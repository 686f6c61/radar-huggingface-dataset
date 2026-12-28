# mr-radix/Palimpscan-model

## Resumen

Palimpscan es un conjunto de checkpoints de visión por computador desarrollados por mr-radix para la detección de estructuras de impacto circulares en modelos digitales de elevación (DEM). El repositorio agrupa 18 artefactos: una mezcla congelada de DINOv3 y TabPFN (`palimpscan_v0.3_dinov3_tabpfn_frozen.joblib`) junto con una batería de redes entrenadas en PyTorch (Attention U-Net, ConvNeXt-ASPP, CNN polar de 6 canales, ConvNeXt-ASPP cartesiano de 6 canales, redes con armónicos radiales, pirámide GeM equivariante a escala y un híbrido Conv-ViT).

El enfoque técnico es una transferencia de aprendizaje con conciencia de erosión: parte de un preentrenamiento en cráteres lunares (SLDEM2015) y lo adapta a estructuras de impacto terrestres mediante fine-tuning directo, aumento con erosión simulada, LoRA de rango 8 y 16, y cabezas con pérdida focal. Opera sobre teselas de 256×256 píxeles a 60 m/píxel, es decir, 15,36 km × 15,36 km por tesela, usando Copernicus DEM GLO-30 como capa de elevación terrestre.

Es relevante ahora porque demuestra una cadena completa de transferencia dominio-lunar a dominio-terrestre con evaluación calibrada (ECE, Brier, NLL) y presupuestos de falsos positivos explícitos (Recall@FP5), además de documentar de forma transparente sus modos de fallo. El autor restringe explícitamente el uso a cribado de investigación: las salidas son candidatos no verificados y no confirman origen de impacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble heterogeneo de redes convolucionales y vision transformers: Attention U-Net, ConvNeXt-ASPP, CNN polar de 6 canales, ConvNeXt-ASPP cartesiano de 6 canales, red de armonicos radiales, piramide GeM equivariante a escala, hibrido Conv-ViT, y mezcla congelada DINOv3 + TabPFN |
| Parametros totales | no disponible (el repositorio ocupa 0,5 GB con 18 checkpoints; el recuento por modelo no se publica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica como contexto de texto; ventana de entrada de 256×256 pixeles a 60 m/px (15,36 km × 15,36 km por tesela) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (codigo y pesos entrenados; las licencias de las capas de elevacion subyacentes permanecen con sus proveedores) |
| Formato de pesos | PyTorch (`.pt`) para las redes; joblib (`.joblib`) para la mezcla congelada DINOv3 + TabPFN |

## Arquitectura y entrenamiento

El repositorio combina dos familias. Por un lado, un ensemble de segmentacion y clasificacion sobre teselas DEM con varias arquitecturas: Attention U-Net (`E11`, `E12`), ConvNeXt-ASPP (`E11`, `E12`, `E17`, `E18`), una CNN de 6 canales en representacion polar (`E16`) y otra en representacion cartesiana (`E17`), una red de armonicos radiales (`E20`), una piramide GeM equivariante a escala (`E23`) y un hibrido Conv-ViT (`E26`). Por otro, una mezcla congelada que combina caracteristicas de DINOv3 con un clasificador TabPFN y un umbral congelado de `0.448446`.

El entrenamiento sigue una cadena de transferencia desde lo lunar a lo terrestre. El punto de partida es `lunar_pretrain_unet_E4`, preentrenado con SLDEM2015. Sobre esa base se aplican distintas estrategias: fine-tuning directo en Tierra (`E5`), fine-tuning con erosión simulada (`E6`) y con erosión simulada balanceada (`E6b`), adaptacion con LoRA de rango 8 (`E7`) y rango 16 (`E7b`), y una cabeza de cráter con pérdida focal (`E8`). Las fases posteriores (11 a 14) incorporan los modelos puramente de visión por computador y los ensembles. La evaluacion reporta metricas de calibracion (ECE, NLL, Brier) ademas de recuperacion y precision media, lo que indica que el autor trato la calibracion como criterio de seleccion, no solo el rendimiento bruto.

## Capacidades

- Deteccion de caracteristicas topograficas circulares candidatas a estructura de impacto en teselas DEM de 60 m/px.
- Clasificacion binaria por tesela con puntuacion calibrada y umbral congelado (`0.448446` en la mezcla v0.3).
- Segmentacion por red U-Net con cabeza dedicada a cráteres y perdida focal (`E8`).
- Representaciones alternativas de la entrada: polar de 6 canales y cartesiana de 6 canales, utiles para geometrias radiales.
- Modelos equivariantes a escala (piramide GeM) para robustez frente a variacion de tamano del crater.
- Transferencia de dominio desde cráteres lunares (SLDEM2015) a estructuras terrestres con erosión simulada.
- Adaptacion eficiente con LoRA (rango 8 y 16).
- Mezcla multimodal tabular/vision con DINOv3 + TabPFN y umbral congelado.
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas, tool calling, capacidades de agente, audio ni vision generalista fuera del dominio DEM.

## Casos de uso

- Cribado de investigacion de teselas DEM: el modelo puntua teselas de 15,36 km × 15,36 km y prioriza las de mayor probabilidad para revision geologica experta, reduciendo el volumen de inspeccion manual.
- Priorizacion de candidatos en bases de datos regionales: aplicar el ensemble sobre catálogos DEM de una region concreta y ordenar por puntuacion calibrada para asignar esfuerzo de campo o fotointerpretacion.
- Estudio de casos ciegos en zonas poco exploradas: el autor documenta un caso de estudio en India (`dhala` 0,9192, `lonar` 0,9698, `ramgarh` 0,8623) que ilustra el uso como cribado previo a validacion experta.
- Investigacion sobre transferencia de dominio: el repositorio sirve como banco reproducible de comparacion entre fine-tuning directo, erosión simulada y LoRA para tareas de deteccion en teledeteccion.
- Control de calidad de capas de elevacion: las puntuaciones y la calibracion (ECE, Brier) permiten usar el modelo como detector de artefactos circulares en mosaicos DSM.
- Evaluacion de calibracion en modelos geoespaciales: los JSON de metricas bajo `metrics/` permiten reproducir analisis de Recall@FP5, AP y calibracion por presupuesto de falsos positivos.
- Docencia y prototipado en ciencias planetarias: los checkpoints lunares (`E4`) y terrestres permiten experimentar con la cadena completa sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados de la mezcla `palimpscan-v0.3-dinov3-tabpfn-blend` (`metrics/stage4_final_results.json`):

| Split | Recall@FP5 (IC 95%) | AP (IC 95%) | ROC-AUC | ECE | NLL | Brier |
|---|---|---|---|---|---|---|
| Resumen CV de 5 semillas | 0,6979 [0,6042; 0,7917] (4,44 FP/10k km²) | 0,8798 [0,8219; 0,9223] | 0,8414 | 0,0831 | 0,4798 | 0,1561 |
| Test holdout no tocado (n=24 pos, n=18 neg) | 0,6250 [0,4167; 0,8333] (2,35 FP/10k km² con presupuesto FP5; 4,71 FP/10k km² con umbral congelado 0,448446) | 0,8811 [0,7597; 0,9548] | 0,7963 | 0,1501 | 0,5173 | 0,1732 |

Baselines globales terrestres anteriores (n=24 pos, n=34 neg):

| Modelo | Recall@FP5 (IC 95%) | AP | ECE | NLL |
|---|---|---|---|---|
| E15b_val_stacker_convnext | 0,667 [0,458; 0,833] | 0,842 | 0,125 | 0,608 |
| E10_phase8_hardneg_retrain | 0,625 [0,417; 0,792] | 0,858 | 0,181 | 0,619 |
| E24_pure_cv_best_ensemble | 0,458 [0,250; 0,667] | 0,826 | no disponible | no disponible |
| E17_cartesian_6ch_convnext | 0,417 [0,208; 0,625] | 0,793 | 0,040 | no disponible |
| E6b_earth_erosion_balanced | 0,250 [0,083; 0,417] | 0,688 | no disponible | no disponible |

Caso de estudio ciego en India (n=3, no es una estadistica): `dhala` (11,0 km) 0,9192; `lonar` (1,83 km) 0,9698; `ramgarh` (3,0 km) 0,8623, todos detectados con etiqueta `unverified_case_study_no_expert_mode`.

Nota del autor: el recall sobre Earth Impact Database refleja solo estructuras conocidas, descubiertas y bien conservadas, con sesgo de seleccion; Copernicus GLO-30 es un modelo de superficie digital que incluye dosel vegetal y edificios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 0,5 GB con 18 checkpoints, lo que sugiere que la inferencia individual de cada red cabe en GPU de consumo, aunque no se publican cifras por modelo.
- GPU recomendadas: no disponibles; al tratarse de teselas de 256×256 píxeles, el requisito de memoria por tesela es acotado.
- Cabe en GPU de consumo: previsiblemente si (las arquitecturas son CNN y ConvNeXt-ASPP sobre teselas pequeñas), pero el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: los pesos son PyTorch (`.pt`) y joblib (`.joblib`). No hay informacion sobre exportacion a ONNX, TensorRT, GGUF, vLLM, llama.cpp, Ollama o TGI; estos formatos no son aplicables o no estan documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Recall@FP5 | AP | Licencia |
|---|---|---|---|---|---|
| Palimpscan v0.3 (DINOv3 + TabPFN) | Ensemble + modelo tabular | DEM 60 m/px, tesela 256×256 | 0,6979 (CV 5 semillas); 0,6250 (holdout) | 0,8798 (CV); 0,8811 (holdout) | Apache 2.0 |
| Palimpscan E17 ConvNeXt-ASPP 6ch (CV puro) | CNN | DEM 60 m/px | 0,417 [0,208; 0,625] | 0,793 | Apache 2.0 |
| Palimpscan E6b erosion balanced | U-Net + erosión simulada | DEM 60 m/px | 0,250 [0,083; 0,417] | 0,688 | Apache 2.0 |
| Alternativas externas de deteccion de crateres | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio repositorio.

## Limitaciones y advertencias

- Las salidas son candidatos no verificados ("unverified circular features"): el modelo no confirma el origen de impacto ni permite reclamar descubrimientos; requiere evidencia geologica fisica y revision experta.
- Craters pequenos (menos de 0,2 km) caen por debajo del limite de Nyquist a 60 m/px.
- Craters muy grandes (mas de 30 km, como Siljan con 52 km) exceden el campo de vision de la tesela de 15,36 km.
- Los craters rellenos de lago presentan superficies DSM planas que atenuan el relieve anillo-fondo.
- 33 de cada 100 parches positivos terrestres muestreados contienen huecos nodata en costa o lagos (`mean_valid_pixel_frac = 0.9078`).
- Sesgo de seleccion: la base de datos de impactos terrestres solo contiene estructuras descubiertas y mayoritariamente bien conservadas.
- Copernicus GLO-30 es un modelo de superficie (DSM) con dosel vegetal y edificios, lo que introduce ruido no presente en un DEM desnudo.
- El holdout no tocado es muy pequeno (n=24 positivos, n=18 negativos), con intervalos de confianza amplios (Recall@FP5 entre 0,4167 y 0,8333); el caso de estudio de India tiene n=3 y no es una estadistica.
- Fuera de alcance: deteccion solo optica y redistribucion comercial de capas de elevacion no comerciales.
- La licencia Apache 2.0 cubre codigo y pesos, pero las licencias de Copernicus DEM (ESA/Airbus) y SLDEM2015 (NASA PDS, Barker et al. 2016) permanecen con sus proveedores y condicionan el uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no ha pasado revision por pares ni revision experta (modo "NO-EXPERT MODE, PEER TRIAGE ONLY").

## Enlaces

- Hugging Face (modelo): https://huggingface.co/mr-radix/Palimpscan-model
- Repositorio de codigo fuente: Palimpscan repository (`src/palimpscan/`), referencia citada en la model card sin URL directa disponible
- Dataset acompanante: repositorio de dataset en Hugging Face vinculado (`data/processed/` y `catalogs/`), referencia citada sin URL directa disponible
- Copernicus DEM GLO-30: ESA/Airbus, datum vertical EGM2008, licencia Copernicus DEM
- SLDEM2015: Barker et al. (2016), NASA PDS
- No se han encontrado papers, blogs ni demos con URL directa en la informacion disponible.
