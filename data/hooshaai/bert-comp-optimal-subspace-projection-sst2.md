# Hooshaai/bert-comp-optimal-subspace-projection-sst2

## Resumen

`bert-comp-optimal-subspace-projection-sst2` es un checkpoint de `google-bert/bert-base-uncased` comprimido mediante la tecnica `optimal_subspace_projection` (SVD aleatorizado con conciencia de activaciones) y posteriormente "curado" con LoRA, publicado por el autor Hooshaai dentro del proyecto NeuralOps (compressor zoo). El modelo esta afinado para clasificacion de sentimiento binaria en GLUE SST-2 y se distribuye como artefacto diagnostico de la frontera de Pareto entre rango de compresion y precision.

La relevancia de esta ficha es metodologica mas que de rendimiento: el checkpoint reduce los parametros de 109,5 M a 67,0 M (-38,8 %, ratio fisico de compresion 1,63x) a costa de una caida de 19,04 puntos porcentuales frente al profesor (91,63 % -> 72,59 % de accuracy en validacion). El propio autor lo etiqueta como "Degraded" y lo publica para ilustrar el compromiso rango-precisión en tecnicas de compresion de modelos, no como clasificador listo para produccion.

Arquitectura BERT-base (transformer encoder, 12 capas, dimension oculta 768), contexto de 512 tokens, licencia MIT, unico idioma soportado: ingles. Repositorio de 0,1 GB con 86 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, D=768 |
| Parametros totales | 67.016.450 (comprimido); base original 109.483.778 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (BERT-base) |
| Tipos de cuantizacion | No disponible (pesos en `pytorch_model.bin`, sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados) |
| Rango de compresion (k) | 256 (showcase); evaluados tambien 128, 64 y 32 |
| Ratio de compresion fisico | 1,63x (-38,8 % de parametros) |
| Libreria | `neuralops` (requiere `neuralops` y `transformers`) |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 de dimension, 109.483.778 parametros) ya afinado en GLUE SST-2. Sobre ese checkpoint se aplica `OptimalSubspaceProjectionCompressor`, un compresor de la familia SVD que realiza una SVD aleatorizada sensible a las activaciones para proyectar las matrices de pesos sobre un subespacio optimo de rango `k`. En el checkpoint publicado se fija `k=256`, lo que reduce la matriz de parametros a 67.016.450 (-38,79 %, ratio fisico 1,634x).

Tras la compresion en frio (zero-shot), la precision cae drasticamente (50,92 % de accuracy, practicamente azar en una tarea binaria). Para recuperar capacidad se aplica "LoRA healing": adaptadores de rango `r=8`, 50 pasos de entrenamiento con `lr=2e-4` y un presupuesto de 45 segundos, ejecutados sobre una NVIDIA GeForce RTX 3090 (24 GB). El resultado es 72,59 % en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor. El autor evalua tambien los rangos 128, 64 y 32 para trazar la curva de Pareto rango-precisión.

No se documentan en la informacion disponible datos sobre el corpus de preentrenamiento (heredado de BERT-base-uncased), ni detalles de RLHF/DPO (no aplica a una tarea de clasificacion), ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, con dos etiquetas de salida.
- Codificacion de texto con el vocabulario `bert-base-uncased` (WordPiece, minusculas).
- Inferencia sobre secuencias de hasta 512 tokens.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada al ingles (el base `uncased` es monolingue).
- No incluye modo "thinking" ni etiquetas think.

## Casos de uso

- Investigacion en compresion de modelos: usar el checkpoint como referencia empirica para medir el coste de precision de `optimal_subspace_projection` a distintos rangos (256, 128, 64, 32) frente al profesor sin comprimir.
- Analisis de Pareto rango-precisión: reproducir la tabla de evaluacion del autor (50,92 % zero-shot -> 72,59 % tras LoRA a k=256) para validar la metodologia de "LoRA healing" en otros dominios.
- Prototipado de pipelines de clasificacion de bajo coste: en entornos donde 67 M de parametros (127,9 MB) son aceptables y la precision del 72,59 % es suficiente para tareas internas de etiquetado de sentimiento.
- Benchmark de infraestructura de compresion: integrar el checkpoint en tests de regresion de la libreria NeuralOps para detectar cambios en el compresor `OptimalSubspaceProjectionCompressor`.
- Educacion y divulgacion: ejemplo reproducible de SVD aleatorizado con conciencia de activaciones aplicado a un transformer encoder.
- Filtrado preliminar de resenas en ingles: clasificacion rapida de polaridad en conjuntos pequenos donde no se requiere la precision de un modelo sin comprimir.
- No se recomienda para produccion de atencion al cliente, moderacion de contenido ni cualquier flujo donde la caida de 19 puntos porcentuales respecto al profesor sea inaceptable.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 | validation | Accuracy | 72,59 % |

Comparativa interna de rangos publicada por el autor en la model card:

| Rango (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Acc tras LoRA | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (showcase) | 1,63x | 67.016.450 (-38,8 %) | 50,92 % | 72,59 % | -19,04 pp |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 50,23 % | 72,25 % | -19,38 pp |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,20 % | 71,22 % | -20,41 pp |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 67,66 % | -23,97 pp |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El profesor `google-bert/bert-base-uncased` afinado en SST-2 alcanza 91,63 % segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250-270 MB en FP32 (127,9 MB de pesos mas activaciones de secuencias de hasta 512 tokens); ~130 MB en FP16.
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM es suficiente; el autor realizo la evaluacion en NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en GPUs consumer de gama baja (GTX 1650, RTX 3060, etc.).
- Cabe en CPU: si, con latencias de decenas de milisegundos por secuencia.
- Opciones de despliegue: la model card indica inferencia con `transformers` (`BertForSequenceClassification`) y la libreria `neuralops` (`compress_model` + `load_state_dict`). No se documentan variantes GGUF, ONNX, vLLM, TGI ni Ollama; la reconstruccion de la topologia comprimida requiere la libreria NeuralOps, por lo que no es un checkpoint "plug-and-play" de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor menciona un presupuesto de 45 segundos para el paso de LoRA healing en RTX 3090, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-optimal-subspace-projection-sst2` (k=256) | 67,0 M (comprimido) | 512 | 72,59 % | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` + fine-tune SST-2 (profesor) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia comun) | 109,5 M | 512 | ~92-93 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91 % | Apache 2.0 | Hugging Face |

Nota: los valores de los modelos alternativos son referencias aproximadas de la literatura; solo el 72,59 % del modelo principal y el 91,63 % del profesor estan declarados en la informacion proporcionada. El checkpoint comprimido iguala en tamano a DistilBERT pero rinde ~18-20 puntos por debajo, lo que subraya su caracter diagnostico.

## Limitaciones y advertencias

- Degradacion de precision severa: 72,59 % frente al 91,63 % del profesor (-19,04 pp). El propio autor lo etiqueta como "Degraded" y "Pareto-frontier diagnostic artifact"; no es apto para produccion sin reentrenamiento adicional.
- En rangos menores (k=32) la caida llega a -23,97 pp, con accuracy de 67,66 %.
- Zero-shot sin LoRA healing cae a ~50 % (azar en clasificacion binaria): la compresion destruye la capacidad del modelo si no se aplica el adaptador.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` (corpus en ingles, sesgos de genero, raza y dominio); no se han publicado analisis de sesgo especificos.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si puede producir etiquetas erroneas con alta confianza en dominios fuera de SST-2.
- Limitacion de contexto: 512 tokens; textos mas largos requieren truncado o segmentacion.
- Limitacion de idioma: solo ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera pobre.
- Restricciones de licencia: MIT, permite uso comercial, pero la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y de la libreria NeuralOps deben respetarse.
- Dependencia de la libreria `neuralops` para reconstruir la topologia comprimida: sin ella, `load_state_dict` con `strict=False` sobre un `BertForSequenceClassification` estandar no reproduce fielmente el modelo.
- Verificacion: los resultados del model-index tienen `verified: false`; no han sido reproducidos de forma independiente.
- Fecha de creacion (2026-11-10) y actualizacion (2026-12-19) indican un artefacto reciente y poco contrastado (86 descargas, 0 likes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-optimal-subspace-projection-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/optimal_subspace_projection.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
