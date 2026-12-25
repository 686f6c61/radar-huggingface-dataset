# muslimanim/Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K

## Resumen

Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K es un fine-tune multimodal del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario muslimanim el 22 de diciembre de 2026. El modelo parte de una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, 3.000 millones activos por token y una ventana de contexto de 262.144 tokens gestionada con una caché KV en formato HMFP8. Sobre ese base se han fusionado una LoRA de código (rango 32, alpha 32, en BF16), una LoRA SimPO de EfficientThink para reducir el razonamiento repetitivo y un proceso de abliteración que neutraliza hiperconexiones en las capas 6 a 35.

El modelo está empaquetado específicamente para Tiiny Pocket, un dispositivo de 48 GB de memoria NPU XH2 que ejecuta TiinyOS. El paquete incluye el modelo compilado, el tokenizer y un runtime ARM64 (`tiiny-qwen4-fable5-fast:v1`, derivado de `tiiny-craft-runtime:v6`) que se instala mediante importación local. La etiqueta "Fast" hace referencia a una decodificación optimizada de un token a la vez, con el estado de trabajo en la NPU y doble buffer, que el autor mide en 23,74 tokens/s en un test de nueve chats; una variante experimental con cabeza de predicción multi-token (MTP) alcanzó 27,14 tokens/s pero no se publicó por reproducibilidad inconsistente.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un fine-tune de código sin censura, con 256K de contexto, empaquetado como imagen ejecutable para hardware NPU concreto (no GPU) y con la licencia Apache 2.0 del modelo base. Es un ejemplo de despliegue local especializado más que de un modelo generalista listo para cualquier runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; 40 capas, 8 expertos seleccionados por token |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 262.144 tokens (caché KV en HMFP8) |
| Tipos de cuantizacion | Modelo de lenguaje en 4 bits SSFP; encoder de visión dinámico en 8 bits; tabla PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario TiinyOS: imagen `image.tar.zst` con runtime ARM64, modelo compilado y tokenizer; no se indica safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 32,8 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Descargas / likes | 55 descargas, 4 likes |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen4-35B-A3B, una arquitectura MoE multimodal de 35.000 millones de parámetros con 3.000 millones activos por token y 40 capas. En inferencia se seleccionan ocho expertos por token. La ventana de contexto es de 262.144 tokens, soportada mediante una caché KV en HMFP8. El encoder de visión está cuantizado a 8 bits dinámicos y el modelo de lenguaje a 4 bits SSFP; los embeddings residen en una tabla PLE Q4_0 mapeada en memoria de 11,52 GB.

El entrenamiento añadido sobre el base consta de tres piezas: (1) una LoRA de código fusionada en BF16, con rango 32 y alpha 32; (2) una LoRA SimPO fusionada, EfficientThink, tomada del checkpoint `step_18`, orientada a reducir el razonamiento repetitivo; y (3) una abliteración en BF16 con ortogonalización que tiene en cuenta las hiperconexiones de las capas 6 a 35, orientada a eliminar el rechazo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo DPO o RLHF adicional sobre el checkpoint publicado.

La innovación técnica destacable es el empaquetado de decodificación para la NPU XH2: recompilación del decodificador de un solo token con optimizaciones O3, estado de trabajo alternando entre dos buffers en la NPU, y envío solo de los 32 candidatos más probables al CPU para configuraciones de muestreo compatibles (con lectura del vocabulario completo cuando se activa el modo pensamiento). El autor midió un 16% de mejora en velocidad mediana de generación frente a la versión original Fable-5, con coincidencia exacta de 1.533 tokens de salida en diez pruebas. Existe una variante experimental con cabeza MTP que logró 27,14 tokens/s frente a 23,74 tokens/s del decodificador Fast, con un 63% de aceptación de borradores, pero no se publica por dar resultados distintos con entradas idénticas.

## Capacidades

- Generación de texto y de código (fine-tune de coding con LoRA de rango 32).
- Entrada de imagen y texto simultánea (pipeline image-text-to-text, encoder de visión de 8 bits).
- Razonamiento extenso con ventana de 262.144 tokens, adecuado para documentos largos o código de gran tamaño.
- Modo pensamiento opcional (desactivado por defecto; las etiquetas `think` se procesan con lectura de vocabulario completo).
- Soporte de tool calling y function calling de Qwen4.
- Chat en streaming con imágenes.
- Control de rechazo reducido mediante abliteración (tag `uncensored`).
- Reducción de razonamiento repetitivo vía SimPO/EfficientThink.
- Idiomas concretos no disponibles en la documentación.

## Casos de uso

- Autocompletado y generación de código en repositorios grandes: la ventana de 262.144 tokens permite enviar varios ficheros y dependencias en el prompt sin truncado, útil para tareas de refactorización a nivel de módulo.
- Integración en pipelines de CI/CD con tool calling: el modelo puede invocar funciones para leer errores de compilación, consultar documentación o generar parches, reencajando la respuesta con las herramientas Qwen4.
- Análisis de capturas y diagramas de arquitectura junto con texto: el encoder de visión en 8 bits permite adjuntar pantallas de errores, esquemas de base de datos o bocetos y pedir explicaciones o código asociado.
- Asistentes de desarrollo sin censura en entornos internos: la LoRA de abliteración y el modo sin rechazo resultan útiles para consultas sobre seguridad ofensiva en contextos de pentest autorizados o para evitar falsos positivos en documentación técnica sensible.
- Procesamiento de expedientes o documentación extensa en un único prompt: con 256K de contexto y caché KV cuantizada, caben informes largos o libros completos para resumen y extracción estructurada en local.
- Razonamiento iterativo con reducción de bucles: el componente EfficientThink/SimPO está diseñado para tareas de matemáticas y depuración donde el modelo tiende a repetirse, como resolución de problemas paso a paso o búsqueda de errores en trazas.
- Despliegue en estaciones de trabajo aisladas con Tiiny Pocket: el paquete autocontenido permite importar el modelo en una NPU XH2 de 48 GB sin compilación adicional, adecuado para entornos sin GPU ni acceso a nube.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las pruebas de velocidad del autor en Tiiny Pocket:

| Prueba | Decodificador | Velocidad |
|---|---|---:|
| Test de nueve chats con borrador (límite 256 tokens/respuesta) | MTP experimental | 27,14 tokens/s |
| Test de nueve chats con borrador (límite 256 tokens/respuesta) | Fast de un solo token | 23,74 tokens/s |
| Test de seis chats (límite 160 tokens/respuesta) | Fast vs. Fable-5 original | +16% en mediana de velocidad; 1.533 tokens de salida idénticos en diez pruebas |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo declarado: Tiiny Pocket con NPU XH2 de 48 GB; el modelo reserva 23.040 MB, aproximadamente el 48% de la memoria del dispositivo de 48G.
- Empaquetado para ARM64 con runtime propio (`tiiny-qwen4-fable5-fast:v1`), sin requisito de construir una imagen Docker aparte.
- Consumo de memoria adicional: 11,52 GB de tabla PLE Q4_0 mapeada en memoria.
- No se documenta compatibilidad con CUDA, ROCm, vLLM, llama.cpp, Ollama ni TGI; el paquete es específico de TiinyOS.
- No se dispone de datos de VRAM para GPU ni de si cabe en GPUs de consumo como RTX 4090; por el tamaño del repositorio (32,8 GB) y la cuantización 4-bit SSFP, el autor solo reporta la NPU XH2.
- Latencia y throughput: medidos en el dispositivo Tiiny Pocket, 23,74 tokens/s en decodificación Fast de un token y 27,14 tokens/s con borrador MTP experimental; no hay cifras para otros equipos.
- Restricciones de ejecución en las pruebas: el benchmark fijó los dos decodificadores a los núcleos CPU 0, 9, 10 y 11; en producción el runtime deja la planificación de CPU a TiinyOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K | 35B totales / 3B activos | 262.144 | Apache 2.0 | Paquete TiinyOS (importación local) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la información | Apache 2.0 (heredada) | Hugging Face estándar |
| Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K | 35B totales / 3B activos | 262.144 | Apache 2.0 | Paquete TiinyOS; comparte pesos, encoder y tokenizer con el Fast |
| Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA | LoRA sobre el base | no aplica | no disponible en la información | Hugging Face (LoRA separada) |

La comparación directa con el Fast se refiere al release original Fable-5, que solo difiere en la compilación del decodificador (O3 y doble buffer) y ofrece un 16% menos de velocidad mediana según el autor. La LoRA EfficientThink publicada aparte permite reproducir parcialmente el ajuste de razonamiento repetitivo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la documentación; el modelo está abliterado y sin censura, lo que puede aumentar la probabilidad de contenido no filtrado.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el paquete incluye un runtime ARM64 y una imagen TiinyOS cuyo licenciamiento específico no se detalla en la información disponible.
- Cuantización agresiva (4-bit SSFP, encoder de visión a 8 bits, PLE en Q4_0): puede degradar la calidad frente a la versión FP16 del base.
- Empaquetado no estándar: no se publican pesos en safetensors ni GGUF; el modelo solo se ejecuta en TiinyOS/Tiiny Pocket y no es portable a vLLM, llama.cpp u otros runtimes sin conversión, que no está documentada.
- Reproducibilidad: el autor señala que la variante con borrador MTP daba resultados distintos con entradas idénticas y por eso no se publicó; la versión Fast "genera un token a la vez", por lo que no ofrece decodificación especulativa.
- La versión se instala mediante importación local con API de TiinyOS; el modelo se sirve con el nombre de API `muslimanim/Qwen-Fable5-35B-A3B-Fast-256K`, distinto del ID de Hugging Face, lo que puede provocar confusión en despliegues.
- Modo pensamiento desactivado por defecto; activarlo fuerza la lectura del vocabulario completo en lugar del atajo de candidatos top-32, lo que puede afectar al rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-Fast-Tiiny-256K
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release Fable-5 Uncensored Tiiny 256K: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K
- LoRA EfficientThink SimPO: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA
- Tiiny AI: https://tiiny.ai
- Documentación para desarrolladores de Tiiny: https://dev.tiiny.ai
