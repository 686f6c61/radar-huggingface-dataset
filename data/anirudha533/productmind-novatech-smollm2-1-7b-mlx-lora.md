# anirudha533/ProductMind-NovaTech-SmolLM2-1.7B-MLX-LoRA

## Resumen

ProductMind AI · NovaTech es un adaptador LoRA para MLX-LM entrenado sobre SmolLM2-1.7B-Instruct en su variante cuantizada a 4 bits, orientado a un caso de uso de atencion al cliente en ingles. Lo publica el usuario anirudha533 como demostracion ficticia de un asistente de soporte para la empresa inventada NovaTech. No es un modelo autonomo ni un adaptador PEFT: requiere los pesos base de Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit y hardware Apple Silicon para ejecutarse.

El adaptador se entreno con 1.526 respuestas de asistente derivadas de 1.200 conversaciones, combinando ejemplos preparados manualmente y escenarios sinteticos inspirados en el Customer Support Ticket Dataset de Kaggle. La configuracion es LoRA de rango 8 sobre cuatro capas, con un checkpoint seleccionado por validacion tras 32 pasos de continuacion a learning rate 0,00002 y batch size 1. Su relevancia es acotada: sirve como ejemplo reproducible de ajuste fino eficiente en parametros sobre un modelo pequeno de 1,7B para despliegue local en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-1.7B-Instruct) con adaptador LoRA de rango 8 en cuatro capas |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA anade un numero reducido de parametros entrenables (no se especifica la cifra exacta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | 4 bits (pesos base en formato MLX 4-bit); el adaptador se aplica sobre esos pesos |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | MLX (adaptador LoRA para mlx-lm); requiere pesos base MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-1.7B-Instruct, un transformer decoder-only de 1,7B parametros de la familia SmolLM2 de Hugging Face, en su version cuantizada a 4 bits para MLX. El ajuste fino se realizo con LoRA de rango 8 sobre cuatro capas, lo que reduce drasticamente el numero de parametros entrenables y permite entrenar en equipos con recursos limitados. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales mas alla del ajuste supervisado con pares de conversacion.

El conjunto de entrenamiento consta de 1.526 respuestas de asistente extraidas de 1.200 conversaciones, con ejemplos manuales y escenarios sinteticos basados en el Customer Support Ticket Dataset. La seleccion del checkpoint se hizo por validacion, eligiendo la continuacion de 32 pasos con learning rate 0,00002 y batch size 1. El adaptador tiene un SHA-256 publicado (`5dc2c33e9b5c0701ddc474669de72173c70ac4204c4ccdd40fb4c1319ab8a0e6`), lo que permite verificar integridad en despliegues.

## Capacidades

- Generacion de texto en ingles orientada a conversaciones de soporte al cliente.
- Respuestas asistidas por referencia: el prompt de sistema indica al modelo que responda usando solo una referencia proporcionada.
- Soporte de plantilla de chat (chat template) via `apply_chat_template` de mlx-lm.
- Posible generacion de argumentos de herramienta en formato JSON, segun se menciona en la evaluacion del autor (tool JSON parsing).
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso avanzado.

## Casos de uso

- Atencion al cliente automatizada en ingles: el adaptador responde consultas frecuentes usando una referencia de contexto incluida en el prompt de sistema (por ejemplo, ubicaciones, politicas o datos de producto), lo que reduce alucinaciones cuando la respuesta esta en la referencia.
- Demostracion local en Mac con Apple Silicon: al estar en formato MLX y sobre un base de 1,7B en 4 bits, se puede ejecutar en un portatil Apple sin GPU dedicada, util para prototipos y pruebas de concepto.
- Generacion de respuestas de soporte para bases de conocimiento: dado un fragmento de documentacion como referencia, el modelo produce respuestas concisas en ingles para agentes humanos o chatbots.
- Evaluacion academica de LoRA en modelos pequenos: el repositorio documenta hiperparametros, dataset y metrica de validacion, lo que lo hace util como ejemplo reproducible de ajuste fino eficiente.
- Clasificacion o enrutado de tickets: con prompts adecuados, el modelo puede generar respuestas estructuradas (incluido JSON) que alimenten un sistema de ticketing, aunque el autor advierte de verificar los argumentos de herramienta.
- Pruebas de integracion de pipelines MLX: sirve para validar flujos de carga de adaptadores con `mlx_lm.load(base, adapter_path=adapter)` antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Coincidencia exacta tras normalizacion o parseo de JSON de herramienta | 151 de 190 turnos | 190 turnos asistidos por referencia de 150 conversaciones sinteticas de test |
| Correccion juzgada incluyendo redaccion equivalente | 162 de 190 turnos | Misma evaluacion |
| Turnos con afirmaciones no soportadas o totales incorrectos | 20 de 190 turnos | Misma evaluacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion del autor usa historial registrado, no una aplicacion en vivo, y advierte de verificar hechos y argumentos de herramienta antes de usar en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,7B en 4 bits, el peso ocupa aproximadamente 1 GB; con overhead de MLX y contexto, el consumo de memoria unificada se situa en torno a 1,5-2,5 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; no esta pensado para CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama de entrada; no es directamente ejecutable en GPUs NVIDIA sin reconvertir el adaptador a otro formato.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun el autor) y huggingface_hub para descarga; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProductMind-NovaTech-SmolLM2-1.7B-MLX-LoRA | 1,7B base + LoRA rango 8 | no disponible | Adaptador LoRA para soporte al cliente en ingles sobre MLX 4-bit | no disponible | Hugging Face (0 descargas, 0 likes) |
| SmolLM2-1.7B-Instruct (base) | 1,7B | no disponible en esta ficha | Modelo instructivo generalista de Hugging Face | no disponible en esta ficha | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Version mas pequena de la familia SmolLM2 | no disponible en esta ficha | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de alternativas especificas de soporte al cliente en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo ni un adaptador PEFT: requiere los pesos base exactos de Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit (revision `8804903a4d9dc29fd7edf893168988760f4e73a6`) y hardware Apple Silicon.
- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de alucinacion: en la evaluacion del autor, 20 de 190 turnos contenian afirmaciones no soportadas o totales incorrectos. El autor recomienda verificar hechos y argumentos de herramienta antes de usar en produccion.
- La evaluacion se realizo con historial registrado, no en una aplicacion en vivo, por lo que el rendimiento real en produccion puede diferir.
- No incluye herramientas en vivo, indice de busqueda, base de datos de clientes ni ejemplos de entrenamiento en el repositorio.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene consultar con el autor antes de desplegar.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-19: no hay evidencia de uso comunitario ni mantenimiento.
- El caso de uso es una demostracion ficticia (NovaTech), no un sistema de soporte real; los datos y escenarios son sinteticos.

## Enlaces

- Hugging Face: https://huggingface.co/anirudha533/ProductMind-NovaTech-SmolLM2-1.7B-MLX-LoRA
- Modelo base: https://huggingface.co/Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit
- Dataset de referencia: https://www.kaggle.com/datasets/suraj520/customer-support-ticket-dataset
