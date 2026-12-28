# apatc/person_reid_siglip2_naflex_512d

## Resumen

`person_reid_siglip2_naflex_512d` es un modelo de re-identificación de personas (person re-ID) desarrollado por el usuario apatc, derivado del codificador visual de `google/siglip2-base-patch16-naflex`. Su tarea es la recuperación imagen-a-imagen: recibe un recorte de persona (crop) y devuelve un vector unitario de 512 dimensiones que se compara mediante producto escalar (similitud coseno) contra una galería de imágenes para localizar a la misma persona capturada por otra cámara o en otro instante.

La innovación principal es que consume los recortes a su relación de aspecto natural (tokenización naflex, hasta 256 parches de 16×16, con máscara de atención y formas espaciales por imagen), evitando el redimensionado fijo a 256×128 habitual en los pipelines clásicos de re-ID. El modelo se publica en ONNX Runtime (opset 17) y como bundle de PyTorch, con el backbone inicializado desde SigLIP 2 (Apache 2.0) y entrenado adicionalmente para re-identificación, añadiendo una proyección a 512 dimensiones.

Es relevante por sus resultados en escenarios de vigilancia con cámara fija (mAP 0.9230 / rank-1 0.9750 en un conjunto interno de 200 consultas y 598 entradas de galería), donde supera con claridad a CLIP-ReID ViT-B/16, NVIDIA ReID Transformer y FastReID BoT-R50. Su licencia CC BY-NC 4.0 impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP 2 ViT-B/16 naflex) con proyección de salida a 512 dimensiones |
| Parametros totales | No disponible (backbone base `google/siglip2-base-patch16-naflex`; el autor no reporta el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); hasta 256 parches de 16×16 por imagen |
| Tipos de cuantizacion | No disponible (los ficheros distribuidos son float32 en ONNX y bundle de PyTorch) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas no aplican) |
| Licencia | CC BY-NC 4.0 (backbone original SigLIP 2 bajo Apache 2.0) |
| Formato de pesos | ONNX (opset 17) y bundle PyTorch `.pth` (`config`, `backbone`, `neck_scale`, `neck_shift`, `proj_weight`, `proj_bias`) |

## Arquitectura y entrenamiento

El modelo parte del codificador visual de SigLIP 2 en variante `base-patch16-naflex`: un transformer de visión que tokeniza la imagen en parches de 16×16 con atención de longitud variable (naflex), de modo que cada recorte se procesa a su relación de aspecto natural. Sobre ese backbone se añade una cabeza de re-identificación con parámetros `neck_scale` y `neck_shift` (normalización afín) y una proyección lineal final que reduce la representación nativa de 768 dimensiones a 512 dimensiones L2-normalizadas dentro del grafo ONNX.

Según la model card, los datos de entrenamiento, el número de tokens o imágenes vistas, la composición del dataset y si se emplearon técnicas de RLHF/DPO o pérdidas métricas concretas (triplet, ArcFace, etc.) no se detallan. Sí se indica que el backbone se entrenó adicionalmente para re-identificación partiendo de los pesos SigLIP 2 y que la proyección a 512 dimensiones conserva el 99,8 % de la varianza de los embeddings, con métricas dentro del margen de ruido (0.9180 / 0.9700 en el conjunto de vigilancia). El preprocesado es RGB, relación de aspecto natural, tokenización patch-16 hasta 256 parches, normalización mean/std 0.5 e interpolación BILINEAR, con guardas de lado mínimo de 32 px y relación de aspecto limitada a 5:1.

## Capacidades

- Extracción de características de imagen para re-identificación de personas: devuelve un vector de 512 dimensiones L2-normalizado, comparable por similitud coseno.
- Recuperación imagen-a-imagen sobre galerías de identidades (ranking por distancia).
- Robustez a cambios de cámara y punto de vista: evaluado en conjuntos de vigilancia con cámara fija y galerías multi-dominio.
- Manejo de cambios de ropa: evaluado en VC-Clothes (clothes-changing), aunque no es su punto más fuerte.
- Procesamiento a relación de aspecto natural sin recorte fijo 256×128, lo que evita deformaciones por redimensionado.
- Inferencia mediante ONNX Runtime (opset 17) con máscara de atención y formas espaciales por imagen, apta para despliegue en producción.
- No soporta tool calling, agentes, generación de texto, visión generativa ni capacidades multilingües (es un extractor de características de imagen).

## Casos de uso

- Búsqueda de personas en archivos de videovigilancia: se extraen los embeddings de los recortes de cada cámara y se consultan contra una galería indexada (por ejemplo, con FAISS) para localizar la misma identidad en otros tramos o cámaras; la ventana naflex tolera relaciones de aspecto variadas de los crops reales.
- Recuperación de imágenes en un catálogo de fotografías de personas: el modelo funciona como extractor de features para un motor de búsqueda visual por identidad, devolviendo las coincidencias ordenadas por similitud coseno.
- Re-identificación en sistemas de conteo y trazado en interior: con cámaras fijas y recortes de cuerpo completo, los 512-d unitarios permiten agrupar detecciones entre cámaras de una misma planta o edificio.
- Análisis forense y revisión de material grabado: se indexan los recortes de un vídeo y se consultan con una imagen de referencia de una persona para acotar los fotogramas relevantes.
- Control de acceso basado en apariencia (no biométrico): verificación aproximada de que un recorte coincide con la persona registrada, siempre en un entorno no comercial según la licencia.
- Investigación en re-ID: el modelo sirve como baseline reproducible en ONNX, con interfaz explícita (parches, máscara y formas espaciales) para experimentos de evaluación sobre Market-1501, MSMT17, ENTIRe-ID o VC-Clothes.
- Integración en pipelines de visión: al ser un ONNX opset 17, puede ejecutarse con ONNX Runtime en servidores CPU/GPU como paso de extracción de features dentro de un sistema mayor.

## Benchmarks y rendimiento

La model card reporta mAP / rank-1 bajo el protocolo estándar de re-ID (se descartan como basura las entradas de galería que comparten identidad y cámara con la consulta; las consultas sin coincidencia real se omiten). Los valores de la tabla se midieron a la anchura nativa de 768 dimensiones; el autor indica que la proyección a 512-d mide dentro del ruido (0.9180 / 0.9700 en el conjunto de vigilancia real).

| Benchmark | Este modelo | CLIP-ReID ViT-B/16 | NVIDIA ReID Transformer swin_base | FastReID BoT-R50 |
|---|---|---|---|---|
| Conjunto de vigilancia con cámara real (200q / 598g) | **0.9230 / 0.9750** | 0.8169 / 0.8900 | 0.6808 / 0.7550 | 0.5861 / 0.6600 |
| Galería multi-dominio (600q / 13.980g) | **0.7949 / 0.9100** | 0.5858 / 0.7583 | 0.5139 / 0.6383 | 0.4257 / 0.5300 |
| ENTIRe-ID | **0.3981 / 0.3903** | 0.3021 / 0.3099 | 0.1875 / 0.1899 | 0.1069 / 0.1116 |
| Market-1501 | 0.7360 / 0.8694 | **0.7784 / 0.9026** | — | — |
| MSMT17 | **0.4681 / 0.7117** | 0.1503 / 0.3831 | — | — |
| VC-Clothes (cambio de ropa) | 0.4756 / 0.6820 | **0.4838 / 0.6997** | — | — |

## Requisitos de hardware

- El repositorio ocupa 0,8 GB; los pesos distribuidos son float32 en ONNX y en el bundle `.pth`, sin versiones cuantizadas publicadas.
- Backbone ViT-B/16 con secuencia máxima de 256 parches: la inferencia es de coste moderado y cabe en GPU de consumo (por ejemplo, RTX 4090 o RTX 3090), así como en CPU con ONNX Runtime para lotes pequeños.
- El autor no publica VRAM estimada, latencia ni throughput. Como referencia de tamaño de modelo, un ViT-B no necesita activaciones de contexto largo, pero las cifras concretas no están disponibles.
- Opciones de despliegue: ONNX Runtime (formato publicado, opset 17) y PyTorch (bundle `.pth`). No hay pesos GGUF ni soporte anunciado para llama.cpp, Ollama, vLLM o TGI.
- Para indexación a gran escala se recomienda almacenar los embeddings de 512 dimensiones en un índice vectorial externo (FAISS, hnswlib, etc.); el autor no reporta ninguna configuración de este tipo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `apatc/person_reid_siglip2_naflex_512d` | No disponible (backbone ViT-B/16) | Hasta 256 parches de 16×16, aspecto natural | CC BY-NC 4.0 | ONNX y PyTorch en Hugging Face |
| CLIP-ReID ViT-B/16 | No disponible | Recorte fijo estándar de re-ID | No disponible | Pesos de referencia usados en la comparativa del autor |
| NVIDIA ReID Transformer (swin_base) | No disponible | Recorte estándar de re-ID | No disponible | Pesos públicos citados en la model card |
| FastReID BoT-R50 | No disponible | Recorte estándar de re-ID (256×128) | No disponible | Pesos públicos (versiones Market-1501 y MSMT17) |

En rendimiento, este modelo gana a los tres comparadores en vigilancia real, galería multi-dominio y ENTIRe-ID, pierde ligeramente frente a CLIP-ReID en Market-1501 (0.7360 frente a 0.7784 mAP) y VC-Clothes, y supera ampliamente a CLIP-ReID en MSMT17. Los datos de parámetros y licencia de los comparadores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: uso, compartición y modificación permitidos solo con fines no comerciales y con atribución. El uso comercial está expresamente prohibido; el backbone original SigLIP 2 es Apache 2.0, pero el modelo derivado queda bajo CC BY-NC.
- No es un sistema de reconocimiento biométrico facial ni de identificación legal: la re-identificación de personas en imágenes puede estar sujeta a normativa de protección de datos (RGPD en la UE), y la licencia no cubre ese uso.
- Sesgos conocidos: la model card no documenta sesgos por género, etnia, edad, tipo de cuerpo, iluminación o calidad de imagen. El rendimiento cae en escenarios de cambio de ropa (VC-Clothes: 0.4756 mAP).
- Riesgo de falsos positivos: en el conjunto de vigilancia real, la primera coincidencia es incorrecta 5 de 200 consultas para este modelo (frente a 22 de CLIP-ReID); no es un sistema de verificación exacta y exige umbrales de similitud.
- Limitaciones de entrada: lado mínimo de 32 px y relación de aspecto limitada a 5:1; recortes extremadamente estrechos o de baja resolución se descartan o degradan.
- El modelo solo produce embeddings: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- No hay documentación sobre datos de entrenamiento, posibles sesgos de dominio ni evaluación de robustez ante adversarios; los benchmarks propios del autor (vigilancia real y galería multi-dominio) son conjuntos internos, no reproducibles públicamente.
- No se publican versiones cuantizadas ni métricas de latencia, por lo que el rendimiento en producción debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/apatc/person_reid_siglip2_naflex_512d
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada.
