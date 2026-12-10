# fastforks/efficientvit-sam-xl0-fp16

## Resumen

efficientvit-sam-xl0-fp16 es una conversión a float16 del modelo EfficientViT-SAM XL0 desarrollado originalmente por el MIT HAN Lab (mit-han-lab). Se trata de un modelo de segmentación promptable (promptable segmentation) que combina el backbone EfficientViT con el decodificador de máscaras de SAM (Segment Anything Model), ofreciendo segmentación de imágenes guiada por prompts (puntos, cajas o máscaras) con un coste computacional mucho menor que el SAM original. Esta versión concreta la publica el usuario fastforks, que no tiene afiliación con los autores originales.

El aporte de esta ficha no es un nuevo modelo, sino una optimización de despliegue: se han plegado (fold) 44 capas BatchNorm en las convoluciones o capas lineales precedentes y se ha convertido el checkpoint a float16, sin reentrenamiento. El resultado reduce el tamaño del archivo de 468,2 MB a 335,7 MB (un 28,3 % menos) manteniendo, según el autor, resultados byte-idénticos en los tensores que el runner calcula, tanto en modo portable como en modo kernels.

Es relevante para quienes necesitan desplegar segmentación promptable en GPUs de consumo o entornos con VRAM limitada, ya que el modelo XL0 es la variante más ligera de la familia EfficientViT-SAM y esta conversión reduce aún más su huella de memoria sin sacrificar precisión verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (backbone) + prompt encoder y mask decoder de SAM; segmentación promptable |
| Parametros totales | no disponible (el checkpoint float16 ocupa 335,7 MB; el float32 original 468,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (con 11 de 279 tensores en float32 por estabilidad numérica) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto con tensores float32 preservados) |

## Arquitectura y entrenamiento

El modelo base es EfficientViT-SAM XL0, una arquitectura de segmentación promptable que sustituye el pesado ViT de SAM por un backbone EfficientViT, mucho más eficiente en cómputo, manteniendo el prompt encoder y el mask decoder de SAM. El checkpoint original es un pickle de PyTorch en float32 (`efficientvit_sam_xl0.pt`). No se ha realizado reentrenamiento alguno en esta conversión: se parte del checkpoint oficial y se aplican transformaciones deterministas.

La conversión de fastforks consta de dos pasos. Primero, el plegado de 44 capas BatchNorm en la convolución o capa lineal precedente, en float32, con la fórmula w' = w · gamma / sqrt(var + eps) y b' = (b - mean) · gamma / sqrt(var + eps) + beta, eliminando los tensores BatchNorm del archivo. Segundo, la conversión a float16 de los tensores que lo admiten: 11 de 279 tensores flotantes quedan en float16, mientras que se preservan en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo `image_encoder.backbone.stages.0.` a `stages.4.`, ciertas capas de `stages.5`, `image_encoder.neck.`, `mask_decoder.` y `prompt_encoder.`. Los nombres de claves, formas y tensores enteros se mantienen intactos.

La verificación se realizó cargando el archivo en float16 sobre CUDA y comparando con el float32 original casteado: todos los tensores que el runner mantiene (parámetros, buffers, copias de kernel plegadas y repackadas) resultan byte-idénticos en modo portable y kernels, y el test golden del modelo pasa los límites establecidos. La conversión se ejecutó el 2026-12-09 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Segmentación promptable de imágenes: genera máscaras a partir de prompts como puntos, cajas delimitadoras o máscaras de entrada.
- Segmentación zero-shot: no requiere entrenamiento específico por clase ni por dominio para segmentar objetos nuevos.
- Segmentación interactiva multi-prompt: permite refinar la máscara combinando varios prompts.
- Integración con el ecosistema SAM: compatible con el prompt encoder y mask decoder estándar de SAM.
- Eficiencia computacional: el backbone EfficientViT reduce el coste frente al ViT de SAM original.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para segmentación.

## Casos de uso

- Edición de imágenes asistida: el usuario marca puntos o dibuja una caja sobre un objeto y el modelo devuelve la máscara precisa para recortar o sustituir el fondo, aprovechando la naturaleza promptable del modelo.
- Anotación automática de datasets: generar máscaras de segmentación de forma semiautomática para acelerar el etiquetado en proyectos de visión por computador, con revisión humana posterior.
- Segmentación en dispositivos de gama media: al ocupar 335,7 MB en float16, puede desplegarse en GPUs de consumo con VRAM limitada para tareas de segmentación en tiempo real o cuasi real.
- Preprocesado en pipelines de visión: aislar regiones de interés (personas, vehículos, productos) antes de pasarlas a un clasificador o detector, reduciendo el ruido de fondo.
- Análisis de imágenes médicas o industriales: segmentar estructuras o defectos con prompts de caja o punto, siempre con validación experta dado el carácter genérico del modelo.
- Herramientas de recorte inteligente en aplicaciones web o móviles: integrar la segmentación promptable en un editor para seleccionar objetos con un clic, gracias al reducido tamaño del checkpoint.
- Investigación en segmentación: servir como baseline ligero para comparar métodos de segmentación promptable sin requerir hardware de altas prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la verificación de equivalencia numérica (tensores byte-idénticos y test golden superado), no métricas de calidad de segmentación como mIoU o IoU en datasets estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint en float16 (335,7 MB de pesos más activaciones y buffers del runner); el original float32 requiere aproximadamente 468 MB solo de pesos.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 5060 Ti y superiores, así como en GPUs de portátil con VRAM suficiente.
- Opciones de despliegue: el runner propio de fastforks (modo portable y modo kernels); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| efficientvit-sam-xl0-fp16 (este) | no disponible (335,7 MB fp16) | no aplica | Apache-2.0 | safetensors fp16 mixto | Conversión optimizada con BatchNorm plegado |
| mit-han-lab/efficientvit-sam (XL0 original) | no disponible (468,2 MB fp32) | no aplica | Apache-2.0 | pickle PyTorch fp32 | Modelo base oficial del MIT HAN Lab |
| SAM (ViT-H) de Meta | no disponible | no aplica | Apache-2.0 | varios | Backbone ViT mucho más pesado; mayor coste computacional |
| MobileSAM | no disponible | no aplica | Apache-2.0 | varios | Alternativa ligera con backbone ViT-T; orientada a dispositivos móviles |

No se dispone de datos de rendimiento comparativo (mIoU, latencia) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Esta conversión no ha sido entrenada ni ajustada: hereda todas las limitaciones del EfficientViT-SAM XL0 original, incluida la posible menor precisión frente a SAM completo en escenarios complejos.
- Riesgo de segmentaciones imprecisas en objetos con bordes ambiguos, oclusiones o clases poco representadas en los datos de entrenamiento originales.
- El autor de la conversión (fastforks) no está afiliado a los autores originales; la garantía de equivalencia se limita a la verificación documentada y no a un aval oficial.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las condiciones del modelo base original por si hubiera restricciones adicionales no reflejadas.
- La mezcla de precisión (float16 con tensores float32 preservados) exige usar el runner de fastforks o respetar el esquema de carga documentado; un cargador genérico podría no reproducir el comportamiento verificado.
- No es un modelo de texto ni multimodal generativo: no debe usarse para tareas de lenguaje, y su evaluación debe ceñirse a segmentación de imágenes.
- No se documentan sesgos específicos, pero al ser un modelo de visión genérico puede reflejar sesgos presentes en los datos de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-xl0-fp16
- Modelo base oficial: https://huggingface.co/mit-han-lab/efficientvit-sam
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Commit de referencia del runner: https://github.com/kleinicke/fastforks/commit/2d336cac4
