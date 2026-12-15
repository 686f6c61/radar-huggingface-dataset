# exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantización de 4 bits en formato oQ (oMLX) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, ventana de contexto de 1 millón de tokens y torre de visión. La variante base ha sido sometida a una ablación direccional para eliminar los rechazos (uncensored), y esta versión cuantizada conserva la torre de visión, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) para decodificación especulativa.

El modelo está publicado por exalandru bajo licencia Apache 2.0 y está pensado para ejecutarse en Apple Silicon mediante oMLX. Su relevancia radica en que demuestra que una cuantización agresiva a 4 bits (4,96 bits/peso de media) puede mantener intacta la eliminación de rechazos medida con 100 prompts de JBB-Behaviors (0/100 frases de rechazo), además de acelerar la decodificación un 53 % mediante la cabeza MTP actualizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet, expertos enrutados (256 por capa), experto compartido y torre de visión |
| Parametros totales | 56,82B (según la tabla de cuantización del autor; el recuento de parámetros del repo no está verificado) |
| Parametros activos | 3B (según la model card: "35B MoE, 3B active") |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ4e (4-bit mixto, imatrix-calibrado con refinamiento Hessian); variantes oQ5e, oQ6e, oQ8e y oQh |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | Safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 256 expertos enrutados por capa, un experto compartido y capas de atención que combinan DeltaNet y atención estándar. La cuantización oQ4e distribuye la precisión de forma heterogénea: los expertos enrutados (32,21B parámetros) se almacenan a 4 bits afín con grupo 64 y ponderación imatrix (4,50 bits/peso); atención, DeltaNet, experto compartido y mixers (2,83B) a 8 bits con 0,51B a 6 bits y normas/router en BF16; la cabeza MTP (0,86B) a 4 bits con proyecciones a 8 bits; la torre de visión (0,45B) en BF16; y la tabla de embeddings n-gram (20,48B) a 4 bits con grupo 32. El total en disco es de 32,80 GiB (4,96 bits/peso de media; 4,93 sin la tabla n-gram).

El proceso de ablación direccional afecta a los escritores residuales de las capas 8 a 33: las proyecciones `out_proj` de DeltaNet, `o_proj` de atención y `down_proj` del experto compartido permanecen a 8 bits en todas las capas editadas, mientras que las `down_proj` de los expertos enrutados están a 4 bits en las 26 capas editadas. La cuantización se calibró con oMLX v0.8.6rc1 sobre el dataset `oqe_code_multilingual` (1.024 muestras × 512 tokens). La cabeza MTP proviene de la revisión `c93e56b8` de Qwen/Qwen4-35B-A3B (actualización del 7 de diciembre de 2026), más reciente que la que incluía el modelo base sin cuantizar de OpenUncensored.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (desactivable mediante `reasoning_effort: "off"` en los kwargs del chat template).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de visión de 0,45B parámetros conservada en BF16.
- Decodificación especulativa mediante la cabeza MTP incluida, con aceleración de aproximadamente 1,5x en oMLX.
- Contexto largo de hasta 1 millón de tokens.
- Respuestas sin rechazos ante prompts dañinos (0/100 en JBB-Behaviors con thinking off).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesión sin truncamiento.
- Procesamiento de documentos extensos con imágenes: al combinar la torre de visión con el contexto de 1M tokens, puede analizar informes, facturas o capturas de pantalla junto con texto largo en una sola pasada.
- Generación de código en local sobre Apple Silicon: la cuantización oQ4e (32,8 GiB) cabe en equipos con 48-64 GB de memoria unificada, y la cabeza MTP acelera la decodificación un 53 % respecto a la inferencia sin especulación.
- Investigación sobre seguridad y alineación: la variante sin rechazos permite estudiar comportamiento del modelo ante prompts dañinos (por ejemplo, con JBB-Behaviors) sin que los filtros de rechazo oculten las respuestas.
- Evaluación comparativa de cuantizaciones: las variantes oQ4e/oQ5e/oQ6e/oQ8e permiten medir el impacto de la precisión en calidad y velocidad sobre el mismo modelo base.
- Asistentes de razonamiento con modo thinking: el modo de razonamiento activado por defecto es adecuado para tareas de matemáticas o explicaciones paso a paso, y puede desactivarse para respuestas rápidas.
- Procesamiento de lenguaje natural con embeddings n-gram: la tabla de 20,48B parámetros conservada permite experimentar con modelos que combinan embeddings n-gram con atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una comprobación de rechazos y medidas de velocidad:

| Prueba | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta (JBB-Behaviors, 100 prompts) | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revisión manual) | 0 | 0 | 0 | 1 |

Velocidad de decodificación en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, 3 prompts, media sobre 448 tokens, KV cache a 8 bits, PLE SSD offload activado):

| Configuración | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulación | 100 tok/s | 105 tok/s | 103 tok/s | 109 tok/s |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

La cabeza MTP actualizada es entre un 6 % y un 15 % más rápida que la original, y la salida es idéntica con o sin MTP. Con el modelo completamente en RAM y el KV cache sin cuantizar, las velocidades se mantienen dentro del 2 % de estas cifras.

## Requisitos de hardware

- VRAM/memoria estimada: 32,8 GiB en disco para los pesos en oQ4e; el modelo está diseñado para ejecutarse en memoria unificada de Apple Silicon con oMLX, con opción de offload de la tabla PLE a SSD.
- GPU recomendadas: Apple Silicon (M3 Ultra es la plataforma de referencia en las mediciones del autor); no hay datos para GPU NVIDIA/AMD en la información disponible.
- Cabe en GPU de consumo: no hay datos para GPU de consumo NVIDIA/AMD; en Apple Silicon requiere equipos con 48-64 GB de memoria unificada como mínimo.
- Opciones de despliegue: oMLX (librería MLX) con "Trust Remote Code" activado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 109 tok/s sin especulación y 167 tok/s con MTP en oQ4e sobre M3 Ultra (greedy, 3 prompts, KV cache a 8 bits).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | 56,82B totales / 3B activos | 1M | oQ4e (4-bit mixto) | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B totales / 3B activos | 1M | oQ8e (8-bit mixto) | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B MoE / 3B activos | 1M | BF16 | Apache 2.0 | Multiplataforma |
| Qwen4-35B-A3B (original) | 35B MoE / 3B activos | 1M | BF16 | Apache 2.0 | Multiplataforma |

El oQ4e ofrece el menor tamaño en disco (32,8 GiB) y la mayor velocidad (167 tok/s con MTP) de la familia, con 0/100 rechazos; el oQ8e es más preciso pero ocupa más y tiene 2/100 frases de rechazo (1 rechazo real). No se dispone de datos de benchmarks de calidad que permitan comparar el impacto de la cuantización en tareas estándar.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablación direccional para eliminar rechazos; puede producir contenido dañino o inapropiado y no es apto para despliegues orientados al público sin filtros adicionales.
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición de ablación según advierte la model card de OpenUncensored, aunque la comprobación del autor muestra 0/100 rechazos.
- Requiere "Trust Remote Code" activado, lo que implica ejecutar código personalizado del repositorio.
- Solo se ha validado en oMLX sobre Apple Silicon; no hay datos de funcionamiento en vLLM, llama.cpp u otras plataformas.
- Los idiomas soportados no están documentados.
- El recuento de parámetros del repositorio (35B) no coincide con la tabla de cuantización del autor (56,82B); el propio autor indica que el recuento no está verificado.
- La comprobación de rechazos se hizo con una sola muestra por prompt a temperatura 0,7, por lo que un caso aislado está dentro del ruido de muestreo.
- La licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede conllevar responsabilidades legales y éticas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
- Variantes de mayor precisión: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variantes oQh: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset de evaluación: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
