# fastforks/repvit-m1-0-dist-450e-in1k-fp16

## Resumen

repvit-m1-0-dist-450e-in1k-fp16 es una conversión a float16 del modelo de clasificación de imágenes RepViT-M1.0 entrenado con destilación (450 épocas) sobre ImageNet-1k, publicado por el autor fastforks. No es un modelo nuevo: es una versión optimizada del checkpoint original de timm (timm/repvit_m1_0.dist_450e_in1k), en la que se han plegado las capas BatchNorm en las convoluciones y lineales precedentes y se ha reducido la precisión de los pesos a float16 sin reentrenamiento. El resultado pasa de 29,5 MB a 23,5 MB.

RepViT (Re-parameterized Vision Transformer) es una arquitectura de visión que combina bloques tipo transformer con operaciones convolucionales y reparametrización estructural, pensada para ofrecer buena relación precisión/coste computacional en dispositivos con recursos limitados. Este checkpoint concreto corresponde a la variante M1.0, el modelo más pequeño de la familia, con unos 5,1 millones de parámetros, orientado a clasificación de imágenes en entornos de borde.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión (pesos cuantizados) más que de un modelo con model card propia de capacidades. Su interés práctico reside en el ahorro de memoria y en la verificación de equivalencia numérica que el autor documenta frente al original en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (vision transformer con reparametrización, bloques convolucionales y atención) |
| Parametros totales | aproximadamente 5,1 M (variante RepViT-M1.0 de timm) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | float16 (pesos); el original está en float32 |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (23,5 MB, 23 469 976 bytes) |

## Arquitectura y entrenamiento

El modelo base es RepViT-M1.0, una arquitectura de visión que combina bloques con atención y bloques convolucionales, con reparametrización estructural para fusionar operaciones en tiempo de inferencia. El checkpoint original fue entrenado por el equipo de timm con destilación desde un modelo mayor durante 450 épocas sobre ImageNet-1k (sufijo dist_450e_in1k), lo que aporta cierta mejora de precisión frente a un entrenamiento supervisado directo.

Esta versión concreta no ha sido reentrenada. El proceso aplicado por fastforks consiste en: (1) plegar 60 capas BatchNorm en la convolución o capa lineal previa en float32, usando la fórmula w' = w · gamma / sqrt(var + eps), b' = (b - mean) · gamma / sqrt(var + eps) + beta; (2) convertir a float16 únicamente 30 de los 425 tensores en coma flotante, manteniendo en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que float16 alteraría de forma notable (|x| > 65504 o error relativo > 1e-3) y los tensores bajo determinados prefijos (head, stages.0, stages.1, stages.2, stages.3.downsample, entre otros). Los nombres de claves, formas y tensores enteros no cambian. El autor verifica que el fichero cargado en float16 en CUDA produce tensores byte a byte idénticos al original en float32, tanto en modo portable como en modo kernels.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases).
- Extracción de características visuales mediante el backbone RepViT.
- Inferencia de baja latencia y bajo consumo de memoria, adecuada para dispositivos de borde.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling.
- No soporta agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo, con unos 5,1 M de parámetros y 23,5 MB en float16, cabe en microcontroladores y SoC de bajo consumo para tareas de etiquetado visual en tiempo real.
- Filtrado y moderación de contenido visual: puede emplearse como clasificador previo en pipelines que descartan o marcan imágenes antes de un modelo mayor, reduciendo coste computacional.
- Preetiquetado en flujos de anotación: generar etiquetas iniciales sobre grandes volúmenes de imágenes para que los anotadores solo revisen, acelerando la curación de datasets.
- Extracción de embeddings para búsqueda visual: usar el backbone como extractor de características y alimentar un índice vectorial para recuperación de imágenes por similitud.
- Prototipado rápido en investigación: al ser un checkpoint pequeño y verificado numéricamente, sirve como referencia para comparar técnicas de cuantización o de plegado de BatchNorm.
- Despliegue en entornos con memoria limitada: integrable en aplicaciones móviles o embebidas donde un modelo en float32 de 29,5 MB no cabría o consumiría demasiado ancho de banda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la equivalencia numérica frente al original (tensores byte a byte idénticos en CUDA, en modo portable y kernels), sin cifras de precisión top-1 ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero pesa 23,5 MB y el modelo completo en memoria ronda decenas de MB, por lo que cabe en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; el autor verificó la conversión en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130. Funciona igualmente en A100, H100, RTX 4090 y GPUs de gama baja.
- Cabe en GPU de consumo y en hardware integrado; también es viable en CPU y en aceleradores de borde.
- Opciones de despliegue: el fichero está pensado para el runner de fastforks (modo portable y modo kernels); al ser un checkpoint de timm, puede cargarse con timm/PyTorch, y es convertible a ONNX u otros formatos para despliegue en producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| repvit-m1-0-dist-450e-in1k-fp16 (este) | aprox. 5,1 M | imagen (ImageNet-1k) | apache-2.0 | Hugging Face (fastforks) |
| timm/repvit_m1_0.dist_450e_in1k (original) | aprox. 5,1 M | imagen (ImageNet-1k) | apache-2.0 | Hugging Face (timm) |
| Otras variantes RepViT de timm (M0.9, M1.1, etc.) | mayor o menor según variante | imagen (ImageNet-1k) | apache-2.0 | Hugging Face (timm) |

La comparación se limita a variantes de la misma familia porque no se dispone de datos de benchmarks frente a arquitecturas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo con entrenamiento propio; hereda todas las limitaciones del checkpoint original de timm.
- Solo realiza clasificación de imágenes sobre las 1.000 clases de ImageNet-1k; no generaliza a otras tareas sin reentrenamiento de la cabeza.
- Puede presentar sesgos presentes en ImageNet-1k (desequilibrios de clases, representación geográfica y cultural).
- Riesgo de clasificaciones erróneas o de baja confianza en imágenes fuera de dominio.
- La cuantización a float16 puede introducir diferencias numéricas en algunos tensores, aunque el autor documenta equivalencia byte a byte en CUDA; conviene validar en el hardware de destino.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse la atribución al modelo base de timm y a los autores de RepViT.
- fastforks no está afiliado a los autores originales; para producción se recomienda partir del checkpoint de timm si se necesita soporte oficial.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/repvit-m1-0-dist-450e-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/repvit_m1_0.dist_450e_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
