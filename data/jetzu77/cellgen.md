# Jetzu77/CellGen

## Resumen

CellGen es una familia de generadores de imagenes de hematologia de celula unica basados en Flow Matching Diffusion Transformers, desarrollada por Jetzu77 y publicada en Hugging Face bajo licencia Apache 2.0. El modelo no es un LLM: genera y transforma imagenes de microscopia de sangre periferica y medula osea, con capacidad de sintesis de novo, tincion virtual (virtual staining) entre modalidades y fusion de sensores entre distintos microscopios.

Tecnicamente se apoya en una arquitectura SiT (Scalable Interpolant Transformer) con atencion 2D RoPE, QK-Norm, RMSNorm, SwiGLU y representaciones alineadas REPA, entrenada desde cero sobre latentes congelados de FLUX.1 d16 (16 canales, factor de compresion f=8, de 256x256 a 32x32). El checkpoint mas reciente, CellGenOmni v7, tiene 578,8 M de parametros y soporta vistas variables (V en {1,2,3,5}), lo que permite combinar varias modalidades de imagen en una misma generacion.

Su relevancia actual radica en que aborda un cuello de botella real en hematologia digital: la escasez de datos etiquetados y la variabilidad entre instrumentos. Al condicionar por tipo celular, instituto, microscopio, tejido, tincion, tamano de pixel y marcadores de superficie, permite aumentar datasets, normalizar imagenes entre escaneres y generar modalidades ausentes (por ejemplo, Giemsa a partir de campo claro) sin necesidad de tinciones fisicas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Matching Diffusion Transformer (SiT-L/2 y SiT-B/2) con 2D RoPE, QK-Norm, RMSNorm, SwiGLU y REPA |
| Parametros totales | 578,8 M (CellGenOmni v7, v6a, v5a, v4); 465,9 M (v6b); 169,5 M (v3, v2); 131,5 M (v5b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en float32) |
| Idiomas soportados | no disponible (modelo de generacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, solo pesos EMA, sin estado de optimizador) |

## Arquitectura y entrenamiento

CellGen emplea Flow Matching sobre latentes de un VAE congelado derivado de FLUX.1 d16. La red generadora es un Diffusion Transformer tipo SiT con atencion espacial de 2D RoPE, normalizacion QK-Norm y RMSNorm, activaciones SwiGLU y alineacion representacional REPA. La variante CellGenOmni v7 incorpora ademas adaptadores duales SuperBloom-L anti-fuga: un vector CLS global para generacion guiada por morfologia o transferencia entre microscopios, y un adaptador espacial de parches 16x16 con cuello de botella para sintesis con diseno bloqueado.

El entrenamiento se realizo desde cero sobre corpus propietarios de imagenes de hematologia de celula unica: Corpus v2 (282k imagenes, 6 escaneres Giemsa, 27 clases), Corpus v3 (431k imagenes, 8 instrumentos incluyendo S-BIAD452 y Cleanet IFC, 28 clases) y Corpus v4 (588k imagenes). Los modelos se entrenaron entre 20.000 y 60.000 pasos segun la version. No se especifica en la informacion disponible si hubo RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo generativo de imagenes.

La inferencia soporta tres modos mediante classifier-free guidance multi-condicion incremental con ODE de Heun a 30 pasos: `meta` (sintesis de ruido puro condicionada por metadatos), `cls` (anade una referencia CLS global) y `cls_spatial` (anade un adaptador espacial para sintesis con diseno bloqueado).

## Capacidades

- Generacion de imagenes de celulas sanguineas de novo condicionada por metadatos (tipo celular, instituto, microscopio, tejido, tincion, tamano de pixel y marcadores de superficie opcionales).
- Tincion virtual (virtual staining) entre modalidades: por ejemplo, generacion de Giemsa a partir de campo claro, con PSNR reportado de 28,65 dB en el caso 3 a Giemsa de v7.
- Fusion de sensores entre instrumentos: transferencia entre escaneres y normalizacion de dominio.
- Generacion multi-vista con vistas variables V en {1,2,3,5} en CellGenOmni v7, permitiendo combinar varias modalidades en una misma sintesis.
- Inpainting y generacion condicionada por region.
- Estimacion de incertidumbre (K=4 en v7, con correlacion r=0,55).
- Generacion conjunta de-novo de pares de modalidades (BF + Fluor) en los modelos joint v6b y v5b.
- Condicionamiento por marcadores de superficie (vocabulario canonico de 12 marcadores en `ontology.json`).
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente generativo de imagenes.

## Casos de uso

- Aumento de datasets de hematologia: generar imagenes sinteticas etiquetadas de celulas sanguineas para entrenar clasificadores cuando faltan clases raras, usando el modo `meta` con condicionamiento por tipo celular y marcadores.
- Tincion virtual en laboratorio: sustituir tinciones fisicas costosas o lentas generando Giemsa a partir de imagenes de campo claro, con PSNR de 28,65 dB reportado en v7.
- Normalizacion entre escaneres: transferir imagenes de un microscopio a otro mediante el modo `cls` para reducir la variabilidad entre instrumentos en estudios multicentricos.
- Generacion de modalidades ausentes en biobancos: completar paneles de imagenes donde falta una tincion o un canal de fluorescencia usando los modelos joint v6b/v5b.
- Validacion de pipelines de analisis: crear imagenes sinteticas con incertidumbre cuantificada (K=4 en v7) para probar la robustez de algoritmos de segmentacion y conteo celular.
- Inpainting de artefactos: reconstruir regiones danadas o con artefactos de preparacion en imagenes historicas de microscopia.
- Investigacion en morfologia celular: sintetizar celulas con morfologia controlada via adaptador CLS para estudiar relaciones morfologia-marcador.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a metricas generativas (FID, FDBD, CAS, PSNR, SSIM, correlacion r) sobre los corpus de evaluacion, no a benchmarks de LLM.

| Modelo | Backbone | Params | FID (meta) | FDBD | CAS | Scanner acc | Notas |
|---|---|---:|---:|---:|---:|---:|---|
| CellGenOmni v7 | SiT-L/2 | 578,8 M | 20,05 | 133,0 (V=2 test) | 92,7% | 99,9% | 16/16 modalidades al 100%; PSNR 22,01 dB; 3 a Giemsa 28,65 dB |
| upgraded_multimodal_v6a | SiT-L/2 | 578,8 M | 20,58 | 197,7 | 91,6% | no disponible | 12-mk r=0,535 |
| joint_multichannel_v6b | Joint SiT-L/2 | 465,9 M | no disponible | 160,2 | no disponible | no disponible | 7 tareas virtual staining, r medio 0,835, PSNR 21,85 dB, SSIM 0,599 |
| upgraded_multimodal_v5a | SiT-L/2 | 578,8 M | 22,18 | 217,7 | 90,6% | no disponible | 12-mk r=0,479 |
| joint_multichannel_v5b | Joint SiT-B/2 | 131,5 M | no disponible | no disponible | no disponible | no disponible | 7 tareas, r medio 0,748, PSNR 18,89 dB, SSIM 0,465 |
| upgraded_sitL_v4 | SiT-L/2 | 578,7 M | 23,83 | 387,4/188,0 | 86,6% | 99,85% | 11-mk r=0,531 |
| upgraded_markers_v3 | SiT-B/2 | 169,5 M | 29,22 | 464,2/288,0 | 75,0% | 99,27% | 11-mk r=0,484 |
| upgraded_dual_v2 | SiT-B/2 | 169,5 M | 30,24 | 507,6/360,2 | 85,3% | 99,71% | Evaluado en Corpus v2 |

Techo de referencia en Corpus v3 real: CAS 87,9%, precision de escaner 99,60%, Ridge medio de 11 marcadores r=0,491. El modelo upgraded_sitL_v4 alcanza el 108,1% de ese techo Ridge.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa, un checkpoint de 578,8 M de parametros en float32 ocupa aproximadamente 2,3 GB solo en pesos; con activaciones y latentes de FLUX.1 d16 el consumo real sera mayor, pero no se ha publicado una cifra oficial.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 8-12 GB de VRAM deberia poder cargar los checkpoints en float32; las variantes SiT-B/2 (131,5 M y 169,5 M) son las mas ligeras.
- Cabe en GPU de consumo: probablemente si en RTX 3090/4090 y gamas con 16-24 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: el modelo se distribuye como safetensors cargables con `safetensors.torch.load_file` y clases Python del repositorio `Jetzu/CellGen` (`CellGenOmni`, `CellGenUpgraded`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagenes.
- Latencia y throughput: no disponible. La inferencia usa ODE de Heun a 30 pasos, lo que da una referencia del coste computacional por muestra.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparativas con otras familias de generacion de imagenes de microscopia (por ejemplo, modelos de virtual staining o difusion para histologia), por lo que la comparativa se limita a las variantes internas de la propia familia CellGen:

| Modelo | Params | Vista | FID (meta) | Licencia |
|---|---:|---|---:|---|
| CellGenOmni v7 | 578,8 M | V en {1,2,3,5} | 20,05 | Apache 2.0 |
| upgraded_multimodal_v6a | 578,8 M | 1 | 20,58 | Apache 2.0 |
| upgraded_sitL_v4 | 578,7 M | 1 | 23,83 | Apache 2.0 |
| upgraded_markers_v3 | 169,5 M | 1 | 29,22 | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena sobre corpus concreto (Corpus v2/v3/v4) con un numero limitado de institutos, escaneres y clases (27-28 clases etiquetadas); puede reproducir sesgos de esos datos y degradarse en instrumentos o tejidos no representados.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir morfologias celulares plausibles pero no reales; no debe usarse como sustituto de diagnostico clinico sin validacion.
- Limitaciones de contexto o idioma: no aplica en el sentido de LLM, pero el condicionamiento depende de un vocabulario cerrado (`ontology.json`) de tipos celulares, institutos, microscopios, tejidos, tinciones y 12 marcadores; fuera de ese vocabulario el modelo no puede condicionar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se apoya en latentes de FLUX.1 d16, cuya licencia original puede imponer condiciones adicionales que deben verificarse antes de un despliegue comercial.
- Caveats para produccion: los checkpoints son solo pesos EMA en float32 sin estado de optimizador; no se publican cuantizaciones oficiales, no hay pipeline de Hugging Face declarado y el repositorio ocupa 13 GB, lo que exige planificar el almacenamiento y la carga. La evaluacion se ha hecho sobre corpus propietarios, por lo que la generalizacion a datos externos no esta garantizada.
- No dispone de documentacion sobre latencia, throughput ni requisitos de VRAM medidos, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/Jetzu77/CellGen
- Repositorio de codigo: https://github.com/Jetzu/CellGen
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
