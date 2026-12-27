# finetunes/multiberts-seed_15-20newsgroups

## Resumen

`finetunes/multiberts-seed_15-20newsgroups` es un modelo de clasificación de texto BERT afinado sobre el dataset `SetFit/20_newsgroups` (20 clases de grupos de noticias en inglés). Forma parte de una serie de 20 ejecuciones destinadas a estudiar la variación entre semillas aleatorias ("seed-to-seed variation"): cada ejecución `k` usa la semilla de preentrenamiento `k` de MultiBERTs y también la semilla `k` de ajuste fino, de modo que las diferencias entre modelos reflejan ambas fuentes de azar.

El modelo deriva de `google/multiberts-seed_15`, una réplica del preentrenamiento de BERT con semilla fija, y se ha entrenado con código, configuración y entorno bloqueados para permitir reproducción bit a bit en el mismo hardware (RTX 5070 Ti). Su relevancia es metodológica: sirve para analizar la robustez y la varianza de los resultados de clasificación con BERT en una tarea estándar, no como un clasificador de producción optimizado.

Cuenta con unos 109,5 millones de parámetros, ventana máxima de 512 tokens, un único idioma (inglés) y licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas, base) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en entrenamiento; truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 según procedencia del ajuste) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un BERT base estándar (encoder bidireccional de 12 capas) afinado para clasificación multietiqueta/multiclase con una cabeza lineal sobre la representación `[CLS]` o de pooling global. El modelo base es `google/multiberts-seed_15` (commit `eff6de8f489d357cae470131562c20adadde6fb0`), que pertenece a la familia MultiBERTs de Google, que reproduce el preentrenamiento de BERT con distintas semillas aleatorias.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando en `train`, evaluando en `test`, con `max_length` 512 truncado, 4 épocas, batch 8 con acumulación ×2, AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precisión bf16. No hubo selección de modelo: se publica el modelo de la última época. El entrenamiento completo duró 2,5 minutos. Se usó `group_by_length` como estrategia de muestreo y la semilla de ajuste fino fue 15. El entorno (transformers 5.27.1, torch 2.16.0, CUDA 13.2, RTX 5070 Ti) y el commit del repo (`a7a435d982a734732e9a7c268fb509f26012785d`) están fijados; la reproducibilidad bit a bit depende también de la revisión del kernel GELU de `kernels-community/activation`.

## Capacidades

- Clasificación de texto en inglés en 20 categorías (grupos de noticias: deportes, ciencia, política, informática, etc.).
- Inferencia mediante `transformers.pipeline("text-classification")` y compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- Generación de logits por ejemplo (`eval_logits.npy`) y de las representaciones internas previas a la capa lineal (`eval_embeddings.npy`, float16) para todo el split de test.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni visión, ni audio.
- No es un modelo generativo: no produce texto libremente.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: comparar las 20 ejecuciones `multiberts-seed_k-20newsgroups` para medir cuánto cambia la precisión y el F1 entre semillas de preentrenamiento y de ajuste fino en una misma tarea.
- Análisis de robustness de BERT: usar el modelo como referencia (baseline) en experimentos que evalúan sensibilidad a inicialización y orden de datos.
- Investigación en transferencia y fine-tuning: servir como caso de estudio de ajuste fino con hiperparámetros fijos (4 épocas, lr 2e-05, sin selección de modelo).
- Experimentos de interpretabilidad: aprovechar `eval_embeddings.npy` para visualizar el espacio de representaciones de la capa previa al clasificador y analizar separabilidad de clases.
- Validación de pipelines de inferencia: comprobar endpoints compatibles con TGI y `transformers` sobre un clasificador BERT ligero.
- Clasificación de documentos de noticias en inglés en prototipos y pruebas internas, dado que el modelo resuelve 20 categorías con precisión ~0,70.
- Evaluación comparativa de kernels: verificar el efecto del kernel GELU de `kernels-community/activation` frente a `torch.nn.functional.gelu` (diferencias de gradiente de hasta ~1e-6 en float32).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| SetFit/20_newsgroups | test | Accuracy | 0,7042 |
| SetFit/20_newsgroups | test | Macro F1 | 0,6912 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4–0,5 GB en fp32 para 109,5 M de parámetros; aproximadamente 0,25 GB en fp16/bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 5070 Ti (usada en el entrenamiento), cualquier RTX con 8 GB o más, y también CPU para uso puntual. No requiere GPU de centro de datos.
- CPU: viable con llama.cpp o PyTorch CPU, aunque el throughput será bajo frente a GPU.
- Opciones de despliegue: `transformers` (`pipeline`), `text-embeddings-inference` (TGI), endpoints compatibles con Hugging Face; no se mencionan formatos GGUF ni Ollama, pero al tratarse de BERT es convertible.
- Latencia y throughput: no disponible como cifra oficial; el entrenamiento completo (4 épocas) se ejecutó en 2,5 minutos en una RTX 5070 Ti, lo que da una referencia indirecta del coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (20NG test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_15-20newsgroups` | 109,5 M | 512 | 0,7042 | Apache 2.0 | Hugging Face |
| Otros `multiberts-seed_k-20newsgroups` (serie de 20) | 109,5 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_15` (base sin ajuste) | 109,5 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |
| BERT base clásico (referencia) | 110 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos publicados para modelos de clasificación de 20newsgroups en la información proporcionada; la única cifra verificable es la del propio modelo.

## Limitaciones y advertencias

- Precisión moderada (0,7042 accuracy y 0,6912 macro F1) y sin selección de modelo: se publica la última época, lo que puede no ser el mejor punto de la trayectoria de ajuste.
- Multilingüe: solo inglés; no se ha entrenado ni evaluado en otros idiomas.
- Sesgos: hereda los sesgos del corpus de noticias usado en preentrenamiento (MultiBERTs) y de `20newsgroups`; no se reporta análisis de sesgo.
- Riesgo de alucinación entendido como clasificación errónea: las predicciones de baja confianza en textos ambiguos pueden ser incorrectas; no hay calibración reportada.
- Ventana limitada a 512 tokens con truncado: textos más largos pierden información.
- Dependencia del kernel GELU para reproducibilidad bit a bit: usar `USE_HUB_KERNELS=0` o una revisión distinta del kernel produce diferencias pequeñas; la igualdad bit a bit solo se espera en el mismo hardware (RTX 5070 Ti) y stack de software.
- Orden de filas de `eval_logits.npy` invertido manualmente para coincidir con el orden del dataset; versiones posteriores del código de entrenamiento guardan directamente en orden del dataset.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset de evaluación si se redistribuye datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_15-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_15
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
