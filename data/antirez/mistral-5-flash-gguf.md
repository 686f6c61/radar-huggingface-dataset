# antirez/mistral-5-flash-gguf

## Resumen

`antirez/mistral-5-flash-gguf` es una colección de conversiones a GGUF del modelo multimodal `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicadas por el desarrollador antirez para su motor de inferencia DwarfStar (repositorio `ds4`). Cada archivo empaqueta en un único GGUF el modelo de lenguaje, un predictor MTP (multi-token prediction) y el codificador de imágenes en BF16, de modo que no hace falta un proyector separado.

El modelo base es un Mixture-of-Experts de 422.000 millones de parámetros totales con 24.000 millones activos por token (según la nomenclatura 422B-A24B), con capacidad de entrada de imagen y texto. El interés práctico de esta conversión es que permite ejecutar un modelo de ese tamaño en una máquina única de 128 GB de memoria mediante streaming desde SSD, con cuantizaciones agresivas de 2 bits en los expertos enrutados y Q8_0 en las proyecciones densas.

La relevancia es doble: por un lado, demuestra que es viable servir modelos MoE de más de 400B parámetros en hardware de consumo/disco con técnicas de cuantización por capas y calibración específica; por otro, introduce tipos de tensor propios de DwarfStar (128 y 129) para la variante TQ2, que según el autor obtiene menor perplejidad que IQ2_XXS-Q2_K con el mismo tamaño en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (nomenclatura 422B-A24B del modelo base); decodificador de texto más codificador de imagen BF16 y predictor MTP embebidos |
| Parametros totales | 422.000 millones (según nombre del modelo base; tamaño no verificado por el recuento de parámetros del repo) |
| Parametros activos | 24.000 millones (según nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `--ctx 8192`) |
| Tipos de cuantizacion | Proyecciones densas en Q8_0; expertos enrutados en TQ2/TQ2_5, IQ2_XXS-Q2_K, Q2_K o MXFP4; codificador de imagen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other`) |
| Formato de pesos | GGUF (layout de un solo archivo con visión integrada y predictor MTP), específico para DwarfStar |

Variantes publicadas y tamaño con visión:

| Archivo | Tamaño con visión | Cuantización de expertos |
|---|---:|---|
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-TQ2-TQ2_5-layer.gguf` | 133,75 GiB | TQ2 / TQ2_5 (tipos 128 y 129 de DwarfStar) |
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-IQ2_XXS-Q2_K.gguf` | 133,75 GiB | IQ2_XXS (up) / Q2_K (down) |
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-Q2_K.gguf` | 147,41 GiB | Q2_K |
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-MXFP4.gguf` | 226,32 GiB | MXFP4 (conserva los pesos originales de expertos) |

El tamaño total del repositorio es de 688,5 GB.

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts con 422B parámetros totales y 24B activos, lo que en la práctica implica que cada token solo recorre una fracción de los expertos. Los archivos GGUF conservan esa estructura: las proyecciones densas se guardan en Q8_0 y los expertos enrutados en formatos de 2 bits o MXFP4 según la variante. El paquete incluye además un predictor MTP (activado con `--mtp`) orientado a decodificación especulativa y el codificador de imagen BF16, lo que hace al conjunto un modelo image-text-to-text autocontenido.

La innovación técnica más destacable de la conversión es la calibración diferenciada: según el autor, las proyecciones "up" de 2 bits se calibraron sobre texto y código, y el archivo TQ2 aplica un ajuste adicional a las escalas de la proyección "down" por capa. El resultado, siempre según la información del autor, es un TQ2 con menor perplejidad que IQ2_XXS-Q2_K al mismo tamaño de archivo (133,75 GiB). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de gran escala, con 24B parámetros activos por token.
- Comprensión de imágenes (pipeline image-text-to-text) mediante codificador BF16 embebido en el propio GGUF y flag `--image`.
- Procesamiento de entradas mixtas imagen + texto con layout de visión de archivo único.
- Decodificación especulativa mediante predictor MTP integrado (flag `--mtp`).
- Especialización declarada por el autor en texto y código, al menos en la calibración de cuantización.
- No se documentan en la información disponible capacidades de tool calling, modo de razonamiento explícito con etiquetas think, audio ni otros dominios.

## Casos de uso

- Investigación y experimentación local con modelos de frontera: ejecutar un MoE de 422B parámetros en una sola máquina de 128 GB con streaming desde SSD permite estudiar comportamiento de modelos de gran escala sin infraestructura de clúster.
- Análisis de documentos con imagen y texto: el codificador de visión integrado permite pasar capturas, diagramas o escaneos junto con instrucciones textuales en una única llamada (`--image`), útil para prototipar asistentes documentales.
- Generación asistida de código en un entorno controlado: la calibración de las proyecciones de 2 bits incluye texto y código, por lo que la variante TQ2 es la opción razonable para tareas de programación con la cuantización más agresiva.
- Evaluación comparativa de cuantizaciones: disponer de TQ2, IQ2_XXS-Q2_K, Q2_K y MXFP4 al mismo modelo base permite medir el compromiso perplejidad/tamaño en un benchmark propio.
- Prototipado de decodificación especulativa: el predictor MTP incluido en el GGUF (flag `--mtp`) sirve para estudiar aceleración de generación en modelos MoE de gran escala.
- Validación de motores de inferencia alternativos: los archivos usan tipos de tensor y layout de visión propios de DwarfStar, lo que los convierte en material de prueba para desarrolladores de runtimes GGUF interesados en extensibilidad.
- Experimentación con arquitecturas de memoria externa (SSD streaming): el modelo con 133,75 GiB y caché de expertos configurable (`--ssd-streaming-cache-experts 8000`) es un caso de prueba realista para pipelines que desbordan la VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo aportado por el autor es que la variante TQ2 presenta menor perplejidad que IQ2_XXS-Q2_K con el mismo tamaño (133,75 GiB), sin cifras concretas de perplejidad.

## Requisitos de hardware

- Almacenamiento: se requiere SSD con streaming para ejecutar en una única máquina de 128 GB de memoria; los archivos pesan entre 133,75 GiB y 226,32 GiB con visión.
- VRAM/memoria: no se proporcionan cifras de VRAM por cuantización más allá del peso del archivo en disco; el autor recomienda empezar con Q2_K en una máquina de 128 GB.
- GPU recomendadas: no disponible en la información proporcionada; el proyecto DwarfStar se compila "para tu GPU" pero no se enumeran modelos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible; con 133,75 GiB de pesos, no cabe en GPU de consumo individuales, por lo que el flujo previsto es streaming desde SSD.
- Opciones de despliegue: DwarfStar (`ds4`) compilado con soporte de visión Mistral 5. El soporte en otros lectores GGUF "no está probado" según el autor.
- Ejemplo de ejecución: `hf download antirez/mistral-5-flash-gguf NemoChonk-Flash-422B-A24B-Preview-Q8_0-Q2_K.gguf --local-dir gguf` y `./ds4 -m gguf/... --ssd-streaming --ssd-streaming-cache-experts 8000 --ctx 8192 -p '...'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `antirez/mistral-5-flash-gguf` (esta ficha) | 422B totales / 24B activos (según nombre del base) | no disponible | sin benchmarks públicos; TQ2 con menor perplejidad que IQ2_XXS-Q2_K según autor | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 97.456 descargas, solo DwarfStar |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (modelo base) | 422B totales / 24B activos | no disponible | no disponible | no disponible en esta búsqueda | Hugging Face (origen de la conversión) |
| GGUF Q2_K/Q4_K_M de otros MoE de gran escala (por ejemplo, familias Qwen/Llama de 200-400B) | variable | variable | no disponible | variable | lectores GGUF estándar (llama.cpp) |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada, más allá del propio modelo base y de la advertencia de que el layout de visión de archivo único no está probado en lectores GGUF distintos de DwarfStar.

## Limitaciones y advertencias

- Otras implementaciones: los archivos usan tipos de tensor propios de DwarfStar (128 y 129) y un layout de visión de archivo único; el soporte en otros lectores GGUF no está probado, por lo que no son intercambiables con llama.cpp o Ollama de forma garantizada.
- Cuantizaciones de 2 bits: incluso con calibración por capas, 2 bits en los expertos enrutados es una compresión muy agresiva con riesgo de degradación en tareas sensibles; el autor solo reporta el orden relativo de perplejidad, no cifras absolutas.
- Requisito de streaming: sin streaming desde SSD y 128 GB de memoria, las variantes de 133,75 GiB no son desplegables en una única máquina.
- Licencia: se rige por la Mistral 5 Ecosystem Open-Weight License; las condiciones para uso comercial no están detalladas en la información disponible y deben consultarse en `LICENSE.md` antes de producción.
- Idiomas: no disponible; no se puede asumir cobertura multilingüe.
- Contexto: no documentado; el ejemplo usa 8192 tokens.
- Alucinación y sesgos: no hay información específica disponible; al ser un modelo base de tipo preview, cabe esperar el comportamiento típico de un modelo de lenguaje de gran escala sin datos de alineación publicados.
- Disponibilidad temporal: es un modelo "Preview" con fecha de creación de 18 de diciembre de 2026 y actualización de 26 de diciembre de 2026; las especificaciones pueden cambiar.
- Recuento de parámetros: el ID de Hugging Face advierte que el recuento no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/antirez/mistral-5-flash-gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio DwarfStar: https://github.com/antirez/ds4
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
