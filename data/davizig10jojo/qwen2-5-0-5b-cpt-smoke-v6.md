# Davizig10jojo/qwen2.5-0.5b-cpt-smoke-v6

## Resumen

qwen2.5-0.5b-cpt-smoke-v6 es un modelo de lenguaje de tipo causal-LM obtenido mediante continued pre-training (CPT) sobre el modelo base Qwen/Qwen2.5-0.5B de Alibaba. Lo desarrolla el usuario Davizig10jojo y su objetivo es adaptar el modelo original al portugues brasileno mediante un entrenamiento adicional ligero sobre un corpus en ese idioma. Se trata de un experimento de validacion (smoke test) mas que de un modelo listo para produccion.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-0.5B, con 494.032.768 parametros en float32. El entrenamiento consistio en aproximadamente 8,7 millones de tokens en portugues brasileno, ejecutado en Kaggle sobre dos GPU T4, con una unica shard de datos. La perdida en el conjunto de validacion (200 documentos reales de la version v1) paso de 2,5904 a 2,5792, una mejora marginal que refleja el caracter exploratorio del experimento.

Es relevante unicamente como referencia tecnica dentro del ecosistema de adaptacion linguistica de modelos pequenos: demuestra el flujo de trabajo de CPT sobre Qwen2.5-0.5B, pero no constituye un modelo conversacional ni instruido. El autor indica que el ajuste supervisado (SFT) vendra despues con el dataset Davizig10jojo/SFT-Mix-PT-BR-v1. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal-LM (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | portugues (pt), portugues brasileno |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar y sin mezcla de expertos. Sobre esa base se aplico continued pre-training con aproximadamente 8,7 millones de tokens en portugues brasileno, en una unica shard de datos, ejecutado en Kaggle con dos GPU T4. El resultado del entrenamiento se midio sobre un holdout de 200 documentos reales procedentes de la version v1 del dataset, con una perdida que descendio de 2,5904 a 2,5792.

No se documentan detalles sobre la composicion exacta del corpus, la estrategia de tokenizacion, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El modelo se distribuye en float32 y no es un modelo instruido: completa texto, no mantiene conversaciones. El autor menciona un notebook de CPT publico (davirediske/cpt-qwen2-5-0-5b-pt-br, version v6) y un dataset de SFT posterior (Davizig10jojo/SFT-Mix-PT-BR-v1), pero no se aportan mas especificaciones de entrenamiento.

## Capacidades

- Generacion de texto por completado (causal-LM), no conversacional.
- Adaptacion linguistica al portugues brasileno mediante CPT.
- No dispone de modo instruido ni de plantilla de chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues (etiqueta pt); el modelo base Qwen2.5 soporta mas idiomas, pero esta version no documenta su conservacion.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion academica sobre CPT: sirve como punto de partida para estudiar como afecta un continued pre-training ligero (8,7M tokens) a un modelo de 0,5B en un idioma concreto, comparando la perdida antes y despues.
- Base para SFT posterior: el autor lo plantea como modelo base sobre el que aplicar el dataset Davizig10jojo/SFT-Mix-PT-BR-v1 para obtener un modelo instruido en portugues brasileno.
- Generacion de texto en portugues brasileno en tareas de completado: util para prototipos de autocompletado o generacion de texto plano donde no se requiera dialogo.
- Reproduccion de pipelines de bajo coste: el entrenamiento se realizo en dos GPU T4 de Kaggle, por lo que sirve de referencia para flujos de CPT economicos en modelos pequenos.
- Evaluacion de deriva linguistica: permite medir cuanto se adapta un modelo Qwen2.5-0.5B al portugues brasileno con un presupuesto de tokens reducido.
- Docencia y formacion: ejemplo didactico de publicacion de un modelo en Hugging Face con safetensors, licencia Apache-2.0 y modelo base declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento aportado es la perdida en el holdout de 200 documentos reales: 2,5904 (antes) y 2,5792 (despues del CPT).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2 GB solo para los pesos (494M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion a 8 bits: alrededor de 0,5 GB para pesos; a 4 bits, alrededor de 0,25 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia lenta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser safetensors en float32, es compatible con transformers, vLLM, TGI y llama.cpp (previa conversion a GGUF). No se documenta soporte verificado en Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-cpt-smoke-v6 | 494M | no disponible | pt | Apache-2.0 | CPT ligero en portugues brasileno, no instruido |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 tokens (segun model card del base) | multilingue | Apache-2.0 | Modelo base original, sin adaptacion |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun model card del base) | multilingue | Apache-2.0 | Version instruida del base, conversacional |

La comparativa se limita al modelo base y su variante instruida, ya que no se dispone de datos de rendimiento del modelo adaptado frente a alternativas especificas en portugues. No se han publicado benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo base no instruido: no mantiene conversaciones ni sigue instrucciones; solo completa texto.
- Entrenamiento muy limitado (8,7M tokens): la mejora en perdida es marginal (2,5904 a 2,5792), por lo que la adaptacion al portugues brasileno es superficial.
- Riesgo de alucinacion y de generar texto incoherente, especialmente fuera de los dominios vistos en el corpus de CPT.
- Idiomas: aunque el modelo base es multilingue, esta version solo declara portugues; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no documentada para esta version; se desconoce si el CPT altero la ventana original del base.
- Sin datos de sesgos, evaluaciones de seguridad ni pruebas de robustez.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre calidad o idoneidad.
- Proyecto experimental con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.
- No apto para produccion sin un SFT y una evaluacion posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-smoke-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Notebook de CPT (mencionado en la model card): davirediske/cpt-qwen2-5-0-5b-pt-br (Kaggle)
- Dataset de SFT (mencionado en la model card): Davizig10jojo/SFT-Mix-PT-BR-v1
