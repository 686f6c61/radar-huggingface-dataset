# BobBurgers/is-it-slop-model

## Resumen

is-it-slop-model (v7.0.0) es un detector de texto generado por IA desarrollado por BobBurgers. Se trata de un clasificador de texto pequeno (4,34 millones de parametros) basado en una red convolucional denominada ConvLexV2, que opera sobre representaciones de tokens y no requiere una pila de transformers ni GPU para la inferencia. El modelo se distribuye con pesos en safetensors, tokenizer BPE y un paquete de calibracion, y esta pensado para ejecutarse de forma nativa en Rust con la libreria Burn, aunque tambien incluye pesos de referencia en PyTorch.

El modelo resuelve el problema de distinguir texto humano de texto generado por IA (incluyendo una categoria intermedia de texto asistido por IA) en documentos de hasta aproximadamente 65.000 tokens, con una ventana de analisis de 256 tokens por fragmento. Su relevancia radica en que ofrece un detector ligero, desplegable en entornos sin GPU, con metricas de evaluacion publicadas sobre conjuntos de datos diversos y con una calibracion sensible a la longitud del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLexV2: red convolucional con embeddings compartidos de 64 dimensiones, rama sintactica depthwise dilatada de 4 capas (trunk_dim=288, hidden=384, dilataciones 1, 2, 4, 8) y rama lexica de anchura 2; cabeza de 3 clases por token y cabeza de 15 buckets por fragmento con CRF de Potts de 3 estados |
| Parametros totales | 4.343.831 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256 fragmentos no solapados de 256 tokens cada uno (~65.000 tokens) |
| Tipos de cuantizacion | f32 (referencia) y f16 (inferencia embebida) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors y model.f16.safetensors) |

## Arquitectura y entrenamiento

ConvLexV2 es una red convolucional disenada especificamente para deteccion de texto IA. El texto se tokeniza con un BPE a nivel de byte (joint-32k, 32.768 tokens mas un ID de pad) y se divide en fragmentos no solapados de 256 tokens. Los embeddings de 64 dimensiones se comparten entre dos ramas: una rama sintactica con convoluciones depthwise dilatadas (dilataciones 1, 2, 4 y 8) que captura dependencias a distintas escalas, y una rama lexica de anchura 2 que modela patrones de vocabulario local. La salida incluye una cabeza de 3 clases por token (human, ai_assisted, ai) y una cabeza de 15 buckets por fragmento decodificada mediante un CRF de Potts de 3 estados.

El modelo se calibra con escalado de temperatura dependiente de la longitud, T(L) = 0.6035 + 1.3753 / sqrt(max(L, 8)), ajustado sobre una particion de validacion no vista de 49.385 documentos. Los umbrales de veredicto son doc_human_threshold = 0.2659 y doc_ai_threshold = 0.8522. Los pesos f16 de Burn igualan al ROC AUC de PyTorch f32 en holdout hasta cinco decimales (0.98355). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificacion de texto en tres categorias: humano, asistido por IA y generado por IA.
- Deteccion de texto generado por modelos frontera recientes (evaluado sobre 9 modelos de finales de 2026).
- Analisis de documentos largos mediante fragmentacion en bloques de 256 tokens (hasta ~65.000 tokens).
- Calibracion sensible a la longitud del texto, con umbrales ajustados por longitud.
- Inferencia nativa en Rust con Burn sin necesidad de GPU.
- Enlaces y bindings disponibles en Rust, Python, Kotlin/JVM y Android, C99, JS/TS (WASM y Node.js).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas educativas: el modelo puede clasificar ensayos y trabajos academicos en tres categorias (humano, asistido, IA) con un AUC de 0.9990 en el conjunto ghostbuster-essay, lo que permite automatizar la revision de entregas.
- Filtrado de contenido en foros y redes sociales: con un AUC de 0.9638 en aita-human y 0.9338 en aita-modern-models, puede priorizar publicaciones sospechosas para revision humana sin bloquear automaticamente.
- Deteccion en pipelines de publicacion editorial: integrado como paso previo a la publicacion, permite marcar articulos generados por IA con un TPR del 92,62% a un 1% de FPR en la particion de validacion no vista.
- Analisis de documentos largos en entornos sin GPU: al ejecutarse en Rust con Burn y pesos f16 de 8,69 MB, puede desplegarse en servidores de CPU o dispositivos edge para analizar documentos de hasta ~65.000 tokens.
- Integracion en navegador o aplicaciones moviles: los bindings WASM/Node.js y Kotlin/Android permiten ejecutar la deteccion en cliente, util para formularios web o apps de mensajeria.
- Evaluacion de calidad de datasets: el modelo puede usarse para auditar corpus de entrenamiento y detectar contaminacion con texto generado por IA antes de entrenar otros modelos.
- Investigacion en deteccion de texto IA: los pesos f32 de referencia y la configuracion de calibracion permiten reproducir y comparar resultados en nuevos benchmarks.

## Benchmarks y rendimiento

| Split | Documentos | ROC AUC | ECE | TPR @ 1% FPR |
|---|---:|---:|---:|---:|
| Validacion no vista (val[75%:]) | 49.385 | 0.9947 | — | 92,62% |
| Holdout (9 benchmarks no vistos) | 23.869 | 0.9836 | 0.0150 | 83,16% (89,17% con umbral val 1%) |
| Holdout frontera (9 modelos de finales de 2026) | 740 | 0.9877 | — | 93,78% (0,81% FPR con umbral val 1%) |

Desglose del holdout por fuente:

| Fuente | Documentos | Metrica | Puntuacion |
|---|---:|---|---:|
| ghostbuster-essay | 2.001 | AUC | 0.9990 |
| human-vs-ai-50k | 3.171 | AUC | 0.9988 |
| m4gt | 2.524 | AUC | 0.9968 |
| ghostbuster-reuter | 2.199 | AUC | 0.9908 |
| MAGE | 1.518 | AUC | 0.9855 |
| ghostbuster-wp | 2.093 | AUC | 0.9804 |
| coai-benchmark | 1.173 | AUC | 0.9792 |
| textsight-2026 | 698 | AUC | 0.9713 |
| aita-human | 2.900 | Acc @ 0.5 | 0.9638 |
| raid | 1.770 | AUC | 0.9497 |
| aita-modern-models | 2.900 | Acc @ 0.5 | 0.9338 |
| wasit-benchmark-2026-09 | 922 | AUC | 0.9237 (0,00% ESL FPR con umbral val 1%) |

Auditoria de prefijos cortos (prefijos de holdout, 2.000 documentos por tramo):

| Longitud (tokens) | ROC AUC | ECE | P(AI) media humano / IA |
|---|---:|---:|---:|
| 16–31 | 0.8305 | 0.0727 | 0.285 / 0.680 |
| 32–63 | 0.9093 | 0.0465 | 0.225 / 0.796 |
| 64–127 | 0.9557 | 0.0521 | 0.133 / 0.851 |
| 128–255 | 0.9760 | 0.0324 | 0.065 / 0.877 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB con pesos f16 (8,69 MB) y f32 (17,38 MB); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier modelo consumer (por ejemplo RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, e incluso en dispositivos sin GPU.
- Opciones de despliegue: inferencia nativa en Rust con Burn; bindings para Python, Kotlin/JVM y Android, C99, JS/TS (WASM y Node.js). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de texto IA en la informacion proporcionada. El modelo se evalua frente a benchmarks (ghostbuster, MAGE, raid, coai, etc.) pero no se ofrecen resultados de modelos competidores. No disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en otros idiomas.
- El rendimiento decae en textos cortos: AUC de 0.8305 en prefijos de 16–31 tokens frente a 0.9760 en 128–255 tokens.
- Riesgo de falsos positivos en textos de hablantes no nativos (ESL): aunque el modelo reporta 0,00% de FPR ESL en wasit-benchmark-2026-09 con umbral val 1%, es un ambito sensible que conviene monitorizar.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de clasificacion erronea en generos o estilos no representados en el entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en dominios fuera de los evaluados.
- El modelo esta disenado para Rust/Burn; el uso en Python requiere pesos de referencia f32 y no se describe un pipeline de inferencia PyTorch completo en la model card.
- No se dispone de informacion sobre sesgos demograficos o estilisticos mas alla de los benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BobBurgers/is-it-slop-model
- Repositorio GitHub: https://github.com/SamBroomy/is-it-slop
