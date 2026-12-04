# DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-Heretic-GGUF es una cuantizacion experimental en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un modelo multimodal de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) construido sobre la arquitectura Qwen 3.5. El autor de esta variante, DanMurdoch, ha aplicado una tecnica de "abliteration" denominada Arbitrary-Rank Ablation (ARA) mediante la herramienta Heretic, que reduce sustancialmente el comportamiento de rechazo del modelo base sin reentrenamiento adicional.

El resultado es un modelo de razonamiento y conversacion con capacidades de vision (pipeline image-text-to-text), una ventana de contexto de 262.144 tokens y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa. La cuantizacion GGUF permite ejecutarlo en llama.cpp sobre hardware de consumo, lo que lo hace relevante para quienes necesitan un modelo local de contexto largo con vision y sin las restricciones de rechazo habituales.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes en un mismo paquete: contexto extremadamente largo (256K), entrada multimodal y un proceso de abliteration documentado con metricas concretas (tasa de rechazo de 6/100 y divergencia KL de 0,0421). No obstante, se trata de una publicacion experimental, con cero descargas y sin benchmarks publicados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (qwen35), con MTP (Multi-Token Prediction) y vision encoder |
| Parametros totales | 9.197.093.888 (aprox. 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; vision encoder en F16 y Q8_0 |
| Idiomas soportados | en (ingles declarado; no se detallan otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 33 |
| MTP | Si (nextn_predict_layers = 1) |
| Tamano del repo | 43,1 GB |
| Metodo de abliteration | Arbitrary-Rank Ablation (ARA) via Heretic |

## Arquitectura y entrenamiento

El modelo base es una arquitectura transformer de tipo Qwen 3.5 con 33 capas y una ventana de contexto nativa de 262.144 tokens. Incorpora un encoder de vision independiente (mmproj) que se distribuye como archivo separado y se empareja con cualquiera de las cuantizaciones de texto. Tambien incluye tensores MTP (nextn_predict_layers = 1), extraidos del repositorio base, que habilitan decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`.

Sobre el entrenamiento original no se proporciona informacion en la model card: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si esta documentado es el proceso de modificacion posterior: la abliteration con Heretic aplica ARA entre las capas 10 y 23 (start_layer_index 10, end_layer_index 23) con los parametros preserve_good_behavior_weight 0,1595, steer_bad_behavior_weight 0,0016, overcorrect_relative_weight 0,9949 y neighbor_count 2. El resultado reportado es una tasa de rechazo de 6 sobre 100 y una divergencia KL de 0,0421 respecto al modelo original, lo que indica una modificacion moderada del comportamiento. La cuantizacion se realizo desde BF16 con llama.cpp, usando una imatrix generada a partir del conjunto de calibracion `calibration_datav5.txt` de Bartowski.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento de varios pasos (etiquetas think, segun los tags de razonamiento del modelo base).
- Procesamiento de imagenes: pipeline image-text-to-text con encoder de vision independiente.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o historiales largos.
- Decodificacion especulativa mediante MTP, que acelera la generacion en llama.cpp.
- Comportamiento de rechazo reducido (6/100), orientado a experimentacion sin restricciones convencionales.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente: no confirmado explicitamente; el razonamiento multi-paso es plausible pero no documentado.
- Multilingue: solo se declara ingles; otros idiomas no disponibles.

## Casos de uso

- Analisis de documentos largos: con 256K tokens de contexto, el modelo puede ingerir informes, contratos o bases de codigo completas en una sola pasada para resumir o extraer informacion.
- Procesamiento de imagenes con texto: gracias al encoder de vision, sirve para describir capturas, extraer datos de graficos o responder preguntas sobre diagramas tecnicos en local.
- Experimentacion en seguridad de IA: la variante abliterated permite estudiar el comportamiento de modelos sin rechazo, comparando tasas de rechazo y divergencia KL frente al base.
- Asistentes conversacionales locales: desplegado con llama-server, puede gestionar conversaciones multi-turno en hardware de consumo sin depender de APIs externas.
- Prototipado de pipelines multimodales: util para validar arquitecturas image-text-to-text antes de invertir en modelos mayores.
- Inferencia acelerada con MTP: en escenarios de generacion larga, la decodificacion especulativa reduce la latencia, adecuada para demos interactivas.
- Investigacion sobre cuantizacion: los distintos niveles (Q4_K_M, Q6_K, Q8_0, BF16) permiten medir el impacto de la precision en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "Benchmark: coming" y no incluye cifras de MMLU, HumanEval, GSM8K ni otras metricas. El unico dato cuantitativo reportado es la tasa de rechazo (6/100) y la divergencia KL (0,0421) del proceso de abliteration.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto): BF16 ~18 GB, Q8_0 ~9,2 GB, Q6_K ~7,1 GB, Q4_K_M ~5,5 GB.
- Vision encoder adicional: ~876 MB (F16) o ~596 MB (Q8_0).
- GPU recomendadas: A100 o H100 para BF16 y contexto completo; RTX 4090 (24 GB) para Q8_0 o Q6_K con margen; RTX 3090/4080 para Q6_K; GPUs de 8-12 GB para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M (5,5 GB) en tarjetas de 8 GB o superiores; Q6_K y Q8_0 requieren 12-24 GB.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de mmproj para vision y MTP para decodificacion especulativa. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia reducirlos, pero no se aportan cifras.
- Nota: el contexto de 256K exige mucha memoria KV adicional; la model card usa `--ctx-size 8192` en su ejemplo, lo que sugiere que contextos completos requieren hardware de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-Heretic (este) | ~9,2 B | 262.144 | Si | Apache-2.0 | GGUF | Abliterated, MTP, experimental |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | ~9,2 B | 262.144 | Si | Apache-2.0 | safetensors/GGUF | Modelo original sin abliteration |
| Alternativas de ~9B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo (benchmarks) entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes en el momento de la publicacion; no hay validacion comunitaria.
- Sin benchmarks publicados: no se puede evaluar su calidad objetiva frente a alternativas.
- La abliteration reduce el rechazo (6/100), lo que implica que puede generar contenido que los modelos convencionales bloquearian; el autor advierte que puede no respetar patrones o limites de seguridad esperados.
- Riesgo de alucinacion: el propio autor advierte que todos los LLM pueden producir resultados incorrectos con gran confianza.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El contexto de 256K es nominal; en la practica requiere gran cantidad de VRAM para la cache KV y el ejemplo de uso limita a 8192 tokens.
- Tool calling y capacidades de agente no confirmadas explicitamente.
- Licencia Apache-2.0 declarada por el repositorio base, pero la herramienta Heretic es AGPL-3.0; conviene revisar la compatibilidad para uso comercial del proceso de derivacion.
- Uso comercial: la licencia Apache-2.0 lo permite en principio, pero el caracter "uncensored" puede implicar riesgos legales y de reputacion; el usuario es responsable del cumplimiento normativo.
- El modelo base combina nombres de DeepSeek y Qwen 3.5; no hay documentacion sobre el entrenamiento original, lo que dificulta auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Heretic (proyecto): https://heretic-project.org/
- Repositorio Heretic en GitHub: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Script gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/gguf/scripts/gguf_dump.py
- Jackrong Open Model Lab Guidance: https://huggingface.co/spaces/Jackrong/Jackrong-Open-Model-Lab-Guidance
- Paper BIG-Bench Hard (Suzgun et al., 2022): https://arxiv.org/abs/2210.09261
- Perfil de Bartowski (datos de calibracion): https://huggingface.co/bartowski
- LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness
