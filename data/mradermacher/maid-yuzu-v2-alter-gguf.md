# mradermacher/maid-yuzu-v2-alter-GGUF

## Resumen

`mradermacher/maid-yuzu-v2-alter-GGUF` es una colección de cuantizaciones GGUF estáticas del modelo `rhplus0831/maid-yuzu-v2-alter`, un modelo de fusión (merge) generado con MergeKit y publicado por el usuario rhplus0831. El repositorio lo mantiene mradermacher, que se limita a convertir los pesos originales a formatos GGUF para su uso en entornos de inferencia local como llama.cpp, Ollama o LM Studio, sin aportar entrenamiento propio.

Los metadatos del Hub indican 46.702.792.704 parámetros de pesos completos, es decir, un modelo de aproximadamente 46,7 mil millones de parámetros, con etiqueta de idioma inglés y estado de modelo base. El repositorio ocupa 318,5 GB e incluye 11 cuantizaciones entre Q2_K (17,4 GB) y Q8_0 (49,7 GB), además de una variante IQ4_XS; el autor referencia además cuantizaciones con imatrix en un repositorio separado.

La relevancia es acotada pero práctica: se trata de un modelo pequeño-grande (46,7B) de una fusión comunitaria sin documentación técnica detallada, por lo que el valor principal de este repositorio es permitir ejecutarlo con cuantizaciones que van de 17,4 GB a 49,7 GB según el presupuesto de memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los metadatos solo indican `transformers` y origen MergeKit) |
| Parametros totales | 46.702.792.704 (~46,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estáticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además de variantes imatrix en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base se distribuye en formato Hugging Face `transformers` / safetensors) |

Datos adicionales del repositorio: tamaño total 318,5 GB, 255 descargas, 0 likes, creado el 31 de octubre de 2024, modelo base `rhplus0831/maid-yuzu-v2-alter`, etiquetas `transformers`, `gguf`, `mergekit`, `merge`, `endpoints_compatible`.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura concreta (tipo de atención, número de capas, dimensiones ocultas, cabeceras, tokenizador ni función de activación). Los únicos indicios son las etiquetas `mergekit` y `merge`, que sitúan el modelo como una fusión de dos o más modelos base realizada con MergeKit, y el recuento de parámetros del Hub (46.702.792.704), compatible con un transformer denso de escala ~47B.

Tampoco hay datos sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo ajuste con RLHF, DPO u otro método. La model card del repositorio cuantizado es meramente operativa: describe la conversión a GGUF estática (sin cuantización de tensores de salida, `output_tensor_quantised: 1`, `quantize_version: 2`) y no incluye ficha técnica del modelo original. El usuario cuantizador recomienda las variantes IQ frente a cuantizaciones de tamaño similar y señala que Q4_K_S y Q4_K_M ofrecen buen equilibrio rapidez/calidad.

## Capacidades

- Generación de texto en inglés: es la capacidad mínima garantizada por el etiquetado (`language: en`) y la naturaleza del modelo.
- Razonamiento y conocimiento general: no hay datos verificados sobre su rendimiento en tareas como MMLU, HellaSwag o GSM8K.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible; no se documenta plantilla de chat ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según el tag `language`; no se documentan otros idiomas.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.
- Compatibilidad con endpoints: el repositorio está etiquetado como `endpoints_compatible`.

## Casos de uso

- Inferencia local en estación de trabajo: desplegar la cuantización Q4_K_M (28,5 GB) o Q5_K_M (33,3 GB) con llama.cpp o LM Studio para ejecutar un modelo de ~46,7B en una única GPU de 48 GB o repartido entre dos GPU de 24 GB.
- Experimentación con modelos fusionados: estudiar el comportamiento de un merge comunitario frente a sus antecesores en tareas de generación libre en inglés, siempre con evaluación propia dado que no hay documentación del proceso de fusión.
- Prototipado de chatbots de texto en inglés: usar Q4_K_S o Q4_K_M con una plantilla de chat propia, asumiendo que no se documenta formato de mensajes ni tool calling.
- Procesamiento por lotes sin requisitos de idioma múltiple: con Q8_0 (49,7 GB) en hardware de 80 GB se puede maximizar la fidelidad frente al modelo original en tareas de generación de texto masiva en inglés.
- Servicio de backend compatible con OpenAI: el tag `endpoints_compatible` sugiere uso con endpoints gestionados; en local encaja con vLLM o TGI si se dispone de los recursos, siempre que se validen plantillas y tokenizador.
- Educación y análisis comparativo de cuantizaciones: el repositorio ofrece 11 grados de compresión del mismo modelo, útil para medir la degradación de calidad percibida entre Q2_K (17,4 GB) y Q8_0 (49,7 GB) con pruebas A/B propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en cuantización mínima (Q2_K, 17,4 GB) posible en GPU de 24 GB; la calidad de contexto y generación se degrada notablemente en cuantizaciones de 2 bits, como advierte el propio autor.
- Q3_K (20,5–24,3 GB) y Q4_K (25,5–28,5 GB) caben en una GPU de 32–48 GB (A6000, A100 40/80 GB, L40S, RTX 6000 Ada).
- Q5_K (32,3–33,3 GB) y Q6_K (38,5 GB) requieren 40–48 GB de VRAM o reparto en dos GPU de 24 GB (por ejemplo, dos RTX 4090) con offloading parcial en CPU.
- Q8_0 (49,7 GB) está en el límite de una A100 80 GB o H100 80 GB y requiere considerar la caché KV y el contexto; con ventanas de contexto grandes será necesario reparto multi-GPU.
- No cabe íntegramente en una RTX 4090 (24 GB) salvo en Q2_K–Q4_K con calidad degradada o con offloading parcial a CPU.
- Opciones de despliegue: llama.cpp por ser el formato nativo, Ollama y LM Studio como envoltorios, y vLLM o TGI si el formato GGUF está soportado por la versión usada; los formatos multi-parte requieren concatenar los archivos según indica la model card.
- Latencia y throughput no disponibles: no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Rendimiento conocido | Disponibilidad |
|---|---|---|---|---|---|
| `mradermacher/maid-yuzu-v2-alter-GGUF` | ~46,7B | no disponible | no disponible | no disponible | GGUF (11 cuantizaciones) |
| `rhplus0831/maid-yuzu-v2-alter` (modelo base) | ~46,7B | no disponible | no disponible | no disponible | formato `transformers` |
| `mradermacher/maid-yuzu-v2-alter-i1-GGUF` (imatrix) | ~46,7B | no disponible | no disponible | no disponible | GGUF con imatrix |
| Otras fusiones comunitarias de escala ~47B | no disponible | no disponible | varía | no disponible | GGUF en el ecosistema mradermacher |

No se dispone de datos públicos (contexto, licencia, benchmarks) de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al ser una fusión sin ficha técnica, los sesgos de los modelos de origen son desconocidos y must ser evaluados por el usuario.
- Alucinación: riesgo no mitigado ni documentado; no hay datos de tasas de alucinación ni de pruebas de groundedness.
- Idioma: soporte declarado únicamente para inglés; el rendimiento en castellano no está garantizado.
- Licencia: no disponible; en ausencia de licencia explícita no se debe asumir uso comercial, redistribución o reentrenamiento permitidos. Es un riesgo importante antes de usar el modelo en producción.
- Procedencia incierta: el modelo proviene de un merge comunitario sin documentación de los modelos originales, su data de entrenamiento ni sus exponentes; puedan aplicar restricciones de los modelos fusionados.
- Repositorio de gran tamaño: 318,5 GB en total; descargar solo la cuantización necesaria, no el repositorio completo.
- Cuantizaciones Q2_K y Q3_K degradan la calidad; el autor recomienda Q4 o superiores para uso real.
- Ausencia de benchmarks y de ficha técnica del modelo base: no hay evidencia publicada de su rendimiento frente a alternativas.
- Compatibilidad: requiere verificar la plantilla de chat y el tokenizador antes de exponerlo como endpoint de tipo OpenAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/maid-yuzu-v2-alter-GGUF
- Modelo base: https://huggingface.co/rhplus0831/maid-yuzu-v2-alter
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/maid-yuzu-v2-alter-i1-GGUF
- Página de resumen y descargas del autor: https://hf.tst.eu/model#maid-yuzu-v2-alter-GGUF
- Guía de uso de archivos GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
- Perfil de colaborador citado: https://huggingface.co/nicoboss
