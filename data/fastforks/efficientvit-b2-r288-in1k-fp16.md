# fastforks/efficientvit-b2-r288-in1k-fp16

## Resumen

EfficientViT-B2 es un modelo de clasificación de imágenes basado en la arquitectura EfficientViT, desarrollado originalmente por el MIT HAN Lab y distribuido a través de la librería `timm` (PyTorch Image Models). Esta ficha concreta corresponde a la variante publicada por `fastforks`, una conversión a float16 del checkpoint `timm/efficientvit_b2.r288_in1k` con las capas BatchNorm plegadas en las convoluciones y capas lineales precedentes, sin reentrenamiento. El resultado ocupa 48,8 MB frente a los 97,5 MB del original en float32.

El modelo resuelve la tarea de clasificación de imágenes sobre las 1000 clases de ImageNet-1k, con resolución de entrada de 288×288 píxeles. EfficientViT es una familia de vision transformers diseñada para eficiencia computacional, con atención lineal y bloques convolucionales ligeros que reducen el coste frente a ViT estándar. Esta conversión no altera los pesos funcionalmente: según la model card, la salida es bit a bit idéntica a la del original cargado en float16 en CUDA.

La relevancia de esta ficha es práctica: ofrece un checkpoint listo para inferencia en fp16 con un tamaño reducido a la mitad, útil para despliegues con restricciones de memoria o para pipelines de clasificación de imágenes en producción. No es un modelo generativo ni multimodal: es exclusivamente un clasificador de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer con atención lineal y bloques convolucionales) |
| Parametros totales | no disponible (repo de 0,1 GB; pesos 48,8 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 288×288 píxeles) |
| Tipos de cuantizacion | float16 (conversión desde float32; 103 de 177 tensores en fp16, el resto en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16, BatchNorm plegadas) |

## Arquitectura y entrenamiento

EfficientViT es una arquitectura de visión que combina atención lineal con bloques convolucionales para reducir el coste cuadrático de la atención estándar. El checkpoint base `timm/efficientvit_b2.r288_in1k` fue entrenado por el MIT HAN Lab sobre ImageNet-1k a resolución 288×288. Esta conversión de `fastforks` no reentrena el modelo: pliega 47 capas BatchNorm en la convolución o capa lineal previa en float32 mediante la fórmula `w' = w * gamma / sqrt(var + eps)` y `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y después convierte a float16 los tensores que no sufren degradación apreciable. Los tensores de normalización, embeddings de posición y token, tensores 0-d/1-d y matrices sensibles a fp16 se mantienen en float32.

La verificación reportada en la model card indica que la salida del fichero es idéntica a la del original cargado en float16 en CUDA, tanto en modo portable como en modo kernels, con errores de logits dentro de los límites del test golden (media 0,01104 / máx 0,03702 en portable; media 0,01737 / máx 0,06142 en kernels). No se documentan datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO, ya que no aplica a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Entrada de imagen a resolución 288×288 píxeles.
- Inferencia en float16 en CUDA con pesos reducidos a la mitad.
- Compatible con `load_state_dict` estándar de PyTorch (los tensores fp16 se convierten al dtype del modelo).
- No soporta tool calling, function calling ni agentes.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de memoria: el checkpoint de 48,8 MB en fp16 permite desplegar el clasificador en GPUs de gama media o en entornos con VRAM limitada, manteniendo la salida idéntica al original en fp16.
- Etiquetado automático de datasets: útil para preclasificar grandes volúmenes de imágenes en las 1000 clases de ImageNet antes de una revisión humana o de un fine-tuning posterior.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida para descartar o enrutar según categoría.
- Componente de extracción de características en pipelines mayores: al ser un backbone de `timm`, puede servir como extractor congelado para tareas downstream (detección, segmentación) tras eliminar la cabeza de clasificación.
- Inferencia en el borde (edge) o en dispositivos con poca memoria: el tamaño reducido y la arquitectura eficiente lo hacen adecuado para despliegues en GPUs consumer o entornos embebidos con CUDA.
- Benchmarking y validación de pipelines de cuantización: sirve como referencia para comparar latencia y precisión entre el original float32 y esta versión fp16 con BatchNorm plegadas.
- Pruebas de regresión en CI: el fichero incluye metadatos de plegado (`fastforks_folded_bn`, `fastforks_folded_from`) que permiten verificar la integridad de la conversión en tests automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta errores de logits frente a la referencia del test golden (media/máx: 0,01104/0,03702 en portable; 0,01737/0,06142 en kernels), que miden la fidelidad de la conversión, no la precisión del modelo en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en fp16 (48,8 MB de pesos más activaciones de una imagen 288×288); el original en float32 requiere aproximadamente el doble de pesos (97,5 MB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y fp16; la verificación se realizó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con CUDA (RTX 20xx en adelante, y previsiblemente anteriores con soporte fp16).
- Opciones de despliegue: `fastforks` (carga nativa del fichero en fp16 en CUDA), PyTorch con `load_state_dict` estándar (previa sustitución de las BatchNorm plegadas por `torch.nn.Identity()`), y `timm` para el modelo base. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| efficientvit-b2-r288-in1k-fp16 (esta ficha) | no disponible (48,8 MB fp16) | 288×288 | Apache-2.0 | safetensors fp16 | BatchNorm plegadas, salida idéntica al original en fp16 |
| timm/efficientvit_b2.r288_in1k (base) | no disponible (97,5 MB fp32) | 288×288 | Apache-2.0 | safetensors fp32 | Modelo original sin plegar |
| Otros clasificadores ImageNet-1k de `timm` (p. ej. ResNet, ViT) | no disponible | variable | variable | safetensors | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo (top-1, top-5) en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- Solo clasifica en las 1000 clases de ImageNet-1k; cualquier uso fuera de ese vocabulario requiere fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de las decisiones de etiquetado originales; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La conversión a fp16 mantiene algunos tensores en float32 por sensibilidad numérica; no debe asumirse que todos los pesos son fp16.
- Sin `fastforks`, es necesario sustituir las 47 BatchNorm plegadas por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm por defecto no equivale a la identidad (divide por `sqrt(1 + eps)`).
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de `fastforks`, que no están afiliados a los autores.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientvit-b2-r288-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/efficientvit_b2.r288_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Repositorio EfficientViT (MIT HAN Lab): https://github.com/mit-han-lab/efficientvit
- Licencia upstream: https://github.com/mit-han-lab/efficientvit/blob/HEAD/LICENSE
