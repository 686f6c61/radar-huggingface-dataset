# EryriLabs/Caelum-G4-38B-A12.5B-GGUF

## Resumen

Caelum-G4-38B-A12.5B-GGUF es la distribucion en formato GGUF del modelo Caelum-G4-38B-A12.5B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por EryriLabs (proyecto personal de Dwain Barnes). El modelo cuenta con 38.010 millones de parametros totales repartidos en cuatro expertos y activa aproximadamente 12.530 millones de parametros por token mediante enrutamiento top-1, lo que reduce el computo de inferencia respecto a un modelo denso del mismo tamano.

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF optimizadas para ejecucion en CPU y RAM, con llama.cpp como runtime principal. El archivo Q4_K_M (23,16 GB) es la cuantizacion recomendada por defecto y la unica que ha completado la matriz completa de validacion AirGapBench v1 (28 casos). El modelo esta orientado a tareas agenticas, generacion de codigo y uso de herramientas, y se distribuye bajo licencia Apache 2.0.

El repositorio ocupa 153,0 GB e incluye artefactos de cuantizacion derivados de un GGUF F16 de 75.931.245.984 bytes. La arquitectura se etiqueta como Gemma 4 Unified MoE, lo que implica compatibilidad con las builds recientes de llama.cpp que soportan dicho formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, etiquetada como Gemma 4 Unified MoE; transformer con 4 expertos y enrutamiento top-1 |
| Parametros totales | 38.010 millones (37.955.453.168 segun metadatos del Hub) |
| Parametros activos | Aproximadamente 12.530 millones por token |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de la model card usan 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (publicada), Q5_K_M (publicada); Q6_K, Q8_0, Q3_K_M e IQ2_M planificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en otros formatos no detallados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts dispersa con cuatro expertos y enrutamiento top-1, lo que significa que por cada token se selecciona un unico experto. Aunque solo se activan unos 12.530 millones de parametros por token, los cuatro expertos permanecen almacenados en el archivo GGUF y contribuyen al uso de disco y a los requisitos de mapeo en memoria. Esta configuracion reduce el computo frente a un modelo denso de 38B, pero no reduce proporcionalmente la huella de almacenamiento.

La model card menciona un GGUF F16 de origen de 75.931.245.984 bytes del que se derivan directamente todas las cuantizaciones, con la politica explicita de no recuantizar archivos ya cuantizados. Se emplea una importance matrix (imatrix) que debe ejercitar los cuatro dominios de expertos, y se recomienda verificar la utilizacion de expertos y las decisiones del router, ya que las cuantizaciones de baja precision pueden alterar el enrutamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card hace referencia a "donantes densos" y a una "base oficial Gemma 4 12B IT", lo que sugiere un proceso de construccion o destilacion a partir de modelos Gemma 4, aunque los detalles completos no estan incluidos en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en modo chat (`-cnv` en llama.cpp).
- Razonamiento y resolucion de tareas de codigo, segun las etiquetas del repositorio (coding).
- Uso de herramientas y function calling (tool-use), orientado a flujos agenticos.
- Soporte de razonamiento multi-paso y comportamiento agentico (agentic).
- Capacidad de ejecucion en CPU mediante llama.cpp, con cuantizaciones disenadas para entornos con RAM limitada.
- Modo de pensamiento (thinking) desactivable; los benchmarks internos se midieron con thinking deshabilitado.
- Capacidades de vision y audio: la model card indica que el proyector combinado de vision/audio de llama.cpp esta bloqueado durante la inicializacion del frontend de audio, por lo que la ruta validada es solo texto.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar codigo en entornos sin GPU gracias a las cuantizaciones Q4_K_M y Q5_K_M, integrándose en editores o CLIs que consuman un servidor OpenAI-compatible de llama-server.
- Automatizacion agentica con tool calling: su etiqueta agentic y tool-use permite construir agentes que invocan funciones externas, con la precaucion de validar cada llamada por el riesgo de alucinacion en acciones consecuentes.
- Despliegue en servidores sin GPU: con 23,16 GB para Q4_K_M y un working set medido de 17,2 GiB en proceso, es adecuado para maquinas de RAM amplia que no dispongan de acelerador grafico.
- Procesamiento por lotes en CPU: la ejecucion via llama-cli o llama-server permite tareas de generacion offline en infraestructura existente, aunque con throughput limitado (mediciones preliminares de 5,01 tokens/s en generacion con Q4).
- Evaluacion e investigacion de arquitecturas MoE: el modelo sirve como banco de pruebas para estudiar enrutamiento top-1, utilizacion de expertos y efectos de la cuantizacion sobre las decisiones del router.
- Prototipado de pipelines RAG o de atencion al cliente con contexto corto: con ventanas de 2.048 tokens validadas, puede gestionar conversaciones multi-turno acotadas en entornos de prueba.
- Integracion en herramientas de desarrollo con API local: el servidor OpenAI-compatible en el puerto 8080 facilita conectar el modelo a frameworks que esperan ese contrato.

## Benchmarks y rendimiento

La model card reporta resultados de una suite interna propia (AirGapBench v1, 28 casos congelados), no de un leaderboard externo. Todas las mediciones se realizaron con Q4_K_M, llama.cpp en CPU, contexto de 2.048 tokens, temperatura 0, limite de salida de 256 tokens y thinking deshabilitado.

| Modelo | Resultado AirGapBench v1 |
|---|---|
| Caelum-G4-38B-A12.5B (Q4_K_M) | 20/28 (71,43 %) |
| Mejor donante denso | 18/28 (64,29 %) |
| Gemma 4 12B IT oficial | 17/28 (60,71 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 23.157.726.624 bytes en disco; Q5_K_M ocupa 27.036.802.464 bytes. El working set medido en proceso para Q4 con `--no-repack`, un slot de 256 tokens y prompts de los cuatro dominios fue de 17,2 GiB.
- GPU recomendadas: no disponible; la validacion publicada es exclusivamente CPU con llama.cpp.
- Cabe en GPU consumer: no hay datos de validacion en GPU; el enfoque declarado es CPU/RAM.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con API OpenAI-compatible), build reciente con soporte Gemma 4 Unified MoE; commit validado 69bf6437914596fbbc4caf09a7ac16f2acdd1a94.
- Latencia y throughput: mediciones preliminares de smoke test en CPU: Q4_K_M con 10,82 tokens/s de prompt y 5,01 tokens/s de generacion; Q5_K_M con 3,68 y 4,33 tokens/s respectivamente. La propia model card advierte que son muestras pequenas de comprobacion funcional, no cifras de rendimiento de release.
- Una maquina fisica de 32 GB de RAM aun no ha sido validada segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AirGapBench v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelum-G4-38B-A12.5B-GGUF | 38,01B totales / ~12,53B activos | 2.048 validado | 20/28 (71,43 %) | Apache 2.0 | GGUF en Hugging Face |
| Mejor donante denso (no identificado) | No disponible | No disponible | 18/28 (64,29 %) | No disponible | No disponible |
| Gemma 4 12B IT oficial | No disponible | No disponible | 17/28 (60,71 %) | No disponible | No disponible |

La comparativa se limita a los datos de la suite interna del autor; no hay informacion suficiente para comparar con alternativas MoE de tamano similar en benchmarks publicos.

## Limitaciones y advertencias

- Solo Q4_K_M ha completado la matriz completa de 28 casos de benchmark; Q5_K_M solo paso un smoke test funcional. Q6_K, Q8_0, Q3_K_M e IQ2_M estan planificadas y no publicadas.
- Las cuantizaciones de baja precision pueden alterar las decisiones del router y la utilizacion de expertos, degradando la calidad de forma no lineal.
- Contextos mas largos incrementan los requisitos de KV-cache y memoria de trabajo.
- El proyector de vision/audio de llama.cpp esta bloqueado en la inicializacion del frontend de audio; la ruta validada es solo texto.
- Riesgo de alucinacion, sesgos y salidas incorrectas o inseguras; las llamadas a herramientas y acciones consecuentes requieren validacion y supervision humana.
- No se han publicado datos sobre idiomas soportados ni sobre sesgos conocidos.
- Licencia Apache 2.0, pero la model card exige cumplir tambien las licencias de los modelos base upstream.
- Proyecto independiente de hobby e investigacion, distribuido "AS IS" sin garantias; el autor declina responsabilidad por danos en hardware, perdidas de datos o uso de las salidas.
- Los datos de throughput son mediciones aisladas en CPU y no deben tomarse como cifras de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/Caelum-G4-38B-A12.5B-GGUF
- Modelo base: EryriLabs/Caelum-G4-38B-A12.5B (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Commit de llama.cpp validado: 69bf6437914596fbbc4caf09a7ac16f2acdd1a94 (sin URL de repositorio en la informacion disponible)
