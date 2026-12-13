# emee-ai/buffalo_l

## Resumen

`buffalo_l` es un paquete de analisis facial del proyecto InsightFace, distribuido en este repositorio como espejo de cinco ficheros ONNX independientes. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una coleccion de redes especializadas que cubren el pipeline completo de analisis de rostros: deteccion, reconocimiento (embedding), landmarks 2D y 3D, y estimacion de genero y edad. El autor del repositorio es `emee-ai`, que publica este espejo para que el escaner facial local de MyEmee pueda descargarlo.

El modelo original procede del model zoo de InsightFace (repositorio `deepinsight/insightface`) y se distribuye aqui sin cambios en los pesos, con hashes SHA-256 documentados para verificar la integridad de cada fichero. La relevancia de este repositorio es practica: permite a `insightface` resolver la ruta `<root>/models/buffalo_l` y cargar los cinco modelos de forma automatica mediante `FaceAnalysis(root=...)`.

El tamano del repositorio es de aproximadamente 0,3 GB, coherente con la suma de los cinco ficheros ONNX. No se proporcionan datos sobre arquitecturas internas, parametros, contexto ni idiomas, ya que no es un modelo de texto. La licencia de los pesos remite a la licencia del model zoo de InsightFace, que el autor no reproduce en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales especializadas por tarea (deteccion, reconocimiento, landmarks, genero/edad); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX en precision original) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible en la model card; se remite a la licencia de InsightFace |
| Formato de pesos | ONNX (cinco ficheros) |

Ficheros incluidos:

| Fichero | Funcion |
|---|---|
| `det_10g.onnx` | Deteccion de rostros |
| `w600k_r50.onnx` | Embedding de reconocimiento facial |
| `2d106det.onnx` | Landmarks 2D (106 puntos) |
| `1k3d68.onnx` | Landmarks 3D (68 puntos) |
| `genderage.onnx` | Estimacion de genero y edad |

## Arquitectura y entrenamiento

El paquete `buffalo_l` agrupa cinco modelos ONNX independientes, cada uno entrenado para una subtarea del analisis facial. `det_10g.onnx` realiza deteccion de caras; `w600k_r50.onnx` genera embeddings de identidad facial para reconocimiento y verificacion; `2d106det.onnx` y `1k3d68.onnx` extraen landmarks faciales en 2D (106 puntos) y 3D (68 puntos) respectivamente; y `genderage.onnx` estima genero y edad a partir del rostro detectado.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF/DPO (no aplicables en este dominio). El autor indica que los pesos son un espejo del model zoo oficial de InsightFace, sin modificaciones, y proporciona los hashes SHA-256 de cada fichero para verificar su procedencia e integridad.

## Capacidades

- Deteccion de rostros en imagenes mediante `det_10g.onnx`.
- Extraccion de embeddings de identidad facial para reconocimiento y comparacion (verificacion 1:1 e identificacion 1:N) mediante `w600k_r50.onnx`.
- Localizacion de landmarks faciales 2D con 106 puntos (`2d106det.onnx`).
- Localizacion de landmarks faciales 3D con 68 puntos (`1k3d68.onnx`).
- Estimacion de genero y edad a partir del rostro (`genderage.onnx`).
- Integracion con la libreria `insightface` mediante `FaceAnalysis(root=...)`.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Reconocimiento facial en aplicaciones de control de acceso: se usa `det_10g.onnx` para localizar el rostro y `w600k_r50.onnx` para generar el embedding que se compara contra una galeria de identidades registradas.
- Verificacion de identidad en procesos KYC: comparacion 1:1 entre la selfie del usuario y la foto del documento mediante embeddings de `w600k_r50.onnx`, con landmarks para comprobar la calidad y orientacion del rostro.
- Analisis demografico agregado en retail: `genderage.onnx` permite estimar genero y edad de transeuntes para metricas anonimas de audiencia, combinado con `det_10g.onnx` para el filtrado previo.
- Animacion y avatares digitales: los landmarks 3D de `1k3d68.onnx` y los 2D de `2d106det.onnx` sirven para mapear expresiones y movimientos faciales sobre un avatar.
- Preprocesado para pipelines de analisis facial: el paquete completo se usa como etapa inicial (deteccion, alineacion por landmarks y embedding) antes de modelos posteriores de emocion, anti-spoofing o calidad.
- Escaner facial local en la aplicacion MyEmee: el repositorio se publica precisamente para que el escaner local descargue los cinco ONNX y los cargue via `insightface` sin depender de servicios externos.
- Investigacion en biometria facial: los embeddings de `w600k_r50.onnx` permiten evaluar metricas de verificacion y comparar contra otros modelos del estado del arte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El tamano total del repositorio es de 0,3 GB, lo que sugiere que la inferencia cabe holgadamente en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponible. Por el formato ONNX, es compatible con CPU y con GPU mediante los execution providers de ONNX Runtime.
- Cabe en GPU de consumo: probablemente si, dado el tamano del paquete, pero no confirmado en la informacion disponible.
- Opciones de despliegue: `insightface` con `FaceAnalysis(root=...)`, ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Ficheros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| buffalo_l (este repo) | Paquete de analisis facial InsightFace | 5 ONNX | ONNX | no disponible (remite a InsightFace) | Hugging Face |
| Otros paquetes del model zoo InsightFace (p. ej. buffalo_s, buffalo_m, buffalo_sc) | Paquetes de analisis facial con distinto tamano/precision | Variable | ONNX | Licencia InsightFace | Repositorio oficial de InsightFace |
| Alternativas de reconocimiento facial de otros proyectos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos paquetes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: los modelos de estimacion de genero y edad pueden presentar sesgos demograficos; no se documentan en la model card.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero el reconocimiento facial puede producir falsos positivos o negativos en condiciones de baja calidad, oclusion o iluminacion adversa.
- Limitaciones de contexto o idioma: no aplica (modelo de vision).
- Restricciones de licencia: la model card no reproduce la licencia; se remite a la licencia del model zoo de InsightFace. Antes de uso comercial es imprescindible consultar dicha licencia, ya que los modelos de reconocimiento facial de InsightFace tienen restricciones de uso no comercial en algunas versiones.
- Este repositorio es un espejo no oficial publicado por `emee-ai`; la procedencia se documenta con hashes SHA-256, pero conviene verificar que coinciden con los originales de InsightFace.
- El uso de reconocimiento facial esta sujeto a normativa de proteccion de datos (RGPD en la UE) y a requisitos de consentimiento y base legal; debe evaluarse antes de cualquier despliegue en produccion.
- No se documentan requisitos de preprocesado (tamano de entrada, normalizacion) mas alla de lo que gestiona la libreria `insightface`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/emee-ai/buffalo_l
- Repositorio oficial de InsightFace: https://github.com/deepinsight/insightface
- Model zoo de InsightFace (origen de `buffalo_l`): https://github.com/deepinsight/insightface/tree/master/model_zoo
