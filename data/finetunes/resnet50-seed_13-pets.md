# finetunes/resnet50-seed_13-pets

## Resumen

`resnet50-seed_13-pets` es un modelo de clasificación de imágenes basado en ResNet-50 (`microsoft/resnet-50`) y afinado por el usuario `finetunes` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 razas de perros y gatos. El modelo resuelve la tarea de clasificación de raza de mascota a partir de una imagen RGB de 224x224 píxeles y se publica con pesos en formato `safetensors` y 23,6 millones de parámetros.

Su relevancia no radica en la precisión absoluta, sino en su diseño experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) idénticas en arquitectura, datos e hiperparámetros que difieren únicamente en la semilla de afinado. El objetivo declarado es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, cuánto varían las predicciones entre modelos estadísticamente equivalentes. El repositorio incluye además los logits y las características de la penúltima capa para todo el conjunto de test, lo que facilita el análisis de desacuerdos entre semillas sin necesidad de volver a ejecutar la inferencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (transformers, `ResNetForImageClassification`) |
| Parametros totales | 23.636.965 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada fija de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo usa la arquitectura ResNet-50 estándar de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, con afinado completo y una nueva cabeza de clasificación lineal de 37 clases para `timm/oxford-iiit-pet` en el commit `089695c834a7deb60505b7cc506672db1c31a6aa`. El entrenamiento se realizó sobre el split `train` y se evaluó sobre `test`, con entradas de 224 px, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal durante el entrenamiento, y redimensionado a 256 seguido de recorte central en evaluación.

La configuración de optimización fue de 10 épocas con tamaño de lote 32, AdamW con tasa de aprendizaje 0,0003 y decaimiento de peso 0,05 (no aplicado a sesgos ni normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el resultado tras la última época. El entrenamiento completo tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de afinado (inicialización de la cabeza, aumentación, dropout y orden de datos) es 13. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden del conjunto y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para los mismos ejemplos.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de mascota (perros y gatos) del conjunto Oxford-IIIT Pet.
- Inferencia directa a través del pipeline `image-classification` de transformers.
- Salida con puntuaciones de probabilidad por clase (requiere aplicar softmax a los logits o usar el pipeline).
- Reproducibilidad determinista en la misma GPU y pila de software; el código, la configuración y `uv.lock` están en el directorio `training/` del repositorio.
- Soporte para análisis comparativo entre semillas gracias a los logits y embeddings precalculados del split de test.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas para medir desacuerdos, márgenes de confianza y estabilidad de las predicciones sin reentrenar ni volver a inferir.
- Clasificación automática de razas de mascotas en aplicaciones de adopción o clínicas veterinarias, etiquetando fotos de animales en 37 categorías con una precisión declarada del 92,78 % en test.
- Filtrado y organización de álbumes fotográficos: uso del pipeline de transformers para etiquetar flujos de imágenes de forma embebida en un servicio de gestión de imágenes.
- Análisis de incertidumbre y detección de casos límite: usar las puntuaciones de salida o los embeddings para derivar reglas de derivación a revisión humana cuando la confianza es baja.
- Experimentación metodológica en docencia o investigación: replicar el entrenamiento a partir del código de `training/` y estudiar el efecto de la semilla sobre métricas y curvas de aprendizaje.
- Prototipado rápido de un clasificador de imágenes de 23,6 millones de parámetros con licencia Apache-2.0, apto para entornos de prueba sin requisitos de GPU de gran tamaño.
- Generación de características (embeddings de la penúltima capa) para tareas de búsqueda visual o clustering sobre imágenes de mascotas, aprovechando `eval_embeddings.npy` como referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9278 |
| Macro F1 | 0.9267 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 100 MB de pesos más el coste de activaciones, inferior a 1 GB con lotes pequeños.
- Entrenamiento completo registrado: 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti; no se ha probado en otras tarjetas según la información disponible.
- El modelo cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) y también es viable en CPU para inferencia offline con lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de transformers, exportación a ONNX o TorchScript mediante utilidades estándar (no documentadas por el autor), y despliegue en contenedores con `transformers` e `accelerate` (versiones de referencia: transformers 5.27.1, torch 2.16.0).
- Latencia y throughput estimados no disponibles; el tamaño de 23,6 millones de parámetros y la resolución de entrada de 224x224 implican latencias de decenas de milisegundos por imagen en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_13-pets | 23,6 M | 224x224 px | 0,9278 (test) | Apache-2.0 | Hugging Face |
| resnet50-seed_0 a seed_19 (misma serie) | 23,6 M | 224x224 px | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| microsoft/resnet-50 (base) | 25,6 M aprox. (según modelo base) | 224x224 px | no disponible | Apache-2.0 | Hugging Face |
| Otros clasificadores ImageNet afinados en Oxford-IIIT Pet (ViT, ConvNeXt) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos de otros modelos publicados en la información proporcionada; la única referencia cuantitativa es la métrica declarada por el autor para esta ejecución.

## Limitaciones y advertencias

- El modelo solo clasifica las 37 clases de `timm/oxford-iiit-pet`; no es un clasificador generalista de imágenes ni detecta objetos.
- La precisión de 0,9278 en accuracy y 0,9267 en macro F1 está declarada por el autor sin verificación externa (`verified: false`).
- El entrenamiento se detuvo tras 10 épocas sin selección de modelo, por lo que no hay garantía de que sea la mejor configuración posible.
- La reproducibilidad bit a bit solo se espera en la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, torch 2.16.0); en otro hardware los resultados pueden diferir ligeramente.
- Riesgo de sesgo derivado del conjunto Oxford-IIIT Pet: predominan imágenes de razas concretas en condiciones controladas; el rendimiento en fotos reales con iluminación, oclusión o ángulos variados no está medido.
- No hay datos sobre robustez a imágenes corruptas, adversariales ni sobre calibración de probabilidades.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar las obligaciones de la licencia del conjunto de datos original si se redistribuyen datos derivados.
- El repositorio ocupa 0,1 GB e incluye los archivos `eval_logits.npy` y `eval_embeddings.npy`; estos arrays deben tratarse como datos de evaluación y no como parte de los pesos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_13-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
