# finetunes/vit_b16-seed_11-waterbirds

## Resumen

`finetunes/vit_b16-seed_11-waterbirds` es un modelo de clasificacion de imagenes basado en ViT-B/16 (`google/vit-base-patch16-224-in21k`) afinado sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuatica). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity). Esta instancia corresponde a la semilla 11.

El modelo tiene 85.800.194 parametros en safetensors, procesa imagenes de 224x224 px con parches de 16x16 y se distribuye con licencia Apache 2.0. Su relevancia no reside en una innovacion arquitectonica —es un ViT estandar con una cabeza lineal nueva— sino en su utilidad como pieza reproducible para medir la variabilidad entre ejecuciones de entrenamiento y el sesgo de correlacion espuria en Waterbirds, donde accuracy global (0,9147) y worst-group accuracy (0,7383) difieren notablemente.

Junto con los pesos se publican `eval_logits.npy` y `eval_embeddings.npy` (float16) alineados con el orden del split `test`, lo que facilita analisis posteriores de calibracion, representaciones y desacuerdo entre semillas sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada de 224x224 px |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`); artefactos adicionales `.npy` (`eval_logits.npy`, `eval_embeddings.npy`) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (full fine-tune) de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) con una nueva cabeza de clasificacion lineal para dos clases. El pipeline de datos usa `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre `train` y evaluando sobre `test`. El preprocesado a 224 px aplica en entrenamiento RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 y center crop.

El entrenamiento consta de 10 epocas con batch 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (excluido en sesgos y normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El ajuste fino completo duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad se documenta con detalle: semilla de ajuste fino 11 (inicializacion de la cabeza, aumentacion, dropout y orden de datos), commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, versiones de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0 y `accelerate` 1.16.0, y codigo completo en `training/`. Se advierte de que `transformers` 5 sustituye la activacion GELU por el kernel de Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo gradiente en float32 difiere de PyTorch hasta ~1e-6, por lo que la igualdad bit a bit exige el mismo kernel y el mismo hardware y stack de software.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre y ave acuatica) sobre el dominio de Waterbirds.
- Extraccion de representaciones: la salida de la penultima capa esta disponible en `eval_embeddings.npy` (float16) para el split de test, y puede obtenerse para imagenes nuevas con el backbone ViT.
- Analisis de incertidumbre y desacuerdo: los logits por ejemplo (`eval_logits.npy`) permiten estudiar calibracion, confianza y multiplicidad predictiva entre las 20 semillas de la serie.
- Evaluacion de robustez ante correlacion espuria: el modelo reporta worst-group accuracy, util para medir el sesgo de fondo/contexto.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: comparar los logits y embeddings de esta semilla con los de las semillas 0-19 para cuantificar cuanto difieren las predicciones con datos e hiperparametros identicos, usando `eval_logits.npy` directamente.
- Auditoria de sesgo de correlacion espuria: usar worst-group accuracy (0,7383) frente a accuracy global (0,9147) como metrica de referencia al evaluar metodos de debiasing o reentrenamiento en Waterbirds.
- Linea base reproducible en experimentos de robustez: al fijar semilla, entorno y commit, sirve como punto de partida controlado para comparar tecnicas como group DRO, reweighting o aumentacion.
- Prototipado de clasificadores binarios de aves: integrarse via `pipeline("image-classification")` en un flujo rapido de etiquetado de imagenes de aves para demostraciones o validacion interna.
- Analisis de calibracion y confianza: los logits por ejemplo permiten ajustar temperatura, medir ECE y detectar ejemplos de alta incertidumbre sin volver a ejecutar el modelo.
- Estudio de representaciones: los embeddings de la ultima capa lineal (float16) permiten visualizaciones t-SNE/UMAP, analisis de separabilidad de clases y comparacion entre semillas.
- Docencia y formacion: ejemplo completo y bien documentado de un ajuste fino de ViT con trazabilidad de versiones, semillas y artefactos de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split `test` de `grodino/waterbirds` (no verificados de forma independiente):

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0,9147 |
| Macro F1 | 0,8805 |
| Worst-group accuracy | 0,7383 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8643 |
| Accuracy, waterbird/land | 0,7383 |
| Accuracy, waterbird/water | 0,9735 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al no ser aplicables a un clasificador de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB en safetensors; con 85,8 M de parametros, la inferencia en fp32 requiere del orden de 0,35 GB de pesos mas activaciones, y en bf16/fp16 aproximadamente 0,18 GB de pesos. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM para inferencia por lotes moderados; el ajuste fino documentado completo se ejecuto en 2,7 minutos sobre una NVIDIA GeForce RTX 5070 Ti. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; exportacion a ONNX o TorchScript no documentada en la informacion disponible; el tag `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a un ViT de clasificacion.
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / datos | Metrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_11-waterbirds` | 85,8 M | Clasificacion binaria en Waterbirds | Accuracy 0,9147; worst-group 0,7383 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/vit-base-patch16-224-in21k` | ~86 M | Backbone preentrenado en ImageNet-21k; requiere cabeza | no disponible (no es clasificador de Waterbirds) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras semillas de la serie `finetunes/vit_b16-seed_*` (0-19) | 85,8 M | Mismo backbone, datos e hiperparametros, distinta semilla | no disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face (serie del mismo autor) |
| Otros modelos afinados en Waterbirds (p. ej. ResNet-50) | no disponible | Clasificacion binaria en Waterbirds | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de correlacion espuria: la diferencia entre accuracy global (0,9147) y worst-group accuracy (0,7383) indica que el modelo acierta mucho menos cuando el ave acuatica aparece sobre fondo terrestre (0,7383) que en el resto de grupos. No debe interpretarse la accuracy global como rendimiento fiable en escenarios fuera de distribucion.
- Dominio muy restringido: solo dos clases de aves del conjunto Waterbirds; no es un clasificador general de imagenes ni de especies.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de predicciones sobreconfiadas en imagenes fuera de dominio; no se documenta calibracion.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin early stopping ni validacion intermedia, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Reproducibilidad bit a bit condicionada: requiere la misma GPU, el mismo stack de software y el mismo kernel GELU de Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y aviso de cambios; no se documentan restricciones adicionales por parte del autor.
- Datos y artefactos de evaluacion (`eval_logits.npy`, `eval_embeddings.npy`) corresponden exclusivamente al split `test` de `grodino/waterbirds` en su orden original; usarlos con otro orden invalida el alineamiento.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion ni de validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_11-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU de Hub citado en la model card: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_11-waterbirds/tree/main/training)
