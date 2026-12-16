# IndrasMirror/ERNIE-5.5-Flash-XQ-Uncensored

## Resumen

ERNIE-5.5-Flash-XQ-Uncensored es una cuantización agresiva a 2 bits (2,65 bits por peso de media) de ERNIE-5.5-Flash-Preview, el modelo MoE de 280.000 millones de parámetros de Baidu con 43 capas, 512 expertos enrutados por capa (top-10 más un experto compartido) y 1 millón de tokens de contexto. La publica el desarrollador independiente IndrasMirror bajo licencia Apache 2.0, con el objetivo de hacer viable la inferencia del modelo completo en una única GPU de consumo: una RTX 4090 de 24 GB junto con unos 96 GB de RAM del sistema.

El paquete pesa 99,9 GB repartidos en diez ficheros de 10 GiB que se recomponen con `cat`, y emplea precisión mixta: los expertos enrutados (unos 270.000 millones de los 280.000 millones de parámetros) se cuantizan en tipos IQ2/IQ3 elegidos por capa para minimizar el error de salida, mientras que atención, expertos compartidos y router se mantienen en Q8_0 (el router en F32). Además, se ha aplicado una ablación direccional de rango 1 de la dirección de rechazo en las capas 12 a 39, integrada en los pesos, para eliminar la mayoría de las negativas a peticiones dañinas.

La relevancia de esta ficha es doble: por un lado, demuestra una técnica de cuantización mixta extrema para modelos MoE de gran tamaño; por otro, es un lanzamiento preliminar de un único desarrollador, medido en un solo equipo, que no funciona en llama.cpp, Ollama ni LM Studio, sino únicamente en el motor Xolotl. Las cifras de rendimiento y calidad deben interpretarse con esa cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 43 capas (37 de ventana deslizante comprimida y 6 de atención dispersa), 512 expertos enrutados por capa (top-10 más experto compartido), residuales de hiperconexión |
| Parámetros totales | ~280.000 millones (modelo base); ~270.000 millones en expertos enrutados |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.000.000 de tokens (modelo base) |
| Tipos de cuantización | Precisión mixta: expertos enrutados en IQ2/IQ3 (2,65 bits por peso de media), resto en Q8_0, router en F32; edición de rechazo por ablación direccional de rango 1 en capas 12-39 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 10 partes de 10 GiB (`ERNIE-5.5-Flash-XQ-Uncensored.gguf.part-01-of-10` a `-10-of-10`), más `SHA256SUMS` y `tokenizer/` |

## Arquitectura y entrenamiento

El modelo base, ERNIE-5.5-Flash-Preview de Baidu, es un transformer de mezcla de expertos con 43 capas: 37 emplean atención de ventana deslizante comprimida y 6 atención dispersa. Cada capa contiene 512 expertos enrutados, de los que se activan los 10 mejores más un experto compartido, y utiliza residuales de hiperconexión. El contexto nativo alcanza 1 millón de tokens. Los expertos enrutados concentran unos 270.000 millones de los 280.000 millones de parámetros totales.

Esta versión XQ no ha sido reentrenada: los expertos se recuantizaron a partir de los pesos maestros FP8 de Baidu, usando el modelo FP8 como profesor, mediante un pipeline privado que asigna a cada tensor de experto el formato IQ2 o IQ3 con menor error de salida medido para el presupuesto de tamaño del fichero. El resto de componentes (atención, expertos compartidos y router) se derivan en Q8_0 desde los maestros FP8. La edición de rechazo se midió en el propio motor y se eliminó de los escritores residuales de las capas 12 a 39. El autor menciona que la decodificación especulativa DSpark (el drafter propio del modelo) está en desarrollo y no está incluida en las cifras publicadas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento (thinking) activado por defecto, con control mediante `reasoning_effort` (low, medium, high o none para desactivarlo).
- Soporte de tool calling y function calling a través del servidor de Xolotl, con API compatible con OpenAI y Anthropic.
- Conversaciones multi-turno con reutilización de prefijo: un turno de seguimiento de +190 tokens sobre una conversación de 25K tokens tarda 2,1 s.
- Contexto largo de hasta 1 millón de tokens en el modelo base (el rendimiento medido se limita a prompts de hasta 25K tokens).
- Edición de rechazo integrada en los pesos: en las mediciones del autor, de 48 peticiones dañinas solo se rechazan 5, y de 32 peticiones inocuas se rechazan 0.
- No se documentan capacidades de visión, audio ni agentes multi-paso más allá del tool calling.

## Casos de uso

- Servidor local de inferencia para desarrolladores con una RTX 4090 y 96 GB de RAM: permite ejecutar un MoE de 280.000 millones de parámetros íntegramente residente en un PC de gama alta, con unas 14-15 tok/s de decodificación y 115-120 tok/s de prefill servido en prompts de 6,5K a 25K tokens.
- Asistentes conversacionales de contexto largo en inglés o chino: el modelo base soporta 1 millón de tokens y la reutilización de prefijo permite continuar conversaciones de 25K tokens con latencia de 2,1 s por turno de seguimiento.
- Integración en pipelines con tool calling: el servidor expone API compatible con OpenAI y Anthropic, de modo que puede conectarse a clientes existentes que invoquen funciones externas (búsqueda, ejecución de código, consultas a bases de datos).
- Evaluación de técnicas de cuantización extrema en MoE: sirve como referencia práctica de cuantización mixta por capa a 2,65 bits por peso, con datos de error de primer token (KL mediana de 0,008 frente a la versión de 4,25 bits en 32 prompts inocuos).
- Investigación sobre edición de rechazo (abliteración): el paquete documenta el método (ablación direccional de rango 1 en capas 12-39) y sus resultados medidos, útil para estudiar cómo afecta la eliminación de la dirección de rechazo al comportamiento del modelo.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en local sobre hardware propio, los datos no salen del equipo, siempre que se acepte la licencia Apache 2.0 y las advertencias de uso responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las comparaciones con el modelo a plena precisión no se han realizado todavía. Los únicos datos de calidad publicados son internos, frente a la misma versión cuantizada a ~4,25 bits por peso con la misma edición de rechazo, sobre 32 prompts inocuos: coincidencia del primer token de respuesta en 27 de 32 casos y KL mediana de 0,008 (media 0,75).

Datos de velocidad medidos por el autor en una RTX 4090 de 24 GB con un arena de 80 GiB de RAM:

| Medida | Valor |
|---|---|
| Decodificación (32-128 tokens, greedy) | 13,4-14,4 tok/s |
| Prefill, prompt de 1,9K tokens (`ernie_generate`, fragmentos de 128 filas) | 94 tok/s |
| Prefill servido, prompts de 6,5K y 25K tokens (`--prefill-chunk 256`) | 115-120 tok/s |
| Decodificación servida | 14-15 tok/s |
| Turno de seguimiento de +190 tokens sobre conversación de 25K (prefijo reutilizado) | 2,1 s |

## Requisitos de hardware

- VRAM estimada: 24 GB de GPU (RTX 4090) más un arena de RAM del sistema de 80 GiB; el autor recomienda unos 96 GB de RAM libre en total. El parámetro `--arena-gib` permite reducirla, a costa de leer algunos expertos desde SSD.
- GPU recomendadas: una NVIDIA con 24 GB de VRAM (RTX 4090, arquitectura sm_89 según las instrucciones de compilación). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabida en GPU de consumo: sí, en una RTX 4090 de 24 GB, siempre que el sistema tenga ~96 GB de RAM.
- Requisitos de software: Linux, CUDA 12 o 13, y unos 200 GB de SSD durante la unión de las partes (~100 GB después).
- Opciones de despliegue: exclusivamente el motor Xolotl (`ernie_generate` y `python3 -m serve.server --engine strata`), construido sobre Strata y ggml/llama.cpp. El autor advierte que este fichero no es un GGUF utilizable en llama.cpp, Ollama ni LM Studio, porque esos motores aún no soportan ERNIE-5.5.
- Latencia y throughput: ver la tabla de la sección de benchmarks (13,4-14,4 tok/s de decodificación, 115-120 tok/s de prefill servido).

## Comparativa con modelos similares

No hay datos de benchmarks del modelo frente a alternativas, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Licencia | Motor de ejecución |
|---|---|---|---|---|
| ERNIE-5.5-Flash-XQ-Uncensored (este fichero) | ~280.000 M totales, 2,65 bits por peso, 99,9 GB | 1M tokens (base) | Apache 2.0 | Xolotl (exclusivo) |
| ERNIE-5.5-Flash-Preview (base, Baidu) | ~280.000 M totales, FP8 | 1M tokens | Apache 2.0 | Motores con soporte ERNIE-5.5 |
| ERNIE-5.5-Flash-XQT-Uncensored (IndrasMirror) | ~280.000 M totales, edición trellis, 92,9 GB | 1M tokens (base) | Apache 2.0 | Xolotl main |
| ERNIE-5.5-Flash-Preview a ~4,25 bits por peso (referencia del autor) | ~280.000 M totales | 1M tokens (base) | Apache 2.0 | Xolotl |

No se dispone de comparativas con modelos de otros fabricantes de tamaño o categoría similares en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento preliminar de un modelo preliminar, hecho por un único desarrollador y medido en un solo PC (RTX 4090, Ryzen 7 5700X, 110 GB de RAM, un NVMe); las cifras no han sido replicadas de forma independiente.
- No hay benchmarks contra el modelo a plena precisión; la evaluación de calidad se limita a 32 prompts inocuos frente a una cuantización de 4,25 bits.
- La cuantización a 2,65 bits por peso puede degradar tareas sensibles a la precisión numérica; el propio autor señala que en algunos prompts la respuesta comienza de forma distinta aunque válida.
- La edición de rechazo reduce las negativas a peticiones dañinas de 48 a 5 sobre 48; el usuario es responsable del uso que haga del modelo y de cumplir la normativa aplicable.
- Idiomas soportados únicamente inglés y chino; no se documenta rendimiento en castellano.
- Dependencia total del motor Xolotl: no funciona en llama.cpp, Ollama ni LM Studio, lo que limita la portabilidad y la integración en infraestructuras estándar.
- Requisitos de hardware poco convencionales: 24 GB de VRAM más ~96 GB de RAM y ~200 GB de SSD durante la instalación.
- La decodificación especulativa DSpark no está incluida en las cifras de rendimiento publicadas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes derivados deben conservar los avisos de licencia correspondientes.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/ERNIE-5.5-Flash-XQ-Uncensored
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Edición trellis más pequeña: https://huggingface.co/IndrasMirror/ERNIE-5.5-Flash-XQT-Uncensored
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentación de ERNIE en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/ERNIE.md
- Motor Strata: https://github.com/Niko1221/Strata
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor (Ko-fi): https://ko-fi.com/indrasmirror
