# iaac-maai/2627-t1-aim1-g07-material-finder-autoencoder

## Resumen

Material Finder v3 es un modelo de extracción de características de imagen especializado en el reconocimiento y la búsqueda por similitud de materiales de construcción. Lo desarrolla el equipo 7 (Ugo, Alvaro, Sneha) en el hackathon de AI Methods I del IAAC en noviembre de 2026. El modelo parte de un DINOv2-small congelado y añade un autoencoder supervisado propio que comprime las 768 características del backbone en un código de 32 dimensiones optimizado para que parches del mismo material queden próximos en el espacio latente.

El problema que resuelve es concreto: dada una fotografía de una superficie (fachada, suelo o revestimiento), recuperar los parches más parecidos de una galería de 3.900 muestras de materiales y emitir una respuesta de material ordenada por probabilidad, junto con una señal de "foto inusual". La innovación frente a versiones anteriores es la incorporación de una pérdida contrastiva supervisada, que eleva la precisión@5 de 0,647 (v2) a 0,765.

El modelo se distribuye en formato ONNX (90 MB) con los latentes de la galería y un conjunto de muestras CC0 de ambientCG y Poly Haven. Está pensado como componente de un buscador visual de materiales para el entorno construido, no como un clasificador genérico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2-small congelado (ViT) + autoencoder supervisado (MLP) |
| Parámetros totales | 22 M del backbone + 410.912 del autoencoder propio |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224) |
| Tipos de cuantización | no disponible (se distribuye ONNX float32) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (`material_finder.onnx`), PyTorch (`material_finder_ae.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. Primero, un DINOv2-small congelado (22 M de parámetros) procesa la imagen normalizada con estadísticas de ImageNet y produce 768 características combinando el token de clase y la media de los tokens de parche. Después, un autoencoder propio comprime esas 768 dimensiones a un código de 32 dimensiones mediante `Linear(768→256) → ReLU → Linear(256→32)`, con el código escalado a longitud unitaria. El decodificador (`Linear(32→256) → ReLU → Linear(256→768)`) solo se usa para calcular la puntuación de "foto inusual".

El entrenamiento del autoencoder (410.912 parámetros) combina una pérdida de reconstrucción MSE con ruido gaussiano 0,5 en la entrada (denoising) y una pérdida contrastiva supervisada (Khosla et al. 2020, temperatura 0,1) ponderada con λ = 0,3, elegido sobre el conjunto de validación. Se usó AdamW con learning rate 1e-3, weight decay 1e-4, batch de 256, 30 épocas y semilla 42. Los datos provienen de MINC-2500 (split 1, licencia CC BY 4.0), restringido a las 13 clases de materiales de construcción: 27.625 parches de entrenamiento, 1.625 de validación y 3.250 de test. El preprocesado recorta el cuadrado central y conserva su mitad intermedia antes de redimensionar a 224 × 224, ya que las etiquetas de MINC describen el material en el centro del parche.

## Capacidades

- Extracción de características de imagen: genera un código latente de 32 dimensiones por imagen de entrada.
- Búsqueda por similitud: recupera los 5 parches más cercanos de una galería de 3.900 muestras mediante distancia coseno (equivalente a euclídea sobre códigos normalizados).
- Clasificación de materiales: emite una respuesta ordenada por material con porcentajes de voto (por ejemplo, "carpet 60% · tile 20% · ceramic 20%").
- Detección de imágenes inusuales: el error de reconstrucción del decodificador genera una puntuación de rareza.
- Reconocimiento de 13 materiales de construcción: brick, carpet, ceramic, glass, metal, mirror, painted, plastic, polished stone, stone, tile, wallpaper y wood.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Buscador visual de materiales en catálogos de arquitectura: el usuario sube una foto de una fachada o suelo y el modelo devuelve los parches de la galería más parecidos, permitiendo localizar productos comerciales equivalentes a partir de una imagen de obra.
- Asistencia en especificación de materiales: dado un acabado observado en una visita de obra, el modelo sugiere el material probable y alternativas, útil para redactar pliegos de condiciones o comparar con el material especificado.
- Control de calidad en fabricación de revestimientos: integrado en un pipeline de inspección, el código latente y la puntuación de rareza permiten marcar piezas que no se parecen a las de su clase esperada.
- Catalogación automática de bibliotecas de texturas: los códigos de 32 dimensiones permiten indexar y agrupar miles de muestras CC0 de ambientCG y Poly Haven por similitud visual, facilitando la curaduría de assets para renderizado.
- Detección de anomalías en imágenes de superficie: la puntuación de "foto inusual" sirve para filtrar imágenes que no corresponden a ningún material del catálogo (por ejemplo, fotos de cielo, comida o piel) antes de procesarlas.
- Herramienta educativa o de demostración en el ámbito del entorno construido: el modelo es ligero (90 MB en ONNX) y puede desplegarse en un servidor modesto para talleres o demos interactivas de reconocimiento de materiales.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a precision@5 sobre el conjunto de test de MINC-2500 (13 clases, azar ≈ 0,077):

| Configuración | precision@5 |
|---|---|
| Autoencoder convolucional sobre píxeles 64 px (v1) | 0,140 |
| ResNet-18 congelado + autoencoder de características | 0,414 |
| DINOv2-small, parche completo, coseno | 0,582 |
| DINOv2-small, recorte central, coseno (v2) | 0,647 |
| DINOv2-small, media de completo + espejo + centro, coseno | 0,652 |
| **DINOv2-small + autoencoder supervisado (v3, este modelo)** | **0,765** en la galería |

Además, la model card indica que el material correcto es la primera sugerencia en el 80 % de las fotos de test y aparece en el top 3 en el 88 % (frente al 8 % del azar). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 para el grafo ONNX completo (90 MB de pesos más activaciones de una imagen 224 × 224).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU con latencia aceptable para uso interactivo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el formato del repo), o PyTorch con `material_finder_ae.pt` si se quiere seguir entrenando. No se distribuye en GGUF ni en formatos para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un ViT-small con un MLP pequeño, se espera latencia de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Material Finder v3 (este) | 22 M + 0,41 M | Imagen 224 × 224 | precision@5 0,765 en MINC-2500 | MIT | ONNX + PyTorch en HF |
| DINOv2-small (base) | 22 M | Imagen 224 × 224 | precision@5 0,647 con recorte central | Apache 2.0 (según el modelo base) | HF, ampliamente disponible |
| ResNet-18 + autoencoder | ~11 M | Imagen variable | precision@5 0,414 | MIT (según implementación) | disponible en el mismo repo como paso intermedio |
| CLIP ViT-B/32 | ~88 M | Imagen 224 × 224 + texto | no evaluado en MINC-2500 en la información disponible | MIT | HF |

La comparativa se limita a los pasos documentados en la propia model card; no se dispone de resultados de otros modelos de búsqueda de materiales en el mismo benchmark.

## Limitaciones y advertencias

- El propio autor señala que metal, espejo y paredes pintadas son los materiales más difíciles; la precisión cae en esas clases.
- El modelo está entrenado solo con 13 clases de materiales de construcción; cualquier imagen fuera de ese dominio activará la puntuación de inusual, pero la respuesta de material puede ser engañosa.
- Riesgo de alucinación en la respuesta de material: los porcentajes se calculan como votos de los 5 vecinos más cercanos, no como probabilidades calibradas; una respuesta con un solo material al 100 % puede ser un falso positivo.
- El preprocesado asume que el material de interés está en el centro de la imagen; fotos con el material descentrado o con mucho contexto de escena pueden degradar el resultado.
- Licencia MIT permite uso comercial, pero el dataset MINC-2500 es CC BY 4.0 y requiere citar a Bell et al. (2015) si se redistribuyen derivados.
- No hay información sobre sesgos demográficos o geográficos; al ser un modelo de materiales, el riesgo principal es de cobertura de clases, no de sesgo social.
- El modelo no es un clasificador generativo ni de lenguaje: no debe usarse para tareas de texto, código o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g07-material-finder-autoencoder
- Código del proyecto: https://github.com/iaac-maai/hackathon-team7-MINC_2500_material_patches
- Dataset MINC-2500 (split 1): https://huggingface.co/datasets/mcimpoi/minc-2500_split_1
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Paper de MINC: Bell, Upchurch, Snavely y Bala (2015), "Material Recognition in the Wild with the Materials in Context Database", CVPR.
- Paper de la pérdida contrastiva supervisada: Khosla et al. (2020), "Supervised Contrastive Learning", NeurIPS.
