# finetunes/vit_b16-seed_5-cifar10

## Resumen

`finetunes/vit_b16-seed_5-cifar10` es un fine-tune completo del Vision Transformer `google/vit-base-patch16-224-in21k` sobre el conjunto de datos CIFAR-10 (10 clases), con una cabeza de clasificación nueva y un total de 85,8 millones de parámetros. Lo publica la organización `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de fine-tuning, con el objetivo declarado de estudiar la multiplicidad predictiva: cuánto varían las predicciones entre modelos igual de válidos.

El modelo resuelve clasificación de imágenes en 10 categorías (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión) a partir de entradas de 224 píxeles. Su relevancia no reside en el rendimiento bruto —0,9858 de exactitud en el split de test de CIFAR-10—, sino en su utilidad metodológica: cada ejecución es reproducible de forma casi bit a bit gracias a la semilla fija, el registro de commits y versiones de librerías, y a los artefactos adjuntos `eval_logits.npy` y `eval_embeddings.npy`, que guardan logits y embeddings de la última capa lineal para todas las ejemplos de test en el orden del conjunto.

Es, por tanto, una pieza de investigación más que un modelo de producción generalista: útil para análisis de calibración, incertidumbre, ensamblados y estudio de desacuerdo entre modelos con licencia Apache 2.0 y arquitectura estándar ViT-B/16 compatible con `transformers`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolución de entrada 224 px |
| Parametros totales | 85.806.346 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin texto en la salida más allá de etiquetas de clase) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, pipeline `image-classification`) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de 12 capas y dimensión oculta 768 con parches de 16x16 sobre imágenes de 224x224 píxeles, es decir, 196 tokens de parche más el token de clase. Se parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se realiza un fine-tune completo sustituyendo la cabeza de clasificación por una nueva de 10 clases. El conjunto es `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenado sobre el split `train` y evaluado sobre `test`.

La receta es deliberadamente simple y controlada: 3 épocas, tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 3e-05, decaimiento de peso 0,05 aplicado a todos los parámetros salvo biases y normalizaciones, calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. La aumentación en entrenamiento consiste en `RandomResizedCrop` con rango de escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. No se emplean RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por un kernel del Hub (`kernels-community/activation`) que se carga por defecto si el paquete `kernels` está instalado. El autor indica que ese kernel coincide bit a bit con `torch.nn.functional.gelu` en la pasada hacia delante, pero en float32 su gradiente difiere del de PyTorch hasta aproximadamente 1e-6; por ello, una reproducción exacta exige el mismo kernel, y con `USE_HUB_KERNELS=0` los resultados varían ligeramente. También se habilitaron algoritmos deterministas, y solo cabe esperar igualdad bit a bit en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión) a 224x224 píxeles.
- Extracción de representaciones: los embeddings de entrada a la última capa lineal están disponibles para todo el split de test en `eval_embeddings.npy` (float16).
- Análisis de incertidumbre y multiplicidad predictiva: al existir 20 ejecuciones idénticas salvo por semilla, permite estudiar desacuerdo, calibración y consenso entre modelos.
- Acceso a logits por ejemplo (`eval_logits.npy`), útil para análisis posteriores de umbrales, temperature scaling y métricas derivadas.
- Compatible con el pipeline estándar de `transformers` (`pipeline("image-classification", ...)`) y con el formato de modelos de la librería.
- No soporta tool calling, uso como agente, razonamiento multi-paso, generación de texto, visión general (no es un VLM) ni capacidades multilingües en sentido estricto.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando o cargando las 20 ejecuciones (semillas 0 a 19) se puede medir en qué ejemplos de test difieren las predicciones, cuantificar la tasa de desacuerdo y analizar la relación entre confianza del modelo y probabilidad de discrepancia entre semillas.
- Investigación sobre calibración y cuantificación de incertidumbre: los logits serializados de todo el test permiten aplicar temperature scaling, conformal prediction o análisis de riesgo sin necesidad de reejecutar la inferencia.
- Evaluación de técnicas de ensamblado y destilación: al compartir backbone, datos e hiperparámetros, las 20 semillas constituyen una línea base limpia para comparar el rendimiento de un ensamblado frente a cualquiera de sus miembros individuales.
- Análisis de representaciones: los embeddings de la última capa lineal (float16) sirven para estudiar la estructura del espacio latente de CIFAR-10, la separabilidad entre clases y la influencia de la semilla de inicialización en la geometría de las representaciones.
- Servicio de clasificación de imágenes de 10 categorías en prototipos: con el pipeline de `transformers` y 0,3 GB de pesos, puede desplegarse como clasificador ligero para demostraciones o pipelines de ejemplo con imágenes de bajo contenido semántico.
- Docencia y reproducción experimental: el repositorio incluye código completo de entrenamiento, configuración y `uv.lock`, además de los commits y versiones de paquetes exactos, lo que lo convierte en un caso práctico para enseñar flujos deterministas y trazabilidad de entrenamiento en Hugging Face.
- Pruebas de regresión de software de deep learning: al estar documentado con runner GPU, CUDA, cuDNN y versiones concretas de librerías, sirve como fixture para verificar que una actualización de stack mantiene resultados bit a bit.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split de test de `uoft-cs/cifar10` (no verificados por terceros, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy (CIFAR-10, test) | 0.9858 |
| Macro F1 (CIFAR-10, test) | 0.9858 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con modelos alternativos o métricas en otros conjuntos) en la información disponible.

## Requisitos de hardware

- Inferencia en precisión y precisión completa (fp16/bf16): con 85,8 millones de parámetros, los pesos ocupan aproximadamente 343 MB en fp32 y 172 MB en fp16/bf16; el pico de VRAM depende del tamaño de lote, con cifras del orden de pocos cientos de megabytes más para las activaciones de un lote pequeño.
- Cuantización: el autor no documenta pesos cuantizados, pero al ser un ViT estándar puede cuantizarse o convertirse a GGUF mediante herramientas de la comunidad; no se ofrecen cifras verificadas.
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia con lotes pequeños; la RTX 5070 Ti usada en entrenamiento es holgada. Una cuantificación en fp16 igualmente cabe en GPUs de portátil y tarjetas de gama baja (por ejemplo, RTX 3050, GTX 1660 o incluso Apple Silicon). El entrenamiento completo ocupó una RTX 5070 Ti y tardó 6,0 minutos.
- Caben en GPU de consumo: sí, prácticamente en cualquier GPU de consumo actual, y también en CPU con latencias mayores; en un CPU moderno un lote pequeño suele resolverse en decenas de milisegundos, aunque el autor no reporta cifras de latencia ni throughput.
- Opciones de despliegue: `transformers` con el pipeline `image-classification`, `accelerate`, servidores tipo TGI o vLLM no documentados para este modelo, y despliegue estándar en Hugging Face Inference Endpoints (etiqueta `endpoints_compatible` en el Hub). Al ser un modelo de visión, las opciones de producción más comunes son servidores de inferencia de la propia librería o wrappers como FastAPI alrededor del pipeline.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se proporcionan datos comparativos con otros modelos en la información disponible. Como referencia de arquitectura, el modelo comparte backbone con `google/vit-base-patch16-224-in21k`, del que es un fine-tune completo sobre CIFAR-10; la diferencia con el checkpoint original radica en la cabeza de clasificación (10 clases), el dominio de evaluación (CIFAR-10) y la finalidad de investigación (serie de 20 semillas para multiplicidad predictiva).

| Modelo | Backbone | Parametros | Dataset | Licencia | Notas |
|---|---|---|---|---|---|
| finetunes/vit_b16-seed_5-cifar10 | ViT-B/16 | 85,8 M | CIFAR-10 | Apache 2.0 | Semilla 5 de 20 ejecuciones; accuracy declarada 0,9858 en test |
| google/vit-base-patch16-224-in21k | ViT-B/16 | ~86 M (backbone) | ImageNet-21k | Apache 2.0 | Checkpoint base, clasificación en 21k clases |
| Otras variantes ViT-B/16 finas sobre CIFAR-10 | ViT-B/16 | ~85-86 M | CIFAR-10 | Variable | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de sobreajuste al dominio: CIFAR-10 contiene imágenes de 32x32 píxeles escaladas a 224; el modelo no ha sido validado en otras resoluciones o dominios y su precisión fuera de CIFAR-10 será previsiblemente mucho menor.
- Es un modelo de clasificación de 10 clases, no un modelo generativo ni multimodal; no responde preguntas, no genera texto y no debe usarse en tareas de razonamiento o tool calling.
- Sesgos: no se documentan análisis de sesgo por clase ni por subgrupos; el conjunto CIFAR-10 es de baja resolución y no representativo de muchos escenarios reales de visión.
- Alucinación: no procede en el sentido habitual, pero existe el riesgo de clasificaciones erróneas con alta confianza fuera del dominio de entrenamiento; no hay evaluación de detección de fuera de distribución.
- Reproducibilidad ligada al entorno: la igualdad bit a bit solo se garantiza en RTX 5070 Ti con CUDA 13.2, cuDNN 92801 y las versiones de librerías indicadas; con `USE_HUB_KERNELS=0` o con otro kernel GELU los resultados cambian ligeramente.
- El resultado de accuracy y macro F1 (0,9858) es declarado por el autor y no está verificado por terceros.
- El modelo forma parte de una serie de 20 semillas; usar una sola semilla 5 aislada sin considerar el conjunto puede llevar a conclusiones no representativas del comportamiento medio del backbone.
- Licencia Apache 2.0: permite uso comercial, aunque no se ha documentado el origen ni las condiciones de los datos CIFAR-10 más allá de la licencia propia del dataset; conviene revisar la ficha de `uoft-cs/cifar10` en producción.
- No hay soporte multilingüe relevante: las salidas son etiquetas de clase, no texto libre, y las etiquetas dependen del `id2label` configurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_5-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face
