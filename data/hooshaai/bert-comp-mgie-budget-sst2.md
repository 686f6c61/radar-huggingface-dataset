# Hooshaai/bert-comp-mgie-budget-sst2

## Resumen

`Hooshaai/bert-comp-mgie-budget-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y comprimido mediante el compresor `mgie_budget` (`MGIESVDBudgetCompressor`, familia `low_rank`) de la librería NeuralOps. El modelo está ajustado sobre GLUE SST-2 y serializado con rango `k=64`, lo que reduce el recuento de parámetros a 35,17 M (−67,88 %, ratio de compresión físico de 3,11x) y deja los pesos en 67,2 MB dentro de un repositorio de 0,1 GB.

El interés del modelo es metodológico más que de rendimiento final: documenta una evaluación de Pareto multirrango (`k=256, 128, 64, 32`) sobre la partición de validación de SST-2 (872 muestras), con compresión SVD de asignación de rango global proporcional a la entropía y un paso posterior de "LoRA healing" (r=8, 50 pasos, lr=2e-4) para recuperar precisión tras el colapso del zero-shot. El resultado publicado es 74,77 % de accuracy en validación, frente al 91,63 % del profesor sin comprimir, es decir, una pérdida de paridad de −16,86 puntos.

Es relevante ahora porque ejemplifica una línea de trabajo práctica en compresión de modelos: cuantificar explícitamente el coste en precisión de cada nivel de compresión y publicar el checkpoint intermedio con sus artefactos de telemetría (`compression_summary.json`), en lugar de presentar solo el punto final. No obstante, el modelo no es un clasificador de sentimiento listo para producción: su propia model card lo etiqueta como showcase de un zoo de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERT-base, 12 capas, D=768), comprimido mediante SVD de bajo rango (`MGIESVDBudgetCompressor`, clave `mgie_budget`) con adaptadores LoRA de recuperación |
| Parametros totales | 35.170.562 en el checkpoint empaquetado (base sin comprimir: 109.483.778; reduccion del 67,88 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens, dato no declarado en la ficha) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA "horneados", sin variantes GGUF ni cuantizaciones declaradas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), 67,2 MB; requiere reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model` antes de cargar el `state_dict` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-base estándar para clasificación de secuencias (`BertForSequenceClassification`, `num_labels=2`), con 12 capas de encoder y dimensión oculta 768, inicializado desde `google-bert/bert-base-uncased` y ajustado previamente en GLUE SST-2. Sobre ese punto de partida se aplica el compresor `mgie_budget` (MGIE-SVD Budget Compressor), que realiza una asignación global de rango proporcional a la entropía: en lugar de recortar todas las matrices con el mismo rango, reparte el presupuesto de rango entre capas según su contribución entrópica. El checkpoint publicado corresponde al rango `k=64`, seleccionado por un criterio de Pareto sobre los rangos evaluados (`k=256, 128, 64, 32`).

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2. La política de recuperación de NeuralOps indica que, cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, se aplica un ajuste LoRA dirigido de rango 8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el rango `k=64` la accuracy zero-shot fue de 51,38 % y tras el healing ascendió a 74,77 %. El rango `k=32` falló (`FAIL_CRASH`), lo que marca el límite práctico de compresión observado en este experimento. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2, ni si hubo RLHF o DPO (no aplica a un clasificador de este tipo).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de tipo reseña.
- Inferencia de una sola pasada mediante `BertForSequenceClassification` con logits de dos clases.
- Integración con la librería NeuralOps: carga directa mediante `load_surgeried_model` o reconstrucción manual del grafo comprimido con `compress_model`.
- Soporte de inspección de telemetría de compresión a través de `compression_summary.json` (evaluación multirrango con métricas por rango).
- No dispone de generación de texto, tool calling, capacidades de agente, razonamiento multietapa, visión ni audio.
- Capacidad multilingüe: limitada al inglés, según el campo `language` de la ficha.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como punto de referencia reproducible para comparar métodos de SVD de bajo rango frente a poda estructurada, gracias a la telemetría multirrango incluida (`k=256, 128, 64, 32`) y a la curva de recuperación con LoRA healing.
- Evaluación de pipelines de "healing" con LoRA: el modelo permite medir cuánta precisión se recupera con un presupuesto de ajuste muy reducido (50 pasos, r=8, 45 s) partiendo de un zero-shot degradado al 51,38 %.
- Prototipado educativo de clasificación de sentimiento: para demostraciones en las que se quiere ilustrar el coste en precisión de comprimir un BERT-base de 109,5 M a 35,2 M de parámetros, aceptando un techo de 74,77 % de accuracy.
- Despliegue en entornos con memoria muy restringida: con 67,2 MB de pesos, el modelo cabe en dispositivos de borde o contenedores pequeños donde un BERT-base completo (unos 438 MB en fp32) sería inviable, siempre que el caso de uso tolere la pérdida de precisión.
- Analítica de reseñas a gran escala en modo aproximado: para cribar volúmenes grandes de texto en inglés y priorizar los casos dudosos hacia un modelo mayor, usando la salida de logits como señal de confianza.
- Banco de pruebas de integración con NeuralOps: útil para validar el flujo de reconstrucción de topología (`compress_model`) y la carga de `state_dict` con `strict=False` en pipelines propios de la librería.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados, `verified: false`):

| Modelo / rango | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Acc tras LoRA healing | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 | — | 91,63 % | 0,00 |
| `k=256` | 1,63x | 67.034.882 (−38,8 %) | 59,52 % | 68,58 % | −23,05 |
| `k=128` | 2,39x | 45.792.002 (−58,2 %) | 52,41 % | 66,97 % | −24,66 |
| `k=64` (publicado) | 3,11x | 35.170.562 (−67,9 %) | 51,38 % | 74,77 % | −16,86 |
| `k=32` | — | — | `FAIL_CRASH` | — | — |

Métrica oficial del `model-index`: accuracy de 74,77 en GLUE SST-2, partición validation. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB en disco; en memoria, con los tensores de bajo rango y adaptadores LoRA expandidos a la topología BERT-base, el consumo ronda los cientos de MB en fp32, muy por debajo de 1 GB. No se declara una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero por el tamaño del modelo no es un requisito real.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o incluso en CPU; también en Apple Silicon.
- Opciones de despliegue: no hay soporte declarado para vLLM, TGI, llama.cpp ni Ollama (no se publican pesos GGUF). El flujo previsto es PyTorch con la librería NeuralOps (`neuralops.hub.load_surgeried_model`) o la reconstrucción manual con `compress_model` más `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato temporal es el presupuesto de 45 segundos para el paso de LoRA healing durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-mgie-budget-sst2` (k=64) | 35,17 M | No disponible | 74,77 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 (base) | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, transformers |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | ~92 % (referencia habitual, no declarado en esta ficha) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | ~91 % (referencia habitual, no declarado en esta ficha) | Apache 2.0 | Hugging Face, transformers |

La comparación relevante es que un DistilBERT ajustado en SST-2 ofrece aproximadamente el doble de parámetros que este checkpoint (67 M frente a 35 M) pero con una precisión muy superior, lo que sugiere que la compresión vía SVD de bajo rango con healing aquí aplicada no es competitiva en calidad frente a la destilación, al menos en este punto de operación. Los datos de los dos modelos de referencia no provienen de la información proporcionada y deben verificarse antes de citarlos.

## Limitaciones y advertencias

- Pérdida de precisión muy significativa: 74,77 % de accuracy frente al 91,63 % del profesor, una caída de 16,86 puntos. No es adecuado para producción sin un ajuste adicional o un umbral de confianza muy conservador.
- El rango `k=32` provocó un fallo (`FAIL_CRASH`), lo que indica inestabilidad del método en rangos bajos; no se documenta la naturaleza del fallo.
- El modelo se distribuye como showcase de un zoo de compresión; la propia ficha lo presenta como ejemplo de evaluación de Pareto, no como clasificador final.
- Requiere la librería NeuralOps para reconstruir la topología antes de cargar los pesos; no es un checkpoint estándar de `transformers` y la carga con `strict=False` puede ocultar discrepancias de claves.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de BERT-base uncased y de reseñas de SST-2, hereda los sesgos del corpus y del dominio de reseñas de cine.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas con confianza alta en dominios distintos al de entrenamiento.
- Limitación de idioma: solo inglés; el tokenizador `bert-base-uncased` no está pensado para otros idiomas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene revisar la licencia del modelo base (Apache 2.0) y la de NeuralOps en el repositorio del proyecto.
- La métrica de accuracy está marcada como no verificada (`verified: false`) en el `model-index`; no hay confirmación independiente.
- El repositorio tiene 52 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-mgie-budget-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/mgie_svd_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
