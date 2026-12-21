# lovetech-ai/historical-print-encoder

## Resumen

`lovetech-ai/historical-print-encoder` es un encoder de visión ViT-L/16 basado en DINOv3 (arquitectura `vit_large_patch16_dinov3`) y adaptado al dominio de la impresión histórica: libros escaneados de los siglos XVI a XIX con tipografías fraktur/blackletter, griego politónico, hebreo, árabe, devanagari, tintas desvaídas, transparencias y encuadernaciones deformadas. Lo desarrolla lovetech-ai y se publica como un fichero de pesos 100 % compatible con `timm`, sin capas de atención personalizadas ni envoltorios propietarios.

El modelo tiene 303.079.424 parámetros (1,21 GB en `fp32` `model.safetensors`) y se obtiene por adaptación continua auto-supervisada sobre más de 600.000 recortes de impresión histórica procedentes de 2.330 libros, estrictamente disjuntos por libro respecto al corpus de evaluación. Su pipeline es `image-feature-extraction`: no genera texto, sino características densas por parche de 16×16 píxeles, pensadas para alimentar cabezales de segmentación de líneas, detección de marcas diacríticas y etapas posteriores de OCR.

Es relevante ahora porque demuestra que un backbone de 303 M adaptado al dominio supera a un DINOv3 ViT-H+/16 sin adaptar de 840 M (2,8× mayor) en transferencia a libros no vistos, con una mejora de 4× en independencia geométrica entre parches y una coherencia latente en regiones enmascaradas de +47,5 puntos. La licencia es la DINOv3 License de Meta, no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 DINOv3 (`vit_large_patch16_dinov3`): 24 bloques ViT, dimensión 1024, 16 cabezas, parches 16×16, RoPE, 4 registros |
| Parametros totales | 303.079.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada arbitraria H×W divisible por 16 (`dynamic_img_size=True`); adaptado a 768×768 (48×48 parches) y paso de línea de 56 px |
| Tipos de cuantizacion | no disponible (los pesos publicados son `fp32`; no se documentan variantes cuantizadas) |
| Idiomas soportados | multilingüe (etiqueta `multilingual`); cubre impresión histórica en fraktur/blackletter, griego politónico, hebreo, árabe y devanagari |
| Licencia | DINOv3 License (Meta); el acuerdo completo se incluye en `LICENSE` y la atribución en `NOTICE` |
| Formato de pesos | `safetensors` (`model.safetensors`, `fp32`, 1,21 GB); tamaño del repositorio 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo DINOv3: 24 bloques, dimensión de embedding 1024, 16 cabezas de atención, parches de 16×16 píxeles, embeddings posicionales rotatorios (RoPE) y 4 tokens de registro. No hay delta arquitectónico respecto al `timm/vit_large_patch16_dinov3.lvd1689m` original, de modo que los pesos se cargan directamente con `timm` y admiten tanto extracción congelada de características como fine-tuning posterior. El entrenamiento es auto-supervisado (familia DINO/iBOT), con adaptación continua al dominio sobre 600.000 recortes de impresión histórica totalmente encuadrados procedentes de 2.330 libros, construidos a su vez sobre un corpus previo de 250.000 recortes de 3.144 libros; la partición es disjunta por libro para evitar fuga de información.

El checkpoint publicado (`p2-flagship-14k/ckpt-010000.pt`, backbone EMA tras enfriamiento) resulta de más de 40 experimentos controlados en GPU, con más de 365 horas de RTX 3090 y una campaña en cinco fases con compuertas de validación en RTX PRO 6000 Blackwell. Cada decisión de diseño se ablacionó empíricamente antes de fijarla. El objetivo de la adaptación es afinar la geometría densa de los parches: en impresión histórica importan más la separación de líneas de 1–2 px y la atribución de diacríticos flotantes a la línea superior o inferior que la semántica global de objetos, que es lo que optimizan los backbones de propósito general.

## Capacidades

- Extracción de características densas por parche (pipeline `image-feature-extraction`) a resolución arbitraria divisible por 16.
- Representaciones de alta independencia espacial entre parches: reducción de 4,0× en el colapso parche-`[CLS]` (`patch_cls_cos` de 0,2318 a 0,0586).
- Coherencia de estructura de impresión enmascarada: similitud latente en caja central de 0,393 a 0,868 (+47,5) y en tira de dos líneas de 0,551 a 0,902 (+35,1).
- Segmentación de líneas y marcas diacríticas como tarea downstream (transferencia a resolución completa).
- Robustez a tipografías históricas: fraktur/blackletter, itálicas arcaicas con ligaduras de s larga, griego politónico, hebreo, árabe y devanagari.
- Robustez a degradaciones físicas: tinta de bajo contraste, transparencia (bleed-through), foxing y encuadernaciones deformadas.
- No incluye tool calling, function calling, agentes, modo de razonamiento ni capacidades de texto, visión generativa o audio: es exclusivamente un encoder visual.

## Casos de uso

- Segmentación de líneas en corpus históricos digitalizados: el modelo actúa como backbone congelado o afinado que alimenta un cabezal de segmentación; con un único teacher Noisy-Student alcanza un 92,41 % de líneas limpias en 68.644 líneas no vistas, lo que permite trocear páginas de libros antiguos antes de pasarlas a un OCR.
- Atribución de diacríticos flotantes: en griego politónico, hebreo o francés arcaico las marcas pueden pertenecer a la línea superior o inferior; la precisión del 97,80 % en marcas diacríticas con el teacher NS-1 lo hace adecuado para pipelines de transcripción que necesitan conservar la posición exacta de cada signo.
- Preprocesado para OCR de fraktur y blackletter: al mejorar la coherencia de líneas limpias en el subconjunto difícil Hard-7 (58,87 % en sonda congelada frente a 51,65 % del backbone sin adaptar), reduce los errores de recorte que degradan motores OCR entrenados en tipografía moderna.
- Detección de regiones dañadas y control de calidad de escaneos: las características densas separan tinta desvaída, bleed-through y foxing del texto real, lo que permite enrutar páginas problemáticas a revisión manual o a un modelo de restauración.
- Recuperación de documentos por similitud visual: las características por parche y por imagen permiten indexar libros y localizar páginas o columnas parecidas sin OCR previo, útil en archivos y bibliotecas digitales con metadatos incompletos.
- Búsqueda de correspondencias entre ediciones: comparar la geometría de columnas y líneas entre dos digitalizaciones de la misma obra permite detectar ediciones, reimpresiones o páginas duplicadas en un corpus.
- Fine-tuning downstream con presupuesto reducido: al ser un fichero `timm` estándar de 303 M, se puede afinar en una sola GPU para tareas específicas de una colección concreta, sin necesidad de adaptar un backbone de 840 M.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Extraccion de caracteristicas (sonda congelada) | benchmark-v1: 28 libros historicos no vistos, 1.395 lineas, 7.187 marcas | 1x1 Linear Readout Val Loss (3 semillas, menor mejor) | 0,3659 |
| Extraccion de caracteristicas (sonda congelada) | benchmark-v1 | 1x1 Linear Readout Pixel Accuracy (3 semillas) | 89,44 % |
| Extraccion de caracteristicas (sonda congelada) | benchmark-v1 | Frozen Patch Probe Work-Macro Clean-Line Rate (3 semillas) | 87,78 % |
| Extraccion de caracteristicas (sonda congelada) | benchmark-v1 | Frozen Patch Probe Hard-7 Fraktur/Worn Clean-Line Rate (3 semillas) | 58,87 % |
| Segmentacion downstream | Sealed fly-test: 35 libros estrictamente reservados, 1.624 columnas, 68.644 lineas | Single Teacher (NS-1) Pooled Clean-Line Rate | 92,41 % |
| Segmentacion downstream | Sealed fly-test | Single Teacher (NS-1) Work-Macro Clean-Line Rate | 88,94 % |
| Segmentacion downstream | Sealed fly-test | Single Teacher (NS-1) Work-Macro Diacritic Mark Accuracy | 97,80 % |
| Segmentacion downstream | Sealed fly-test | 3-Teacher Cross-Lineage Ensemble Pooled Clean-Line Rate | 92,66 % |

Datos comparativos adicionales citados en la model card (sin entrada propia en el `model-index`): frente al backbone DINOv3 sin adaptar, el `1×1` linear val loss baja de 0,4294 a 0,3659 y la tasa de líneas limpias en Hard-7 sube de 51,65 % a 58,87 % (+7,22 pp). En `fly-dev-200`, el modelo adaptado de 303 M obtiene 90,94 % pooled / 89,18 % WM, frente a 90,05 % pooled / 88,24 % WM de un DINOv3 ViT-H+/16 sin adaptar de 840 M, que además pierde 7,33 pp en marcas diacríticas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint `fp32` ocupa 1,21 GB de pesos; en `fp32` el pico de memoria ronda los 2–3 GB con lotes pequeños, y en `fp16`/`bf16` baja aproximadamente a 0,6–1,5 GB. Las activaciones dependen de la resolución: a 768×768 con 48×48 = 2.304 parches la memoria de activaciones es la parte dominante.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para extracción a lotes pequeños en `fp16`; para lotes grandes a 768×768 o fine-tuning completo se recomienda una RTX 3090/4090 (24 GB), A100 o H100. El autor entrenó en RTX 3090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con precisión mixta y lotes reducidos; en 4 GB es viable solo con resoluciones bajas o recortes pequeños.
- Opciones de despliegue: `timm` (vía de referencia, `dynamic_img_size=True`), PyTorch nativo, exportación a ONNX o TensorRT para servir en producción; no se documentan pesos GGUF ni soporte en `llama.cpp`/Ollama, que no aplican a un encoder de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento en impresion historica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lovetech-ai/historical-print-encoder` | 303 M | Resolucion arbitraria divisible por 16; adaptado a 768×768 | 92,41 % pooled / 88,94 % WM / 97,80 % marcas (NS-1, fly-test); 90,94 % pooled en fly-dev-200 | DINOv3 License | Hugging Face, `timm` |
| `timm/vit_large_patch16_dinov3.lvd1689m` (base sin adaptar) | 303 M | Resolucion arbitraria divisible por 16 | 0,4294 de val loss en sonda 1×1; 51,65 % en Hard-7; colapso parche-`[CLS]` de 0,2318 | DINOv3 License | Hugging Face, `timm` |
| DINOv3 ViT-H+/16 sin adaptar | 840 M | Resolucion arbitraria divisible por 16 | 90,05 % pooled / 88,24 % WM en fly-dev-200; -7,33 pp en marcas diacriticas | DINOv3 License | Hugging Face, `timm` |
| Otros encoders de documentos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de terceros para establecer una comparación más amplia.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está adaptado a impresión histórica europea y de Oriente Próximo y Sur de Asia; su comportamiento en manuscritos, incunables con tipos móviles tempranos, impresión moderna o documentos no textuales no está documentado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las características densas pueden producir segmentaciones incorrectas en tipografías o degradaciones no representadas en el corpus. La tasa de líneas limpias en el subconjunto difícil Hard-7 es solo del 58,87 % con sonda congelada, muy por debajo del 87,78 % global.
- Limitación de resolución: la entrada debe tener altura y anchura divisibles por 16; no se documenta el comportamiento con resoluciones muy superiores a 768×768 ni con imágenes de relación de aspecto extrema.
- Licencia: DINOv3 License de Meta, no una licencia permisiva estándar. El uso comercial está sujeto a los términos del acuerdo incluido en `LICENSE`; es obligatorio revisarlo antes de desplegar en producción y conservar la atribución de `NOTICE`.
- Verificación: los resultados de benchmarks están declarados por el autor con `verified: false`; no hay evaluación independiente publicada.
- Adopción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó y actualizó en diciembre de 2026; no existe historial de uso en producción.
- Metadatos incompletos: no se documentan tipos de cuantización, latencia ni throughput, lo que obliga a medirlos en el entorno de despliegue concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/historical-print-encoder
- Modelo base en `timm`: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Licencia DINOv3 incluida en el repositorio: https://huggingface.co/lovetech-ai/historical-print-encoder/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/lovetech-ai/historical-print-encoder/blob/main/NOTICE
- Imagen de benchmarks: https://huggingface.co/lovetech-ai/historical-print-encoder/blob/main/assets/benchmarks_overview.png
- Imagen de características PCA antes/después: https://huggingface.co/lovetech-ai/historical-print-encoder/blob/main/assets/pca_before_after.png
