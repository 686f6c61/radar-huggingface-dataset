# Hooshaai/bert-hybrid-attention-sst2

## Resumen

`bert-hybrid-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) sustituye los bloques de atencion softmax cuadraticos de las 12 capas del encoder BERT por un mecanismo denominado `hybrid_attention`, distribuido dentro del proyecto NeuralOps. El modelo se entrenó y evaluó sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en inglés) mediante un protocolo de destilacion con representaciones cacheadas offline, ejecutado en una unica NVIDIA RTX 3090 de 24 GB (pico de 12029 MB) durante 49,7 segundos y 202 pasos de optimizacion.

Su relevancia no reside en el rendimiento —puntuacion muy lejos del baseline— sino en el aspecto de ingenieria: el repositorio serializa solo los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB) en lugar de re-subir los 110 M de parametros de BERT, dejando que un shim de codigo remoto inicialice el modelo base congelado de `bert-base-uncased`. El modelo usa `trust_remote_code=True` y la libreria propietaria `neuralops`, y la model card indica un accuracy de 50,92 % en la validacion de SST-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con mecanismo `hybrid_attention` (scaling subcuadratico O(N) o O(N log N)) en las 12 capas |
| Parametros totales | 110 M (heredados de `bert-base-uncased`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se indica explicitamente; la del BERT base es de 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, solo atencion y cabeza de clasificacion, ~55 MB); codigo remoto en `modeling_neuralops_bert.py` |
| Tarea / pipeline | Text classification (SST-2, 2 clases) |
| Libreria | neuralops |
| Tamano del repositorio | 0,5 GB |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parametros, hidden size 768) y reemplaza la atencion multi-cabeza softmax clasica por el bloque `hybrid_attention` de NeuralOps, cuyo objetivo es reducir la complejidad operativa de O(N²) a O(N) o O(N log N). No se detalla en la informacion disponible la formulacion matematica concreta del bloque ni la composicion exacta de las operaciones hibridas. La model card describe el checkpoint como FP16 y orientado unicamente a la atencion y la cabeza de clasificacion, con los pesos base congelados inicializados dinamicamente desde el Hugging Face Hub.

El entrenamiento se realiza bajo el **NeuralOps Cached Representation Distillation Protocol**, en dos fases: primero alineacion de subespacios de capas ocultas y despues KL sobre logits mas entropia cruzada de la tarea. Se evita asignar VRAM al profesor mediante cache offline de representaciones. En la RTX 3090 se procesaron 33298,2 tokens/s en 202 pasos (49,7 s), con un pico de 12029 MB de VRAM. Los datos de evaluacion indicados en la model card muestran un accuracy en SST-2 del 50,92 % tras la destilacion (49,08 % antes), frente al 91,63 % del baseline BERT-Base; no se aporta informacion sobre composicion del dataset de entrenamiento ni sobre tecnicas adicionales (RLHF/DPO, decodificacion especulativa, etc.).

## Capacidades

- Clasificacion binaria de sentimiento (SST-2) en ingles: salida `0` (negativo) o `1` (positivo) mediante `AutoModelForSequenceClassification`.
- Ejecucion mediante codigo remoto (`trust_remote_code=True`) y via API de carga del ecosistema NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Carga modular: reconstruye la atencion entrenada sobre los pesos base congelados de BERT, lo que simplifica distribucion y versionado diferencial.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso ni soporte multimodal, al no ser un modelo de proposito general.
- Soporte multilingue: no (solo ingles).

## Casos de uso

- **Prototipado de mecanismos de atencion subcuadraticos**: investigar sustituciones de atencion cuadratica en BERT sin tener que reentrenar desde cero; el checkpoint sirve como referencia reproducible de entrenamiento/distilacion sobre SST-2.
- **Validacion de protocolos de destilacion sin VRAM del docente**: el protocolo de cache offline permite reproducir experimentos de alineacion de representaciones en una unica GPU consumer de 24 GB.
- **Integracion como baseline de comparacion**: usar este checkpoint (50,92 % en SST-2) como cota inferior frente a implementaciones de atencion subcuadratica mas avanzadas en estudios de ablacion.
- **Pruebas de API de la libreria NeuralOps**: validar `load_surgeried_model` y el shim de codigo remoto en pipelines propios, gestionando solo ~55 MB de pesos en lugar de ~450 MB completos.
- **Experimentos de serializacion modular**: comparar costes de almacenamiento y distribucion frente a un checkpoint completo de BERT-Base, util en entornos con ancho de banda limitado.
- **Prototipos de clasificacion de sentimiento en ingles para demo o tests de integracion**: util como pieza de prueba en CI que verifique el pipeline de inferencia extremo a extremo, siempre que la calidad no sea el objetivo.
- **Docencia y estudio de atencion hibrida en transformers**: base para talleres sobre implementaciones de atencion no cuadratica y su impacto en la precision.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre el split de validacion de SST-2 (872 muestras):

| Metrica | Baseline BERT-Base | Estudiante pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 49,08 % | 50,92 % | +1,83 % |
| Cross-entropy de validacion | 0,2428 | Sin calibrar | 0,7200 | Convergido |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~11,7 GB de pico reportado durante el entrenamiento en una RTX 3090 (12029 MB); para inferencia de BERT-Base (110 M) en FP16 cabe holgadamente en GPUs consumer de 4-8 GB, pero no se aporta una medicion especifica de inferencia.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) para reproducir el procedimiento; para solo inferencia son suficientes GPUs consumer tipo RTX 3060/4060 en FP16 o menores.
- Opciones de despliegue: la model card muestra `AutoModelForSequenceClassification` con `trust_remote_code=True` y la API `neuralops.hub`. No se menciona soporte de vLLM, TGI, llama.cpp ni Ollama; dado que `hybrid_attention` no es una atencion estandar de Transformers, es probable que estas herramientas no lo soporten sin portar el mecanismo.
- Latencia y throughput: 33298,2 tokens/s en entrenamiento sobre una RTX 3090 (202 pasos en 49,7 s). No se publica la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hoosha AI `bert-hybrid-attention-sst2` | 110 M (atencion y cabeza reentrenadas) | No disponible (base BERT 512) | 50,92 % | MIT | Hugging Face (requiere codigo remoto) |
| `google-bert/bert-base-uncased` (baseline) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, uso estandar en Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion dada | Apache 2.0 | Hugging Face, uso estandar en Transformers |

El punto clave de la comparativa no es el rendimiento, que es muy inferior al baseline, sino la diferenciacion neuronal: el proyecto persigue atencion subcuadratica, no accuracy en SST-2.

## Limitaciones y advertencias

- El accuracy reportado (50,92 %) esta muy cerca del azar; el modelo no es fiable para decisiones de produccion en clasificacion de sentimiento.
- Requiere `trust_remote_code=True` y codigo remoto (`modeling_neuralops_bert.py`), lo que implica ejecutar codigo de terceros al cargar el modelo; conviene auditar antes de usarlo en entornos sensibles.
- La dependencia de la libreria `neuralops` y de la init dinámica desde `bert-base-uncased` obliga a disponer de acceso a la red o al modelo base local; la carga no es autocontenida con solo el repositorio.
- Licencia MIT es permisiva, pero la model card incluye avisos de procedencia (commit de 2026) y referencias a la organizacion Hoosha AI; conviene revisar el repositorio de NeuralOps antes de uso comercial por si hubiera detalles adicionales.
- Idiomas limitados al ingles; no se garantiza el comportamiento en otros idiomas ni en tareas fuera de SST-2.
- Longitud de contexto no documentada explicitamente; se asume la del BERT base (512 tokens) pero no hay confirmacion.
- Posible incompatibilidad con herramientas de despliegue estandar (vLLM, TGI, llama.cpp) al no usar la atencion estandar de Transformers.
- Las metricas de evaluacion son de la model card del autor (872 muestras de SST-2); no se ha verificado de forma independiente.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Hooshaai/bert-hybrid-attention-sst2)
- [Organizacion Hoosha AI en Hugging Face](https://huggingface.co/Hooshaai)
- [Repositorio GitHub de Hoosha AI](https://github.com/Hooshaai)
- [Repositorio GitHub de NeuralOps](https://github.com/tahamajs/NeuralOps)
- [Blog de investigacion](https://hooshaai.substack.com/)
- [Modelo base google-bert/bert-base-uncased](https://huggingface.co/google-bert/bert-base-uncased)
