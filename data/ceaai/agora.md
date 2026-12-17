# CEAai/AGORA

## Resumen

AGORA (Actor-centric Graph Organization for Relational Activities) es un modelo de vision por computador desarrollado por CEAai (CEA-LIST) que aborda la deteccion de actividades grupales e interacciones no verbales en video. A diferencia de los modelos de accion individual, AGORA modela las relaciones entre actores mediante una organizacion en grafo centrada en el actor, lo que permite razonar sobre actividades colectivas y personas atipicas dentro de un grupo. El modelo se apoya en el backbone DINOv2 para extraer representaciones visuales.

El modelo se publica como un conjunto de checkpoints para dos tareas: deteccion de interacciones no verbales (NVI-DET) y analisis de actividades de cafeteria (Cafe), con variantes de vista y de lugar. La contribucion ha sido aceptada en WACV 2027 y el articulo esta disponible en arXiv (2612.11009). Es relevante para desarrolladores e investigadores que necesitan analizar comportamiento social y dinamicas de grupo en video, un campo con aplicaciones en vigilancia, analitica de espacios publicos y estudios de interaccion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 con organizacion en grafo centrada en el actor (detalles completos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | CeCILL 2.1 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

AGORA se construye sobre el backbone DINOv2 y propone una representacion en grafo centrada en el actor para modelar relaciones entre personas dentro de una escena. La idea central es organizar las interacciones no verbales y las actividades grupales como un grafo donde los nodos son actores y las aristas capturan relaciones espaciales y de interaccion. Esta formulacion permite detectar tanto la actividad colectiva del grupo como identificar actores atipicos (outliers) que se desvian del comportamiento del grupo.

El modelo se evalua en dos datasets: NVI-DET (deteccion de interacciones no verbales) y Cafe (analisis de actividades en entornos de cafeteria). Se publican checkpoints especificos para cada tarea y variante: `agora_nvi_det.pt` para NVI-DET, y `agora_cafe_view.pt` y `agora_cafe_place.pt` para Cafe en configuraciones de vista y de lugar. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Deteccion de interacciones no verbales (NVI-DET) entre personas en video.
- Deteccion de actividades grupales en entornos de cafeteria (tarea Cafe).
- Identificacion de actores atipicos (outliers) dentro de un grupo mediante metrica Outlier mIoU.
- Modelado de relaciones entre actores mediante grafo centrado en el actor.
- Analisis de escenas con multiples personas y dinamicas sociales.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo de vision puro).
- No se menciona soporte de thinking mode, audio ni otras modalidades.

## Casos de uso

- Analisis de interacciones sociales en espacios publicos: el modelo puede detectar interacciones no verbales entre personas en video, util para estudios de comportamiento y analitica de espacios como cafeterias o areas comunes.
- Vigilancia inteligente y seguridad: identificacion de actividades grupales y actores atipicos permite detectar comportamientos anomalos o situaciones que se desvian del patron normal del grupo.
- Analitica de retail y hosteleria: la variante Cafe permite analizar actividades de grupos en entornos de cafeteria, util para optimizar disposicion de espacios y flujo de clientes.
- Investigacion en ciencias sociales y etologia humana: el modelo ofrece metricas cuantitativas (mR@K, AR, mAP, mIoU) para estudiar dinamicas de grupo en video de forma automatizada.
- Sistemas de asistencia en entornos colaborativos: deteccion de interacciones no verbales puede alimentar sistemas que adaptan el entorno (iluminacion, musica, atencion) segun la actividad del grupo.
- Evaluacion de espacios arquitectonicos: la variante place permite analizar como se organizan las actividades grupales en funcion del lugar, util en estudios de diseno de espacios.
- Deteccion de exclusion social o aislamiento: la capacidad de identificar outliers en un grupo puede aplicarse a detectar personas que no participan en la actividad colectiva.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Tarea | Checkpoint | Split | Metrica | Valor |
|---|---|---|---|---|
| NVI-DET | `nvi/agora_nvi_det.pt` | val | mR@25 | 70.01 |
| NVI-DET | `nvi/agora_nvi_det.pt` | val | mR@50 | 85.18 |
| NVI-DET | `nvi/agora_nvi_det.pt` | val | mR@100 | 94.15 |
| NVI-DET | `nvi/agora_nvi_det.pt` | val | AR | 83.11 |
| NVI-DET | `nvi/agora_nvi_det.pt` | test | mR@25 | 68.75 |
| NVI-DET | `nvi/agora_nvi_det.pt` | test | mR@50 | 88.31 |
| NVI-DET | `nvi/agora_nvi_det.pt` | test | mR@100 | 95.36 |
| NVI-DET | `nvi/agora_nvi_det.pt` | test | AR | 84.14 |
| Cafe | `cafe/agora_cafe_view.pt` | view | Group mAP@1.0 | 34.26 |
| Cafe | `cafe/agora_cafe_view.pt` | view | Group mAP@0.5 | 46.10 |
| Cafe | `cafe/agora_cafe_view.pt` | view | Outlier mIoU | 74.76 |
| Cafe | `cafe/agora_cafe_place.pt` | place | Group mAP@1.0 | 31.76 |
| Cafe | `cafe/agora_cafe_place.pt` | place | Group mAP@0.5 | 43.10 |
| Cafe | `cafe/agora_cafe_place.pt` | place | Outlier mIoU | 72.19 |

No se proporcionan comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0.1 GB, lo que sugiere checkpoints ligeros compatibles con GPU de consumo, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. Al estar basado en DINOv2, es probable que funcione en GPU consumer (RTX 3060 o superiores), pero no se confirma en la informacion.
- Cabe en consumer GPU: probablemente si, dado el tamano del repo (0.1 GB), aunque no se confirma.
- Opciones de despliegue: el modelo se usa via PyTorch con el codigo del repositorio GitHub de CEA-LIST/AGORA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. AGORA aborda una tarea especifica (deteccion de actividades grupales e interacciones no verbales) sobre datasets concretos (NVI-DET y Cafe), y la model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGORA (CEAai) | no disponible | no aplica (vision) | ver tabla de benchmarks | CeCILL 2.1 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada. Al entrenarse sobre datasets especificos (NVI-DET y Cafe), el modelo puede heredar sesgos de esos datasets en cuanto a demografia, entornos y tipos de interaccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en detecciones falsas positivas o clasificaciones erroneas de actividades e interacciones.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). La generalizacion a dominios distintos de los datasets de entrenamiento no esta documentada.
- Restricciones de licencia: CeCILL 2.1 es una licencia copyleft compatible con GPL, con obligaciones de distribucion de codigo fuente y atribucion. Es importante revisar los terminos antes de uso comercial. Ademas, los datasets de entrenamiento (NVI-DET y Cafe) mantienen sus propios terminos, lo que puede imponer restricciones adicionales al uso de los checkpoints.
- Caveats para produccion: el modelo se distribuye como checkpoints de investigacion (WACV 2027) sin pipeline de inferencia empaquetado; requiere integrar el codigo del repositorio GitHub. No hay garantias de soporte ni mantenimiento. La licencia copyleft puede ser incompatible con productos propietarios.

## Enlaces

- Hugging Face: https://huggingface.co/CEAai/AGORA
- arXiv: https://arxiv.org/abs/2612.11009
- GitHub (codigo, entrenamiento y evaluacion): https://github.com/CEA-LIST/AGORA
- Dataset NVI-DET: https://github.com/weijianan1/NVI
- Dataset Cafe: https://dk-kim.github.io/CAFE/
- Licencia CeCILL 2.1: archivo LICENSE en el repositorio de Hugging Face
