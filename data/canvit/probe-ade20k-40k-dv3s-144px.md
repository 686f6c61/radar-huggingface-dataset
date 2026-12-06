# canvit/probe-ade20k-40k-dv3s-144px

## Resumen

`canvit/probe-ade20k-40k-dv3s-144px` es una sonda lineal (linear probe) de segmentación semántica entrenada sobre características congeladas de DINOv3 ViT-S/16 a una resolución de 144 píxeles. No es un modelo generativo ni un transformer completo: es un cabezal de segmentación de pequeño tamaño (59.286 parámetros) que se apoya en el extractor de características DINOv3 para producir mapas de 150 clases del dataset ADE20K.

El modelo lo publica el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), autores del artículo "CanViT: Toward Active-Vision Foundation Models" presentado en NeurIPS 2026. Su función dentro de ese trabajo es servir de referencia pasiva: mide qué rendimiento se obtiene al segmentar una escena completa de una sola pasada con un backbone congelado, para compararlo con el paradigma de visión activa que propone CanViT.

Es relevante para quien necesite un baseline reproducible y ligero de segmentación semántica sobre DINOv3, o para reproducir las comparaciones del paper. La sonda se distribuye bajo licencia MIT, pero las características que consume provienen de DINOv3, sujeto a su propia licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sonda lineal: dropout, BatchNorm y convolución 1 × 1 sobre parches de DINOv3 ViT-S/16 |
| Parámetros totales | 59.286 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 144 × 144 px, rejilla de 9 × 9 parches) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (las características DINOv3 subyacentes se rigen por la DINOv3 License) |
| Formato de pesos | safetensors |
| Modelo base | facebook/dinov3-vits16-pretrain-lvd1689m |
| Dimensión de características | 384 por parche |
| Clases de salida | 150 (ADE20K) |
| Librería | canvit-pytorch (>= 0.2) |

## Arquitectura y entrenamiento

La sonda es un cabezal mínimo: aplica dropout (0,1), normalización por lotes y una convolución 1 × 1 que proyecta los 384 canales de cada parche de DINOv3 a las 150 clases de ADE20K. El backbone DINOv3 permanece completamente congelado; solo se entrenan los 59.286 parámetros del cabezal. La entrada se procesa a 144 px, lo que produce una rejilla de 9 × 9 parches y una salida de logits de forma [1, 150, 9, 9].

El entrenamiento siguió el protocolo de probing del paper de CanViT: 40.000 pasos con batch size 16, optimizador AdamW con learning rate máximo de 0,0003 y weight decay de 0,001, calentamiento lineal de 1.500 pasos seguido de decaimiento coseno, y autocast en bfloat16. Se usaron las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por proporción de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 29.500, seleccionado por mIoU en validación de ADE20K, no al paso final.

## Capacidades

- Segmentación semántica densa de 150 clases del vocabulario ADE20K (interior, exterior, objetos, vegetación, etc.).
- Extracción de mapas de logits por parche a partir de características DINOv3 congeladas.
- Funciona como referencia pasiva reproducible para comparar con modelos de visión activa como CanViT.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión de vídeo, audio ni otras modalidades.
- Entrada de imagen fija a 144 px; no admite resoluciones arbitrarias sin adaptar la rejilla.

## Casos de uso

- Baseline de investigación en segmentación semántica: permite reproducir la referencia pasiva del paper de CanViT con un coste de entrenamiento mínimo, útil para comparar metodologías de visión activa frente a visión pasiva.
- Evaluación de características DINOv3: al ser una sonda lineal, mide de forma directa la calidad de los embeddings de DINOv3 ViT-S/16 para segmentación sin reentrenar el backbone.
- Prototipado rápido de segmentación en entornos con recursos limitados: los 59.286 parámetros del cabezal caben en cualquier GPU consumer y permiten iterar sobre el pipeline sin coste de fine-tuning del backbone.
- Etiquetado asistido de escenas interiores y exteriores: las 150 clases de ADE20K cubren categorías habituales en datasets de robótica y conducción, lo que permite preanotar imágenes antes de revisión humana.
- Docencia y experimentación con probing: ejemplo compacto de cómo entrenar y evaluar una sonda lineal sobre un transformer de visión congelado, con hiperparámetros y transformaciones documentados.
- Componente en pipelines de percepción de bajo coste: combinado con el backbone DINOv3, puede integrarse en sistemas donde la segmentación semántica gruesa a 144 px sea suficiente y el presupuesto de cómputo sea ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los pesos se seleccionaron por mIoU en validación de ADE20K en el paso 29.500, pero no se proporciona el valor numérico de esa métrica ni comparaciones con otras sondas.

## Requisitos de hardware

- VRAM estimada para inferencia: el cabezal ocupa menos de 1 MB en safetensors; el consumo real lo domina el backbone DINOv3 ViT-S/16 (aproximadamente 21 millones de parámetros), que en bfloat16 requiere del orden de 1-2 GB incluyendo activaciones para una imagen de 144 px.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090, RTX 3090 o superiores no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería `canvit-pytorch` (>= 0.2) con `transformers` para cargar DINOv3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| probe-ade20k-40k-dv3s-144px | Sonda lineal sobre DINOv3 ViT-S/16 | 59.286 (cabezal) + ~21 M (backbone) | Imagen 144 × 144 px, rejilla 9 × 9 | MIT (backbone con DINOv3 License) | Hugging Face, 82 descargas |
| Sondas lineales ADE20K sobre DINOv2 ViT-S/14 | Sonda lineal sobre backbone congelado | Órdenes similares | Resolución dependiente del backbone | Apache 2.0 (DINOv2) | Disponibles en distintos repos de la comunidad |
| Segmentores completos tipo SegFormer-B0 | Transformer de segmentación entrenado de extremo a extremo | ~3,7 M | Resolución flexible | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación directa con segmentores completos no es homogénea: esta sonda no entrena el backbone y su rendimiento depende enteramente de la calidad de las características DINOv3. No se dispone de cifras de mIoU para establecer una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar DINOv3 ViT-S/16 como extractor de características y la librería `canvit-pytorch`; sin el backbone no produce ninguna salida.
- Resolución fija de 144 px y rejilla de 9 × 9 parches: pierde detalle en objetos pequeños y no admite entradas de mayor resolución sin modificar el pipeline.
- Vocabulario cerrado de 150 clases de ADE20K: no generaliza a categorías fuera de ese conjunto.
- Riesgo de alucinación entendido como falsos positivos de segmentación en regiones ambiguas o mal iluminadas; no hay métricas publicadas de robustez.
- Sesgos heredados del dataset ADE20K (predominio de escenas interiores y exteriores de ciertas regiones) y de las características DINOv3.
- Licencia del cabezal MIT, pero el uso comercial está condicionado por la DINOv3 License del backbone, que debe revisarse por separado.
- Los pesos publicados corresponden al paso 29.500 de 40.000, seleccionados por mIoU de validación; no es el checkpoint final del entrenamiento.
- Sin datos publicados de benchmarks, latencia ni throughput: no se puede garantizar un nivel de rendimiento concreto en producción.
- La versión 0.1 de `canvit-pytorch` requiere pasar `revision="canvit-pytorch-0.1"` a `from_pretrained`; usar la versión incorrecta provoca errores de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-dv3s-144px
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper en OpenReview (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints de CanViT: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
