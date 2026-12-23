# mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-GPU-LiteRT es una conversión del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB al formato `.litertlm` de Google LiteRT-LM, con los grafos de prefill y decode reescritos específicamente para el backend GPU de LiteRT-LM en Macs con Apple Silicon. La publicación corre a cargo del usuario mlboydaisuke y no modifica ningún peso respecto al archivo original de OpenBMB: solo adapta la ejecución para aprovechar la GPU en lugar de la CPU.

El modelo base es un Mixture of Experts de 15.000 millones de parámetros totales con aproximadamente 2.500 millones activos por token, lo que lo sitúa en la categoría de modelos "grandes pero baratos de inferir". Esta conversión recorta la ventana de contexto a 2.048 tokens (prompt y respuesta combinados), muy por debajo de los 4.096 tokens del archivo de OpenBMB y de los 16.384 de la variante 16k del mismo autor.

Su relevancia es acotada pero práctica: permite ejecutar un MoE de 15B en local sobre un Mac con GPU Apple Silicon usando un runtime de Google (LiteRT-LM) en lugar de llama.cpp o MLX, con una licencia Apache 2.0 permisiva. Es una pieza de ecosistema más que un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; grafos reescritos para LiteRT-LM GPU |
| Parámetros totales | 15B (según el nombre del modelo base) |
| Parámetros activos | 2,5B (según el nombre del modelo base) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta juntos) |
| Tipos de cuantización | Pesos en int8 en el archivo por defecto; variante opcional con cuatro grupos de capas fully connected en int4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamaño del repositorio | 24,9 GB |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Librería | litert-lm |
| Backend | Solo GPU (`backend_constraint: gpu`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con arquitectura Mixture of Experts: 15B parámetros totales y 2,5B activos por token. La conversión de mlboydaisuke no altera los pesos, solo reescribe los grafos de prefill y decode para el backend GPU de LiteRT-LM. El archivo por defecto mantiene los pesos en int8; un segundo archivo opcional (`MiniCPM5-15B-A2.5B_gpu_int4-fc.litertlm`) cuantiza a int4 las capas fully connected de cuatro grupos, lo que acelera la decodificación a costa de precisión.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas del modelo original más allá de la propia arquitectura MoE. La contribución técnica de esta ficha es únicamente de despliegue: compatibilidad con LiteRT-LM 0.20.0, 0.20.1, 0.21.0 y nightlies 0.21.0.dev20261203 y 0.21.0.dev20261213. La versión 0.19.2 no arranca en GPU porque el MoE solo soporta `activation='gelu_tanh'`.

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe (idiomas no documentados).
- Razonamiento matemático básico: el autor verificó respuestas correctas en las preguntas 0 a 2 del test set de GSM8K.
- Generación de código: la model card incluye un ejemplo de función Python para detectar años bisiestos.
- Conversaciones multi-turno mediante `create_conversation()` de LiteRT-LM.
- Inferencia en GPU Apple Silicon vía LiteRT-LM; no funciona en CPU con este archivo.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente local en Mac con Apple Silicon: ejecutar un MoE de 15B en GPU sin depender de la nube, usando LiteRT-LM como runtime y el archivo `.litertlm` directamente con `litert_lm.Engine`.
- Prototipado de aplicaciones LiteRT-LM: validar integraciones con la API de Google (conversaciones, backend GPU) antes de pasar a modelos mayores o a producción en dispositivos.
- Generación de código en local para tareas cortas: funciones auxiliares, scripts de automatización o snippets Python, aprovechando la ventaja de velocidad de un MoE con 2,5B activos.
- Evaluación comparativa de cuantizaciones: usar el archivo por defecto (int8) y el archivo int4-fc para medir el compromiso entre velocidad de decodificación (1,11x en el int4) y precisión en GSM8K.
- Pruebas de razonamiento matemático acotado: preguntas de aritmética de primaria o problemas de varios pasos que quepan en 2.048 tokens.
- Investigación sobre runtimes alternativos: comparar LiteRT-LM frente a llama.cpp o MLX con el mismo modelo base para decidir qué stack conviene en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. Los únicos datos aportados por el autor son:

| Prueba | Archivo por defecto (int8) | Archivo int4-fc |
|---|---|---|
| GSM8K test, preguntas 0-2 (nightly 0.21.0.dev20261203) | Correctas | Preguntas 0 y 1 correctas, 2 incorrecta |
| GSM8K test, preguntas 0-2 (nightly 0.21.0.dev20261213) | Correctas | No documentado |
| GSM8K test, 300 preguntas | Respuestas correctas (recuento no indicado) | Menos correctas que el archivo por defecto |
| Longitud media de respuesta (GSM8K, 300 preguntas) | 241,2 tokens nuevos | 282,7 tokens nuevos |
| Respuestas que agotan el contexto de 2.048 tokens | 4 de 300 | 12 de 300 |
| Velocidad de decodificación (mediana) | Referencia | 1,11x respecto al archivo por defecto |

No hay datos de MMLU, HumanEval, velocidad absoluta en tokens por segundo ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa 24,9 GB; el autor recomienda unos 17 GB libres para el archivo del modelo más sus cachés GPU (dos archivos de 7.966.861.472 y 25.318.104 bytes, unos 8 GB juntos).
- GPU recomendada: Apple Silicon; las pruebas del autor se hicieron en un Mac Studio M4 Max con 128 GB de RAM y macOS 27.0.
- No funciona en CPU con este archivo: el header declara `backend_constraint: gpu` y litert-lm 0.21.0 falla con `Main backend constraint mismatch`.
- No se ha probado en otros Macs, en móviles ni en GPU NVIDIA o AMD.
- Runtime: LiteRT-LM, versiones 0.20.0, 0.20.1, 0.21.0 y nightlies 0.21.0.dev20261203 y 0.21.0.dev20261213. Requiere Python 3.10 o superior.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.litertlm` es específico de LiteRT-LM.
- Latencia y throughput absolutos: no disponibles. Solo se conoce la mejora relativa de 1,11x en decodificación del archivo int4 frente al int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPU-LiteRT (esta ficha) | 15B totales / 2,5B activos | 2.048 | Apache 2.0 | `.litertlm` (solo GPU) | Hugging Face, 77 descargas |
| openbmb/MiniCPM5-15B-A2.5B-LiteRT | 15B / 2,5B | 4.096 | Apache 2.0 | `.litertlm` (CPU y GPU) | Hugging Face, repositorio oficial de OpenBMB |
| mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT | 15B / 2,5B | 16.384 | Apache 2.0 (presumible) | `.litertlm` | Hugging Face, mismo autor |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | No disponible | Apache 2.0 | Pesos originales | Hugging Face |

La comparativa directa es con las otras dos conversiones LiteRT-LM del mismo modelo base: la oficial de OpenBMB (contexto 4.096, funciona en CPU y GPU) y la variante 16k del mismo autor. Esta ficha se distingue por estar optimizada solo para GPU Apple Silicon y por un contexto recortado a 2.048 tokens.

## Limitaciones y advertencias

- Contexto muy reducido: 2.048 tokens para prompt y respuesta juntos. Al agotarlo, LiteRT-LM devuelve `RESOURCE_EXHAUSTED` y los mensajes posteriores de la misma conversación fallan con `Task failed with state: 7`; hay que abrir una conversación nueva.
- Solo GPU: el archivo no arranca en CPU. Para CPU hay que usar el archivo de OpenBMB.
- Restricción de backend declarada en el header desde el 2026-12-23; versiones anteriores del archivo no la llevaban.
- Incompatibilidad con litert-lm 0.19.2 en GPU por la restricción `activation='gelu_tanh'` en MoE.
- En litert-lm 0.20.0 y 0.20.1 se registran avisos `Invalid decode and sample result` y aparecen marcas `<s>` sueltas en las respuestas; en 0.21.0.dev20261203 no se observaron en 300 respuestas.
- El archivo int4-fc es menos preciso en GSM8K y genera respuestas más largas, con más casos de agotamiento de contexto.
- Riesgo de alucinación: no documentado, pero es un modelo de 15B con 2,5B activos y contexto corto, por lo que conviene validar salidas en tareas factuales.
- Sesgos: no documentados.
- Idiomas: no documentados; no hay garantía de buen rendimiento fuera del inglés.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- No se ha probado en plataformas distintas de macOS 27.0 sobre Apple Silicon.
- Las pruebas del autor son limitadas (3 preguntas de GSM8K en la mayoría de casos); no hay evaluación exhaustiva publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Conversión LiteRT-LM oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Conversión 16k del mismo autor: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
