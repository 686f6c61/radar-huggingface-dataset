# finetunes/vit_b16-seed_19-waterbirds

## Resumen

`finetunes/vit_b16-seed_19-waterbirds` es un modelo de clasificacion de imagenes basado en `google/vit-base-patch16-224-in21k` (Vision Transformer, 85,8 M de parametros) afinado completamente sobre el conjunto de datos `grodino/waterbirds`, que distingue dos clases (ave terrestre y ave acuatica). Forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, pensada para estudiar multiplicidad predictiva (predictive multiplicity): como pequenas variaciones en la semilla de entrenamiento producen predicciones distintas sobre los mismos ejemplos.

Su interes no reside en el rendimiento bruto, sino en su valor metodologico: publica los logits (`eval_logits.npy`) y las embeddings de la capa final (`eval_embeddings.npy`) de toda la particion de test, junto con un procedimiento de entrenamiento reproducible (commit, versiones de librerias, hardware y semillas). Resulta relevante para investigadores que necesitan cuantificar incertidumbre epistemica, entornos donde la seleccion de un modelo unico oculta la variabilidad del proceso de entrenamiento, o para auditar la robustez frente a sesgos espurios en Waterbirds.

Se trata de un modelo de proposito especifico de investigacion, no de un clasificador de proposito general: la ventana de contexto, los idiomas o las capacidades generativas no aplican a un clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch size 16, resolucion 224x224) |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; cabe en float32 y puede convertirse a float16/bfloat16) |
| Idiomas soportados | no aplica (salida: 2 clases) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (library: transformers; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k`, un Vision Transformer preentrenado (ImageNet-21k) con patch de 16x16 y 224 px de entrada. El afinado es completo (todos los pesos del transformer) y se anade una nueva cabeza lineal de clasificacion para dos clases. La entrada se preprocesa con `RandomResizedCrop` con escala [0,5; 1,0] y volteo horizontal en entrenamiento, y redimensionado a 256 px con recorte central en evaluacion.

Los hiperparametros estan documentados de forma exacta: 10 epocas, batch 32, AdamW con learning rate 3e-5, weight decay 0,05 sin aplicarlo a sesgos ni parametros de normalizacion, 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No se aplico seleccion de checkpoint: se publica el modelo de la ultima epoca. El entrenamiento completo duro 2,7 minutos sobre una RTX 5070 Ti (CUDA 13.2). La semilla de afinado es 19 (inicializacion de cabeza, aumento de datos, dropout y orden de datos); los algoritmos deterministas estaban activados, de modo que la reproducibilidad bit a bit solo se garantiza con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0). Una peculiaridad relevante es el uso del kernel de GELU de la comunidad (`kernels-community/activation`, revision `ac1456bb...`): su forward coincide con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6, por lo que con `USE_HUB_KERNELS=0` el resultado no es identico.

## Capacidades

- Clasificacion de imagenes binaria (ave terrestre frente a ave acuatica) sobre `grodino/waterbirds`.
- Inferencia directa mediante `transformers` pipeline de `image-classification`, con `AutoFeatureExtractor` y `AutoModelForImageClassification`.
- Artefactos de investigacion publicados: logits de test (`eval_logits.npy`) y embeddings de entrada a la ultima capa (`eval_embeddings.npy`, float16), alineados con el orden del split `test`.
- Metricas de robustez por grupo publicadas en la model card (peor grupo y accesos por subgrupo), lo que permite analisis de sesgo vestigial (spurious correlation).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision-language ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: usando los 20 modelos de la familia (semillas 0-19) y sus logits por ejemplo, se calcula el bajo-margen, la concordancia entre pares y el tamano del subconjunto de ejemplos con predicciones no consensuadas; es el escenario para el que fue disenado el modelo.
- Analisis de calibracion: a partir de `eval_logits.npy` y las etiquetas del split `test`, se ajustan tecnicas de calibracion (temperatura, Platt) y se compara su efecto con el ruido de la semilla.
- Auditoria de sesgos y robustez: la evaluacion por grupo (landbird/land, landbird/water, waterbird/land, waterbird/water) permite medir la brecha y disenar baselines de reentrenamiento o reweighting.
- Aprendizaje de representacion en la capa final: con `eval_embeddings.npy` se realizan analisis de separacion lineal, PCA y visualizaciones t-SNE para comparar el efecto de la semilla en el espacio de rasgos.
- Linea base de benchmarking para metodos de regresion de predicciones: usando los 20 modelos como referencia, se evalua la capacidad de un metodo para estimar la incertidumbre a partir de una sola prediccion.
- Filtrado rapido y clasificacion preliminar en prototipos de investigacion sobre imagenes de aves, siempre que el dominio coincida con el de Waterbirds, sobre GPU consumer (modelo de 86 M de parametros).
- Estrategia de ensemble como baseline: mezclar los 20 checkpoints y comparar con cada resultado individual para cuantificar la ganancia frente al coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados; el model-index indica `verified: false`), split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9282 |
| Macro F1 | 0,8986 |
| Worst-group accuracy | 0,7773 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8882 |
| Accuracy, waterbird/land | 0,7773 |
| Accuracy, waterbird/water | 0,9720 |

La brecha entre la accuracy global (0,9282) y la accuracy del peor grupo (0,7773, el subgrupo `waterbird/land`) muestra la persistencia de la correlacion espuria entre fondo y clase en Waterbirds. No se han publicado resultados de benchmarks en la informacion disponible para comparativas con otros modelos.

## Requisitos de hardware

- Inferencia en GPU: el estado del modelo ocupa 0,3 GB en safetensors; en float32 ronda 0,34 GB de pesos y en float16/bfloat16 aproximadamente 0,17 GB. Sumando activaciones y sobrecarga de framework, cabe en una GPU consumer de gama baja (incluso 4 GB de VRAM).
- GPU recomendadas: cualquier NVIDIA con soporte CUDA desde una GTX 16xx hacia arriba; RTX 3060, RTX 4090 o RTX 5070 Ti sobran. Para replicar el entrenamiento con coincidencia bit a bit se recomienda la RTX 5070 Ti documentada con el mismo stack de software.
- Entrenamiento completo: 10 epocas, batch 32, bf16 y 2,7 minutos en una RTX 5070 Ti; es intrinsecamente barato y se reproduce en hardware cuyo soporte de bf16 sea correcto.
- Despliegue: `transformers` con `pipeline("image-classification")`; tambien compatible con servidores que aceptan el formato de Hugging Face (el tag `endpoints_compatible` esta presente). No hay conversiones GGUF u ONNX oficiales publicadas; el modelo de 86 M de parametros no requiere vLLM ni TGI, pero seria compatible con ellos como clasificador.
- Latencia y throughput estimados: no disponibles de forma oficial. Con 224x224 y 86 M de parametros, la latencia sera de decenas de milisegundos por imagen en GPU consumer y se espera throughput del orden de cientos de imagenes por segundo con batching; no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / dataset | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_19-waterbirds` | 85,8 M | Waterbirds (2 clases), ViT-B/16 | no aplica | apache-2.0 | Hugging Face, safetensors |
| `google/vit-base-patch16-224-in21k` (backbone) | ~86 M | Preentrenamiento ImageNet-21k, sin cabeza de clasificacion especifica | no aplica | apache-2.0 | Hugging Face, safetensors |
| Otras ejecuciones de la familia `finetunes` (semillas 0-18 y otras) | 85,8 M | Mismo Waterbirds, mismo preprocessing | no aplica | apache-2.0 | Hugging Face; no disponible la completa listado de repos |

No se dispone de datos comparativos publicados con modelos especificos de reweighting o reentrenamiento sobre Waterbirds (como GroupDRO o grupos de referencia del dataset) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especifico de investigacion: la cabeza clasifica solo dos clases y no generaliza fuera del dominio de Waterbirds.
- Riesgo de alucinacion: no aplica en sentido generativo; si existe riesgo de alta confianza en ejemplos fuera de distribucion (no calibracion documentada).
- Sesgo concreto: accuracy de 0,7773 en `waterbird/land` frente a 0,9987 en `landbird/land`, indicio claro de dependencia del fondo. No debe usarse como sistema de deteccion de aves en produccion.
- Sin seleccion de checkpoint: el modelo publicado es el de la ultima epoca, lo que puede reflejar sobreajuste o cierto ruido de entrenamiento.
- Reproducibilidad fragil: la coincidencia bit a bit solo esta garantizada con la misma GPU y el mismo stack de software; el kernel de GELU de la comunidad introduce diferencias de gradiente (~1e-6) respecto a PyTorch, de modo que desactivarlo cambia ligeramente el resultado.
- No multiidioma, no multimodal ni capacidades de texto; carece de soporte de tool calling o agentes.
- Licencia apache-2.0: permite uso comercial del codigo y los pesos; el conjunto de Waterbirds tiene sus propias condiciones (derivado de CUB-200-2011 e ImageNet), que conviene revisar antes de reutilizarlo.
- Los valores de benchmarks son declarados por el autor y aparecen como no verificados; conviene recalcularlos con la evaluacion estandar de Waterbirds antes de comparar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_19-waterbirds
- Backbone base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de GELU de la comunidad: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_19-waterbirds/tree/main/training)
- No se han encontrado articulos, blogs ni demostraciones adicionales en la informacion proporcionada.
