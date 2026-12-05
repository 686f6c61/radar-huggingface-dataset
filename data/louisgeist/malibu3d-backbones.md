# LouisGeist/MALiBU3D-backbones

## Resumen

MALiBU3D-backbones es una coleccion de siete checkpoints de backbones para segmentacion semantica de nubes de puntos LiDAR aereo, publicados por LouisGeist como artefactos de acompanamiento del benchmark MALiBU3D (*A Multitask Aerial LiDAR Benchmark for Large-Scale 3D Scene Understanding*). No es un modelo generativo ni un LLM: son redes de segmentacion 3D entrenadas con un fork de Pointcept sobre datos LiDAR aereos de Francia, pensadas para evaluar transferencia de representaciones en escenarios geoespaciales a gran escala.

El repositorio agrupa seis modelos multitarea completamente supervisados (Sonata, LitePT-B, Point Transformer V3, SpUNet, KPConvX-Base y Volt-S) mas un encoder Sonata preentrenado de forma auto-supervisada sin cabezas de tarea. Cada checkpoint multitarea incluye un backbone y las cabezas de ocho objetivos simultaneos: segmentacion de cobertura del suelo, forestal 2D, elevacion, tipo de habitat, regimen de humedad, quimica del suelo, zona bioclimatica y red viaria. Los tamanos van de 13,6 M a 124,8 M de parametros y el repositorio ocupa 1,6 GB.

La relevancia es doble: por un lado, ofrece una comparativa controlada de arquitecturas dispares (basadas en voxel, en puntos y en transformers con atencion serializada) bajo un mismo protocolo multitarea; por otro, el checkpoint auto-supervisado permite hacer *linear probing* con backbone congelado en dominios externos (DALES, H3D, ECLAIR, OpenGF, PureForest), lo que lo convierte en una referencia util para investigacion en representaciones 3D y en teledeteccion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: Sonata (Point Transformer V3m2), LitePT-B, Point Transformer V3, SpUNet, KPConvX-Base, Volt-S; todas redes de segmentacion de nubes de puntos 3D |
| Parametros totales | 13,6 M (KPConvX-Base) a 124,8 M (Sonata FT); encoder Sonata preentrenado: 108,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el equivalente es el numero de puntos por escena, no documentado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | etalab-2.0 (Open Licence 2.0 / Licence Ouverte 2.0) |
| Formato de pesos | `model.pth` (tensores PyTorch, compatible con `torch.load(..., weights_only=True)`), mas `meta.json` y `SHA256SUMS` |

Desglose por checkpoint:

| Carpeta | Backbone | Parametros | Entrenamiento | Val mIoU | Test mIoU | Tamano |
|---|---|---|---|---|---|---|
| `sonata-ft/` | Sonata (PT-v3m2) | 124,8 M | fine-tuning multitarea de `sonata-pretrained` | 72,1 | 71,6 | 499 MB |
| `litept-b/` | LitePT-B | 45,1 M | supervisado multitarea desde cero | 70,0 | 71,5 | 181 MB |
| `ptv3/` | Point Transformer V3 | 46,2 M | supervisado multitarea desde cero | 67,3 | 67,5 | 185 MB |
| `spunet/` | SpUNet | 42,3 M | supervisado multitarea desde cero | 68,8 | 68,4 | 169 MB |
| `kpconvx/` | KPConvX-Base | 13,6 M | supervisado multitarea desde cero | 67,9 | 66,7 | 55 MB |
| `volt-s/` | Volt-S | 23,7 M | supervisado multitarea + destilacion desde profesor SpUNet (pesos EMA) | 69,6 | 68,2 | 95 MB |
| `sonata-pretrained/` | Sonata (encoder PT-v3m2) | 108,5 M | auto-supervisado en MALiBU3D (epoca 140), sin cabezas | – | – | 434 MB |

## Arquitectura y entrenamiento

El conjunto cubre familias arquitectonicas distintas dentro del paradigma de segmentacion de nubes de puntos. Sonata y Point Transformer V3 emplean transformers con atencion serializada sobre puntos (PT-v3m2 en el caso de Sonata), lo que reduce el coste cuadratico de la atencion y permite procesar escenas grandes. LitePT-B es una variante ligera de transformer de puntos. SpUNet es una U-Net dispersa sobre vóxeles; KPConvX-Base usa convoluciones en puntos con kernels deformables; Volt-S es una arquitectura compacta que en este repositorio se entrena con destilacion de conocimiento desde un profesor SpUNet (se conservan los pesos EMA usados en validacion y test, y el profesor y la cabeza de destilacion se descartan, por lo que debe construirse con `model.teacher=None`).

El entrenamiento se realizo con un fork de Pointcept (`github.com/louisgeist/malibu3d`) sobre el dataset MALiBU3D de LiDAR aereo frances. Los seis modelos multitarea se entrenan de forma supervisada con ocho cabezas simultaneas; solo Sonata parte de un encoder preentrenado de forma auto-supervisada (epoca 140) sobre el propio dataset, mientras que el resto se entrena desde cero. El checkpoint `sonata-pretrained` contiene unicamente el backbone estudiante, descartando profesor y cabezas de enmascaramiento, e incluye los valores aprendidos que sustituyen a las entradas enmascaradas de color e intensidad (`color_mask_value`, `strength_mask_value`). No se documentan en la model card el volumen de tokens, la composicion detallada del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Segmentacion semantica de nubes de puntos LiDAR aereo con ocho objetivos simultaneos: `segment` (cobertura del suelo), `forest_2d`, `elevation`, `nathab_habitat_type`, `nathab_moisture_regime`, `nathab_soil_chemistry`, `nathab_bioclimatic_zone` y `network`.
- Extraccion de representaciones con backbone congelado para *linear probing* y evaluacion de transferencia entre dominios (DALES, H3D, ECLAIR, OpenGF, PureForest).
- Preentrenamiento auto-supervisado disponible como encoder independiente (Sonata, 108,5 M) para inicializar tareas posteriores.
- Inferencia sobre nubes de puntos a gran escala de escenas aereas, con soporte para `spconv` y `flash-attn` en las variantes LitePT, PTv3, Sonata y Volt.
- Carga estricta de pesos (`load_state_dict` con coincidencia completa de claves) y verificacion de integridad mediante `SHA256SUMS`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo y no linguistico.

## Casos de uso

- Cartografia de cobertura del suelo a escala nacional: usar la cabeza `segment` para clasificar cada punto LiDAR en clases de ocupacion del suelo, aprovechando que el modelo fue entrenado sobre datos franceses y que la licencia Etalab permite reutilizacion administrativa.
- Inventario forestal: la cabeza `forest_2d` permite derivar metricas de masa forestal a partir de vuelos LiDAR, integrable en pipelines de inventario y seguimiento de cubierta arborea.
- Modelos digitales de elevacion: la cabeza `elevation` produce estimaciones de altura por punto que pueden alimentar la generacion de MDT/MDS en flujos GIS.
- Caracterizacion de habitats naturales: las cabezas `nathab_habitat_type`, `nathab_moisture_regime`, `nathab_soil_chemistry` y `nathab_bioclimatic_zone` permiten clasificar habitats segun el marco Natura 2000 y derivar indicadores ecologicos sin etiquetado manual.
- Inventario de infraestructuras viarias: la cabeza `network` extrae la red de vias a partir de la nube de puntos, util para actualizacion de bases de datos de carreteras y analisis de accesibilidad.
- Investigacion en representaciones 3D: emplear `sonata-pretrained` con backbone congelado y *linear probing* para comparar la transferibilidad de representaciones entre dominios LiDAR aereos distintos (DALES, H3D, ECLAIR, OpenGF, PureForest).
- Seleccion de arquitectura en produccion: los checkpoints permiten comparar coste y precision (por ejemplo, KPConvX-Base con 13,6 M y 66,7 mIoU frente a Sonata con 124,8 M y 71,6 mIoU) para decidir el compromiso entre recursos y exactitud.
- Destilacion y compresion de modelos: Volt-S sirve como referencia de un modelo compacto (23,7 M) destilado de un profesor SpUNet, replicable para desplegar segmentadores ligeros en entornos con recursos limitados.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los mIoU sobre la tarea de cobertura del suelo del benchmark MALiBU3D:

| Modelo | Parametros | Val mIoU | Test mIoU |
|---|---|---|---|
| Sonata (PT-v3m2) fine-tuned | 124,8 M | 72,1 | 71,6 |
| LitePT-B | 45,1 M | 70,0 | 71,5 |
| Volt-S (destilado) | 23,7 M | 69,6 | 68,2 |
| SpUNet | 42,3 M | 68,8 | 68,4 |
| KPConvX-Base | 13,6 M | 67,9 | 66,7 |
| Point Transformer V3 | 46,2 M | 67,3 | 67,5 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de vision 3D (mIoU por clase, OA, mAcc) ni comparaciones numericas con modelos externos; la model card remite al paper, cuyo enlace arXiv figura como `TODO`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa por tamano de pesos, KPConvX-Base (55 MB) y Volt-S (95 MB) caben holgadamente en cualquier GPU consumer; Sonata FT (499 MB) y Sonata preentrenado (434 MB) requieren mas memoria por las activaciones de atencion sobre puntos.
- GPU recomendadas: no especificadas en la model card. Por dependencias (`flash-attn`), las variantes LitePT, PTv3, Sonata y Volt se benefician de GPU NVIDIA Ampere o superior (A100, H100, RTX 30/40); KPConvX y SpUNet no requieren `flash-attn`.
- GPU consumer: los checkpoints mas pequenos (KPConvX-Base, Volt-S, SpUNet) son plausibles en GPU consumer; el limite real lo marca el numero de puntos por escena, no el tamano del modelo.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje). El despliegue se realiza via Pointcept (`build_model` + `load_state_dict`), con `spconv` y `flash-attn` como dependencias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mIoU (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sonata FT (este repo) | 124,8 M | no aplica | 71,6 | etalab-2.0 | Hugging Face |
| LitePT-B (este repo) | 45,1 M | no aplica | 71,5 | etalab-2.0 | Hugging Face |
| Point Transformer V3 (este repo) | 46,2 M | no aplica | 67,5 | etalab-2.0 | Hugging Face |
| KPConvX-Base (este repo) | 13,6 M | no aplica | 66,7 | etalab-2.0 | Hugging Face |

La comparacion con backbones de terceros (por ejemplo, versiones originales de PTv3, KPConvX o Sonata entrenadas en otros datasets) no esta disponible en la informacion proporcionada: los resultados de esta tabla corresponden exclusivamente a los checkpoints de este repositorio evaluados sobre MALiBU3D, por lo que no son directamente comparables con cifras publicadas en otros benchmarks.

## Limitaciones y advertencias

- Dominio restringido: entrenados sobre LiDAR aereo de Francia (MALiBU3D); el rendimiento en otras regiones, sensores o densidades de puntos puede degradarse y requiere validacion previa.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el riesgo de predicciones erroneas con alta confianza en clases poco representadas o en escenas fuera de distribucion.
- Sesgos: no documentados en la model card; la cobertura geografica francesa del dataset implica un sesgo geografico y de sensores inherente.
- Restricciones de licencia: Etalab 2.0 permite reutilizacion, incluido uso comercial, siempre que se atribuya la fuente; es obligatorio conservar la atribucion.
- Dependencias fragiles: requiere el fork especifico de Pointcept, `spconv` y `flash-attn` (en LitePT, PTv3, Sonata y Volt), lo que complica la reproducibilidad en entornos distintos.
- Carga no estandar en dos checkpoints: `volt-s` debe construirse con `model.teacher=None` y `sonata-pretrained` solo contiene el backbone estudiante, sin cabezas de tarea; usarlos con las configuraciones por defecto sin ajustar puede fallar.
- El paper no esta disponible publicamente (el enlace arXiv figura como `TODO`), lo que limita la verificacion de metodologia y resultados completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LouisGeist/MALiBU3D-backbones
- Dataset MALiBU3D: https://huggingface.co/datasets/LouisGeist/MALiBU3D
- Repositorio Pointcept fork: https://github.com/louisgeist/malibu3d
- Pointcept original: https://github.com/Pointcept/Pointcept
- Licencia Etalab 2.0: https://www.etalab.gouv.fr/licence-ouverte-open-licence/
- Texto completo de la licencia: https://huggingface.co/LouisGeist/MALiBU3D-backbones/blob/main/LICENSE
- Paper: no disponible (marcado como `TODO: arXiv` en la model card)
