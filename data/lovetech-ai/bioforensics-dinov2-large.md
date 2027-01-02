# lovetech-ai/bioforensics-dinov2-large

## Resumen

BioForensics DINOv2-Large es un modelo de extracción de características de imagen (image feature extraction) desarrollado por lovetech-ai, especializado en la detección de reutilización de figuras biomédicas y científicas. Se basa en una arquitectura ViT-Large (DINOv2) con 305.977.500 parámetros y entrada de 336×336 píxeles, y produce un embedding global de 256 dimensiones con soporte Matryoshka (64/128/256-d), además de descriptores densos y predicciones de puntos clave en una sola pasada.

El modelo resuelve un problema concreto de integridad científica: detectar si una figura de un artículo biomédico ha sido reutilizada, recortada, recoloreada o invertida en otro artículo. Para ello se entrenó sobre 840.233 paneles disjuntos a nivel de artículo procedentes de datos CC-BY/CC0, y se publica con licencia Apache-2.0, lo que lo hace apto para uso comercial sin restricciones.

Es relevante ahora porque ofrece pesos abiertos con licencia permisiva en un nicho donde las alternativas conocidas (SSCD de Meta) tienen licencia no comercial, y porque combina búsqueda de paneles completos, correspondencia geométrica densa y verificación con pocos falsos positivos en un único modelo de 306M de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-Large (DINOv2), transformer de visión con cabezas de embedding global, descriptor denso y puntos clave |
| Parámetros totales | 305.977.500 (305,98M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 336×336 píxeles) |
| Tipos de cuantización | no disponible (pesos publicados en FP32); embedding Matryoshka truncable a 64/128/256 dimensiones |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1167,26 MB, FP32, EMA-only) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer Large de la familia DINOv2 con entrada RGB float32 de forma (B, 3, 336, 336) en rango [0, 1]. En una sola pasada devuelve cuatro salidas: un embedding global de 256 dimensiones con truncamiento Matryoshka a 64 y 128 dimensiones, un descriptor denso de forma (B, 128, H/4, W/4), y dos mapas de puntos clave (logits y offsets) de forma (B, 1, H/4, W/4) y (B, 2, H/4, W/4). Esta combinación permite usar el mismo modelo tanto para recuperación por similitud global como para alineación geométrica fina y verificación.

El entrenamiento se realizó sobre 840.233 paneles disjuntos a nivel de artículo, a resolución 336×336, en 8 GPU RTX 5090. Los datos proceden estrictamente de fuentes CC-BY y CC0, lo que sostiene la licencia Apache-2.0. Los pesos publicados son solo EMA en FP32, con paridad 0.0 frente al checkpoint de entrenamiento. La model card menciona además estudiantes destilados (bioforensics-convnextv2-tiny, bioforensics-dinov2-small, bioforensics-nano) que añadieron un anclaje de cambio de color e inversión en GPU durante la destilación. No se detalla en la información disponible el uso de RLHF o DPO, ni el número exacto de tokens o épocas.

## Capacidades

- Extracción de características de imagen para recuperación (image retrieval) a gran escala sobre paneles biomédicos y figuras científicas.
- Embedding global Matryoshka de 256 dimensiones truncable a 64 y 128 dimensiones, lo que permite almacenar índices compactos (la model card reporta 91,9% de Recall@20 con 64 dimensiones y 8 bytes por panel).
- Descriptor denso de 128 canales a resolución H/4×W/4 para correspondencia de características y alineación geométrica.
- Predicción de puntos clave con logits y offsets en una sola pasada, lo que habilita emparejamiento geométrico entre recortes parciales.
- Detección de reutilización de figuras bajo ediciones controladas: recorte extremo (hasta un 10% de solapamiento), recoloreado, inversión y compuestos de hasta tres ediciones.
- Verificación de pares con umbral de falsos positivos (la model card reporta Stage 3 con 5 puertas, 91,5% de TPR y ROC-AUC de 0,9451).
- Desenredo de estilo y contenido (evaluado en TissueQuartets con 99,95% de exactitud de ordenación).
- Compatibilidad con búsqueda entre artículos distintos (SPP-v2) y dentro del mismo conjunto (BioFors EDD).
- No dispone de capacidades de texto, tool calling, agentes ni generación; es exclusivamente un extractor de características de imagen.

## Casos de uso

- Revisión de integridad científica en editoriales: indexar todos los paneles de un corpus de artículos biomédicos con el embedding global y buscar coincidencias entre manuscritos nuevos y publicados, aprovechando el Recall@20 de 96,21% en BioFors EDD y la verificación con ROC-AUC de 0,9451.
- Detección de recortes y reutilización parcial en figuras de laboratorio: usar el descriptor denso y los puntos clave para localizar coincidencias cuando solo un 10% del panel original aparece en la figura sospechosa (la model card reporta 71,0% en recortes del 10%).
- Verificación de recoloreados e inversiones de figuras: detectar paneles de blot o microscopía recoloreados o invertidos, con 90,8% de Recall@20 en recoloreados y 100% en invertidos sobre el conjunto Controlled 19k.
- Búsqueda entre artículos de un mismo tema: recuperar paneles reutilizados de un artículo a otro mediante SPP-v2, con 63,23% de Recall@20 dirigido y 97,4% de Any-Hit@20.
- Construcción de un índice vectorial para auditoría retroactiva: almacenar embeddings de 64 dimensiones a 8 bytes por panel para revisar corpus de decenas de miles de figuras (la evaluación usa galerías de 23.547 y 47.379 paneles) con una sola pasada por panel.
- Ensamblaje con un segundo modelo: concatenar los embeddings normalizados de este modelo con los de bioforensics-convnextv2-large (199M) para alcanzar los techos reportados de 96,88% en BioFors y 63,70% en SPP-v2.
- Pipeline de prepublicación: integrar el extractor en un flujo de revisión de manuscritos que indexe cada figura al recibirla y consulte coincidencias antes del envío a revisión por pares.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card (todos marcados como no verificados, `verified: false`).

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | Recall@20 | 96,21 |
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | PQ8 64-d Recall@20 (8 B/panel) | 91,9 |
| Recuperación entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Directed Recall@20 | 63,23 |
| Recuperación entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Query Any-Hit@20 | 97,4 |
| Recuperación con 19 ediciones controladas | Controlled 19k (galería de 23.547) | Overall Recall@20 | 95,18 |
| Recuperación con 19 ediciones controladas | Controlled 19k (galería de 23.547) | Recolour Recall@20 | 90,8 |
| Recuperación con 19 ediciones controladas | Controlled 19k (galería de 23.547) | Invert Recall@20 | 100 |
| Desenredo estilo-contenido | Held-Out TissueQuartets (500 conjuntos) | Ordering Accuracy | 99,95 |
| Verificación de 5 puertas (Stage 3) | Stage 3 Forensics Benchmark (1.400 pares) | 5-Gate Pos TPR | 91,5 |
| Verificación de 5 puertas (Stage 3) | Stage 3 Forensics Benchmark (1.400 pares) | ROC-AUC | 0,9451 |

La model card reporta además, en texto (fuera del model-index): 97,8% en Blot/Gel, 71,0% en recortes del 10%, 93,0% en compuestos de 3 ediciones, 1 falso positivo adversarial, y en el ensamblaje con bioforensics-convnextv2-large: 96,88% BioFors, 98,76% Blot/Gel, 100% Macroscopy, 63,70% SPP-v2 y 99,90% TissueQuartets. También afirma superar a SSCD-R50 en +11,1 puntos en SPP-v2. No se dispone de resultados comparativos verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB en RTX 3090 con bf16 y batch B=64, según la model card. Con FP32 y batch mayor, el requisito aumenta proporcionalmente.
- GPU recomendadas: RTX 3090 (referencia de la model card, 97,6 paneles/s, 10,25 ms/panel), RTX 5090 (usada para el entrenamiento en configuración de 8 GPU). GPUs de gama alta como A100 u H100 son compatibles por arquitectura, pero no se reportan cifras concretas.
- Cabe en GPU de consumo: sí, en RTX 3090 con bf16 a 5,8 GB. No se especifica el comportamiento en GPUs con menos de 8 GB de VRAM.
- Opciones de despliegue: PyTorch con safetensors (formato publicado); la model card menciona ejecución en CPU ONNX a 4 hilos como vía alternativa, aunque recomienda modelos más pequeños (bioforensics-convnextv2-tiny o bioforensics-nano) para CPU.
- Latencia y throughput: 10,25 ms por panel y 97,6 paneles/s en RTX 3090 con bf16 y batch 64.
- Tamaño de repositorio: 1,2 GB (pesos FP32 de 1167,26 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| bioforensics-dinov2-large | 305,98M | 336×336 píxeles | Apache-2.0 | BioFors 96,21% Recall@20; SPP-v2 63,23% | Hub, pesos abiertos |
| bioforensics-convnextv2-large | 199M | 384×384 píxeles | Apache-2.0 (según model card) | No comparado directamente; el ensamblaje con este modelo da 96,88% BioFors | Hub, pesos abiertos |
| SSCD-R50 (Meta) | no disponible | no disponible | No comercial (según model card) | La model card le atribuye 11,1 puntos menos en SPP-v2 que a este modelo | Pesos publicados |
| LoFTR / EfficientLoFTR / LightGlue | no disponible | no disponible | no disponible | La model card afirma que este modelo les supera; no se aportan cifras concretas | Repositorios públicos |

Los datos de la comparativa proceden únicamente de la model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Riesgo de falsos positivos en verificación: aunque la model card reporta 1 falso positivo adversarial en Stage 3, el uso en decisiones editoriales debe combinar el score con revisión humana.
- Rendimiento limitado en recuperación dirigida entre artículos: SPP-v2 se queda en 63,23% de Directed Recall@20, sensiblemente inferior al 97,4% de Any-Hit@20, por lo que la identificación exacta del artículo de origen puede fallar.
- Recoloreado: la model card reconoce que los estudiantes destilados superan al modelo en recoloreado (+5 a +9 puntos), y advierte de casos de intercambio de canales de fluorescencia; para ese supuesto recomienda usar los modelos destilados.
- Los benchmarks no están verificados (`verified: false`) y los datasets (BioFors EDD, SPP-v2, Controlled 19k, TissueQuartets, Stage 3) no se detallan ni se enlazan en la información disponible.
- No hay información sobre sesgos demográficos ni de dominio; el entrenamiento se limita a datos CC-BY/CC0, lo que puede introducir sesgos de cobertura frente a figuras con otras licencias.
- El modelo no procesa texto ni lenguaje: no sirve para describir figuras, generar informes ni responder preguntas; solo produce representaciones vectoriales.
- La model card describe el modelo como «flagship 306M ViT-L Teacher»; no se detalla el proceso de destilación más allá de la mención de los estudiantes.
- En CPU, la model card recomienda no usar este modelo y recurrir a variantes más pequeñas; el rendimiento en CPU no está cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-dinov2-large
- Modelo relacionado (ConvNeXtV2-Large): https://huggingface.co/lovetech-ai/bioforensics-convnextv2-large
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
