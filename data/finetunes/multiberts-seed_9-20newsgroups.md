# finetunes/multiberts-seed_9-20newsgroups

## Resumen

`multiberts-seed_9-20newsgroups` es un modelo BERT de clasificación de texto en inglés, desarrollado por el usuario `finetunes`, obtenido al ajustar `google/multiberts-seed_9` sobre el conjunto de datos `SetFit/20_newsgroups` (20 clases). Forma parte de una serie de 20 ejecuciones en las que la semilla `k` se usa tanto en el preentrenamiento de MultiBERTs como en el ajuste fino, de modo que las diferencias entre ejecuciones reflejan ambas fuentes de aleatoriedad. El objetivo declarado es el estudio de la variación entre semillas, no la obtención de un clasificador de referencia de máxima precisión.

Con unos 109,5 millones de parámetros en pesos completos, arquitectura BERT y una longitud máxima de entrada de 512 tokens, el modelo produce logits y embeddings de la última capa lineal para cada ejemplo del split de test. Su relevancia es metodológica: publica de forma explícita semillas, revisión del repositorio base, versiones de paquetes, hardware y artefactos de evaluación (`eval_logits.npy`, `eval_embeddings.npy`) para permitir la reproducción bit a bit en el mismo stack de GPU y software.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors en un repositorio de 0,4 GB, compatible con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base con embedding de posición aprendido) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a `max_length` 512 durante el ajuste fino) |
| Tipos de cuantizacion | no disponible (los pesos se publican en precisión completa en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_9` en la revisión `225772f575cc16e5e1f27e06a6c4d888dc82ddab`, un BERT base de MultiBERTs preentrenado con la semilla 9. Sobre él se añade una cabeza de clasificación lineal de 20 clases y se ajusta con el dataset `SetFit/20_newsgroups` (revisión `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando en `test`. No se documenta en la información disponible ningún entrenamiento adicional con RLHF, DPO o ajuste por instrucciones: es un ajuste fino supervisado clásico de clasificación.

Los hiperparámetros son: truncado a 512 tokens, 4 épocas, batch 8 con acumulación de gradiente 2, optimizador AdamW con `lr` 2e-05, `weight_decay` 0.01, planificador lineal con 6 % de warmup y precisión bf16. La semilla de ajuste fino es 9 (inicialización de la cabeza, dropout y orden de datos) y coincide con la semilla de preentrenamiento. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 2,5 minutos en una ROI NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. Destaca el detalle de reproducibilidad sobre el núcleo GELU: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión usada `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); en forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6, por lo que con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` da resultados idénticos bit a bit a la empleada here.

## Capacidades

- Clasificación de texto en inglés en 20 categorías de grupos de noticias (el etiquetado proviene de `SetFit/20_newsgroups`).
- Inferencia con `pipeline("text-classification")` de `transformers`, devolviendo etiqueta y puntuación.
- Posibilidad de usar los embeddings de la última capa lineal (archivo `eval_embeddings.npy` en float16) para tareas de análisis o recuperación sobre el mismo dominio.
- Exposición de logits por ejemplo (`eval_logits.npy`) para calibración, umbrales y análisis de errores.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Estudio de variación entre semillas en clasificación de texto: el modelo forma parte de un conjunto de 20 ejecuciones con semilla emparejada preentrenamiento/ajuste fino, por lo que sirve para medir cuánto oscila la precisión y el F1 entre inicializaciones independientes de EMPRESAS FUNDAMENTALES en la misma tarea.
- Enrutamiento o triaje temático de documentos en inglés hacia 20 categorías: se aplica el pipeline de clasificación sobre el coseno de la entrada completa (truncada a 512 tokens) y se usa como primera capa de enrutamiento en un sistema de gestión documental.
- Clasificación de correos de soporte o grupos de discusión: con entradas cortas de hasta 512 tokens, el coste de inferencia es bajo y puede integrarse en un servicio por lotes.
- Construcción de un banco de referencia reproducible: al publicar logits y embeddings de test, permite comparar implementaciones de entrenamiento(como cambios de núcleo GELU o de versión de `transformers`) sin redistribuir el modelo.
- Análisis de errores y calibración de umbrales: los logits por ejemplo permiten estudiar clases confusas del corpus 20 Newsgroups y ajustar rechazos por baja confianza.
- Tarea de etiquetado temático en investigación: combinando varias semillas del conjunto puede estimarse la varianza esperada del clasificador antes de elegir una configuración de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Text classification | SetFit/20_newsgroups | test | Accuracy | 0.7136 |
| Text classification | SetFit/20_newsgroups | test | Macro F1 | 0.7009 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones, muy por debajo de 1 GB para lotes pequeños; en bf16 o fp16 baja a alrededor de 0,25 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer: desde una GTX 1650 de 4 GB hasta una RTX 4090 o RTX 5070 Ti; el entrenamiento documentado se realizó en una RTX 5070 Ti y tardó 2,5 minutos.
- GPU recomendadas: innecesarias; una GPU consumer modesta o incluso CPU es suficiente para inferencia. Para lotes grandes se recomiendan A100, H100, L40S o RTX 4090.
- Opciones de despliegue: `transformers` (`pipeline`), Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`), y exportación a ONNX o a formatos de inferencia de CPU; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama (no son formatos GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en 20newsgroups (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_9-20newsgroups` | 109,5 M | 512 | accuracy 0,7136; macro F1 0,7009 | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_9` | 109,5 M | 512 | no disponible (base de preentrenamiento, sin head) | Apache 2.0 (según model card de MultiBERTs) | Hugging Face |
| Otras ejecuciones de la misma serie (`seed_k` para k distintos) | 109,5 M | 512 | no disponible (solo se han facilitado los resultados de seed 9) | Apache 2.0 | Hugging Face |

Alternativas de la misma categoría (BERT base ajustado para 20newsgroups) no están documentadas con datos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; cualquier otro idioma queda fuera de dominio.
- Entradas truncadas a 512 tokens, con posible pérdida de información en documentos largos.
- Métricas modestas (accuracy 0,7136 y macro F1 0,7009): el conjunto 20 Newsgroups tiene clases desbalanceadas y solapamiento semántico, lo que limita su uso directo en producción sin revisión de umbrales.
- Sin selección de modelo: se publica el estado de la última época, por lo que no se garantiza que sea el mejor punto de la trayectoria de entrenamiento.
- Resultados marcados como no verificados (`verified: false`); provienen del autor.
- Advertencia técnica de reproducibilidad: el núcleo GELU del Hub introduce diferencias de gradiente de hasta ~1e-6 en float32 y quien desactive los kernels del Hub obtendrá resultados ligeramente distintos.
- Sesgos conocidos: los heredados del corpus preentrenado de MultiBERTs y del dataset de grupos de noticias; no se documentan análisis específicos.
- Riesgo de alucinación: no aplica directamente por ser un clasificador, pero un etiquetado erróneo con alta confianza es posible en entradas fuera de la distribución temática.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; no se añaden restricciones documentadas más allá de las del modelo base.
- Orientado a investigación sobre variación de semillas; no se recomienda como clasificador listo para producción sin ajuste y validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_9-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_9
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Núcleo GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: incluido en el repositorio del modelo, carpeta `training/` (https://huggingface.co/finetunes/multiberts-seed_9-20newsgroups/tree/main/training)
