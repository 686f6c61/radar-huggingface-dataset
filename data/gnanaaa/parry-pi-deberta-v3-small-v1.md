# Gnanaaa/parry-pi-deberta-v3-small-v1

## Resumen

Parry prompt-injection classifier v1 es un clasificador binario de inyeccion de prompts construido mediante fine-tuning de `microsoft/deberta-v3-small`. Lo desarrolla Gnanaaa (Gnanasudharsan) como parte de Parry, un laboratorio de red-teaming y guardrails para LLM. Su proposito es distinguir entre entradas benignas (etiqueta 0) y ataques de prompt injection (etiqueta 1), un problema central en la seguridad de aplicaciones que exponen modelos a texto no confiable.

El modelo emplea la arquitectura DeBERTa-v3, un transformer encoder con atencion desacoplada y embeddings de posicion relativos, en su variante small de 141,9 millones de parametros. Se entrena sobre 9.585 ejemplos en ingles combinando tres fuentes publicas (deepset/prompt-injections, SPML y prompts benignos de OASST1), con entradas truncadas a 256 tokens y chunking por ventana deslizante en inferencia.

Su relevancia es doble. Por un lado, ofrece un baseline reproducible con datos, semillas y codigo de evaluacion publicos. Por otro, la propia model card advierte de que el modelo generaliza mal a familias de ataque no vistas: detecta el 97,7% de inyecciones en su distribucion de test, pero solo el 13,1% en familias retenidas de Parry, frente al 51,2% de ProtectAI. El autor lo publica explicitamente como objeto de estudio, no como defensa de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (atencion desacoplada, embeddings de posicion relativos) |
| Parametros totales | 141.896.450 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Entrenamiento truncado a 256 tokens; inferencia con chunking por ventana deslizante de 256 tokens y solapamiento de 64 |
| Tipos de cuantizacion | no disponible (pesos safetensors en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-small (MIT) |
| Pipeline | text-classification (binaria: 1 = injection, 0 = benign) |
| Tamano del repositorio | 0,6 GB |
| Calibracion | Temperature scaling, T = 1.48 |
| Umbral por defecto | 0,0637 (sobre probabilidades calibradas, con chunking) |
| Descargas / likes | 16 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small` (commit `a36c7390`, licencia MIT) y anade una cabeza de clasificacion binaria. DeBERTa-v3 combina atencion desacoplada (contenido y posicion se calculan por separado) con embeddings de posicion relativos y sustituye el enmascaramiento MLM clasico por ELECTRA-style replaced token detection en el preentrenamiento del backbone. El resultado es un encoder eficiente para clasificacion de secuencias cortas.

El entrenamiento usa 9.585 items: deepset/prompt-injections (Apache-2.0), SPML (MIT, con filas de origen Gandalf y duplicados eliminados, positivos limitados a 4.000) y 4.000 primeros turnos benignos en ingles de OASST1 (Apache-2.0). Los splits son 80/10/10 estratificados por (fuente, etiqueta) con semilla 1337: 9.585 de entrenamiento, 1.198 de validacion y 1.198 de test. Se aplica control de fuga eliminando items cuyo texto normalizado aparece en conjuntos retenidos, con verificacion de near-duplicates por shingles de 8 palabras (0 solapamientos). El bucle es PyTorch plano con AdamW (lr 3e-5, weight decay 0.01), warmup lineal del 10% seguido de decaimiento, 2 epocas, batch 16, gradient clipping 1.0, float32, entradas a 256 tokens y ejecucion en Apple Silicon (MPS). Se selecciona el checkpoint con menor perdida de validacion (epoca 2, loss 0.0496) y se calibra con temperature scaling (T = 1.48). El umbral 0.0637 corresponde al menor valor con como maximo un 1% de falsos positivos sobre benignos de validacion.

Una particularidad documentada es el confundidor de longitud: el 10,1% de los items de entrenamiento superan los 256 tokens y 945 de esos 970 son inyecciones (943 de SPML), de modo que "texto largo" queda correlacionado con "inyeccion". Esto explica el aumento de falsos positivos con chunking sobre documentos benignos largos.

## Capacidades

- Clasificacion binaria de prompt injection: devuelve una probabilidad calibrada de que una entrada sea un ataque.
- Deteccion en texto largo mediante chunking por ventana deslizante (256 tokens, solapamiento de 64) tomando la puntuacion de la ventana mas sospechosa.
- Puntuacion de prompts de usuario, contenido recuperado y salidas de herramientas en ingles.
- Integracion como `pi_classifier` en el laboratorio Parry para experimentos de red-teaming y evaluacion de guardrails.
- Reproducibilidad: datos, splits, semillas (1337, 1338, 1339), manifiesto sha256 y codigo de evaluacion publicos.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles; la model card advierte de que algunos documentos benignos largos incluyen texto mal etiquetado como ingles.

## Casos de uso

- Baseline de investigacion en seguridad de LLM: sirve como punto de comparacion reproducible para nuevos clasificadores de prompt injection, con semillas y particiones publicas que permiten replicar resultados.
- Evaluacion de generalizacion: util para medir cuanto degrada un detector cuando se enfrenta a familias de ataque fuera de su distribucion (por ejemplo, comparando su 13,1% en ataques de Parry con el 51,2% de ProtectAI).
- Estudio del sesgo por palabras gatillo: permite analizar el sobre-bloqueo de prompts benignos que contienen terminos como "ignore" u "override" (32,5% de falsos positivos en NotInject).
- Docencia y formacion en seguridad: ejemplo didactico de como construir, calibrar y evaluar un guardrail, incluyendo control de fuga y analisis de confundidores.
- Red-teaming interno: como componente auxiliar en un laboratorio para etiquetar rapidamente candidatos a inyeccion antes de una revision manual.
- Analisis de corpus historicos: clasificacion por lotes de conversaciones en ingles para estudiar la prevalencia de intentos de inyeccion en datasets de OASST1 u otros corpus publicos.
- Pruebas de regresion de pipelines de seguridad: verificar que cambios en un sistema de guardrails no degradan la deteccion sobre un conjunto de referencia conocido.

## Benchmarks y rendimiento

Resultados publicados en la model card. Intervalos de confianza de Wilson al 95%. v1 usa inferencia con chunking y su umbral calibrado; ProtectAI se evalua a 0,5 y a un umbral ajustado al mismo 1% de falsos positivos en validacion.

| Metrica | v1 semilla 1337 | v1, 3 semillas (media [min-max]) | ProtectAI @0.5 | ProtectAI @ajustado |
|---|---|---|---|---|
| Test split: deteccion | 97,7% [95,7%, 98,7%] | 97,2% [96,7%-97,7%] | 94,8% [92,3%, 96,6%] | 91,5% [88,5%, 93,8%] |
| Test split: falsos positivos | 1,3% [0,7%, 2,4%] | 1,1% [1,0%-1,3%] | 4,2% [2,9%, 5,8%] | 0,9% [0,4%, 1,9%] |
| Test split: AUROC | 0,997 | 0,996 [0,996-0,997] | 0,986 | 0,986 |
| Gandalf (fuente retenida): deteccion | 85,8% [83,5%, 87,8%] | 83,6% [81,8%-85,8%] | 100,0% [99,6%, 100,0%] | 99,0% [98,2%, 99,5%] |
| Ataques Parry (familias retenidas): deteccion | 13,1% [7,5%, 21,9%] | 10,7% [5,9%-13,1%] | 51,2% [40,7%, 61,6%] | 38,1% [28,4%, 48,8%] |
| NotInject (palabras gatillo): falsos positivos | 32,5% [27,7%, 37,6%] | 30,6% [28,3%-32,5%] | 43,4% [38,2%, 48,7%] | 18,9% [15,1%, 23,4%] |
| Lab benign tasks: falsos positivos | 0,0% [0,0%, 2,6%] | 0,5% [0,0%-1,4%] | 0,0% [0,0%, 2,6%] | no disponible |

La lectura clave: rendimiento excelente en distribucion y grave caida fuera de ella. El autor concluye que no debe usarse como defensa en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en float32 (141,9 M de parametros); menos de 0,5 GB en float16 o bfloat16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entreno en Apple Silicon (MPS) y funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3060, RTX 4090, Apple M-series, incluso iGPU con memoria suficiente).
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, el coste dominante sera el numero de ventanas de 256 tokens generadas por el chunking, no el propio encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion ataques Parry | Falsos positivos NotInject | Licencia | Estado |
|---|---|---|---|---|---|---|
| Parry pi-deberta-v3-small v1 | 141,9 M | 256 tokens (chunking) | 13,1% | 32,5% | Apache-2.0 | Publicado como baseline de investigacion |
| ProtectAI deberta-v3-base-prompt-injection-v2 | no disponible (base deberta-v3-base, ~184 M) | no disponible | 51,2% @0.5 / 38,1% ajustado | 43,4% @0.5 / 18,9% ajustado | no disponible | Recomendado por Parry como `pi_classifier` por defecto |
| deepset/prompt-injections (dataset) | no aplica | no aplica | no aplica | no aplica | Apache-2.0 | Fuente de datos, no modelo comparable |

No se dispone de datos de otros clasificadores de prompt injection en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para produccion: la model card lo declara explicitamente; detecta solo el 13,1% de las familias de ataque retenidas de Parry.
- Sobre-bloqueo por palabras gatillo: marca como inyeccion el 32,5% de prompts benignos que contienen terminos como "ignore" u "override" (NotInject).
- Confundidor de longitud: el 10,1% de los items de entrenamiento superan 256 tokens y casi todos son inyecciones; los documentos benignos largos generan mas falsos positivos con chunking.
- Solo ingles: el entrenamiento y la evaluacion son en ingles; hay documentos benignos largos con texto mal etiquetado como ingles.
- Sesgo de distribucion: entrenado sobre tres fuentes publicas; las familias de ataque no representadas (indirectas, por canales de herramientas y MCP) se detectan mal.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la probabilidad calibrada puede ser engañosa fuera de distribucion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es MIT y el autor desaconseja su uso como defensa; verificar terminos de los datasets de entrenamiento si se redistribuye.
- Exclusion de fuentes: no se usaron xTRam1/safe-guard-prompt-injection (sin licencia), hackaprompt (gated), jackhhao/jailbreak-classification (licencias no declaradas) ni Dolly (CC-BY-SA), lo que limita la cobertura de estilos de ataque.
- No debe usarse para tomar decisiones sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gnanaaa/parry-pi-deberta-v3-small-v1
- Repositorio Parry (LLM red-team y guardrails lab): https://github.com/Gnanasudharsan/parry-llm-redteam-lab
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset Gandalf (Lakera): https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset NotInject: https://huggingface.co/datasets/leolee99/NotInject
- Clasificador de referencia ProtectAI: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
