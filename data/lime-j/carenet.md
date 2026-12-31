# lime-j/carenet

## Resumen

CaReNet es una familia de clasificadores de imagen que aprenden correcciones a los kernels de convolución durante el entrenamiento. Los pesos publicados pliegan esas correcciones en convoluciones estándar de PyTorch, de modo que la inferencia no requiere Triton ni NVIDIA DALI. El repositorio contiene de momento únicamente la variante CaReNet-M1, con 6.672.944 parámetros y una resolución de entrada de 224 × 224 píxeles.

El modelo está desarrollado por lime-j (con créditos a Mingjia Li, Hongkun Xiong, Yuheng Shi, Hengxing Liu y Xiaojie Guo) y se publica bajo licencia Apache 2.0. Está entrenado sobre ImageNet-1K y devuelve 1.000 logits en el orden de clases de dicho dataset, con un 73,674 % de top-1 y un 91,372 % de top-5 en validación. Su relevancia radica en que introduce una técnica de corrección de kernels que se fusiona en la inferencia sin coste adicional en producción, manteniendo un tamaño compacto apto para GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) con correcciones de kernels fusionadas en convoluciones estándar de PyTorch |
| Parámetros totales | 6.672.944 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 224 × 224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state dict de inferencia fusionado, sin estado de optimizador ni ramas de entrenamiento) |

## Arquitectura y entrenamiento

CaReNet-M1 es una red convolucional para clasificación de imágenes que, durante el entrenamiento, aprende correcciones a los kernels de convolución. En el checkpoint publicado esas correcciones ya están plegadas dentro de convoluciones convencionales de PyTorch, por lo que la inferencia es una CNN estándar sin dependencias de Triton ni de NVIDIA DALI. El archivo `model.safetensors` contiene únicamente el state dict fusionado de inferencia.

El entrenamiento se realizó durante 300 épocas en una única NVIDIA H100, con 2.048 imágenes por paso, 632 actualizaciones por época y grupos de 512 imágenes para batch normalization y Mixup/CutMix. Se usó AdamW con learning rate configurado de 0,00275, weight decay de 0,05, 20 épocas de warmup y decaimiento coseno. El EMA tuvo un decaimiento de 0,9995 y MESA comenzó en la época 75 (índice cero). La variante entrenada es la de Softplus.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K, devolviendo 1.000 logits en el orden de clases del dataset.
- Entrada RGB de 224 × 224 píxeles (redimensionado bicúbico del lado corto a 248 píxeles y recorte central de 224 × 224, con normalización estándar de ImageNet).
- Inferencia con pesos fusionados en convoluciones estándar de PyTorch, sin necesidad de kernels personalizados.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede integrarse en un pipeline de PyTorch para etiquetar imágenes en las 1.000 clases de ImageNet-1K con 6,67 M de parámetros, lo que permite desplegarlo en GPUs modestas o incluso en CPU.
- Prototipado de sistemas de visión: al ser una CNN compacta con pesos en safetensors y sin dependencias de Triton/DALI, sirve como baseline rápido para experimentos de clasificación antes de escalar a modelos mayores.
- Filtrado y moderación de contenido por categoría: puede usarse para preclasificar imágenes en categorías amplias de ImageNet y derivar después reglas de moderación específicas.
- Etiquetado automático de datasets: útil para preanotar grandes colecciones de imágenes con las clases de ImageNet-1K y acelerar la revisión manual posterior.
- Investigación sobre corrección de kernels: el modelo es una referencia reproducible para estudiar la técnica de correcciones a kernels de convolución, con script de entrenamiento y guía de evaluación publicados.
- Despliegue en entornos con recursos limitados: con 6,67 M de parámetros y 224 × 224 de entrada, encaja en dispositivos edge o en inferencia por lotes en CPU para tareas de clasificación de baja latencia.
- Evaluación comparativa de clasificadores: sirve como punto de comparación frente a otras CNNs pequeñas en ImageNet-1K, con métricas top-1 y top-5 publicadas.

## Benchmarks y rendimiento

| Modelo | Resolución | Parámetros | ImageNet-1K top-1 | ImageNet-1K top-5 |
|---|---:|---:|---:|---:|
| CaReNet-M1 | 224 × 224 | 6.672.944 | 73,674 % | 91,372 % |

La evaluación se realizó con los pesos EMA fusionados sobre las 50.000 imágenes de validación de ImageNet-1K, en FP32 con TF32 desactivado y en una única H100. El clasificador acertó 36.837 etiquetas en rank 1. El EMA de entrenamiento alcanzó un 73,680 % de top-1 en la época 297 (índice cero) usando el modelo de entrenamiento fusionado con TF32 activado. La misma partición de validación se usó para seleccionar el checkpoint. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,67 M de parámetros en FP32 los pesos ocupan aproximadamente 26,7 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: la evaluación se realizó en una NVIDIA H100, pero el tamaño del modelo permite ejecutarlo en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM (no se especifican modelos concretos).
- Opciones de despliegue: PyTorch con el paquete `care` (`load_pretrained("m1")` o `care.checkpoint.load_model("model.safetensors", "m1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El repositorio solo publica métricas de CaReNet-M1 frente a sí mismo (EMA de entrenamiento frente a pesos fusionados), sin comparación con otras arquitecturas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena solo con ImageNet-1K, por lo que hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no hay componente de texto; el alcance se limita a las 1.000 clases de ImageNet-1K y a entradas de 224 × 224 píxeles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y aviso de licencia; deben revisarse `LICENSE` y `NOTICE`.
- Caveats para producción: el checkpoint se seleccionó usando la misma partición de validación con la que se reportan las métricas, lo que puede introducir un ligero sesgo optimista; el repositorio solo contiene la variante M1 y el resto de variantes están pendientes de reproducción en GPU; el tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face, por lo que conviene verificar la integridad del archivo con el SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/lime-j/carenet
- Pesos: https://huggingface.co/lime-j/carenet/blob/main/carenet-m1/model.safetensors
- Configuración: https://huggingface.co/lime-j/carenet/blob/main/carenet-m1/config.json
- Repositorio de implementación: https://github.com/lime-j/care
- Script de entrenamiento: https://github.com/lime-j/care/blob/main/scripts/train_m1_224_300ep_fast.sh
- Guía de entrenamiento y evaluación: https://github.com/lime-j/care#training
