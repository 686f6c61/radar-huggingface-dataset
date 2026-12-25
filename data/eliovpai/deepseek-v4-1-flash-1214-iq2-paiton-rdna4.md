# EliovpAI/DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4 es una cuantización de 2 y 3 bits realizada por EliovpAI sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos (MoE) orientado a generación de texto. El paquete está diseñado específicamente para ejecutarse con el motor Paiton sobre dos tarjetas AMD Radeon AI PRO R9700 (32 GB cada una) en un equipo con abundante RAM, y no es compatible con otros motores de inferencia.

La cuantización promedia 2,63 bits por peso de experto (incluyendo factores de escala): 14 de las 40 capas quedan íntegramente en 3 bits y las otras 26 en 2 bits con la proyección descendente en 3 bits. El modelo original distribuye estos pesos en 4 bits (MXFP4). El resultado ocupa 432,4 GB en el repositorio y exige al menos 96 GB de RAM para arrancar, con 256 GB o más para velocidad plena.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de gama profesional AMD (RDNA4) con ROCm, algo poco habitual en el ecosistema. La evaluación del autor muestra una pérdida global pequeña frente al original (87,8 % frente a 88,1 % en la primera pasada sobre 3.484 preguntas), aunque con una caída medible en MMLU-Pro.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | Probado hasta 64K tokens (el modelo base puede soportar más; no disponible) |
| Tipos de cuantización | 2 bits y 3 bits (formato propietario Paiton; media de 2,63 bits por peso de experto) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Propietario del motor Paiton (no es safetensors ni GGUF) |

Detalle de la cuantización por componente:

| Componente | Original | En esta versión |
|---|---|---|
| Expertos enrutados | 4 bits (MXFP4) | 14 capas (10, 11, 24-31, 36-39) en 3 bits; 26 capas en 2 bits con proyección descendente en 3 bits |
| Expertos compartidos | FP8 (E4M3) | Pesos originales sin cambios |
| Cabeza de salida | BF16 | 8 bits |
| Tablas Engram | E4M3 | Filas originales sin cambios |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de DeepSeek, con 40 capas y expertos enrutados y compartidos. La versión publicada conserva los expertos compartidos y las tablas Engram byte a byte, y solo recuantiza los expertos enrutados y la cabeza de salida. El modelo original también procesa imágenes; esta versión es solo texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable de esta release es el formato Paiton, un esquema de cuantización a 2 y 3 bits diseñado para RDNA4 que incluye una heurística de omisión: cuando un token selecciona un experto residente en RAM con un peso de enrutamiento inferior a 0,155, el servidor salta ese experto. El servidor además emplea decodificación con drafting (decodificación especulativa) activada.

## Capacidades

- Generación de texto en general, con soporte de razonamiento y modo de pensamiento (thinking mode) en el modelo base, aunque el modo thinking no se ha evaluado en esta cuantización.
- Resolución de problemas matemáticos, incluidos problemas de competición (AIME 2025 evaluado con thinking).
- Generación de código (evaluado con HumanEval+).
- Seguimiento de instrucciones (evaluado con IFEval).
- Manejo de contexto largo, evaluado entre 16K y 64K tokens.
- Soporte de tool calling: se aceptan `tool_choice` con valor `"required"` y funciones con nombre, pero se comportan como `"auto"`; la llamada no está garantizada y el modelo puede invocar otra herramienta, por lo que conviene revisar `tool_calls` y no `finish_reason`.
- Capacidades multimodales (imágenes): el modelo base las tiene, pero esta versión es solo texto.
- Salida JSON estructurada: no soportada de forma fiable; se recomienda pedir JSON plano en el prompt.

## Casos de uso

- Inferencia local en estación de trabajo con dos Radeon AI PRO R9700: el paquete está pensado para este hardware concreto y permite servir el modelo con una API compatible con OpenAI en el puerto 8000 mediante el script `run-ds41.sh`.
- Generación de código asistida en entornos con restricciones de GPU: HumanEval+ de 90,9 % lo sitúa a la par del original (89,6/90,2 %), lo que lo hace adecuado para autocompletado y revisión de código en un servidor local AMD.
- Razonamiento matemático en pipelines internos: GSM8K de 94,6 % permite resolver problemas de palabras y cálculos en flujos automatizados sin depender de servicios en la nube.
- Procesamiento de documentos largos: el contexto probado hasta 64K tokens con 85,0 % de acierto permite resumir o extraer información de contratos, informes o expedientes extensos.
- Atención al cliente y chat multi-turno: la API compatible con OpenAI facilita integrarlo en aplicaciones existentes, siempre que se eviten `response_format` y `structured_outputs`.
- Investigación sobre cuantización extrema en RDNA4: el repositorio documenta métodos, métricas de KL y comparativas frente al original, útil para estudiar el impacto de 2/3 bits en MoE.
- Evaluación de tool calling en agentes: aunque el comportamiento de las herramientas es aproximado, sirve para prototipar agentes que revisen `tool_calls` en el cliente y no dependan de garantías de llamada.

## Benchmarks y rendimiento

| Test | Preguntas | Original, dos pasadas | Esta versión |
|---|---|---|---|
| HumanEval+ (código) | 164 | 89,6 / 90,2 % | 90,9 % |
| GSM8K (problemas de matemáticas) | 1.319 | 93,9 / 94,3 % | 94,6 % |
| MMLU-Pro (conocimiento) | 1.400 | 82,4 / 83,1 % | 81,1 % |
| IFEval (seguimiento de instrucciones) | 541 | 88,7 / 87,2 % | 87,6 % |
| Contexto largo, 16K a 64K tokens | 60 | 86,7 / 86,7 % | 85,0 % |
| KL, prompts de chat (menor es mejor) | 58 | 0 | 0,0731 |
| KL, prompts largos (menor es mejor) | 119 | 0 | 0,0867 |

Además, el autor reporta sobre 3.484 preguntas globales: 87,8 % en esta versión frente a 88,1 % en la primera pasada del original y 88,4 % en la segunda. Frente a la primera pasada, la diferencia es de 0,4 puntos antes de redondear, con intervalo del 95 % de -1,1 a +0,4, sin diferencia clara global. En MMLU-Pro la caída es de 1,3 puntos respecto a la primera pasada (-2,7 a +0,1) y de 1,9 respecto a la segunda (-3,3 a -0,6), lo que apunta a una pérdida pequeña pero real. En AIME 2025 con thinking, sobre 30 problemas y cuatro intentos, el original acertó 119 de 120 y esta versión 115; la versión además genera de media 814 tokens más por respuesta (un 19 % más), lo que alarga la espera. Todo se midió con temperatura 0 y sin thinking, salvo el AIME, que es con thinking y muestreo.

## Requisitos de hardware

- Dos GPU AMD Radeon AI PRO R9700 (32 GB cada una), conectadas por PCIe Gen4 x16 o superior.
- 96 GB de RAM para arrancar; 256 GB o más para velocidad completa. Los expertos que no caben en las tarjetas quedan en RAM y los calcula la CPU.
- 400 GB de espacio en una unidad NVMe.
- CPU con AVX2 y Linux con driver amdgpu y Docker.
- Opciones de despliegue: solo el motor Paiton mediante el plugin `paiton-vllm-plugin`; no sirve vLLM estándar, llama.cpp u Ollama, ya que los pesos no son safetensors ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada (el README del repositorio del plugin contiene velocidades medidas que no se detallan aquí).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | MIT (heredada; no confirmado en la ficha) | Hugging Face, repo oficial | 4 bits MXFP4, multimodal, ~88,1-88,4 % global; necesita hardware mayor (evaluado en dos MI355X) |
| Esta versión (Paiton RDNA4) | no disponible | probado hasta 64K | MIT | Hugging Face (432,4 GB) | 2,63 bits/peso, solo texto, exclusivo para Paiton en dos R9700 |

No se dispone de其他 modelos comparables de similar tamaño y formato dentro de la información suministrada.

## Limitaciones y advertencias

- Los pesos solo funcionan con la imagen de release de Paiton; otros programas no pueden cargarlos.
- No es multimodal: el modelo base acepta imágenes, pero esta versión es solo texto.
- No es fiable la salida JSON estructurada (`response_format`, `structured_outputs`): la mayoría de solicitudes fallaron en las pruebas; hay que pedir JSON plano en el prompt.
- `tool_choice` con `"required"` o función con nombre se comporta como `"auto"`; la llamada no está garantizada y puede invocar otra herramienta. Comprobar `tool_calls` en el cliente.
- `bad_words` y `prompt_logprobs` no tienen efecto; la misma `seed` no reproduce el texto y `/v1/completions` con `echo` y `logprobs` devuelve HTTP 500.
- Pérdida de precisión en MMLU-Pro (1,3 a 1,9 puntos), posible pérdida en razonamiento matemático con thinking (AIME 2025: 3,3 puntos menos en media por problema, intervalo -7,4 a +0,7) y respuestas más largas en thinking (+814 tokens, ≈19 %).
- No evaluados: modo thinking de forma amplia, respuestas con muestreo ni contextos superiores a 64K.
- Sesgos: no disponibles en la información proporcionada; al ser una cuantización agresiva de 2/3 bits, el riesgo de alucinación y degradación en casos límite puede aumentar frente al original.
- Idiomas: no disponibles; el modelo base puede ser multilingüe, pero no se confirma aquí.
- Licencia MIT en el repositorio de cuantización, pero conviene verificar la licencia del modelo base para uso comercial.
- Heurística de omisión de expertos con peso de enrutamiento inferior a 0,155 para expertos en RAM; puede afectar a la calidad en consultas cercanas al umbral.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- README de la versión concreto: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/deepseek-v41-flash-1214-rdna4-rocm10-vllm029-20261223-r1/models/DeepSeek-V4.1-Flash-1214
