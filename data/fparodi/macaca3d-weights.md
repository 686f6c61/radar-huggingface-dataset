# fparodi/macaca3d-weights

## Resumen

Macaca3D-Face es un sistema abierto de reconstruccion facial 3D y seguimiento end-to-end con una sola camara para macacos, desarrollado por un consorcio academico liderado por Felipe Parodi (University of Pennsylvania) junto al NIMH/NIH, Stanford, McGill y el Mindspan Institute. Resuelve un problema especifico de la neurociencia y del estudio del comportamiento animal: obtener poses de cabeza, expresiones faciales y landmarks fiables en primates no humanos a partir de video monoculo, algo que los modelos de cara humana no cubren.

El repositorio distribuye pesos y activos auxiliares, no un modelo de lenguaje: dos regresores neuronales de reconstruccion 3D (Macaca3D-Net en variantes v3, v6 y v8), modelos de cabeza articulados en formato `.npz` (morphable model con malla de 6.195 vertices, 6 articulaciones moviles y 49 controles de expresion facial), una matriz de sobremuestreo a la malla CT de 24.679 vertices y los pesos del detector de caras PrimateFace v2.1 (RF-DETR-Medium en ONNX y RTMPose-M en TorchScript).

Es relevante ahora porque publica la version unificada v8 como valor por defecto general, con metricas verificables de error de landmarks, deteccion de parpadeo y velocidad, bajo licencia MIT y con un paquete Python (`macaca3d-face`) que descarga los checkpoints automaticamente. El tamano del repositorio es de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor neuronal de imagen unica con encoder DINOv2-Base, puente de expresion con limites anatomicos y mascara de 5 clases (cara/boca/pelaje); modelo morfable articulado 3D asociado; detector RF-DETR-Medium y estimador RTMPose-M en el pipeline PrimateFace |
| Parametros totales | No disponible (checkpoints de 351-361 MB en `.pt`; el encoder es DINOv2-Base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch `.pt`, TorchScript `.ts` y ONNX sin cuantizacion documentada) |
| Idiomas soportados | No disponible (no es un modelo de texto; las especies objetivo son macacos, incluidas cuatro especies salvajes en reconstruccion zero-shot) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), TorchScript (`.ts`), ONNX (`.onnx`) y NumPy comprimido (`.npz`) |

## Arquitectura y entrenamiento

Macaca3D-Net es un regresor de una sola imagen que combina un encoder DINOv2-Base con un puente de expresion acotado anatomicamente y una cabeza de segmentacion de 5 clases (cara, boca, pelaje y clases asociadas). Su salida se ajusta contra un modelo morfable articular: `macaca3dmm_v1.npz` y `macaca3dmm_v3.npz` (51 MB cada uno) y `macaca3dmm_v5.npz` (52 MB), con malla de seguimiento de 6.195 vertices, 6 articulaciones moviles, 49 controles de expresion facial y 68 landmarks calibrados de PrimateFace. La matriz `S_up_coarse_to_fine.npz` (101 KB) sobremuestrea esa malla a la superficie CT completa de 24.679 vertices con una diferencia superficial media de 0,14 mm. La variante v5 anade articulacion PSD de embudo bucal y dientes descubiertos, y un unico control firmado de parpado.

El pipeline se completa con PrimateFace v2.1: un detector de caras de macaco RF-DETR-Medium (`primateface_rfdetr_m_v21.onnx`, 115 MB) y un verificador de visibilidad facial de 68 landmarks RTMPose-M (`primateface_rtmpose_m_v21.ts`, 60 MB). Ademas de los checkpoints neuronales existe `Macaca3D-Opt`, un optimizador de perspectiva por imagen sin etiquetas que reduce el contraste nulo en pruebas de apertura bucal entre grupos filmados desde angulos distintos al 4,2% (5,0% en held-out), frente al 99,4%-99,9% de las razones 2D brutas.

No se ha detallado en la informacion disponible el numero de imagenes o videos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste por refuerzo o preferencias; para un modelo de vision 3D estos ultimos no aplican en el sentido habitual.

## Capacidades

- Reconstruccion facial 3D a partir de una sola imagen o fotograma, con salida de malla de 6.195 vertices y 68 landmarks.
- Seguimiento 3D de cabeza en video monoculo con una sola camara, con suavidad de pose entre fotogramas y baja dependencia del angulo de vision.
- Estimacion de pose de cabeza y de apertura bucal.
- Deteccion automatica de caras de macaco (RF-DETR-Medium) y verificacion de visibilidad de landmarks (RTMPose-M).
- Control de expresiones faciales: 49 controles en v1/v3, articulacion de embudo bucal y dientes descubiertos, y control de parpado en v5.
- Seguimiento independiente de parpados izquierdo y derecho en la variante extendida v6 (`0.965` ROC-AUC de ojo cerrado en v6; `0.987` en v8).
- Refinamiento bilateral de orejas visibles en v6 (error mediano de 8,5 px, mejora del 65,5%).
- Filtrado de vistas traseras sin ojos (`--min-eye-vis 0.30`) y estimacion de distancia focal en telefoto en v6.
- Gating de visibilidad anatomica en 6 partes en v6.
- Reconstruccion zero-shot de fotos unicas en cuatro especies de macaco salvaje.
- Clasificador opcional de especie (`species_gate_stock_cls.npz`) derivado de `facebook/dinov2-base`, en modo solo aviso.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Registro de expresiones en estudios de comportamiento: el tracker de video monoculo extrae pose de cabeza y apertura bucal fotograma a fotograma, lo que permite cuantificar despliegues de amenaza o sumision sin marcar manualmente el video.
- Comparacion estadistica de apertura bucal entre grupos filmados desde angulos distintos: `Macaca3D-Opt` en modo `--mode accurate` reduce el contraste nulo al 4,2% (5,0% en held-out), frente al 99,4%-99,9% de las razones 2D, lo que habilita pruebas de hipotesis fiables entre cohortes con geometria de camara diferente.
- Analisis de parpadeo y estado ocular en neurociencia: la variante v8 alcanza `0.987` de ROC-AUC de parpadeo (`r_EAR=0.873`) y reduce el falso positivo de apertura cerrada a Δ=60% al 30,5% (frente al 96,2% de v6), adecuado para estudios de atencion y vigilia.
- Monitorizacion de primates en instalaciones y zoologicos: el detector ONNX de caras mas la verificacion de landmarks permiten localizar y seguir individuos con camaras fijas sin GPU dedicada.
- Reconstruccion anatomia a partir de un unico retrato de campo: la matriz `S_up_coarse_to_fine.npz` eleva la malla de seguimiento a la superficie CT de 24.679 vertices con 0,14 mm de diferencia media, util para morfometria facial de poblaciones salvajes.
- Control de calidad de datasets de video: el gating de visibilidad anatomica en 6 partes de v6 (`--min-eye-vis 0.30`) descarta fotogramas de espaldas o sin ojos antes de entrar en el analisis.
- Pipelines de investigacion reproducibles: el paquete `macaca3d-face` descarga los checkpoints automaticamente via `huggingface_hub`, de modo que un script de analisis puede fijar version de checkpoint (v3, v6 u v8) y ejecutarse en CI con resultados deterministas.
- Evaluacion adversarial de apertura bucal pequena: v8 reporta `0.655 / 0.819` de ROC-AUC adversarial, util para validar la sensibilidad del modelo a cambios finos de expresion.

## Benchmarks y rendimiento

| Metrica | v6 (extended) | v8 (unified) | Notas |
|---|---|---|---|
| NME en test300 AFLW | No disponible | 3,18% (3,15% QC) | Error normalizado medio de landmarks |
| ROC-AUC de parpadeo | 0,965 | 0,987 | `r_EAR=0,873` en v8 |
| Contraste nulo con apertura cerrada Δ=60% | 96,2% | 30,5% | Menor es mejor |
| ROC-AUC adversarial de apertura pequena | No disponible | 0,655 / 0,819 | Dos condiciones |
| Proxy de identificacion en video entre poses | No disponible | 0,701 | v8 |
| Error mediano de oreja bilateral visible | 8,5 px (-65,5%) | No disponible | v6 |
| Contraste nulo en `Macaca3D-Opt` | No disponible | 4,2% (5,0% held-out) | Frente al 99,4%-99,9% de razones 2D |
| Rendimiento de inferencia (RTX 4090) | No disponible | 111 / 82 / 430 FPS | Tres configuraciones de recorte (crop) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con modelos de cara humana) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints ocupan 351-361 MB en `.pt`, el detector ONNX 115 MB y el estimador TorchScript 60 MB, por lo que la huella en memoria es de una fraccion de GB mas las activaciones del encoder DINOv2-Base.
- GPU recomendadas: RTX 4090 es la unica GPU con cifras publicadas (111 / 82 / 430 FPS segun configuracion de recorte).
- Cabe en GPU de consumo: si, por el tamano de los checkpoints; el autor reporta medidas en una RTX 4090.
- Opciones de despliegue: paquete Python `macaca3d-face` (CLI con `video` y `fit`), ejecucion de los `.pt` en PyTorch, detector en ONNX Runtime y verificador de landmarks en TorchScript; descarga y cache de pesos via `huggingface_hub`.
- Latencia y throughput: 111 / 82 / 430 FPS en RTX 4090 para v8 segun el tipo de recorte; no se detallan latencias por imagen en CPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Malla / landmarks | Licencia | Disponibilidad |
|---|---|---|---|---|
| Macaca3D-Face v8 | Reconstruccion 3D facial de macaco y tracker monoculo | Malla 6.195 vertices, 68 landmarks | MIT | Pesos en este repositorio y paquete `macaca3d-face` |
| PrimateFace v2.1 (incluido) | Detector de caras y estimador de landmarks de primate | 68 landmarks | No disponible en la informacion | Incluido en este repositorio (ONNX y TorchScript) |
| Modelos de cara humana 3DMM | Reconstruccion facial humana | No disponible | No disponible | No disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible alternativas especificas para reconstruccion facial 3D de primates no humanos con las que comparar parametros, contexto o rendimiento; la unica pieza comparable documentada es PrimateFace v2.1, que el propio repositorio incluye como etapa del pipeline.

## Limitaciones y advertencias

- El modelo esta especializado en macacos; no es un modelo de cara humana y no se reportan metricas sobre humanos.
- La licencia MIT permite uso comercial, pero no se documenta la licencia de los activos de terceros (por ejemplo, el backbone `facebook/dinov2-base` o los componentes de PrimateFace); conviene verificar antes de uso en produccion.
- No se detalla el dataset de entrenamiento ni su composicion, por lo que el sesgo por especie, iluminacion, edad o camara no se puede evaluar con los datos disponibles.
- Las metricas publicadas se centran en macaco rhesus y cuatro especies salvajes en modo zero-shot; el rendimiento en otras especies de primates no esta documentado.
- El gating de visibilidad y la deteccion de parpadeo dependen de umbrales explicitos (`--min-eye-vis 0.30`); valores por defecto inadecuados pueden descartar fotogramas validos o admitir vistas traseras.
- El proxy de identificacion en video entre poses de v8 es 0,701, por lo que la reidentificacion de individuos no debe usarse como verificacion dura sin validacion propia.
- `species_gate_stock_cls.npz` es un clasificador de especie opcional en modo solo aviso; no actua como filtro bloqueante.
- No hay soporte de texto, tool calling ni agentes: el modelo no es un LLM y no debe integrarse en flujos conversacionales.
- La version v6 presenta un contraste nulo alto (96,2%) en apertura cerrada Δ=60%, por lo que se recomienda v8 o `Macaca3D-Opt` para comparaciones de apertura bucal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fparodi/macaca3d-weights
- Pagina del proyecto y documentacion: https://pipeparodi.com/macaca3d-face/
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/fparodi/macaca3d-face
- Cita de referencia (eLife, 2026): Parodi, F. et al., "Macaca3D-Face: an open 3D face model and end-to-end single-camera tracker for macaques"
- Backbone de terceros referenciado: https://huggingface.co/facebook/dinov2-base
