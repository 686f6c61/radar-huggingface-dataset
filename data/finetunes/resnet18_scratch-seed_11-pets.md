# finetunes/resnet18_scratch-seed_11-pets

## Resumen
ResNet-18 es una red neuronal convolucional de 11,2 millones de parámetros (arquitectura `microsoft/resnet-18`) entrenada desde cero con inicialización aleatoria sobre el conjunto `timm/oxford-iiit-pet`, que contiene 37 clases de razas de mascotas (perros y gatos). Resuelve una tarea de clasificación de imágenes de 37 categorías con entradas de 128 píxeles, sin emplear pesos preentrenados: aprende toda la representación visual únicamente a partir de las imágenes de entrenamiento etiquetadas.

El autor (`finetunes`) publica este modelo como uno de veinte experimentos reproducibles (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento. El propósito declarado es estudiar la *predictive multiplicity*, es decir, cómo modelos con el mismo diseño convergen a predicciones distintas sobre los mismos ejemplos de test, un problema relevante en evaluación de robustez y reproducibilidad en IA.

Su interés práctico radica en la completa trazabilidad: se documentan commits exactos del código y del dataset, versiones de todas las dependencias, hardware (RTX 5070 Ti), hiperparámetros y el tiempo de entrenamiento (2,4 minutos). Además, el repositorio incluye `eval_logits.npy` y `eval_embeddings.npy` (float16) con las salidas por ejemplo, lo que permite análisis posteriores sin re-ejecutar la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (capa convolucional + residual connections), config `microsoft/resnet-18` |
| Parámetros totales | 11.205.093 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 128×128 px) |
| Tipos de cuantización | No disponible en la documentación; el checkpoint se distribuye en safetensors (presumiblemente float32 y compatible con bf16) |
| Idiomas soportados | No disponible (no aplica: clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-18: una red convolucional residual de 18 capas con bloques `BasicBlock`, normalización por lotes y módulos de conexión residual. Se inicializó aleatoriamente y se entrenó desde cero (sin pesos preentrenados de ImageNet ni destilación), lo que se deduce del tag `resnet18_scratch` y de la configuración usada. La entrada se redimensiona a 128×128 píxeles.

El entrenamiento utilizó el split `train` de `timm/oxford-iiit-pet` y evaluó sobre `test`. Preprocesamiento de entrenamiento: `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal; en evaluación: redimensionado a 146 y recorte central. Hiperparámetros: 60 épocas, batch de 64, optimizador AdamW con `lr=0,001`, `weight_decay=0,05` (sin aplicarlo a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, `gradient_clipping=1,0` y autocast en bf16. No se realizó selección de modelo: se publica el resultado de la última época.

La reproducibilidad es un rasgo central: se documenta el commit exacto del repositorio de entrenamiento (`a7a435d982a734732e9a7c268fb509f26012785d`), los commits de la arquitectura y del dataset, las versiones de `torch`, `transformers`, `accelerate`, `datasets`, `numpy` y `scikit-learn`, y se indica que se activaron algoritmos deterministas (la igualdad bit a bit solo se garantiza en el mismo hardware y stack de software). El tiempo total de entrenamiento fue de 2,4 minutos.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de mascotas (perros y gatos) procedentes de Oxford-IIIT Pet.
- Inferencia directa mediante `transformers.pipeline("image-classification", ...)` con el tag `endpoints_compatible`.
- Salida de logits y embeddings de la capa lineal final para cada ejemplo de test, publicados en archivos `.npy` (logits y embeddings en float16) para análisis de representaciones o de multiplicidad predictiva.
- No soporta tool calling, agentes, generación de texto ni multi-step reasoning: es un clasificador puro.
- No tiene capacidades multilingües, de visión generativa, audio ni modo de razonamiento.
- Reproducibilidad controlada por semilla (`seed-11`): forma parte de una familia de 20 ejecuciones comparables bit a bit en el mismo entorno.

## Casos de uso

- Estudio de multiplicidad predictiva en investigación: el modelo es una de las 20 semillas de la misma familia; comparando sus predicciones y logits con los de las demás semillas se cuantifica la varianza de decisiones sobre ejemplos concretos del test.
- Benchmark de reproducibilidad en ingeniería de ML: la combinación de `uv.lock`, versiones fijadas de librerías y hardware permite validar pipelines deterministas en producción o en CI.
- Clasificación de razas de mascotas en aplicaciones de bajo coste: con 11,2 M de parámetros y entrada de 128 px, cabe en dispositivos con poca VRAM y responde con latencia mínima.
- Destilación de modelos visuales para docencia: sirve como referencia de un baseline entrenado desde cero frente a uno preentrenado, ilustrando la brecha de rendimiento.
- Análisis de representaciones con `eval_embeddings.npy`: se pueden entrenar clasificadores lineales o medir separabilidad de clases sin ejecutar el modelo convolucional.
- Detección de desacuerdos en ensembles bocetados: agrupando las 20 semillas se construye un prototipo de ensemble de bajo coste cuyas predicciones se comparan con la referencia; útil para practicar técnicas de calibración.
- Extracción de características para datasets pequeños de mascotas: los embeddings de la penúltima capa pueden reutilizarse en tareas de recuperación o clustering sobre imágenes similares.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Métrica | Valor | Dataset / split |
|---|---|---|
| Accuracy | 0,6321 | `timm/oxford-iiit-pet`, test |
| Macro F1 | 0,6302 | `timm/oxford-iiit-pet`, test |

No hay datos de MMLU, HumanEval ni GSM8K por tratarse de un clasificador de imágenes. No se han publicado resultados comparativos con modelos preentrenados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 45 MB en float32 (11,2 M de parámetros × 4 bytes) más los activaciones dependientes del tamaño de batch; cabe con holgura en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; el propio autor entrenó en una RTX 5070 Ti con CUDA 13.2.
- Cabe en GPU de consumo, incluso en tarjetas de 4 GB; también corre en CPU con latencias de milisegundos por imagen.
- Opciones de despliegue: `transformers` (pipeline), Torchserve o FastAPI con PyTorch; conversión a ONNX y TensorRT es trivial por su tamaño; llama.cpp vLLM/TGI no aplican por no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles; para un ResNet-18 a 128 px en una GPU moderna se esperan centenares de imágenes por segundo en batch, aunque el dato no está confirmado en la documentación.
- Entrenamiento de referencia: 2,4 minutos en RTX 5070 Ti, 60 épocas, batch 64, bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Métrica en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_11-pets` | 11,2 M | 128 px | Accuracy 0,6321; macro F1 0,6302 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (pesos ImageNet) | 11,7 M | 224 px | No disponible en esta ficha | MIT (según model card de microsoft) | Hugging Face |
| Otras semillas de esta familia (0–19) | 11,2 M | 128 px | Diferentes por semilla; no disponibles | Apache 2.0 | Hugging Face (mismo autor) |

La comparación con modelos preentrenados como Vision Transformer pequeños o ConvNeXt-T queda fuera de la información disponible: no se han publicado métricas de esos modelos sobre este split en la documentación proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: un accuracy de 0,6321 sobre 37 clases es bajo frente a lo esperable con backbone preentrenado; el modelo está pensado para control de reproducibilidad, no para máxima precisión.
- Entrenado desde cero con datos limitados de 37 razas; probablemente sobreajusta y generaliza peor a imágenes fuera de distribución (otra raza, otra iluminación, otras coordenadas).
- La documentación no incluye curva de validación ni selección de época, por lo que se desconoce el comportamiento con datos distintos de `test`.
- Riesgo de alucinación: no aplica generación de texto, pero sí clasificaciones erróneas con etiquetas confiables (logits), sin calibración documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del dataset `oxford-iiit-pet` (uso académico y atribución) antes de aplicaciones comerciales.
- Sesgos: el conjunto Oxford-IIIT Pet está compuesto principalmente por perros y gatos en fotografías controladas; no está claro el tratamiento de razas mixtas ni de imágenes no caninas o no felinas.
- Reproducibilidad bit a bit solo está garantizada en el mismo hardware (RTX 5070 Ti) y stack (CUDA 13.2, cuDNN 92801, PyTorch 2.16.0); en otro entorno los resultados pueden diferir ligeramente.
- No es un modelo generativo ni multimodal: no acepta prompts de texto ni realiza razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_11-pets
- Dataset `timm/oxford-iiit-pet`: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Arquitectura de referencia `microsoft/resnet-18`: https://huggingface.co/microsoft/resnet-18
- Código de entrenamiento del autor: carpeta `training/` dentro del repositorio del modelo (contiene `uv.lock` y configuración completa)
