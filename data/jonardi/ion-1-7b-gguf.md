# jonardi/Ion-1.7B-GGUF

## Resumen

Ion-1.7B-GGUF es un asistente conversacional local de 1.728 millones de parametros, publicado por el usuario jonardi, que fusiona dos especialistas LoRA sobre el modelo base LiquidAI/LFM3-1.7B mediante la tecnica TIES de fusion de pesos. Su objetivo es doblar la capacidad del modelo base en dos idiomas, ingles y albanes (shqip), manteniendo simultaneamente las capacidades de generacion de codigo, matematicas y tool calling. La innovacion central es una arquitectura tri-hibrida de 24 capas sobre la que se aplica una eleccion de signo TIES con pesos 0.55/0.45, sin reentrenamiento adicional.

El modelo se distribuye exclusivamente en formato GGUF (cuantizaciones Q4_K_M y Q8_0) con el fin de ejecutarse en equipos de consumo. Segun la documentacion del autor, la variante Q4_K_M ocupa 1.10 GB y la Q8_0 1.85 GB, lo que permite inferencia en GPU de 4 GB o en CPU. Las metricas internas declaradas por el autor muestran mejoras de +13.75 puntos en un indice compuesto frente al LFM3-1.7B original, incluyendo +25 pp en GSM8K y +33.3 pp en la suite de albanes.

Su relevancia actual radica en dos factores: por un lado, es un ejemplo practico de fusion de especialistas LoRA (merging) aplicada a un modelo pequeno y abierto para obtener capacidades multilingues; por otro, presupone un contexto de 256K tokens para un modelo de 1.7B, algo poco comun en esta escala. No obstante, la evaluacion es exclusivamente la declarada por el autor, sin validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido de 24 capas (arquitectura LFM3 de LiquidAI, con atencion hibrida) |
| Parametros totales | 1.728.801.600 (1.73B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 256K tokens (segun metadatos del autor) |
| Tipos de cuantizacion | Q4_K_M (4-bit, 1.10 GB), Q8_0 (8-bit, 1.85 GB) |
| Idiomas soportados | Ingles y albanes (shqip) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, licencia "other") |
| Formato de pesos | GGUF (para llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-1.7B de LiquidAI, descrita por el autor como tri-hibrida de 24 capas. No se proporciona el detalle de composicion de capas (atencion completa, lineal, convolucional o estado espacial) ni del numero de cabezas de atencion. Tampoco se indica el vocabulario ni el numero de tokenizacion. La fusion se realiza mediante TIES (rewelding: Trimming, Elect Sign y Merging) con configuracion `TIES_055_045_k070`: se combinan dos especialistas LoRA entrenados desde el modelo base original.

Los dos especialistas son:
- `v2` (peso 0.45): especialista en codigo, hechos y tool calling en ingles. Datos de entrenamiento: `ukisai/Swift-Qwen4-35B-A3B` (Apache-2.0) y corpus propios.
- `v5` (peso 0.55): especialista en albanes-ingles y matematicas/codigo, con 18.003 filas. Se menciona "clean Albanian corpora" sin detallar composicion, tamano total en tokens ni filtrado.

No se informa de RLHF, DPO ni SFT posterior a la fusion. El autor menciona una evaluacion con splits de test estrictamente retenidos (0% contaminacion) en MBPP-sanitized, GSM8K, tool calling nativo en XML, abstencion y 6 prompts en albanes sin system prompt. Las mejoras sobre el modelo base de LiquidAI se presentan como resultado de la fusion, sin reentrenamiento adicional; no se documentan hiperparametros de TIES distintos de la ponderacion (0.55/0.45) y el umbral k070.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y albanes.
- Generacion de codigo Python: el autor reporta 35-40% en MBPP-20 sin ver; el desempeno cae respecto a v2 y v5, aunque con menos tokens generados.
- Razonamiento matematico: 55% en GSM8K-20 sin ver segun el autor, frente al 30% del modelo base.
- Tool calling nativo en XML: 100% en la prueba declarada del autor, con funcion de abstencion cuando la herramienta no es aplicable.
- Modo de razonamiento desactivable (`enable_thinking=False`): el autor reporta 100% de adherencia en "No-Think Clean Compliance".
- Capacidades conversacionales con matiz emocional: respuestas empaticas en ingles segun muestras del README.
- Traduccion ingles-albanes y generacion de codigo comentado en albanes.
- Sin capacidades multimodales, de vision, audio ni agentes de multiples pasos documentadas.
- No se menciona function calling en JSON; el tool calling es en XML segun la documentacion del autor.

## Casos de uso

- Atencion al cliente bilingue (ingles/albanes): el modelo gestiona conversaciones con contexto de hasta 256K tokens, lo que permite adjuntar historiales largos sin truncado. La cuantizacion Q4_K_M cabe en portatiles con 4 GB de GPU.
- Asistente local de programacion en portatil: con Q4_K_M (1.10 GB) y llama.cpp, se pueden generar funciones Python y comandos de shell sin conexion, aprovechando el formato GGUF y la compatibilidad con Ollama y LM Studio.
- Traduccion y generacion de contenido en albanes: el autor reporta 100% en una suite de 6 tareas en albanes (traduccion, hechos, generacion de codigo comentado). Util para equipos que publican documentacion en shqip.
- Tool calling en agentes ligeros: el 100% declarado en XML tool calling y en abstencion permite integrar el modelo en pipelines donde deba invocar APIs o declinar hacerlo cuando no aplique, aunque solo se ha probado con prompts del autor.
- Prototipado de razonador matematico en entornos educativos: 55% en GSM8K-20 es modesto; sirve para demostraciones en aula, no para aplicaciones de produccion con precision exigente.
- Base para experimentos de merging y cuantizacion: el repositorio documenta el proceso TIES y los datos de fusion, lo que permite a investigadores reproducir o modificar la combinacion de pesos y los checkpoints cuantizados.
- Chat de bajo consumo para dispositivos edge: 1.73B de parametros y cuantizacion de 4 bits lo hacen apto para mini-PC, Raspberry Pi 5 con memoria suficiente o telefonos con runtime GGUF.

## Benchmarks y rendimiento

Segun los datos declarados por el autor, sobre splits de test sin ver:

| Metrica | Stock LFM3-1.7B | Ion-1.7B v2 | Ion-1.7B v5 | Ion-1.7B v6 (fusion) | Delta vs Stock |
|---|---:|---:|---:|---:|---:|
| Compuesto 4 pilares | 58.75 | 70.00 | 69.69 | 72.50 | +13.75 pp |
| MBPP-20 (Python sin ver) | 5.0% (984.5 tok) | 40.0% (311.1 tok) | 40.0% (415.7 tok) | 35.0% (424.1 tok) | +30 pp; 2.3x menos tokens |
| GSM8K-20 (mate sin ver) | 30.0% (926.6 tok) | 40.0% (164.3 tok) | 45.0% (153.8 tok) | 55.0% (152.6 tok) | +25 pp; 6.07x menos tokens |
| Tool calling XML nativo | 100.0% | 100.0% | 100.0% | 100.0% | 0 pp |
| Abstencion de herramienta | 100.0% | 100.0% | 100.0% | 100.0% | 0 pp |
| Hechos del mundo (enable_thinking=False) | 100.0% | 100.0% | 87.5% | 100.0% | 0 pp |
| Cumplimiento "No-Think" | 100.0% | 100.0% | 100.0% | 100.0% | 0 pp |
| Suite albanes (6 tareas) | 66.7% (respondio en turco) | 83.3% | 100.0% | 100.0% | +33.3 pp |

Advertencia: todos los resultados preceden del autor, con muestras de 20 items (MBPP-20, GSM8K-20) y 6 tareas en albanes. No hay evaluacion independiente ni comparacion con otros modelos de la misma escala. Las diferencias de 5-10 pp en muestras tan pequenas no son estadisticamente concluyentes.

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 1.2-1.4 GB en inferencia (peso de 1.10 GB mas cache KV, que depende del contexto; a 256K tokens el cache KV puede crecer bastante segun configuracion); Q8_0 en torno a 2.0-2.3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (NVIDIA RTX 3050 6 GB, RTX 4060, GTX 1660, Apple M1/M2/M3 unificada). En GPU profesionales cabe con holgura en A100, H100, L4 y A6000; para 1.7B, estas GPUs son sobredimensionadas salvo por el contexto largo.
- Cabe en GPU consumer: si, en cualquier modelo con 4 GB o mas para Q4_K_M. En CPU, el modelo corre en 4-8 GB de RAM con llama.cpp.
- Despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama segun las instrucciones del autor. No se documenta integracion con vLLM ni TGI, y el formato GGUF limita el uso de frameworks que esperan safetensors.
- Latencia y throughput: no disponibles. El autor reporta "6.1x mas rapido que Stock" en la generacion para GSM8K, medido en tokens generados por prompt; no se especifica hardware de medida.
- Ajustes recomendados por el autor: temperature 0.3-0.6, repeat_penalty 1.05, top_p 0.95. Requiere runtime de llama.cpp compatible con LFM3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---:|---|---|---|
| Ion-1.7B-GGUF (v6) | 1.73B | 256K (declarado) | LFM Open License v1.0 | Ingles y albanes; cuantizaciones Q4_K_M y Q8_0; resultados solo del autor |
| LiquidAI/LFM3-1.7B (base) | 1.73B | no disponible | LFM Open License v1.0 | Sin especializacion en albanes; valores de referencia del autor: 58.75 compuesto, 30% GSM8K, 5% MBPP |
| Gemma 2 2B | 2.6B | 8K | Gemma License | Ampliamente evaluado; no especializado en albanes; no comparable en contexto declarado |
| Qwen2.5-1.5B | 1.54B | 32K | Apache 2.0 | Sin especializacion en albanes, aunque cobertura multilingue amplia; licencia permisiva |
| Llama 3.2 1B | 1.24B | 128K | Llama 3.2 Community License | Sin albanes destacado; ecosistema maduro |

La tabla compara dimensiones objetivas y disponibilidad. Para el modelo base LFM3-1.7B no se dispone de especificaciones de contexto propias salvo las citadas por el autor, y la licencia depende del LFM Open License v1.0. No hay evidencia independiente de que Ion-1.7B supere a Gemma 2 2B o Qwen2.5-1.5B en codigo o matematicas; sus ventajas son el albanes y el tool calling en XML, y su formato GGUF listo para uso local.

## Limitaciones y advertencias

- Evaluacion propia del autor. Las tasas (35% MBPP, 55% GSM8K, 100% tool calling) provienen de muestras muy pequenas (20 items) sin evaluacion externa ni intervalos de confianza.
- Rendimiento modesto en codigo. El 35% en MBPP-20 esta por debajo de los especialistas padre (40%) y de lo que ofrecen modelos generalistas del mismo tamano.
- Sesgos no evaluados. Se menciona "emotional intelligence" y comportamiento conversacional sin datos sobre sesgos demograficos, de genero o politicos.
- Riesgo de alucinacion. Es un modelo de 1.7B; los hechos del mundo se afirman al 100% en pruebas del autor, pero no hay evaluacion de consistencia factual en otros dominios.
- Cobertura de idiomas limitada. Solo ingles y albanes; la evaluacion del base en albanes reporto respuestas erroneas en turco, lo que sugiere que el preentrenamiento no cubria bien ese idioma.
- Contexto de 256K en 1.2 GB: aunque el autor lo declara, no hay evidencia de que el modelo mantenga calidad en ventanas largas ni cual es el coste real en memoria KV.
- Licencia. La LFM Open License v1.0 condiciona el uso comercial y puede exigir atribucion o restricciones adicionales; debe revisarse el archivo LICENSE antes de uso en produccion.
- Runtime. Requiere una version de llama.cpp con soporte LFM3; versiones antiguas de LM Studio, Ollama o llama.cpp pueden no cargar la arquitectura tri-hibrida correctamente.
- Sin tool calling JSON documentado. El tool calling XML puede no ser compatible con frameworks de agentes que esperan JSON Schema.
- No existe soporte de vision, audio ni modo de agente multi-paso en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonardi/Ion-1.7B-GGUF
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (archivo LICENSE en el repo): https://huggingface.co/jonardi/Ion-1.7B-GGUF/blob/main/LICENSE
- Modelo complementario Ion-25M: https://huggingface.co/jonardi/Ion-25M
- Dataset citado por el autor (Swift-Qwen4-35B-A3B): https://huggingface.co/datasets/ukisai/Swift-Qwen4-35B-A3B (enlace inferido del texto de la model card, no verificado en la busqueda web)
