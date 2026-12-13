# abcdef-higklmn/moiqa2026-net4u-athena

## Resumen

net4u_athena es el conjunto de pesos y artefactos intermedios presentado por el equipo net4u para la fase de test del MoIQA Challenge 2026 (IEEE SPS), una competicion de evaluacion de calidad de imagen orientada a maquinas (machine-oriented image quality assessment, MoIQA). No es un modelo unico entrenado de extremo a extremo, sino un pipeline de tres etapas que combina arboles de gradient boosting, estudiantes ConvNeXt-Tiny, un ajuste LoRA sobre Qwen2.5-VL-7B-Instruct y un stacking con ridge sobre caracteristicas derivadas de 13 modelos de lenguaje multimodal abiertos.

El repositorio publica todos los parametros entrenados que produjeron el envio puntuado en CodaBench (ID 1052394, fichero `exp94a_within_m13vqa_test.zip`), con PLCC 0.9342, SRCC 0.9236 y puntuacion final 0.9289. El objetivo declarado es permitir la verificacion por parte de los organizadores y la reproducibilidad del resultado, incluyendo las salidas intermedias de cada etapa para que cada paso pueda comprobarse sin reejecutar los modelos grandes.

La relevancia del artefacto es doble: por un lado documenta una solucion competitiva a un benchmark de calidad de imagen con restricciones de solo pesos abiertos; por otro, sirve como referencia de ingenieria para pipelines de evaluacion de imagen que combinan modelos visuales congelados, estudiantes ligeros y componentes de consenso entre modelos. El tamano del repositorio es de 2,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa: arboles (HistGradientBoosting + ExtraTrees), ConvNeXt-Tiny, LoRA sobre Qwen2.5-VL-7B-Instruct, ridge stacking |
| Parametros totales | No disponible (depende del componente; el backbone mayor es Qwen2.5-VL-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | joblib (sklearn), .pt (torch state_dict), CSV/JSON/JSONL intermedios |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas. La etapa 0 recupera la estructura del conjunto de test: 300 imagenes anonimas se agrupan en 10 grupos de 30, infiriendo dominio, tipo de distorsion y severidad mediante modelos de sklearn ajustados dentro de los scripts. La etapa 1 combina tres submodelos: 1a, un modelo estructural sobre caracteristicas pseudo-referencia reconstruidas por atencion a partir de DINOv2-S, CLIP-B/32 y LLaVA-OV-0.5B congelados, alimentando HistGradientBoosting y ExtraTrees con reparto rank-aware 50/50; 1b, estudiantes ConvNeXt-Tiny con prior de metadatos y residual de imagen, entrenados conjuntamente en MoIQA y MPD en 5 folds; y 1c, expertos ConvNeXt-Tiny especificos por dominio (AIGI, NSI, SCI) tambien en 5 folds. La base de la etapa 1 es 0,75·(1a) + 0,25·(0,5·(1b) + 0,5·(1c enrutado por dominio inferido)).

La etapa 2 incorpora un VLM: Qwen2.5-VL-7B-Instruct con LoRA (r 16, alpha 32, sobre q/k/v/o) y cabeza de regresion, entrenado con 3 semillas por 5 folds. Ademas, la etapa 2b simula anotadores mediante subtitulos de 13 modelos multimodales abiertos, detectores y segmentadores de torchvision y recuperacion CLIP, generando caracteristicas de consenso entre hermanos sin referencia que alimentan predictores ridge para los componentes de caption y otros. La etapa 2c evalua consistencia de QA con preguntas por grupo generadas por Qwen2.5-VL-7B y respondidas por 4 modelos abiertos. Finalmente, la etapa 3 aplica un ridge stacking sobre [base, vlm, pc_cap, pc_oth, sim_lmm_a] con predicciones out-of-fold tipo test, recentrando cada grupo de test sobre su media de etapa 1 y conservando la etiqueta MPD para imagenes identicas a las publicas.

El entrenamiento usa el conjunto MoIQA (2.100 imagenes etiquetadas) y el dataset externo oficial MPD (3.000 imagenes publicas), eliminando de cada pool las imagenes MPD que comparten referencia con MoIQA-train. Los estudiantes ConvNeXt eliminan tambien las 2 referencias MPD presentes en validacion publica; el regresor LoRA y los predictores de componentes eliminan las 2 referencias MPD presentes en test (2.700 imagenes MPD en cada caso). No se usaron etiquetas de validacion ni de test del challenge. Solo se emplearon modelos de pesos abiertos, sin APIs propietarias ni restringidas.

## Capacidades

- Evaluacion de calidad de imagen orientada a maquina (MoIQA) con prediccion de puntuaciones de calidad.
- Inferencia de dominio, tipo de distorsion y severidad a partir de imagenes anonimas.
- Extraccion de caracteristicas visuales con DINOv2-S, CLIP-B/32 y LLaVA-OV-0.5B congelados.
- Regresion sobre caracteristicas multimodales mediante LoRA sobre Qwen2.5-VL-7B-Instruct con cabeza de regresion.
- Simulacion de consenso entre anotadores mediante subtitulos de 13 LMM abiertos y detectores/segmentadores de torchvision.
- Consistencia de QA por grupo mediante preguntas generadas y respondidas por modelos multimodales abiertos.
- Stacking con ridge sobre predicciones out-of-fold y recentrado por grupo.
- No soporta tool calling, agentes ni generacion de texto general: es un artefacto de evaluacion de imagen, no un modelo conversacional.

## Casos de uso

- Verificacion de envios en competiciones: los organizadores pueden reproducir el `submission.tsv` con `101a_export_final_models.py` y comprobar la maxima desviacion de 5,0e-7 atribuible al redondeo a 6 decimales.
- Reproducibilidad de resultados de investigacion: las salidas intermedias en `intermediate/` permiten auditar cada etapa sin reejecutar los modelos grandes, util para revisores y replicas.
- Benchmark de calidad de imagen en produccion: el pipeline base (etapa 1) sirve para puntuar lotes de imagenes con estudiantes ConvNeXt-Tiny ligeros y arboles, sin necesidad del VLM.
- Evaluacion de imagenes generadas por IA: los expertos de dominio AIGI permiten puntuar calidad en el dominio de imagen generada, con enrutado automatico por dominio inferido.
- Analisis de distorsion y severidad: la etapa 0 infiere tipo y severidad de distorsion, util en control de calidad de pipelines de captura o compresion.
- Investigacion en evaluacion sin referencia: las caracteristicas de consenso entre hermanos (etapa 2b) sirven como base para metodos reference-free en nuevos datasets.
- Estudio de consenso entre modelos: la etapa 2c y los subtitulos de 13 LMM permiten analizar acuerdos y discrepancias entre modelos multimodales en tareas de calidad.

## Benchmarks y rendimiento

Resultados del envio puntuado en CodaBench (ID 1052394, fichero `exp94a_within_m13vqa_test.zip`):

| Metrica | Valor |
|---|---|
| PLCC | 0.9342 |
| SRCC | 0.9236 |
| Puntuacion final | 0.9289 |

No se han publicado en la informacion disponible resultados comparativos con otros equipos ni desgloses por subconjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; el componente mayor es Qwen2.5-VL-7B-Instruct, que requiere aproximadamente 14-16 GB en FP16 y en torno a 5-6 GB en cuantizacion de 4 bits, aunque el repositorio no documenta cuantizaciones.
- Los estudiantes ConvNeXt-Tiny y los arboles de la etapa 1 son ligeros y pueden ejecutarse en GPU de consumo; el pipeline completo con los 13 LMM de la etapa 2b exige agregar la VRAM de cada modelo por separado.
- GPU recomendadas: no disponible en la informacion; por el tamano del backbone VLM, se requiere al menos una GPU con 16 GB para el componente LoRA en FP16.
- Cabe en GPU de consumo: los componentes de etapa 1 si; el pipeline completo con todos los LMM probablemente no en una sola GPU de consumo.
- Opciones de despliegue: no documentadas; los pesos se cargan con sklearn (joblib) y PyTorch (.pt), y el repositorio incluye `SHA256SUMS.txt` para verificacion de integridad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros equipos ni artefactos comparables del MoIQA Challenge 2026, y el objeto es un pipeline especifico de competicion mas que un modelo generico con alternativas directas.

## Limitaciones y advertencias

- Es un artefacto de competicion, no un modelo de proposito general: no genera texto, no soporta tool calling ni agentes.
- La licencia es "other"; no se detallan condiciones de uso comercial, por lo que debe consultarse el texto completo antes de cualquier uso en produccion.
- El pipeline depende de multiples checkpoints base con sus propias licencias (Qwen2.5-VL, DINOv2, CLIP, LLaVA, ConvNeXt, entre otros), cuyas condiciones deben respetarse por separado.
- El rendimiento reportado (PLCC 0.9342, SRCC 0.9236) corresponde a un unico conjunto de test del challenge; no hay evidencia de generalizacion a otros dominios o datasets.
- La etapa 0 infiere estructura de test con modelos de sklearn ajustados en los scripts; errores en esa inferencia pueden propagarse al enrutado por dominio y al recentrado por grupo.
- La etapa 2b depende de 13 LMM abiertos y de detectores de torchvision, lo que introduce sensibilidad a versiones y a posibles sesgos de esos modelos.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento multilingue, ya que el artefacto no es un modelo linguistico de uso general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abcdef-higklmn/moiqa2026-net4u-athena
- Backbone VLM: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Backbone ConvNeXt-Tiny (torchvision): no disponible como enlace directo en la informacion
- DINOv2-S: https://huggingface.co/facebook/dinov2-small
- CLIP-B/32: https://huggingface.co/openai/clip-vit-base-patch32
- LLaVA-OV-0.5B: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
- Paper, blog o demo del metodo: no disponible en la informacion proporcionada
