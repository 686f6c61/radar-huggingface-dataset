# eigami/BEN3-ONNX

## Resumen

BEN3-ONNX es una conversión a ONNX en precisión media (fp16) del modelo de eliminación de fondos BEN3 (BackgroundErase) de Prama LLC, publicada por Eigami, la empresa detrás de un editor de vídeo. El modelo resuelve la tarea de segmentación de primer plano (image-segmentation / background-removal): a partir de una imagen RGB produce tres máscaras de primer plano candidatas y una puntuación de calidad para cada una, de modo que el consumidor puede elegir la mejor.

La conversión fija la entrada a 768 × 768 píxeles, pliega el código posicional en constantes mediante las optimizaciones básicas de ONNX Runtime y mantiene en precisión simple la entrada, las salidas, los productos de atención (Q·Kᵀ antes del escalado) y el Softmax, para evitar desbordamientos de fp16 en la primera capa. Según el autor, difiere del mismo grafo en fp32 en un 0,02-0,05 % de los píxeles y frente a BEN3 a 1024 en fp32 discrepa en un 1,3 % de los píxeles, ejecutándose 3,7 veces más rápido (220 ms por fotograma frente a 810 ms en una RTX 3060 con DirectML).

Es relevante porque ofrece un artefacto ONNX listo para producción (217 MB, un único archivo) que se puede desplegar con ONNX Runtime en CPU o GPU sin necesidad de framework de PyTorch, orientado a pipelines de vídeo donde el rendimiento por fotograma y la estabilidad temporal son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 (ViT con parches posicionados por rotación) con cabecera de segmentación; grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 768 × 768 RGB) |
| Tipos de cuantizacion | fp16 (half precision) para el grafo; entrada, salidas, productos de atención y Softmax en fp32 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | mit-and-dinov3 (MIT para implementación y generador de hipótesis; pesos derivados bajo DINOv3 License de Meta) |
| Formato de pesos | ONNX (`BEN3_768_fp16.onnx`, 217.036.485 bytes) |

## Arquitectura y entrenamiento

El modelo base, PramaLLC/BEN3 (revisión `65375e59851e9ce58ca5033bfa44f4ff75aa00d5`), es un modelo de eliminación de fondos cuya columna vertebral es un encoder DINOv3 de Meta, que posiciona los parches mediante rotación y por tanto admite resoluciones distintas de 1024. Sobre ese encoder se sitúa una cabecera que emite tres máscaras de primer plano y tres puntuaciones de ranking.

La conversión de Eigami parte del `ben3.onnx` de los autores originales y aplica tres transformaciones: fijar la resolución a 768 × 768, plegar el código posicional en constantes con las optimizaciones básicas de ONNX Runtime y pasar el grafo a fp16 manteniendo en fp32 la entrada, las salidas, los productos Q·Kᵀ (que en la primera capa exceden el rango de fp16 antes del escalado) y el Softmax. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Segmentación de primer plano en imágenes RGB: genera tres máscaras candidatas de 1024 × 1024 y una puntuación por máscara para seleccionar la mejor.
- Eliminación de fondos (background removal) para fotografía y vídeo.
- Estabilidad temporal sobre clips de vídeo, según el autor comparable a la versión fp32.
- Inferencia acelerada: 220 ms por fotograma en una RTX 3060 con DirectML, 3,7 veces más rápida que la variante fp32 a 1024.
- Entrada y salida explícitas y tipadas: `images` float32 [1, 3, 768, 768] en rango 0-1; `masks` float32 [1, 3, 1024, 1024] en rango 0-1; `scores` float32 [1, 3].
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Edición de vídeo con sustitución de fondo: el modelo procesa fotogramas a 768 × 768 y devuelve máscaras estables temporalmente, lo que permite aplicar un fondo nuevo sin parpadeos; su latencia de 220 ms por fotograma en una RTX 3060 lo hace viable para previsualización y renderizado por lotes.
- Automatización de catálogo de producto: recorte de objetos sobre fondo blanco para fichas de e-commerce, eligiendo entre las tres máscaras la de mayor `scores`.
- Creación de miniaturas y material para redes sociales: extracción del sujeto para componer plantillas con texto y fondos corporativos en un pipeline por lotes con ONNX Runtime.
- Procesado en el navegador o en el borde: al ser un único archivo ONNX de 217 MB, puede ejecutarse con ONNX Runtime Web o en dispositivos sin GPU dedicada, útil para herramientas de recorte en cliente.
- Segmentación previa para modelos de visión posteriores: las máscaras de primer plano sirven para aislar al sujeto antes de pasar la imagen a un clasificador, un modelo de reidentificación o un generador de imagen.
- Sustitución de fondo en videollamadas y retransmisión: integración en un pipeline de captura que aplica la máscara por fotograma, aprovechando la precisión fp16 y la aceleración DirectML en GPUs de consumo.
- Etiquetado y curación de datasets: generación automática de máscaras de primer plano para preanotar imágenes en proyectos de visión por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento aportados por el autor son comparativos internos:

| Metrica | Valor |
|---|---|
| Diferencias frente al mismo grafo en fp32 | 0,02-0,05 % de los píxeles |
| Discrepancia frente a BEN3 a 1024 en fp32 | 1,3 % de los píxeles |
| Latencia por fotograma (RTX 3060, DirectML) | 220 ms (frente a 810 ms de BEN3 a 1024 en fp32) |
| Aceleración | 3,7× |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo de pesos ocupa 217 MB, por lo que la inferencia en fp16 cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 2 GB contando activaciones a 768 × 768).
- GPU recomendadas: el autor reporta pruebas en una RTX 3060 con DirectML; cualquier GPU con soporte de fp16 y ONNX Runtime (DirectML, CUDA o TensorRT) es adecuada.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 y superiores; también es viable en CPU con ONNX Runtime, aunque con mayor latencia.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT), ONNX Runtime Web; no se distribuye en GGUF ni en formato para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: 220 ms por fotograma en RTX 3060 con DirectML (aproximadamente 4,5 fotogramas por segundo); no se han publicado cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigami/BEN3-ONNX | no disponible (archivo de 217 MB) | Entrada fija 768 × 768 RGB | 220 ms/fotograma en RTX 3060 (DirectML) | mit-and-dinov3 | ONNX en Hugging Face |
| PramaLLC/BEN3 (base) | no disponible | Admite 1024 y otras resoluciones | 810 ms/fotograma a 1024 en fp32 en RTX 3060 | MIT + DINOv3 License | Hugging Face |
| Otros modelos de eliminación de fondos (p. ej. familia rembg/U2-Net) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base PramaLLC/BEN3.

## Limitaciones y advertencias

- Resolución de entrada fija a 768 × 768: no admite otras resoluciones sin reconvertir el grafo, lo que puede degradar la calidad en imágenes muy grandes o con detalles finos.
- Precisión mixta: aunque la discrepancia frente a fp32 es pequeña (0,02-0,05 % de píxeles), existe una diferencia medible y de un 1,3 % frente a BEN3 a 1024, relevante en aplicaciones que exijan máscaras exactas.
- Licencia: los pesos derivan del encoder DINOv3 de Meta y se distribuyen bajo la DINOv3 License; su uso implica aceptar esos términos, que pueden restringir el uso comercial. La implementación y el generador de hipótesis de BEN3 están bajo MIT.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de segmentación errónea en escenarios con fondos complejos, objetos transparentes o sujetos poco contrastados; el modelo no ofrece una medida de confianza calibrada más allá del ranking relativo de `scores`.
- Sesgos: no se ha publicado información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- Sin soporte de texto ni multilingüe: no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y validación comunitaria limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigami/BEN3-ONNX
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Licencia DINOv3: https://huggingface.co/eigami/BEN3-ONNX/blob/main/LICENSE_DINOv3.md
- Sitio del autor: https://eigami.com
