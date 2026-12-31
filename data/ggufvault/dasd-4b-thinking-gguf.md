# ggufvault/DASD-4B-Thinking-GGUF

## Resumen

DASD-4B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo de razonamiento DASD-4B-Thinking (4.022 millones de parametros), desarrollado por Alibaba Apsara y redistribuido por el usuario ggufvault. El modelo original esta orientado a tareas de razonamiento complejo (matematicas de competicion, programacion y ciencia) mediante cadenas de pensamiento, y esta construido sobre la arquitectura Qwen3ForCausalLM con una ventana de contexto de 262.144 tokens.

El problema que resuelve esta distribucion concreta es el despliegue local: el repositorio ofrece cuantizaciones K-Quants estaticas (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI en hardware de consumo. Con 4.02B de parametros, el modelo cabe en GPU de gama media incluso en cuantizacion Q4_K_M, lo que permite razonamiento con cadenas de pensamiento extendidas sin depender de una API en la nube.

La relevancia actual radica en que el modelo base reporta cifras de referencia superiores a modelos de su misma escala en AIME24 (88.5), AIME25 (83.3), LiveCodeBench v6 (67.5) y GPQA-D (68.4), segun los datos copiados de la model card del autor original, y ahora esta disponible con licencia Apache 2.0 en pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, Qwen3ForCausalLM |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) y Q8_0 mencionado como metodo; variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Modelo base | Alibaba-Apsara/DASD-4B-Thinking |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.040 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>` y `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=1.0, top_p=1.0 |
| Tamano del repositorio | 9,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Qwen3 (Qwen3ForCausalLM), con 4.022 millones de parametros. La model card no detalla el numero de capas, dimensiones ocultas ni el mecanismo de atencion mas alla del identificador de arquitectura y la ventana de contexto de 262.144 tokens. El modelo base emplea un modo de razonamiento que genera cadenas de pensamiento antes de la respuesta final; la plantilla ChatML incluida en el GGUF esta preparada para este flujo ("Thinking-Ready").

Los datasets de entrenamiento citados en los metadatos son Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, es decir, datos de ajuste supervisado de razonamiento destilados o generados a partir de un modelo de 120B. No se indica en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO. La cuantizacion se realizo con K-Quants estaticos de llama.cpp sobre un corpus de calibracion propietario denominado bartowski_v6 (mezcla de chat multi-turno, tool calling, matematicas CoT y codigo: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Razonamiento matematico de competicion con cadenas de pensamiento (AIME24 y AIME25 reportados en la model card del modelo base).
- Generacion de codigo evaluada en LiveCodeBench v5 y v6; la plantilla de chat soporta bloques de tool call.
- Razonamiento cientifico de nivel postgrado segun la evaluacion GPQA-D reportada.
- Soporte de tool calling y function calling mediante etiquetas XML `<tools>` y `<tool_call>` en la plantilla ChatML.
- Conversacion multi-turno con ventana de contexto de 262.144 tokens, adecuada para casos con mucho contexto acumulado.
- Modo de razonamiento tipo thinking heredado del modelo base (etiquetas think en la plantilla de chat).
- Compatibilidad con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Inferencia local en estacion de trabajo de desarrollo: ejecutar el modelo en cuantizacion Q4_K_M con Ollama o llama.cpp para consultas de razonamiento y generacion de codigo sin enviar datos a una API externa, gracias a que 4,02B en Q4_K_M ocupa del orden de 2,5 a 3 GB.
- Asistente de programacion integrado en el editor: usa la plantilla ChatML con soporte de tool calling para invocar funciones (ejecucion de tests, lectura de ficheros) y la cuantizacion Q6_K para minimizar la perdida de precision en codigo.
- Resolucion de problemas matematicos paso a paso: el modelo base reporta 88.5 en AIME24 y 83.3 en AIME25, y la generacion bidireccional en escenarios de tutoria permite exponer el razonamiento intermedio al estudiante.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite cargar repositorios, contratos o transcripciones largas en una sola pasada, aunque conviene verificar el comportamiento real segun la cuantizacion utilizada.
- Automatizacion de agentes multi-paso: la combinacion de tool calling definido por plantilla XML y modo razonamiento permite construir flujos donde el modelo planifica, invoca herramientas y verifica resultados antes de emitir la respuesta final.
- Prototipado en entornos sin GPU dedicada: al existir cuantizaciones GGUF, puede ejecutarse en CPU con llama.cpp o en GPU de consumo, lo que permite evaluar capacidades de razonamiento de 4B con coste despreciable.
- Evaluacion comparativa de cuantizaciones para pipelines de IA local: el repositorio del modelo ofrece tres niveles (Q6_K, Q5_K_M, Q4_K_M) para medir la degradacion de rendimiento frente a los numeros del modelo base sin cuantizar.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del modelo base, copiados como referencia previa a la cuantizacion. No se han publicado resultados de benchmarks para las cuantizaciones GGUF especificas.

| Modelo | Datos | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | No | - | 81,3 | - | 55,2 | 65,8 |
| Qwen3-14B | No | 79,3 | 70,4 | 63,5 | - | 64,0 |
| Qwen3-32B | No | 81,4 | 72,9 | 65,7 | - | 68,4 |
| DeepSeek-R1-0528-Qwen3-8B | No | 86,0 | 76,3 | 60,5 | - | 61,1 |
| GLM-Z1-32B-0414 | No | 80,8 | 63,6 | 59,1 | - | 66,1 |
| GLM-Z1-9B-0414 | No | 76,4 | 56,6 | 51,8 | - | 58,5 |
| Mistral3-3B | No | - | 72,1 | 54,8 | - | 53,4 |
| Mistral3-8B | No | - | 78,7 | 61,6 | - | 66,8 |
| AM-thinking-v1 | Si | 85,3 | 74,4 | 70,3 | - | - |
| POLARIS-4B-Preview | Si | 81,2 | 79,4 | - | - | - |
| OpenThoughts3-7B | Si | 69,0 | 53,3 | 51,7 | - | 53,7 |
| Pai-DistillQwen-ThoughtY-4B | Si | 76,7 | - | - | - | 56,1 |
| Pai-DistillQwen-ThoughtY-8B | Si | 76,7 | - | - | - | 62,1 |
| NVIDIA-OpenReasoning-Nemotron-7B | Si | 84,7 | 78,2 | 63,9 | - | 61,4 |
| NVIDIA-Nemotron-Ultra-253B | Si | 80,8 | 72,5 | 68,1 | - | 76,0 |
| DASD-4B-Thinking (modelo base) | Si | 88,5 | 83,3 | 69,3 | 67,5 | 68,4 |

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B de parametros): Q6_K en torno a 3,5 GB; Q5_K_M en torno a 3,0 GB; Q4_K_M en torno a 2,5 a 3,0 GB, ademas del espacio para la cache KV.
- GPU recomendadas para produccion: H100, A100 o L40S, apropiadas si se necesita paralelizar sesiones o exprimir la ventana de contexto completa, cuyo coste en memoria KV crece con el numero de tokens activos.
- GPU de consumo: cabe con holgura en RTX 4090, RTX 4080, RTX 4070 Ti y, en Q4_K_M, tambien en tarjetas de 8 GB como RTX 3060 de 12 GB o RTX 3070 de 8 GB (con contexto reducido).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Rendimiento reportado |
|---|---|---|---|---|---|
| DASD-4B-Thinking-GGUF (este repositorio) | 4,02B | 262.144 | Apache 2.0 | Si (Q6_K, Q5_K_M, Q4_K_M) | Base: AIME24 88,5, AIME25 83,3, GPQA-D 68,4 |
| Qwen3-4B-Thinking-2507 | 4B | No disponible | Apache 2.0 (segun origen Qwen3) | Si, en repositorios comunitarios | AIME25 81,3, LiveCodeBench v6 55,2, GPQA-D 65,8 |
| DeepSeek-R1-0528-Qwen3-8B | 8B | No disponible | No disponible en la informacion | Si, en repositorios comunitarios | AIME24 86,0, AIME25 76,3, LiveCodeBench v5 60,5 |
| Pai-DistillQwen-ThoughtY-4B | 4B | No disponible | No disponible en la informacion | No disponible | AIME24 76,7, GPQA-D 56,1 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; cualquier modelo entrenado sobre datasets derivados de datos sinteticos de otro modelo hereda los sesgos de esa fuente (Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b).
- Riesgo de alucinacion: propio de modelos de razonamiento generativos; el modo cadena de pensamiento puede producir justificaciones plausibles pero incorrectas, por lo que se recomienda verificacion en dominios sensibles.
- Limitaciones de contexto: aunque el contexto anunciado es de 262.144 tokens, las cuantizaciones K-Quants reducen precision numerica y la calidad en contextos muy largos no se ha medido en el repositorio.
- Calidad de las cuantizaciones: los benchmarks publicados corresponden al modelo base; ninguno de ellos se ha recalculado sobre Q6_K, Q5_K_M o Q4_K_M, por lo que la degradacion real es desconocida.
- Idioma: la lista de idiomas soportados no esta disponible; la plantilla ChatML no asegura un comportamiento equivalente en castellano frente a ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base (Alibaba-Apsara/DASD-4B-Thinking) y de los datasets de SFT citados, cuya licencia no se indica en la informacion disponible.
- Uso en produccion: el autor de las cuantizaciones es un redistribuidor comunitario (ggufvault), no el equipo creador del modelo; la model card no incluye procesos de aseguramiento de calidad propios del repositorio de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Variantes iQuant separadas: https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de SFT: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset de SFT con logprobs: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking/resolve/main/assets/size_4b-performance-img.jpg
