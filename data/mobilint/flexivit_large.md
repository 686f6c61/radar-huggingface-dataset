# mobilint/FlexiViT_Large

## Resumen

FlexiViT_Large es una versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes `timm/flexivit_large.1200ep_in1k`, publicada por Mobilint (empresa especializada en aceleradores de IA y compiladores de modelos). El modelo original es un Vision Transformer con parches flexibles (FlexiViT) entrenado por Ross Wightman dentro del proyecto `pytorch-image-models` (timm) durante 1200 épocas sobre ImageNet-1k.

La relevancia de esta ficha radica en que no se distribuye un checkpoint estándar de PyTorch, sino un artefacto compilado para el runtime de Mobilint (etiqueta `aries-rb`), con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`) y métricas de retención tras cuantización. Según la model card, el modelo alcanza un top-1 de 0,85572 sobre las 50 000 muestras de validación de ImageNet, con una retención del 99,93 % respecto al modelo de referencia.

Es un modelo de visión puro, sin capacidades de generación de texto, razonamiento ni tool calling; su interés está en despliegues de inferencia de clasificación de imágenes en hardware Mobilint o en pipelines ONNX/MXQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con parches flexibles (FlexiViT), derivada de `timm/flexivit_large.1200ep_in1k` |
| Parametros totales | no disponible (el modelo base FlexiViT-Large de timm ronda los 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes; no procesa texto) |
| Tipos de cuantizacion | Cuantizacion propietaria empaquetada en formato MXQv7; no se detallan esquemas (INT8, FP16, etc.) en la informacion disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para el runtime de Mobilint); el modelo base esta en formato timm/PyTorch; el repo incluye tambien artefactos ONNX segun las etiquetas |

## Arquitectura y entrenamiento

El modelo base `timm/flexivit_large.1200ep_in1k` es un Vision Transformer de la familia FlexiViT, una variante que entrena con tamaños de parche variables para permitir un compromiso flexible entre resolución y coste computacional en inferencia. El entrenamiento del modelo original se realizó durante 1200 épocas sobre ImageNet-1k dentro del proyecto timm, con el pipeline estándar de aumentos de datos y optimización de esa librería.

La versión publicada por Mobilint no reentrena el modelo: lo compila y cuantiza para su runtime (etiqueta `aries-rb`, librería `mobilint`). El artefacto MXQv7 ocupa 317 835 849 bytes (aproximadamente 318 MB) y admite cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que presumiblemente controlan el esquema de paralelismo o agregación de parches en el acelerador. La retención de precisión tras la compilación es del 99,93 % en top-1, lo que indica una pérdida mínima respecto al modelo de referencia. No se documentan detalles del dataset de calibración, el esquema de cuantización ni el proceso de compilación.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1000 clases) con un top-1 de 0,85572 sobre el conjunto de validación completo.
- Extracción de características visuales mediante el backbone ViT, utilizable para tareas downstream (detección, segmentación, recuperación de imágenes) si se accede a las activaciones intermedias.
- Procesamiento de parches flexibles heredado de FlexiViT: el modelo base permite variar el tamaño de parche para ajustar coste y precisión.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) sobre el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativa, audio ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo puede etiquetar imágenes en 1000 categorías de ImageNet con un top-1 del 85,6 %, adecuado para triaje de contenido, moderación preliminar o catalogación masiva cuando las clases de interés se alinean con ImageNet.
- Despliegue en hardware Mobilint: el artefacto MXQv7 está compilado para el runtime `aries-rb`, por lo que es la opción directa para ejecutar clasificación de imágenes en aceleradores de Mobilint sin pasar por PyTorch.
- Filtrado y deduplicación de datasets: usar el backbone para generar embeddings visuales y agrupar o descartar imágenes similares en pipelines de curación de datos.
- Clasificación en el borde con presupuesto computacional ajustado: los modos `global4` y `global8` permiten reducir el coste de agregación de parches, útil en dispositivos con recursos limitados.
- Base para fine-tuning downstream: al provenir de `timm/flexivit_large.1200ep_in1k`, el modelo original sirve como inicialización para tareas de clasificación específicas de dominio (medicina, industria, satélite) con pocos datos etiquetados.
- Verificación de pipelines de compilación: el artefacto incluye hashes SHA-256, identificadores de run y protocolo de evaluación, lo que lo hace útil como caso de prueba reproducible para validar toolchains de cuantización y despliegue.
- Sistemas de búsqueda visual: combinado con un índice vectorial, el modelo puede alimentar búsqueda por similitud de imágenes en catálogos de producto o archivos fotográficos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,85572 | Release check 1.5.1, run `20261205T091501Z-3f915d3c`, toolchain `2ce0bc8a4676` |
| Retencion tras compilacion | Top-1 retention | 99,932 % | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto MXQv7 ocupa unos 318 MB, por lo que la huella de pesos es inferior a 0,5 GB; el modelo base en precision completa (FP32) rondaria 1,2 GB para un ViT-Large de ~300 M de parametros (estimacion, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible; el artefacto esta orientado al runtime `aries-rb` de Mobilint, no a GPU genericas.
- Compatibilidad con GPU de consumo: no confirmada para el formato MXQ; el modelo base timm puede ejecutarse en GPUs de consumo con 4-8 GB de VRAM en FP16.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en la model card); el modelo base es compatible con timm/PyTorch y, segun las etiquetas del repo, existen artefactos ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/FlexiViT_Large (MXQ) | no disponible (~300 M en el base) | Imagen; parches flexibles | 0,85572 (val 50k) | Apache-2.0 | Hugging Face, runtime Mobilint |
| timm/flexivit_large.1200ep_in1k | ~300 M (estimado) | Imagen; parches flexibles | no disponible en esta ficha | Apache-2.0 | Hugging Face / timm |
| ViT-Large/16 (timm, 1200 epocas) | ~300 M | Imagen, parche fijo 16x16 | no disponible en esta ficha | Apache-2.0 | Hugging Face / timm |
| DeiT-Base | ~86 M | Imagen, parche fijo 16x16 | no disponible en esta ficha | Apache-2.0 | Hugging Face / timm |

La comparativa se limita a modelos de la misma familia (Vision Transformers de clasificacion de imagenes); no se dispone de cifras verificadas de los alternativos en la informacion proporcionada, por lo que no se incluyen valores que no puedan contrastarse.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, no genera respuestas y no soporta tool calling ni razonamiento multi-paso.
- El artefacto publicado es un MXQv7 compilado para el runtime `aries-rb` de Mobilint; no es un checkpoint PyTorch estandar y su uso fuera de ese runtime no esta documentado.
- La cuantizacion introduce una perdida de precision del 0,068 % en top-1 (retencion del 99,93 %), aceptable pero no nula.
- Sesgos conocidos: los heredados de ImageNet-1k (sesgos de representacion de clases, geograficos y culturales del dataset de entrenamiento); no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el modelo base timm tambien es Apache-2.0.
- El repo tiene 8 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion comunitaria.
- No se documentan detalles del dataset de calibracion de la cuantizacion ni de los modos `single`, `multi`, `global4` y `global8`, lo que dificulta reproducir el rendimiento fuera del entorno del autor.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/FlexiViT_Large
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/FlexiVit_Large
- Proyecto timm (modelo base): https://github.com/huggingface/pytorch-image-models
- Modelo base en timm: https://huggingface.co/timm/flexivit_large.1200ep_in1k
