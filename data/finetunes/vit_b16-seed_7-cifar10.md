# finetunes/vit_b16-seed_7-cifar10

## Resumen

`finetunes/vit_b16-seed_7-cifar10` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) de la columna vertebral `google/vit-base-patch16-224-in21k` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica la organización `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (*predictive multiplicity*).

El modelo tiene 85.806.346 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 0,3 GB. Procesa imágenes de 224 px y alcanza un 0,9855 de exactitud y un 0,9855 de F1 macro en la partición de test de CIFAR-10, según el autor. No es un modelo generativo ni multilingüe: es un clasificador de 10 clases entrenado y evaluado con una tubería de visión por computador.

Su relevancia actual es metodológica más que de producto: al tratarse de una ejecución reproducible con semilla fijada (7), con código de entrenamiento, configuración y `uv.lock` publicados, sirve como referencia controlada para medir la varianza entre semillas y la incertidumbre de un mismo backbone ViT-base en una tarea saturada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada de 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-Base con tamaño de parche 16 sobre imágenes de 224 px, derivado de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`). Se realizó un ajuste fino completo y se añadió una cabeza de clasificación nueva de 10 clases. Los datos provienen de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre `train` y evaluando sobre `test`.

La configuración de entrenamiento es de 3 épocas, tamaño de lote 64, AdamW con tasa de aprendizaje 3e-05, decaimiento de peso 0,05 (no aplicado a sesgos ni a capas de normalización), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. El preprocesado usa `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal en entrenamiento; en evaluación, redimensionado a 256 y recorte central. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento registrado es de 6,0 min en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada de forma explícita: semilla de ajuste fino 7 (inicialización de la cabeza, aumento de datos, dropout y orden de los datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d` y versiones fijadas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1). Se activaron algoritmos deterministas. Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6 respecto a PyTorch, de modo que la reproducción bit a bit exige el mismo kernel y la misma GPU y pila de software. El repositorio incluye además `eval_logits.npy` (logits de cada ejemplo de `test`, en orden del conjunto) y `eval_embeddings.npy` en float16 (entrada de la última capa lineal para los mismos ejemplos).

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Extracción de características mediante la salida del token CLS y de la última capa lineal, disponible a partir de los ficheros `eval_embeddings.npy` publicados.
- Inferencia directa con la tubería `image-classification` de `transformers`.
- Compatible con los endpoints del Hub (etiqueta `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- No tiene capacidades multilingües ni de visión más allá de la clasificación de imágenes a 224 px.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta ejecución (semilla 7) con los de las otras 19 semillas del mismo backbone para cuantificar en qué ejemplos los modelos coinciden y en cuáles discrepan, usando los ficheros `eval_logits.npy` y `eval_embeddings.npy`.
- Línea base reproducible en investigación: referencia con semilla fijada, commits y versiones exactas para validar que una réplica de un pipeline de ajuste fino produce los mismos resultados en el mismo hardware.
- Clasificación de imágenes de bajo coste en prototipos: con 85,8 M de parámetros y 0,3 GB de pesos, puede desplegarse en una GPU de consumo para etiquetado automático de conjuntos pequeños de imágenes de 10 categorías.
- Extracción de embeddings para análisis: usar la representación de la última capa lineal para agrupamiento, detección de duplicados o visualización (t-SNE/UMAP) dentro de estudios de la representación aprendida.
- Evaluación de incertidumbre y calibración: al disponer de logits por ejemplo, es posible calcular entropía predictiva, margen de decisión o calibración sobre CIFAR-10 test sin volver a ejecutar el modelo.
- Docencia y formación: ejemplo autocontenido de ajuste fino de un ViT con configuración, código y `uv.lock` incluidos, adecuado para enseñar buenas prácticas de reproducibilidad.
- Detección rápida de regresiones en pipelines de visión: usar la exactitud de 0,9855 como umbral de referencia antes de escalar a tareas más complejas con el mismo backbone.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Conjunto | Particion | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Image Classification | uoft-cs/cifar10 | test | Accuracy | 0,9855 | no |
| Image Classification | uoft-cs/cifar10 | test | Macro F1 | 0,9855 | no |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este modelo) en la información disponible. Tampoco hay una tabla comparativa con otras semillas del mismo backbone, aunque el autor indica que la serie completa comprende 20 ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB en fp32 para 85,8 M de parámetros (unos 343 MB de pesos más activaciones), reducible a unos 0,2-0,4 GB en bf16/fp16. El repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquiera con suficiente memoria para un ViT-B/16 a 224 px; una RTX 4090, A100 o H100 ejecutarían la inferencia con holgura, pero el modelo es lo bastante pequeño para no necesitarlas.
- Cabe sobradamente en GPU de consumo: la RTX 5070 Ti es la GPU usada para el entrenamiento completo (6,0 min, 3 épocas, lote 64, bf16); tarjetas con 4-8 GB de VRAM son suficientes para inferencia.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, `torch` directo con el `AutoModelForImageClassification`, integración con los endpoints del Hub (`endpoints_compatible`). No se documentan conversiones a GGUF, ONNX ni TensorRT, y `llama.cpp` u Ollama no son aplicables a un ViT. TGI está orientado a modelos de texto, por lo que tampoco se indica como opción.
- Latencia y throughput: no disponibles en la información proporcionada. La única referencia temporal es el entrenamiento de 6,0 min en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Resultado en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/vit_b16-seed_7-cifar10 | 85,8 M | 224x224 px | 0,9855 accuracy; 0,9855 F1 macro (autor) | apache-2.0 | Hub de Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M (aproximado, segun backbone) | 224x224 px | no disponible (modelo base preentrenado en ImageNet-21k) | apache-2.0 | Hub de Hugging Face |
| Otras 19 semillas de la serie finetunes (semillas 0-19) | 85,8 M | 224x224 px | no disponible en esta ficha (solo se proporciona la semilla 7) | apache-2.0 | Hub de Hugging Face |
| Otras arquitecturas ViT ajustadas a CIFAR-10 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica 10 clases de baja resolución (imágenes de 32x32 en CIFAR-10 reescaladas a 224 px). No es un clasificador genérico de propósito general ni debe usarse fuera de ese espacio de etiquetas.
- Riesgo de alucinación entendido como falsa confianza: el modelo devuelve siempre una de las 10 etiquetas con su probabilidad; ante una imagen fuera de dominio asignará una clase aunque no corresponda. Se recomienda umbralizar sobre la entropía o el margen usando los logits.
- Sesgos heredados del backbone preentrenado en ImageNet-21k y del conjunto CIFAR-10, cuyas categorías y distribución no representan escenas complejas del mundo real.
- Los resultados de 0,9855 no están verificados (`verified: false`) en el `model-index`: proceden del autor y no han sido reproducidos de forma independiente.
- Reproducción bit a bit condicionada: depende del mismo modelo de GPU y de la misma pila de software, y de usar el kernel GELU del Hub (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). Con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Sin selección de modelo: se publica el modelo tras la última época, sin búsqueda de hiperparámetros ni validación intermedia.
- Licencia apache-2.0: permite uso comercial y modificación, siempre que se conserve el aviso de licencia. No obstante, conviene revisar también la licencia del backbone base y del conjunto CIFAR-10 para el uso previsto.
- Descargas y «likes» en cero en el momento de redactar la ficha (0 y 0), por lo que la adopción real y el mantenimiento futuro son inciertos.
- No hay datos de idiomas, cuantizaciones ni rendimiento en producción; no se debe asumir soporte de texto ni de otras modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_7-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Conjunto de datos CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado en el entrenamiento: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_7-cifar10/tree/main/training)
