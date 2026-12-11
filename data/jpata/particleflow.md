# jpata/particleflow

## Resumen

ParticleFlow (MLPF) es un conjunto de checkpoints y utilidades de entrenamiento para la reconstruccion de particulas en detectores de fisica de altas energias. Lo desarrolla jpata y se distribuye bajo licencia Apache 2.0 en Hugging Face. El modelo resuelve el problema de la reconstruccion de eventos: a partir de las senales crudas del detector (pistas de trazas, clusters calorimetricos o hits crudos), predice el conjunto de particulas finales (particle flow) que las originaron. Es relevante porque aborda con aprendizaje profundo una tarea que tradicionalmente se resuelve con algoritmos de reconstruccion basados en reglas, y lo hace de forma agnostica al detector.

El repositorio contiene la campana de diciembre de 2026 con 30 ejecuciones de entrenamiento que comparan dos arquitecturas (Attention con FlashAttention y HEPTv2) sobre tres vistas de entrada y cinco detectores o simulaciones (CLD, CLICdet, IDEA, ILD y ColliderML). Cada ejecucion emplea 100.000 pasos de optimizador, semilla 12345, precision BF16 y el optimizador LAMB con un scheduler OneCycle. La libreria asociada es `mlpf` y el repositorio ocupa 92 GB, incluyendo checkpoints, configuraciones, logs y diagnosticos.

No es un modelo de lenguaje: no procesa texto ni dispone de contexto conversacional. Es un modelo de aprendizaje profundo especifico de dominio, orientado a la reconstruccion de particulas en experimentos de colisionadores. La model card enlaza a documentacion completa con instalacion, datasets, entrenamiento, evaluacion y estudios fisicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: Attention (con FlashAttention) y HEPTv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa eventos de detector) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en `.pth`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); exportacion a ONNX mencionada en tags |
| Tamano del repositorio | 92,0 GB |
| Libreria | mlpf |
| Entrenamiento | 100.000 pasos de optimizador, semilla 12345, BF16, LAMB con OneCycle |
| Vistas de entrada | Tracks + clusters; tracks + calorimeter hits; tracker hits + calorimeter hits |
| Detectores / simulaciones | CLD, CLICdet, IDEA, ILD, ColliderML |

## Arquitectura y entrenamiento

El modelo es una red de aprendizaje profundo que opera sobre conjuntos de elementos del detector (trazas, clusters, hits calorimetricos) y predice las particulas reconstruidas. La campana de diciembre de 2026 compara dos arquitecturas: una basada en atencion con FlashAttention y otra denominada HEPTv2. Se evaluan tres vistas de entrada (tracks + clusters, tracks + calorimeter hits, y tracker hits + calorimeter hits) sobre cinco detectores o simulaciones, lo que da 30 ejecuciones completas.

Todas las ejecuciones usaron 100.000 pasos de optimizador con semilla fija 12345, precision BF16 y el optimizador LAMB con un scheduler OneCycle. Cada carpeta de checkpoint incluye `checkpoints/checkpoint-100000.pth` y `checkpoints/best.pth`, junto con la configuracion guardada, logs de rank y escritores de TensorBoard separados. El repositorio tambien incluye `history.tar.gz` con las historias originales y de replay con verdad compartida, y `diagnostics.tar.gz` con graficos finales y resumenes de benchmarks. Los detectores CLD, CLICdet, IDEA e ILD usan los datasets generales de Key4hep (version v1.4.0); ColliderML usa tfds-1.0.0.

## Capacidades

- Reconstruccion de particulas (particle flow) a partir de entradas del detector en experimentos de colisionadores.
- Procesamiento de tres vistas de entrada distintas: pistas + clusters, pistas + hits calorimetricos, y hits de tracker + hits calorimetricos.
- Generalizacion entre detectores: el mismo marco se entrena y evalua en CLD, CLICdet, IDEA, ILD y ColliderML.
- Comparacion de dos arquitecturas (Attention con FlashAttention y HEPTv2) bajo un protocolo de entrenamiento identico.
- Exportacion a ONNX (segun los tags del repositorio).
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, vision natural, tool calling ni capacidades conversacionales.

## Casos de uso

- Reconstruccion de eventos en el detector CLD: el modelo toma pistas y clusters (o hits crudos) y predice las particulas finales, sustituyendo o complementando el algoritmo de particle flow tradicional en estudios de fisica del futuro colisionador lineal.
- Reconstruccion en CLICdet: se emplea la variante entrenada sobre este detector para evaluar el rendimiento de reconstruccion con las tres vistas de entrada y comparar Attention frente a HEPTv2.
- Reconstruccion en el detector IDEA: permite estudiar la calidad de la reconstruccion con hits de tracker y calorimetro, util para disenos de detectores con alta granularidad.
- Reconstruccion en ILD: se usa para reproducir estudios de fisica del International Large Detector con el pipeline MLPF y comparar con la reconstruccion basada en reglas.
- Evaluacion en ColliderML: sirve como banco de pruebas estandarizado (tfds-1.0.0) para comparar arquitecturas de reconstruccion de forma reproducible.
- Estudios de comparacion de arquitecturas: los 30 checkpoints permiten analizar el efecto de la vista de entrada y de la arquitectura (Attention frente a HEPTv2) manteniendo fijos semilla, pasos y optimizador.
- Reproduccion de resultados: los logs de TensorBoard, las historias de replay y los diagnosticos incluidos permiten reproducir curvas de entrenamiento y resumenes de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona curvas de fisica por detector y resumenes de benchmarks dentro de `diagnostics.tar.gz`, pero no se proporcionan valores concretos (como MMLU, HumanEval o GSM8K, que ademas no aplican a este dominio). No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamano del modelo y del numero de elementos por evento; el repositorio no publica el numero de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento uso BF16 y FlashAttention, lo que sugiere GPUs con soporte de BF16 y atencion eficiente (por ejemplo, familia A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada. Dado el uso de FlashAttention y BF16, las GPUs consumer compatibles con BF16 y FlashAttention (por ejemplo, RTX 30xx/40xx) podrian ser viables para inferencia, pero no hay datos que lo confirmen.
- Opciones de despliegue: la libreria `mlpf` y los checkpoints `.pth` (PyTorch); se menciona exportacion a ONNX en los tags. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Detectores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParticleFlow (MLPF) | Attention / HEPTv2 | Tracks+clusters, tracks+calohits, hits | CLD, CLICdet, IDEA, ILD, ColliderML | Apache 2.0 | Hugging Face (jpata/particleflow) |
| Alternativas de reconstruccion ML | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de reconstruccion de particulas con aprendizaje profundo en la documentacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generacion, razonamiento conversacional ni tool calling.
- El rendimiento esta ligado al detector y a la vista de entrada concretos; un checkpoint entrenado para CLD no es directamente trasladable a otro detector sin reentrenamiento o validacion.
- Los resultados dependen de la version del dataset (Key4hep v1.4.0, tfds-1.0.0) y del protocolo de entrenamiento (semilla 12345, 100.000 pasos); cambios en estos pueden alterar las conclusiones.
- No se publican numeros de benchmarks en la informacion disponible, lo que dificulta la comparacion objetiva con alternativas.
- El repositorio es muy grande (92 GB), lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribucion y aviso de cambios; no obstante, conviene revisar las dependencias de Key4hep y de los datasets utilizados.
- Riesgo de sesgo y alucinacion en el sentido estadistico habitual: el modelo puede producir reconstrucciones fisicamente inconsistentes en eventos atipicos o fuera de la distribucion de entrenamiento; se recomienda validacion con verdad simulada antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jpata/particleflow
- Documentacion completa: https://jpata.github.io/particleflow/
- Vistas de eventos reutilizables: https://huggingface.co/jpata/particleflow/blob/main/images/event_displays/README.md
- Datasets generales de Key4hep: https://jpata.github.io/particleflow/
