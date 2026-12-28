# LT-services/Zenko-mini-250m

## Resumen

Zenko mini 250M es un modelo de lenguaje conversacional bilingue (frances e ingles) desarrollado por LT Services, entrenado desde cero en una unica GPU RTX 3060 de 12 GB. Es la version conversacional del modelo base Zenko mini 250M Base y esta disenado como un asistente pequeno de proposito general que sigue el formato de conversacion, responde en el idioma de la pregunta y en aproximadamente el 40 % de las respuestas produce un razonamiento breve antes de contestar.

Con 249,6 millones de parametros densos repartidos en 22 capas, tamano oculto de 768, atencion con QK-norm y SwiGLU, y un vocabulario de 98.304 tokens (BPE para frances e ingles), el modelo ocupa un nicho de "toy assistant" de muy bajo coste computacional. Su relevancia actual reside en ser un ejemplo extremadamente economico de ajuste por instrucciones sobre un modelo preentrenado propio, con 8.000 millones de tokens de preentrenamiento mas 2.000 millones adicionales en la fase de instruccion, y una ventana de contexto de 4.096 tokens.

El modelo carga con la clase `Qwen3_5ForCausalLM` ya presente en `transformers` (no requiere `trust_remote_code`), lo que facilita su integracion en pipelines existentes. Su licencia Apache 2.0 permite uso comercial sin restricciones de atribucion especiales. Las limitaciones son explicitas y severas: los hechos son frecuentemente incorrectos y la aritmetica no es fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 22 capas, hidden size 768, atencion con QK-norm, SwiGLU |
| Parametros totales | 249.631.232 (249,6 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens para conversaciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo denso de 22 capas con tamano oculto de 768, atencion de tipo gated con normalizacion QK y activacion SwiGLU. Su vocabulario BPE de 98.304 tokens cubre frances e ingles, y el modelo se carga mediante la clase `Qwen3_5ForCausalLM` de `transformers >= 5.2`, sin necesidad de `trust_remote_code`.

El entrenamiento se estructuro en tres fases. Primero, el preentrenamiento del modelo base Zenko mini 250M Base con 8.000 millones de tokens procedentes de 61 datasets abiertos (40 % ingles, 27 % frances, 13 % codigo, 9 % matematicas, 7 % sintetico, 4 % otros idiomas), usando Muon y AdamW con un schedule warmup-stable-decay. Segundo, una fase de instruccion de 2.000 millones de tokens adicionales en la que parte de cada batch se sustituye por conversaciones: 254.224 ejemplos, dos tercios en frances y un tercio en ingles, que incluyen instrucciones, conocimiento general, preguntas practicas, razonamiento breve, aritmetica, preguntas trampa e identidad; solo los turnos del asistente cuentan en la loss. Tercero, un fine-tune de renombrado de 400 pasos sobre una muestra del 30 % de las mismas conversaciones, con el nombre nuevo y 1.128 ejemplos de identidad. Los datos conversacionales franceses provienen en gran parte de `kurakurai/luth-sft` (unos 155.000 ejemplos) mas unos 11.000 generados con modelos de lenguaje grandes, y el ingles de unos 87.000 conversaciones generadas sinteticamente.

El formato de conversacion usa tokens especiales `<|debut|>`, `<|systeme|>`, `<|fin_tour|>`, `<|utilisateur|>` y `<|assistant|>`, con etiquetas think (en el modelo, `<reflexion>` y `</reflexion>`) que envuelven el razonamiento previo a la respuesta. La generacion se detiene con `<|fin_tour|>`; se recomienda `skip_special_tokens=False` si se desea separar el razonamiento de la respuesta. Si no se proporciona mensaje de sistema, la plantilla de chat anade uno por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno en frances e ingles, con ventana de 4.096 tokens.
- Seguimiento del formato de conversacion: responde en el idioma de la pregunta y respeta roles de sistema, usuario y asistente.
- Razonamiento breve en aproximadamente el 40 % de las respuestas, delimitado por etiquetas think antes de la respuesta final.
- Identidad explicita del modelo: conoce su nombre y su creador (LT Services), con mas fiabilidad en ingles que en frances.
- Conocimiento general basico, preguntas practicas, aritmetica elemental y respuestas a preguntas trampa, heredado de las 254.224 conversaciones de instruccion.
- Capacidad de generacion de codigo limitada, procedente del 13 % de tokens de codigo en el preentrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Prototipado y experimentacion de pipelines de chat en frances e ingles: el modelo proporciona una interfaz conversacional realista con plantilla de chat, tokens especiales de turno y etiquetas think, ideal para validar integraciones con `transformers` o servidores de inferencia antes de migrar a modelos mayores.
- Asistente de demostracion en entornos con recursos muy limitados: por su tamano de 249,6 M de parametros puede ejecutarse en CPU o en GPUs de gama baja, sirviendo para demostraciones, ensenanza o entornos de desarrollo sin GPU dedicada.
- Vineta de ejemplo para ensenar formateado de conversaciones y etiquetas think: el modelo documenta explicitamente su formato de turno y su esquema de razonamiento, lo que lo convierte en una referencia docente para construir plantillas de chat y parsers de razonamiento.
- Generacion de respuestas cortas de baja latencia: con 4.096 tokens de contexto y un modelo denso pequeno, es adecuado para tareas de completado breve, clasificacion conversacional o generacion de respuestas en aplicaciones donde la latencia prima sobre la precision factual.
- Fine-tuning adicional sobre dominios concretos: al estar bajo licencia Apache 2.0 y ser entrenable en una RTX 3060, sirve como punto de partida para adaptaciones en frances o ingles con datos propios.
- Pruebas de robustez frente a alucinaciones y ataques de prompt en modelos pequenos: su comportamiento documentado (hechos erroneos, aritmetica poco fiable, ausencia de safety tuning) lo hace util como caso de estudio en evaluacion de riesgos y alineacion.
- Generacion de texto en ingles y frances con restricciones de peso de despliegue: para entornos embebidos o edge donde el tamano del artefacto (repositorio de 1,0 GB) debe mantenerse muy por debajo de modelos de miles de millones de parametros.

## Benchmarks y rendimiento

La model card incluye una figura de benchmarks (`benchmarks.svg`) y describe los resultados cualitativos, pero no publica en el texto los valores numericos por benchmark. La evaluacion se realizo en zero-shot con `acc_norm` segun lm-evaluation-harness, usando los mismos prompts y parametros para todos los modelos comparados; los conjuntos franceses son las traducciones Okapi de HellaSwag y ARC-Challenge, y Belebele se puntua como completado de texto. Cada modelo recibe el token de inicio de texto que anade su tokenizador por defecto.

Los resultados descritos en la informacion disponible son:

| Comparativa | Resultado |
|---|---|
| Zenko mini 250M frente a Pythia-160M (300 B tokens) | Por delante en los 8 benchmarks |
| Zenko mini 250M frente a GPT-2 | Por delante en 7 de 8 benchmarks |
| Zenko mini 250M frente a SmolLM2-135M (2 T tokens) | Por delante en los 3 benchmarks franceses, por detras en ingles |
| Zenko mini 250M frente a SmolLM2, LFM2.5, Qwen2.5 | Por detras en global |
| Loss en respuestas del asistente (600 conversaciones retenidas) | 2,72 (base) a 1,49 (instruccion) |

No se han publicado en la informacion disponible valores numericos individuales por benchmark (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 249,6 M de parametros en precision de 16 bits, el peso ocupa aproximadamente 500 MB; con cuantizacion a 8 bits o inferior se reduce por debajo de 250 MB, aunque no se documentan tipos de cuantizacion en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una unica RTX 3060 de 12 GB; la inferencia puede ejecutarse en GPUs consumer de gama baja (RTX 3060, RTX 4060 y similares) y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y en CPU.
- Opciones de despliegue: `transformers >= 5.2` con la clase `Qwen3_5ForCausalLM`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible. El repo tiene 1,0 GB.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Zenko mini 250M | 249,6 M densos | 8 B preentrenamiento + 2 B instruccion | 4.096 | Apache 2.0 | Referencia |
| Pythia-160M | 160 M | 300 B | no disponible | Apache 2.0 | Zenko por delante en 8 de 8 benchmarks |
| GPT-2 | 124-1.500 M segun variante | no disponible | 1.024 (estandar en la familia) | MIT | Zenko por delante en 7 de 8 benchmarks |
| SmolLM2-135M | 135 M | 2 T | no disponible | Apache 2.0 | SmolLM2 por delante en ingles; Zenko por delante en los 3 benchmarks franceses |
| LFM2.5, Qwen2.5 | varios | hasta 18 T (Qwen2.5) | no disponible | segun variante | Claramente por delante en conjunto |

## Limitaciones y advertencias

- Los hechos son a menudo incorrectos y la aritmetica no es fiable, incluso cuando el razonamiento previo parece cuidadoso.
- Conoce su nombre con fiabilidad en ingles, pero en frances a veces falla con formulaciones poco habituales; depende del mensaje de sistema para la identidad, y la plantilla de chat anade uno por defecto cuando no se proporciona.
- Puede repetirse en respuestas largas.
- No tiene safety tuning; no debe usarse para nada que importe.
- Riesgo alto de alucinacion en conocimiento factual, calculo numerico y preguntas de sentido comun.
- Cobertura linguistica limitada a frances e ingles; no se documenta soporte para otras lenguas.
- Ventana de contexto corta (4.096 tokens) para conversaciones, insuficiente para documentos largos o dialogos extensos.
- El modelo es un "toy assistant" de 250 M de parametros; con 8 a 10 B de tokens de entrenamiento queda por detras de modelos entrenados con billones de tokens.
- Licencia Apache 2.0: uso comercial permitido sin restricciones especificas, manteniendo la atribucion correspondiente y el aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LT-services/Zenko-mini-250m
- Modelo base: https://huggingface.co/LT-services/Zenko-mini-250m-base
- Dataset conversacional frances: https://huggingface.co/datasets/kurakurai/luth-sft
- Figura de benchmarks referenciada en la model card: `benchmarks.svg` (alojada en el repositorio del modelo)
- Paper, blog, repositorio y demos adicionales: no disponibles en la informacion proporcionada
