# Melxtus/prism-breaker-3b-lora

## Resumen

PrismBreaker-3B-LoRA es un adaptador LoRA de 60 MB en FP16 (rango 16, alpha 32) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo desarrolla el usuario Melxtus y esta orientado a clasificacion de intenciones y zero-shot classification con reranking listwise en una sola pasada. Su propuesta central es sustituir a clasificadores basados en modelos masivos (hasta 105B de parametros MoE en el caso de sarvam-prism) por una cascada CPU-first: un bi-encoder pequeno selecciona los 5 candidatos mas probables y el adaptador puntua las 5 opciones en un unico forward pass con `logits_to_keep=1` y cero tokens de decodificacion.

El modelo resuelve el problema del enrutamiento de intenciones en produccion con restricciones de latencia y coste: en lugar de invocar un LLM grande por consulta, se ejecuta un Stage-1 en CPU (0,86 a 2,69 ms) y solo se activa el adaptador de 3B cuando la confianza del gate cae por debajo de un umbral (tau=0,75), logrando un 86% de consultas resueltas en CPU y una latencia media de 12,8 ms.

La relevancia actual del adaptador radica en su calibracion explicita: se entrena con una mezcla 50/50 de entropia cruzada con label smoothing del 5% y una perdida de calibracion Brier, anclada con un termino KL contra el LLM congelado. Esto produce puntuaciones de confianza utilizables para decidir el enrutamiento en cascada, algo que los clasificadores de cabeza fija no ofrecen. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder Qwen2.5-3B-Instruct; r=16, alpha=32 |
| Parametros totales | 3B en el modelo base; adaptador de 60 MB en FP16 (252 matrices LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (adaptador y modelo fusionado); INT8 en los bi-encoders Stage-1 de la cascada |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas; el adaptador se evalua en Bitext-27, BANKING77 y CLINC150/MASSIVE-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); no se indica GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 (60 MB en FP16, con 252 matrices) aplicado sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder de 3B parametros. La innovacion no esta en la arquitectura del modelo base, sino en el esquema de entrenamiento y en el modo de inferencia: el adaptador puntua las 5 opciones del shortlist en un unico forward pass con `logits_to_keep=1` y sin generar tokens de decodificacion, lo que convierte la clasificacion en una tarea de scoring de logits en lugar de generacion autoregresiva.

El entrenamiento combina dos objetivos al 50%: entropia cruzada con label smoothing del 5% y una perdida de calibracion Brier, acompanada de un ancla KL contra el LLM congelado (task-aware Frozen-LLM KL anchor). Los datos de entrenamiento incluyen los splits de entrenamiento de BANKING77, CLINC150 y MASSIVE-en. El autor declara que Bitext-27 se mantuvo completamente fuera del entrenamiento y del minado de datos (cuarentena estricta), por lo que su evaluacion sobre ese conjunto es estrictamente zero-shot. El shortlist de Stage-1 lo generan bi-encoders propios en ONNX (bge-gate-v5-onnx, con variantes Nano-2L, Flash-4L y Slim-6L) que ordenan canonicamente los candidatos: el autor verifica deriva de shuffle de `0.00e+00` sobre 50 permutaciones.

## Capacidades

- Clasificacion de intenciones (intent classification) sobre un conjunto cerrado de etiquetas candidatas, devolviendo puntuaciones calibradas para cada opcion.
- Zero-shot classification: el pipeline declarado en Hugging Face es zero-shot-classification.
- Reranking listwise: ordena y puntua hasta 5 candidatos en una sola pasada.
- Calibracion de confianza: las puntuaciones estan entrenadas con perdida Brier, lo que permite umbrales de decision fiables para cascadas.
- Enrutamiento en cascada: combinado con el gate de Stage-1, decide cuando responder en CPU y cuando escalar al adaptador de 3B.
- Ordenacion canonica determinista: sin deriva de shuffle verificada en 50 permutaciones.
- Inferencia sin decodificacion: `logits_to_keep=1` y cero tokens generados, lo que reduce la latencia frente a esquemas generativos.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de intenciones en atencion al cliente: el adaptador clasifica la consulta del usuario entre las intenciones disponibles de un bot y devuelve una confianza calibrada; si la confianza supera tau=0,75 se responde en CPU y solo las consultas ambiguas escalan al adaptador de 3B, con una latencia media de 12,8 ms y un 86% de carga en CPU.
- Clasificacion zero-shot de tickets de soporte: para categorias nuevas sin datos etiquetados, se pasa la lista de etiquetas como candidatos y el modelo puntua cada una en una sola pasada, sin reentrenamiento.
- Reranking de candidatos en pipelines de busqueda: el Stage-1 recupera un Top-5 con bi-encoders ONNX y el adaptador reordena esos 5 resultados con puntuaciones calibradas, mejorando el Top-5 recall del 82,40% al 92,00% en Bitext-27.
- Moderacion o triaje de contenido con umbral de confianza: la calibracion Brier permite fijar umbrales operativos y derivar a revision humana solo los casos por debajo del umbral, reduciendo coste de inferencia.
- Sustitucion de clasificadores de cabeza fija en produccion: frente a un DistilBERT-base fine-tuned con cabeza fija (73,5 MB INT8, 15,48 ms en CPU, 92,99% en BANKING77), la cascada ofrece 94,25% en BANKING77 con un coste de 12,8 ms medios y capacidad zero-shot para etiquetas nuevas.
- Despliegue en entornos con GPU limitada: la fusion de las 252 matrices LoRA en los pesos FP16 de Qwen2.5-3B-Instruct reduce la latencia p50 de 108,03 ms a 57,85 ms en una unica Tesla T4, lo que permite servir el clasificador en hardware de gama baja.
- Enrutamiento multilingue en asistentes: el adaptador se entrena con CLINC150 y MASSIVE-en y se evalua en Bitext-27, lo que lo hace util para asistentes con intenciones en varios idiomas, aunque la cobertura idiomatica exacta no esta documentada.

## Benchmarks y rendimiento

| Sistema | Tamano activo | Latencia media | Bitext-27 0-shot (N=100 / 1k) | BANKING77 (N=100 / 3.080) | Deriva de shuffle (50x) |
|---|---|---|---|---|---|
| BGE-Nano-2L (solo CPU) | 13,8 MB INT8 | 0,86 ms CPU | 72,0% / 71,70% | 94,0% / 92,44% | 2,98e-08 |
| BGE-Flash-4L (solo CPU) | 18,4 MB INT8 | 1,80 ms CPU | 80,0% / 79,70% | 92,0% / 92,92% | 5,96e-08 |
| BGE-Slim-6L (solo CPU) | 21,9 MB INT8 | 2,69 ms CPU | 85,0% / 82,40% | 92,0% / 92,63% | 0,00e+00 |
| Slim-6L + PrismBreaker-3B (cascada tau=0,75) | 22 MB + 3B | 12,8 ms (86% CPU) | 90,0% / 90,00% (22,7 ms) | 92,0% / 94,25% | 0,00e+00 |
| Slim-6L + PrismBreaker-3B (Top-5 completo) | 22 MB + 3B | 60,5 ms T4 | 95,0% / 92,00% | 92,0% / 94,25% | 0,00e+00 |
| Tri-Arch (+ DeBERTa-v3-Large-c, 0-shot) | 22 MB + 3B + 435M | no disponible | 94,0% / 92,20% | no disponible | 0,00e+00 |
| sarvam-prism (API, 0-shot) | 105B MoE (106 GB) | 200,1 ms API (44 ms B200) | 100,0% / no disponible | 93,0% / no disponible | no disponible |
| clef (API, 0-shot) | API multimodal | 227,5 ms API | 84,0% / no disponible | 94,0% / no disponible | no disponible |
| DistilBERT-base (FT, cabeza fija) | 73,5 MB INT8 | 15,48 ms CPU | no disponible | no disponible / 92,99% | no disponible |

El autor declara explicitamente que Bitext-27 (N=1.000 y N=100 emparejado) es 100% zero-shot y esta en cuarentena, mientras que el split de entrenamiento de BANKING77 si se incluyo en el entrenamiento junto con CLINC150 y MASSIVE-en, a diferencia de sarvam-prism y clef, que se evaluaron zero-shot sobre BANKING77. La fusion de las matrices LoRA en FP16 reduce la latencia p50 de 108,03 ms a 57,85 ms en una Tesla T4 con `logits_to_keep=1`.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en FP16 ocupa 60 MB adicionales sobre los pesos del modelo base Qwen2.5-3B-Instruct; en FP16 el modelo base requiere aproximadamente 6 GB y en INT8 unos 3 GB (estimacion a partir del tamano de parametros, no confirmada en la informacion proporcionada).
- GPU recomendadas: Tesla T4 (latencia medida de 60,5 ms en Top-5 completo y 57,85 ms p50 con pesos fusionados); B200 para comparativas de API de referencia (44 ms en sarvam-prism, no medida para este adaptador).
- Cabe en GPU de consumo: si, el modelo base de 3B en INT8 o FP16 cabe en GPUs consumer con 8 GB o mas de VRAM; el adaptador en si solo anade 60 MB.
- Opciones de despliegue: el modelo base es compatible con vLLM, TGI y llama.cpp por su formato original; el autor no documenta integraciones especificas, pero el pipeline declarado es zero-shot-classification y la inferencia usa `logits_to_keep=1` sobre transformers. Los bi-encoders Stage-1 se sirven en ONNX en CPU.
- Latencia y throughput: Stage-1 en CPU de 0,86 a 2,69 ms segun variante; cascada completa con tau=0,75 en 12,8 ms medios (86% en CPU); Top-5 completo en T4 en 60,5 ms; p50 con pesos fusionados en T4 de 57,85 ms frente a 108,03 ms con adaptador sin fusionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bitext-27 0-shot | BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismBreaker-3B-LoRA | 3B + adaptador 60 MB | no disponible | 95,0% / 92,00% (Top-5) | 94,25% (con train) | Apache 2.0 | Hugging Face |
| sarvam-prism | 105B MoE | no disponible | 100,0% (N=100) | 93,0% (0-shot) | no disponible | API |
| clef | API multimodal | no disponible | 84,0% (N=100) | 94,0% (0-shot) | no disponible | API |
| DistilBERT-base fine-tuned | 73,5 MB INT8 | no disponible | no disponible | 92,99% | no disponible | Hugging Face |

La comparativa muestra el compromiso central del adaptador: frente a sarvam-prism (105B MoE, 106 GB, 200,1 ms de API) pierde 5 puntos en Bitext-27 N=100 pero opera en 12,8 ms medios con el 86% en CPU y un modelo 35 veces menor en parametros activos; frente a DistilBERT-base fine-tuned mejora BANKING77 (94,25% frente a 92,99%) y anade capacidad zero-shot, aunque con la salvedad de que BANKING77 si estaba en su entrenamiento.

## Limitaciones y advertencias

- La evaluacion de BANKING77 no es zero-shot: el split de entrenamiento se incluyo en el entrenamiento, por lo que la comparacion con sarvam-prism y clef (evaluados zero-shot) no es homogenea.
- El adaptador esta especializado en clasificacion y reranking de un conjunto cerrado de hasta 5 candidatos; no esta pensado como modelo generativo general.
- La cobertura idiomatica no esta documentada; el entrenamiento usa CLINC150 y MASSIVE-en y la evaluacion Bitext-27, pero no se detalla que idiomas cubre el adaptador.
- La calidad depende del shortlist de Stage-1: si el bi-encoder no incluye la etiqueta correcta en el Top-5, el adaptador no puede recuperarla.
- El umbral tau=0,75 es un parametro de la cascada que debe revalidarse por dominio; las cifras de latencia y precision reportadas corresponden a los conjuntos y configuraciones del autor.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion: puntuaciones altas en etiquetas incorrectas son posibles fuera de la distribucion de entrenamiento.
- No se han publicado datos sobre sesgos demograficos o linguisticos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe verificarse por separado.
- Las latencias de 12,8 ms y 60,5 ms dependen del hardware declarado (CPU y Tesla T4) y del uso de `logits_to_keep=1`; sin esa optimizacion la latencia p50 sube a 108,03 ms.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Melxtus/prism-breaker-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Bi-encoders Stage-1: https://huggingface.co/Melxtus/bge-gate-v5-onnx
