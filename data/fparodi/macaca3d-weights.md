# fparodi/macaca3d-weights

## Resumen

Macaca3D-Face es un conjunto de pesos y modelos 3D de cara de macaco desarrollado por un consorcio academico liderado por Felipe Parodi (University of Pennsylvania), en colaboracion con el National Institute of Mental Health (NIH), Stanford University, McGill University y el Mindspan Institute. No es un modelo de lenguaje, sino un sistema de vision por computador para reconstruccion facial 3D y seguimiento end-to-end con una sola camara en macacos, orientado a investigacion en neurociencia y comportamiento animal.

El repositorio incluye dos checkpoints de regresion 3D (`Macaca3D-Net` en versiones v3 y v6), dos modelos morfables articulados de cabeza de macaco (`macaca3dmm_v1.npz` y `v3.npz` con 6.195 vertices de malla, 6 articulaciones moviles y 49 controles de expresion facial), una matriz de sobremuestreo, y dos componentes de deteccion y verificacion de landmarks (`PrimateFace` v2.1 con RF-DETR-Medium y RTMPose-M). El modelo base usa un encoder DINOv2-Base con un puente de expresion acotado anatomicamente y una mascara de 5 clases (cara, boca, pelaje).

Su relevancia radica en que ofrece una alternativa abierta (licencia MIT) a los modelos morfables 3D humanos, adaptada a primates no humanos, con capacidad de reconstruccion zero-shot sobre especies salvajes y seguimiento de video con una unica camara, algo poco comun en el ecosistema de vision 3D animal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-Base (regresor de imagen unica) + modelo morfable articulado 3D; deteccion con RF-DETR-Medium y verificacion con RTMPose-M |
| Parametros totales | no disponible (checkpoints de 351 MB y 357 MB; no se indica numero de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en .pt, .npz, .onnx y .ts) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), NumPy (.npz), ONNX (.onnx), TorchScript (.ts) |
| Tamano del repositorio | 1.0 GB |
| Malla de seguimiento | 6.195 vertices; upsampling a malla CT completa de 24.679 vertices |
| Controles de expresion | 49 (v1); v3 anade parpados bilaterales y orejas |
| Landmarks | 68 puntos calibrados (PrimateFace) |
| Articulaciones moviles | 6 |

## Arquitectura y entrenamiento

Macaca3D-Face combina un regresor neuronal de imagen unica (`Macaca3D-Net`) con un modelo morfable 3D articulado (`macaca3dmm`). El regresor emplea un encoder DINOv2-Base seguido de un puente de expresion con cotas anatomicas y una cabeza de mascara de 5 clases (cara, boca, pelaje y clases adicionales). La version extendida v6 anade estimacion de longitud focal para teleobjetivo, refinamiento bilateral de orejas, deteccion de parpados y gating de visibilidad anatomica en 6 partes. El modelo morfable v1 define una malla de 6.195 vertices con 6 articulaciones moviles y 49 controles de expresion; v3 incorpora controles bilaterales de oreja y parpado. Una matriz dispersa `S_up_coarse_to_fine.npz` permite remuestrear la malla de seguimiento a la malla CT completa de 24.679 vertices con 0,14 mm de diferencia media de superficie.

El pipeline de deteccion y verificacion usa `PrimateFace` v2.1: RF-DETR-Medium (ONNX, 115 MB) para deteccion automatica de cara de macaco y RTMPose-M (TorchScript, 60 MB) para estimacion y verificacion de 68 landmarks. Ademas del modo neuronal, existe `Macaca3D-Opt`, un optimizador de perspectiva por imagen sin etiquetas que se apoya en el modelo morfable v1 y RTMPose-M para pruebas de hipotesis entre angulos de camara. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision).

## Capacidades

- Reconstruccion facial 3D a partir de una sola imagen (zero-shot sobre especies salvajes de macaco).
- Seguimiento 3D end-to-end con una unica camara sobre video, con suavidad de pose cabeza-cuadro a cuadro.
- Deteccion automatica de cara de macaco (RF-DETR-Medium) y verificacion/estimacion de 68 landmarks (RTMPose-M).
- Seguimiento de expresiones faciales: 49 controles en v1; parpados bilaterales (ROC-AUC de ojo cerrado 0,965) y colocacion bilateral de orejas (error mediano 8,5 px) en v6.
- Deteccion de despliegues de dientes apretados (bared-teeth) en la version extendida.
- Estimacion de longitud focal para teleobjetivo (v6).
- Filtrado de vistas traseras sin ojos mediante gating de visibilidad (`--min-eye-vis 0.30`).
- Modo de optimizacion de perspectiva por imagen (`Macaca3D-Opt`) para pruebas de hipotesis entre angulos de camara.
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Seguimiento de comportamiento en video de laboratorio: el tracker Base v3 procesa video de una sola camara y reconstruye la pose 3D de la cabeza con baja desviacion por angulo en la apertura de boca, adecuado para estudios longitudinales de expresiones en macacos.
- Neurociencia comparada y etologia: la reconstruccion zero-shot sobre especies salvajes permite analizar repertorios faciales sin reentrenamiento, facilitando estudios de campo con fotografia unica.
- Analisis de expresiones de amenaza y sumision: la version extendida v6 detecta despliegues de dientes apretados y parpadeos, relevante para estudios de comunicacion social y jerarquia.
- Pruebas de hipotesis entre grupos filmados desde angulos distintos: `Macaca3D-Opt` reduce la tasa de contraste nulo al 4,2 % (5,0 % en held-out), frente al 99,4 %-99,9 % de las ratios 2D brutas, lo que permite comparar aperturas de boca entre condiciones experimentales.
- Segmentacion y analisis de regiones faciales: la mascara de 5 clases (cara, boca, pelaje) se puede usar para aislar regiones de interes en pipelines de analisis de imagen.
- Integracion en estudios de comportamiento animal con multiples especies: el detector RF-DETR-Medium y el verificador RTMPose-M permiten construir pipelines automaticos de deteccion y landmarking sin intervencion manual.
- Generacion de mallas 3D para animacion o simulacion biomecanica: la matriz de upsampling permite obtener la malla CT completa de 24.679 vertices para modelado morfometrico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato de tabla comparativa. La model card reporta metricas internas: error de 68 landmarks mas bajo en macacos salvajes no vistos (Base v3), ROC-AUC de ojo cerrado 0,965 (v6), error mediano de oreja de 8,5 px (-65,5 % respecto a version previa, v6), tasa de contraste nulo del 4,2 % (5,0 % held-out) para `Macaca3D-Opt` frente a 99,4 %-99,9 % de ratios 2D brutas, y 0,14 mm de diferencia media de superficie en el upsampling a la malla CT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints de regresion pesan 351-357 MB, el detector ONNX 115 MB y el verificador TorchScript 60 MB, por lo que el conjunto completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; por tamano de los modelos, una GPU consumer con 8-12 GB de VRAM es suficiente para inferencia.
- Cabe en GPU consumer: si, previsiblemente en gamas medias (RTX 3060 o superiores) dado el tamano de los pesos; no hay datos de latencia.
- Opciones de despliegue: paquete Python `macaca3d-face` con descarga automatica via `huggingface_hub`; exportacion a ONNX (detector) y TorchScript (verificador); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Macaca3D-Face | Reconstruccion 3D facial de macaco | no disponible (checkpoints 351-357 MB) | no aplica | MIT | Hugging Face + paquete Python |
| Modelos morfables 3D humanos (p. ej. FLAME, DECA) | Reconstruccion facial humana | no disponible | no aplica | variable | publicos |
| PrimateFace v2.1 | Deteccion y landmarks de primates | no disponible | no aplica | no disponible | incluido en este repo |

No se dispone de una comparativa cuantitativa con alternativas especificas de reconstruccion 3D de primates no humanos en la informacion proporcionada; el modelo se posiciona como una de las pocas opciones abiertas especificas para macacos.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al entrenarse sobre macacos, el rendimiento puede degradarse en otras especies de primates.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero la reconstruccion 3D puede producir poses plausibles pero incorrectas en oclusiones severas o vistas traseras (mitigado parcialmente con el gating `--min-eye-vis` en v6).
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la precision depende de la calidad y angulo de la camara, y la version Base v3 tiene sesgo de angulo en apertura de boca segun la model card.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no obstante, el uso previsto es academico y de investigacion.
- Caveats para produccion: el paquete descarga pesos automaticamente en la primera ejecucion; la version v6 es necesaria para parpadeos, orejas bilaterales y vistas traseras; `Macaca3D-Opt` es mas lento (optimizacion por imagen) y solo se recomienda para pruebas de hipotesis entre angulos.
- La informacion disponible no detalla el dataset de entrenamiento, el numero de parametros exactos ni metricas de latencia, lo que limita la evaluacion de reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fparodi/macaca3d-weights
- Pagina del proyecto y documentacion: https://pipeparodi.com/macaca3d-face/
- Space interactivo: https://huggingface.co/spaces/fparodi/macaca3d-face
- Cita: Parodi et al., "Macaca3D-Face: an open 3D face model and end-to-end single-camera tracker for macaques", eLife, 2026.
