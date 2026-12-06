# iaac-maai/hackathon-team2-ifcnet-ae

## Resumen

hackathon-team2-ifcnet-ae es un autoencoder convolucional de pequeno tamano (593.009 parametros) entrenado para detectar elementos BIM atipicos y recuperar elementos similares a partir de renders. Lo desarrolla el equipo 2 del hackathon de la asignatura AI Methods I del Master in AI for Architecture & Business Innovation (MaAI) del IAAC, en noviembre de 2026. El modelo aprende a reconstruir 18 tipos comunes de elementos IFC (IfcBeam, IfcDoor, IfcWall, IfcSlab, entre otros) y usa el error de reconstruccion como puntuacion de anomalia: si no puede reconstruir bien una imagen, la marca como "objeto inusual, revisar".

La propuesta es relevante porque aborda un problema real de coordinacion BIM: la revision manual de miles de elementos en un modelo federado es costosa, y un filtro automatico de candidatos atipicos puede priorizar la inspeccion humana. Ademas, el vector latente de 64 dimensiones permite una busqueda de similitud por coseno sobre una galeria de referencia de 360 elementos, devolviendo los 5 mas parecidos.

Tecnicamente es un modelo modesto y experimental: entrada en escala de grises de 64 x 64 pixeles, entrenado sobre renders de IFCNet con solo 3 vistas por objeto y un unico seed. Su valor es mas demostrativo (prueba de concepto academica) que de produccion, y la propia model card documenta limitaciones importantes de precision y recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (`conv_64`) con capa de salida lineal |
| Parametros totales | 593.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1 x 64 x 64) |
| Tipos de cuantizacion | no disponible (exportado a ONNX en float32) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), acompanado de `config.json` y `gallery.npz` |
| Entrada | float32 `[batch, 1, 64, 64]`, escala de grises, rango 0-1, invertida (`x = 1 - x`) |
| Salidas | `reconstruction` `[batch, 1, 64, 64]`, `latent` `[batch, 64]`, `score` `[batch]` |
| Tamano del latent | 64 dimensiones |
| Umbral de decision | 0.0340 (percentil 95 del score en validacion normal) |
| Definicion del score | MSE de reconstruccion dividido por la masa de pixeles (media de pixeles + 0.001) |
| Libreria | ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional que comprime una imagen de 64 x 64 en un vector latente de 64 dimensiones y la reconstruye mediante una capa de salida lineal. El score de anomalia no es el MSE bruto, sino el MSE normalizado por la masa de pixeles del objeto, un ajuste introducido porque el MSE plano clasificaba objetos finos (como barandillas) como mas normales de lo que son. La decision se toma comparando el score con un umbral fijado en el percentil 95 de las imagenes normales de validacion.

Los datos provienen de IFCNet (IFCNetCore, renders multi-vista en PNG), usando 3 vistas por objeto, como maximo 300 objetos por clase y resolucion de 64 x 64 en escala de grises. El conjunto resultante tiene 11.931 imagenes de entrenamiento, 1.986 de validacion y 7.137 de test, con la particion de validacion hecha por objeto para evitar fuga de informacion. Las 18 clases normales cubren AirTerminal, Beam, CableCarrierFitting, CableCarrierSegment, Door, DuctFitting, DuctSegment, Furniture, Lamp, Outlet, PipeFitting, PipeSegment, Plate, SanitaryTerminal, Slab, SpaceHeater, Valve y Wall; las clases de anomalia (IfcStair e IfcRailing) solo aparecen en test.

El entrenamiento se hizo en CPU durante 30 epocas con Adam (lr 1e-3), batch de 128, perdida MSE y seleccion de la mejor epoca por MSE de validacion. El equipo comparo cuatro variantes (dense_16, dense_64, conv_16 y conv_64) con el mismo split y seed. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision de este tipo.

## Capacidades

- Deteccion de anomalias en elementos BIM: clasifica una imagen como "typical" o "unusual object, check it" a partir del error de reconstruccion normalizado.
- Puntuacion continua de rareza: devuelve un `score` float que permite ordenar elementos por grado de atipicidad, no solo un veredicto binario.
- Busqueda de similitud: el vector latente L2-normalizado permite recuperar los 5 elementos mas parecidos de una galeria mediante similitud coseno.
- Reconstruccion de imagenes: genera la reconstruccion 64 x 64 del elemento de entrada, util para inspeccion visual del error.
- Procesamiento de renders IFC en escala de grises con preprocesado sencillo (resize, normalizacion e inversion).
- Inferencia en CPU: el modelo ONNX de 593.009 parametros se ejecuta con `CPUExecutionProvider` sin GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingues; es exclusivamente un modelo de vision para una tarea concreta.

## Casos de uso

- Triaje de modelos BIM federados: un coordinador pasa renders de cada elemento por el modelo y obtiene una lista ordenada por score; los elementos con score superior a 0.0340 se revisan manualmente primero, reduciendo el volumen de inspeccion visual.
- Control de calidad en entregas de proyecto: antes de una entrega, se ejecuta el checker sobre los elementos del modelo para detectar geometrias fuera de lo comun (por ejemplo, un IfcBeam con proporcion atipica) que podrian indicar errores de modelado.
- Busqueda de elementos similares en la galeria: dado un elemento nuevo, el modelo devuelve los 5 mas parecidos de una galeria de referencia de 360 elementos (20 por clase), lo que ayuda a localizar precedentes o duplicados.
- Deteccion de clases no vistas: como las clases de anomalia (IfcStair, IfcRailing) no aparecen en entrenamiento, el modelo puede usarse para senalar elementos de tipos poco frecuentes en el catalogo de la organizacion.
- Prototipo educativo y de investigacion: sirve como base reproducible (codigo en GitHub, ONNX portable) para experimentos de autoencoders aplicados a BIM en asignaturas o hackathons.
- Prefiltro en pipelines de revision automatizada: integrado como paso previo a un revisor humano o a un modelo mas costoso, descarta los elementos claramente tipicos y concentra el esfuerzo en los candidatos dudosos.
- Demo interactiva de coordinacion BIM: la interfaz descrita en la model card (subir un render, recibir veredicto y vecinos similares) es directamente desplegable con ONNX Runtime en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo split y seed para las cuatro variantes:

| Modelo | Parametros | Val MSE | Test MSE | ROC AUC | Precision | Recall | P@5 |
|---|---|---|---|---|---|---|---|
| dense_16 | 4.334.864 | 0.00179 | 0.00180 | 0.821 | 0.399 | 0.396 | 0.496 |
| dense_64 | 4.347.200 | 0.00154 | 0.00154 | 0.810 | 0.391 | 0.420 | 0.506 |
| conv_16 | 199.745 | 0.00158 | 0.00158 | 0.884 | 0.449 | 0.515 | 0.507 |
| conv_64 (este modelo) | 593.009 | 0.00055 | 0.00056 | 0.891 | 0.467 | 0.627 | 0.534 |

Referencias de P@5: pixeles crudos 0.504, aleatorio 0.063. El conjunto de test contiene un 6% de imagenes de anomalia y el umbral marca un 5% de imagenes normales como sospechosas.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo se ejecuta en CPU con ONNX Runtime y pesa menos de 1 MB en float32.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; una GPU solo tendria sentido para procesar lotes muy grandes de imagenes.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con CPU, incluidos portatiles modestos y entornos sin acelerador.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en servicios Python con `onnxruntime`, o conversion a otros runtimes ONNX si se necesita.
- Latencia y throughput: no se publican mediciones. Dado el tamano (593.009 parametros, entrada 64 x 64), se espera una latencia del orden de milisegundos por imagen en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | ROC AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| conv_64 (este modelo) | 593.009 | 64 x 64 gris | Anomalia + similitud BIM | 0.891 | MIT | Hugging Face, ONNX |
| conv_16 (misma familia) | 199.745 | 64 x 64 gris | Anomalia + similitud BIM | 0.884 | MIT | Mismo repo de codigo |
| dense_64 (misma familia) | 4.347.200 | 64 x 64 gris | Anomalia + similitud BIM | 0.810 | MIT | Mismo repo de codigo |

No se dispone de comparacion con modelos externos de deteccion de anomalias en BIM en la informacion proporcionada; las unicas alternativas documentadas son las variantes internas del mismo experimento.

## Limitaciones y advertencias

- Precision baja (0.467): aproximadamente la mitad de las alertas son falsos positivos, lo que genera ruido en la revision manual.
- Recall limitado (0.627): se pierde cerca de un tercio de las anomalias reales, sobre todo formas simples y compactas como barandillas y escaleras.
- Sesgo de tamano: la normalizacion por masa de pixeles corrige parcialmente el sesgo del MSE plano, pero objetos muy pequenos o muy grandes pueden seguir puntuandose de forma incorrecta.
- Similitud debil: P@5 de 0.534, apenas por encima de los pixeles crudos (0.504), porque el espacio latente se entreno para reconstruccion, no para clases.
- Solo renders limpios de IFCNet: capturas reales de Revit o Rhino con otros angulos, colores o fondos pueden puntuarse como inusuales.
- Configuracion reducida: 64 px, 3 vistas por objeto, maximo 300 objetos por clase, un solo seed y entrenamiento no completo; los resultados no deben extrapolarse a produccion.
- Licencia del dataset no declarada por sus autores: el uso documentado es solo academico no comercial, aunque el modelo se publique con licencia MIT.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de veredictos erroneos que un revisor humano debe validar.
- No procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/hackathon-team2-ifcnet-ae
- Codigo del proyecto: https://github.com/iaac-maai/hackathon-team2-ifcnet
- Dataset IFCNet: https://ifcnet.e3d.rwth-aachen.de/
- Paper de IFCNet (Emunds et al., 2021): https://arxiv.org/abs/2106.09712
