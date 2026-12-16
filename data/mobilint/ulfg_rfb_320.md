# mobilint/ULFG_RFB_320

## Resumen

ULFG_RFB_320 es un modelo de deteccion de rostros ultra ligero (familia Ultra-Light-Fast-Generic-Face-Detector) publicado por Mobilint, empaquetado en formato ONNX y compilado para el acelerador Aries-RB de la propia compania. El modelo procede del proyecto open source de Linzaer y se distribuye en este repositorio como un artefacto MXQv7 de aproximadamente 1,6 MB, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`.

Su relevancia radica en que es un detector de caras de huella minima pensado para inferencia en el borde (edge) o en hardware especializado, con una licencia MIT permisiva y un protocolo de evaluacion reproducible sobre WIDER FACE (3226 muestras del split de validacion). El modelo esta orientado exclusivamente a deteccion de objetos (rostros), no es un modelo generativo ni multimodal, y su comparativa natural son otros detectores de caras ligeros como Ultra-Light-Fast-Generic-Face-Detector, RetinaFace o BlazeFace.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de rostros basado en la familia Ultra-Light-Fast-Generic-Face-Detector (RFB, resolucion de entrada 320) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7; fuente ONNX) |
| Idiomas soportados | no aplica (deteccion de rostros, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); modelo fuente en ONNX |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Ultra-Light-Fast-Generic-Face-Detector, un detector de una etapa basado en CNN con modulos RFB (Receptive Field Block) para ampliar el campo receptivo efectivo sin incrementar excesivamente el coste computacional. La variante 320 indica que la resolucion de entrada es de 320x320 pixeles, lo que reduce el coste de inferencia a cambio de menor sensibilidad en rostros pequenos.

La informacion disponible no detalla el dataset de entrenamiento, el numero de imagenes o si se aplicaron tecnicas de data augmentation especificas. Si se documenta el protocolo de evaluacion: el release check 1.5.1 (run `20261205T101743Z-ed2358c6`, toolchain `2ce0bc8a4676`) evalua sobre WIDER FACE con 3226 muestras del split de validacion, reportando un `hard_ap` de 0.42604 y una retencion del 99,94 % respecto al modelo de referencia. El artefacto compilado pesa 1 674 259 bytes y tiene SHA-256 `69a5e9f2af4be56391ad420ad95a95ba9cc44ecc13b08c23fc6599eda1fe4604`.

## Capacidades

- Deteccion de rostros en imagenes (object detection / face detection).
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime Aries-RB.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Modelo unicamente de vision: no genera texto, no soporta tool calling, no tiene capacidades de agentes ni multilingues.
- No dispone de modo de razonamiento, vision generativa ni audio.

## Casos de uso

- **Desbloqueo o autenticacion en dispositivos de borde**: el modelo cabe en 1,6 MB y puede ejecutarse en hardware Aries-RB para detectar la presencia de un rostro antes de lanzar un pipeline de reconocimiento facial, reduciendo el consumo energetico.
- **Sistemas de videovigilancia con presupuesto computacional limitado**: al operar a 320x320 y con un modelo de ~1,6 MB, es adecuado para camaras IP o SoCs donde no cabe un detector de mayor tamano.
- **Preprocesado en pipelines de analitica de personas**: deteccion rapida de caras como paso previo a conteo de personas, estimacion de atencion o censura automatica de rostros en video.
- **Aplicaciones de privacidad en el dispositivo**: deteccion local de caras para aplicar desenfoque antes de subir imagenes a la nube, sin enviar datos biometricos fuera del dispositivo.
- **Prototipado rapido de sistemas de vision**: al estar disponible en ONNX y con licencia MIT, sirve como linea base reproducible para comparar con otros detectores antes de invertir en modelos mayores.
- **Integracion en flotas de camaras con hardware Mobilint**: el artefacto MXQv7 y los modos de ejecucion documentados permiten desplegar el mismo modelo en distintos perfiles de rendimiento (`single`, `multi`, `global4`, `global8`) segun la capacidad del dispositivo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| WIDER FACE (val, 3226 muestras) | hard_ap | 0.42604 | widerface/widerface-hard-ap@1 |
| WIDER FACE (retencion vs. referencia) | retention_percent hard_ap | 99.94 % | release check 1.5.1 |

No se han publicado en la informacion disponible resultados de easy_ap, medium_ap ni comparativas con otros detectores.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El modelo pesa 1,6 MB en formato MXQv7, por lo que el requisito de memoria es minimo (del orden de decenas de MB incluyendo buffers de inferencia), pero no se documenta una cifra oficial.
- **GPU recomendadas**: el artefacto esta compilado para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU NVIDIA/AMD en este repositorio.
- **Consumer GPU**: al existir la fuente en ONNX, en principio podria ejecutarse en CPU o GPU consumer mediante ONNX Runtime, pero no se proporcionan datos de rendimiento para ese escenario.
- **Opciones de despliegue**: runtime `mobilint` (libreria declarada en el repo) sobre Aries-RB; para el modelo ONNX fuente, ONNX Runtime u otros runtimes compatibles con ONNX (no documentado en la model card).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULFG_RFB_320 (este) | no disponible (~1,6 MB compilado) | 320x320 | Deteccion de rostros | MIT | Hugging Face + GitHub Mobilint |
| Ultra-Light-Fast-Generic-Face-Detector (Linzaer) | ~1 MB (familia) | 320 / 640 | Deteccion de rostros | MIT | GitHub |
| RetinaFace | no disponible | 640 | Deteccion de rostros | MIT (implementaciones) | Multiples repos |
| BlazeFace | no disponible | 128 / 256 | Deteccion de rostros | Apache 2.0 (MediaPipe) | MediaPipe / TF Hub |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de resultados de benchmark homogeneos para comparar `hard_ap` entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- **Rendimiento en rostros pequenos**: el `hard_ap` de 0.42604 en WIDER FACE hard indica un rendimiento moderado en el subconjunto mas dificil; no es adecuado para escenas con rostros muy pequenos o baja resolucion.
- **Dependencia de hardware**: el artefacto publicado esta compilado en MXQv7 para Aries-RB; usarlo en otro hardware requiere partir del modelo ONNX fuente y verificar compatibilidad.
- **Sin datos de sesgo**: no se documenta evaluacion de sesgos por genero, edad o tono de piel.
- **Riesgo de falsos positivos y negativos**: como todo detector de una etapa con entrada 320x320, puede fallar en condiciones de iluminacion adversa, oclusion o angulos extremos.
- **Licencia MIT**: permisiva para uso comercial, pero se recomienda revisar las condiciones del proyecto original de Linzaer y de los pesos fuente.
- **Alcance limitado**: no es un modelo de reconocimiento facial (no identifica personas), solo de deteccion de la region facial.
- **Documentacion escasa**: la model card no detalla dataset de entrenamiento, hiperparametros ni requisitos de memoria, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ULFG_RFB_320
- Repositorio fuente del modelo: https://github.com/linzaer/ultra-light-fast-generic-face-detector-1mb
- Carpeta de artefactos en GitHub de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/ULFG_RFB_320
