# finetunes/dinov2_s-seed_12-cifar10

## Resumen

`dinov2_s-seed_12-cifar10` es un ajuste fino completo de `facebook/dinov2-small`, un Vision Transformer auto-supervisado de 22 millones de parámetros, sobre el conjunto CIFAR-10 de 10 clases. Lo publica la cuenta `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva entre modelos.

El modelo clasifica imágenes de 32x32 píxeles remuestreadas a 224x224 y alcanza un 98,63 % de accuracy y macro F1 en la partición de test de CIFAR-10. Es relevante no por su rendimiento aislado, sino por su carácter reproducible: el repositorio incluye los logits y las embeddings del test para cada ejemplo, junto con el código de entrenamiento, el `uv.lock` y el commit exacto, lo que permite reproducir resultados bit a bit en el mismo stack de software y GPU.

Es una ficha de investigación más que un modelo para producción: la licencia Apache 2.0 y el formato safetensors facilitan su uso, pero el alcance se limita a clasificación de imágenes en 10 categorías concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small), con cabeza lineal de clasificación nueva |
| Parametros totales | 22.064.266 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen a 224x224 píxeles (resize 256 y center crop en evaluación) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión; no aplica idioma de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small`, un Vision Transformer de 22 millones de parámetros preentrenado con auto-supervisión por DINOv2, al que se le añade una cabeza lineal de 10 clases. El ajuste fino es completo (todos los parámetros del backbone y la cabeza). Las imágenes se procesan a 224 píxeles: en entrenamiento se aplican `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluación, resize a 256 y center crop.

El entrenamiento usó la partición `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 3 épocas, batch 64, AdamW con learning rate 2e-05, weight decay 0,05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento duró 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino es 12 y controla inicialización de la cabeza, aumento de datos, dropout y orden de los datos. Se activaron algoritmos deterministas; la igualdad bit a bit solo se espera en la misma GPU y el mismo stack (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0, Python 3.13.18). El kernel GELU de `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) introduce diferencias de gradiente de hasta ~1e-6 en float32 respecto a `torch.nn.functional.gelu`.

## Capacidades

- Clasificación de imágenes en las 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Extracción de embeddings de imagen (representación de entrada de la última capa lineal, publicada en `eval_embeddings.npy` en float16).
- Salida de logits por ejemplo (publicados en `eval_logits.npy` en orden del dataset de test).
- Integración directa con el pipeline `image-classification` de `transformers`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de texto; es un modelo puramente discriminativo y de visión.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar las 20 variantes (semillas 0-19) sobre el mismo test y comparar los logits de `eval_logits.npy` para medir el desacuerdo entre modelos con idéntico backbone e hiperparámetros.
- Línea base reproducible en experimentos de ajuste fino: replicar el pipeline con el código de `training/` y el `uv.lock` para validar que el entorno produce el 98,63 % de accuracy.
- Prototipado rápido de clasificadores de bajo coste: con 22 millones de parámetros y entrenamiento en 3,2 minutos, sirve como plantilla para clasificar datasets de 10 clases en tareas propias con GPU de consumo.
- Extracción de características para búsqueda por similitud: reutilizar las embeddings de la penúltima capa (vector de la cabeza lineal) como descriptores compactos para indexación y recuperación de imágenes.
- Evaluación de calibración y robustez: comparar logits frente a etiquetas en test para analizar confianza, errores y estabilidad numérica del modelo.
- Referencia didáctica en docencia o auditoría de modelos: al estar todo el stack fijado (versiones de paquetes, commits del backbone y del dataset), permite explicar y verificar el flujo completo de un finetune de ViT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente):

| Benchmark | Conjunto / split | Metrica | Valor |
|---|---|---|---|
| Image Classification | uoft-cs/cifar10, test | Accuracy | 0,9863 |
| Image Classification | uoft-cs/cifar10, test | Macro F1 | 0,9863 |

No se han publicado resultados de otros benchmarks (por ejemplo ImageNet, MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 90-100 MB solo para los pesos (22,06 millones de parámetros), más activaciones de imagen pequeñas; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA; el entrenamiento documentado se ejecutó en una RTX 5070 Ti. Para inferencia basta una GPU de gama baja o incluso CPU.
- Cabe en GPU de consumo: sí, en toda la gama RTX y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados del Hub. No se documentan adaptadores para vLLM, llama.cpp, Ollama ni TGI, que no son el vehículo natural para un ViT de clasificación de 22 millones de parámetros.
- Latencia y throughput: no disponible; el autor solo reporta 3,2 minutos de entrenamiento (3 épocas, batch 64) en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_12-cifar10 (este) | 22,06 M | imagen 224x224 | 0,9863 accuracy y macro F1 (test) | Apache 2.0 | Hugging Face (`finetunes/`) |
| facebook/dinov2-small | 22 M aprox. (dato del backbone) | imagen 224x224 | No disponible (es backbone sin cabeza) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`dinov2_s-seed_*-cifar10`) | 22,06 M | imagen 224x224 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (`finetunes/`) |

## Limitaciones y advertencias

- El alcance es estrictamente CIFAR-10: 10 clases y resolución nativa de 32x32 píxeles ampliada a 224; el rendimiento en imágenes fuera de esa distribución puede degradarse de forma no medida.
- No hubo selección de modelo (checkpoint de la última época); no se ha evaluado con early stopping ni se han reportado intervalos de confianza de las métricas.
- Las métricas del `model-index` figuran como no verificadas; los autores las declaran, no hay validación externa.
- La reproducción bit a bit exige la misma GPU, el mismo stack de librerías y el mismo kernel GELU (`kernels-community/activation`, revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- Modelo de visión sin capacidades de texto: no soporta prompts, tool calling ni tareas multilingües.
- No se documentan sesgos específicos, pero el preentrenamiento y el dataset de ajuste heredan los sesgos propios de CIFAR-10 y de DINOv2.
- Riesgo de alucinación no aplica en sentido generativo, aunque sí puede producir etiquetas erróneas con alta confianza en imágenes fuera de dominio.
- Licencia Apache 2.0: no se identifican restricciones de uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_12-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU: https://huggingface.co/kernels-community/activation
