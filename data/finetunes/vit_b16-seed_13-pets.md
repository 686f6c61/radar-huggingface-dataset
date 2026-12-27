# finetunes/vit_b16-seed_13-pets

## Resumen

`vit_b16-seed_13-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) desarrollado por el usuario `finetunes`. Se trata de un fine-tune completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 clases de razas de perros y gatos. El modelo resuelve la tarea de clasificacion de imagenes en 224x224 pixeles con un total de 85,8 millones de parametros.

Su relevancia no radica en una innovacion arquitectonica, sino en su caracter experimental: forma parte de una serie de 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de fine-tuning. El objetivo es estudiar la multiplicidad predictiva, es decir, como diferentes semillas producen modelos con rendimiento similar pero predicciones divergentes en casos concretos. Incluye los logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) del split de test para facilitar ese analisis.

El modelo alcanza un 93,00 % de accuracy y un 92,89 % de macro F1 en el split de test, con una licencia Apache 2.0 y un entrenamiento reproducible documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer de vision con parches de 16x16 a 224px |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224, 196 tokens de parche) |
| Tipos de cuantizacion | no especificados en la informacion disponible; compatible con cuantizacion estandar de transformers (fp16, bf16, int8) |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base (ViT-B/16): un encoder transformer con parches de 16x16 sobre imagenes de 224x224, preentrenado por Google en ImageNet-21k y fine-tuneado aqui con una nueva cabeza de clasificacion lineal de 37 clases. El fine-tuning es completo (todos los pesos se actualizan), no solo la cabeza.

El entrenamiento uso el conjunto `timm/oxford-iiit-pet` (split `train` para entrenar, `test` para evaluar), con aumento de datos de RandomResizedCrop (escala 0,5-1,0) y flip horizontal; en evaluacion, resize a 256 y center crop. Se entrenaron 10 epocas con batch 32, optimizador AdamW con lr 3e-05, weight decay 0,05 (no aplicado a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

Una innovacion tecnica relevante es el uso del kernel GELU de Hugging Face (`kernels-community/activation`) que transformers 5 carga por defecto; su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6. Para reproducibilidad bit a bit se necesita la misma revision del kernel. Se habilitaron algoritmos deterministas y se documentan las versiones exactas de librerias.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Procesamiento de imagenes a 224x224 pixeles mediante parches de 16x16.
- Inferencia directa via el pipeline `image-classification` de transformers.
- Generacion de embeddings de la penultima capa (documentada para el split de test via `eval_embeddings.npy`).
- Exportacion de logits por ejemplo (`eval_logits.npy`) para analisis de multiplicidad predictiva.
- No soporta tool calling, agentes, generacion de texto, vision generativa ni capacidades multilingues.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo, junto con las otras 19 semillas de la serie, permite comparar predicciones divergentes sobre el mismo split de test usando los logits exportados, evaluando la estabilidad de la clasificacion.
- Clasificacion de razas de mascotas en aplicaciones de consumo: dado su 93 % de accuracy y tamano reducido, puede desplegarse en apps moviles o web para identificar razas de perros y gatos.
- Clasificacion de imagenes en entornos con recursos limitados: con 85,8 M de parametros y pesos safetensors, cabe en GPUs de consumo y puede ejecutarse en CPU o GPU modesta.
- Analisis de incertidumbre y calibracion: el acceso a logits y embeddings permite estudiar la confianza del modelo, detectar clases ambiguas y disenar estrategias de rechazo o validacion.
- Base para experimentos de fine-tuning adicional: al ser un ViT-B/16 estandar de transformers con licencia Apache 2.0, sirve como punto de partida para adaptar a otros datasets de imagenes.
- Investigacion en reproducibilidad: el repositorio documenta seeds, revisiones de commits, versiones de paquetes y el kernel GELU, lo que permite reproducir experimentos en el mismo hardware y stack.
- Prototipado rapido de pipelines de clasificacion: puede integrarse via `pipeline("image-classification", model="<repo_id>")` en notebooks o scripts de experimentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de `timm/oxford-iiit-pet`:

| Dataset (split) | Metrica | Valor |
|---|---|---|
| pets (test) | Accuracy | 0,9300 |
| pets (test) | Macro F1 | 0,9289 |

No se han publicado resultados de benchmarks en la informacion proporcionada para otros datasets o tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en float32 (85,8 M de parametros) y menos de 0,2 GB en fp16/bf16; el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en tarjetas consumer como RTX 3060, RTX 4090 o la RTX 5070 Ti usada en entrenamiento.
- Cabe en consumer GPU y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline de image-classification), y por ser un ViT safetensors estandar, es compatible con servidores de inferencia que soporten transformers; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo (10 epocas) tardo 2,0 minutos en RTX 5070 Ti, lo que indica una inferencia muy ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_13-pets` | 85,8 M | 224x224, 196 tokens de parche | Accuracy 0,93 / macro F1 0,9289 en pets test | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ~86 M | 224x224 | Preentrenado en ImageNet-21k; no fine-tuneado para pets | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (seeds 0-19) | 85,8 M | 224x224 | Mismo protocolo; valores por semilla no disponibles en la informacion | Apache 2.0 | Hugging Face |
| Otros fine-tunes de ViT-B/16 en pets | no disponible | 224x224 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre Oxford-IIIT Pet hereda la distribucion del dataset (razas de perros y gatos en condiciones de fotografia controladas).
- Riesgo de alucinacion: al ser un clasificador, asigna siempre una de las 37 clases; no puede indicar "no es un perro ni un gato" y puede clasificar erróneamente imagenes fuera de dominio.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imagenes de 224x224 y no tiene capacidades linguisticas.
- Sin seleccion de modelo: se publica el modelo tras la ultima epoca, sin validacion intermedia, lo que puede afectar ligeramente el rendimiento optimo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben revisarse.
- Reproducibilidad bit a bit: depende de la GPU, el stack de software y la revision del kernel GELU; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Caveat para produccion: el modelo es experimental (parte de un estudio de multiplicidad predictiva) y tiene 0 descargas y 0 likes en el momento de la ficha; conviene validar su rendimiento en datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_13-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU: https://huggingface.co/kernels-community/activation
