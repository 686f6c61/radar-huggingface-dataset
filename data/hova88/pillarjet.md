# hova88/PillarJet

## Resumen

PillarJet es una conversion de despliegue del modelo CenterPoint Short Range de Autoware Foundation, preparada por el autor hova88 para su runtime homonimo orientado a NVIDIA Jetson Orin. Resuelve la deteccion de objetos 3D sobre nubes de puntos LiDAR en el rango corto (x de -12 a 30 m, y dentro de 20 m), con cinco clases: coche, camion, autobus, bicicleta y peaton.

No se trata de un modelo reentrenado: los pesos provienen de AutowareFoundation/lidar_centerpoint (variante short_range) bajo licencia Apache-2.0, y la conversion aplica plegado de normalizacion, cambio de layout, una rejilla desplazada de 288 celdas, reduccion de precision, division del grafo y poda de la cabeza. El resultado son cuatro artefactos (short_range.pfn, convnext.bin, head_288.onnx y plane_seeds.bin) que deben usarse conjuntamente y que se compilan a planes de TensorRT en el dispositivo objetivo.

Es relevante porque muestra un flujo reproducible de despliegue de un detector LiDAR de referencia en hardware embebido (JetPack 5 sobre Orin), con el codigo y las sumas de verificacion SHA-256 publicados en el repositorio. No incluye cualificacion de seguridad ni evaluacion sobre datos de carretera etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red tipo PointPillars/encoders de pilares con backbone de bloques residuales (estilo ConvNeXt) y cabeza CenterPoint de deteccion 3D |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D sobre nubes de puntos) |
| Tipos de cuantizacion | FP16 en los pesos empaquetados (convnext.bin); el resto de la reduccion de precision no se detalla |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | pfn propietario (short_range.pfn), binario empaquetado (convnext.bin), ONNX (head_288.onnx), binario de semillas (plane_seeds.bin); planes TensorRT generados en el dispositivo |

## Arquitectura y entrenamiento

La arquitectura corresponde al detector CenterPoint de Autoware Foundation en su variante short_range. La entrada es una nube de puntos en coordenadas del vehiculo (XYZI en metros), de la que se extraen caracteristicas de pilares de 10 canales que alimentan un backbone de diez bloques residuales con proyecciones empaquetadas en FP16. La cabeza, exportada como grafo ONNX con tres entradas de caracteristicas y cinco salidas de CenterPoint, produce las detecciones finales. Esta cabeza carece de rama de velocidad, por lo que no estima el vector velocidad de los objetos.

El modelo original no ha sido reentrenado por el autor: la receta de entrenamiento de la variante upstream no esta divulgada, y no se hace ninguna afirmacion de exactitud sobre Waymo. La conversion introduce cambios de normalizacion, layout, rejilla desplazada de 288 celdas, menor precision, division del grafo y poda de la cabeza. El cuarto canal de la entrada (intensidad) se ignora en esta ruta de un solo barrido. Ademas se incluye un fichero plane_seeds.bin con muestras deterministas para la estimacion del plano de suelo, y se aplican recorte, mascara de vehiculo y una prior de altura del suelo que son especificos de la aplicacion.

## Capacidades

- Deteccion de objetos 3D sobre nubes de puntos LiDAR de un solo barrido en rango corto (x de -12 a 30 m, y hasta 20 m).
- Clasificacion en cinco clases: coche, camion, autobus, bicicleta y peaton.
- Extraccion de caracteristicas de pilares con 10 canales y backbone residual de diez bloques.
- Estimacion del plano de suelo mediante muestras deterministas incluidas en el paquete.
- Inferencia acelerada con TensorRT en NVIDIA Jetson Orin (los planes se compilan en el dispositivo).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de vision 3D.
- No ofrece rama de velocidad; el cuarto canal de intensidad se ignora.
- No se declaran capacidades multilingues ni de procesamiento de texto.

## Casos de uso

- Deteccion de obstaculos en robotica movil en interior: el rango corto x de -12 a 30 m y el limite en y de 20 m encajan con plataformas de baja velocidad que necesitan identificar coches, personas y ciclistas alrededor del vehiculo.
- Percepcion embebida en Jetson Orin: el paquete esta pensado para JetPack 5 y compila planes TensorRT en el dispositivo, lo que permite integrar la inferencia en una unidad de computo a bordo con el flujo ./deploy.sh y el visor incluidos.
- Evaluacion offline de algoritmos de percepcion: el visor puede reproducir Waymo y nuScenes mini a 0,5 Hz en bucle, lo que sirve para comparar predicciones sobre datos publicos sin necesidad de hardware de vehiculo.
- Investigacion academica sobre deteccion 3D LiDAR: al derivar de un modelo de referencia de Autoware Foundation bajo Apache-2.0, se puede usar como linea base reproducible para estudios sobre poda, cuantizacion o division de grafo.
- Prototipado de pipelines de percepcion en simulacion: la salida de la cabeza CenterPoint con cinco salidas permite conectar con trazadores de objetos y modulos de mapeo en entornos de investigacion.
- Validacion de recorte, mascara de vehiculo y prior de suelo en sensores propios: el modelo incluye esos pasos como parametros de aplicacion, de modo que un equipo puede ajustar el pipeline a su montaje LiDAR antes de pasar a pruebas cerradas.
- Datos sinteticos o capturados para etiquetado asistido: las detecciones sobre nubes transformadas de nuScenes mini (escenas scene-0916 y scene-1094) ilustran casos de vehiculos aparcados y trafico nocturno para generar propuestas iniciales de cajas 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se realiza ninguna afirmacion de exactitud sobre Waymo ni se ofrece evaluacion sobre datos de carretera etiquetados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB segun Hugging Face, lo que sugiere pesos muy pequenos, pero no se proporciona un desglose de memoria por artefacto.
- GPU recomendadas: NVIDIA Jetson Orin, plataforma objetivo declarada y unica documentada (guia de instalacion en docs/orin.md con JetPack 5 y sus paquetes de desarrollo).
- Cabe en GPU de consumo: no se documenta; la unica plataforma validada en la informacion disponible es Jetson Orin.
- Opciones de despliegue: runtime PillarJet sobre TensorRT (./deploy.sh), con planes generados en el propio dispositivo; exportacion ONNX parcial de la cabeza (head_288.onnx). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector LiDAR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rango de deteccion | Clases | Rama de velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PillarJet (Short Range) | Conversion TensorRT/ONNX de CenterPoint | x de -12 a 30 m, y en 20 m | 5 (car, truck, bus, bicycle, pedestrian) | No | Apache-2.0 | Hugging Face y GitHub de hova88 |
| AutowareFoundation/lidar_centerpoint (short_range) | Modelo upstream | no detallado | no detallado | no detallado | Apache-2.0 | Hugging Face (Autoware Foundation) |
| CenterPoint de referencia (paper original) | Detector LiDAR/radar 3D | no aplica | multiples clases segun dataset | Si | no disponible | Paper de investigacion |

El modelo upstream es la fuente directa de los pesos: PillarJet anade normalizacion plegada, rejilla desplazada, menor precision, division de grafo y poda de la cabeza, pero no mejora ni reentrena el rendimiento. La comparativa con el CenterPoint original solo puede hacerse a nivel conceptual en la informacion disponible, y no se han encontrado datos numericos para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; cualquier sesgo del dataset de entrenamiento upstream (no divulgado) se hereda de forma directa.
- Riesgo de alucinacion: en deteccion 3D equivale a falsos positivos y falsos negativos; la model card no aporta tasas de error ni evaluacion sobre datos de carretera etiquetados.
- Limitaciones de contexto: la entrada se limita al rango corto x de -12 a 30 m y y en 20 m, y el cuarto canal (intensidad) se ignora en esta ruta de un solo barrido; no hay rama de velocidad, por lo que no se estima movimiento de objetos.
- Restricciones de licencia: el modelo pesos estan bajo Apache-2.0, pero el material de demo renderizado usa CC BY-NC-SA 4.0 (no comercial). Los datos de tutorial Waymo permanecen en el dispositivo local y estan sujetos a las condiciones de Waymo; nuScenes mini se cita con atribucion a Motional.
- Aviso de uso: la model card senala que el modelo debe emplearse para investigacion y evaluacion offline, sin cualificacion de seguridad ni benchmark sobre datos de carretera etiquetados, por lo que no debe usarse como base de un sistema de seguridad en produccion.
- Dependencia de la aplicacion: el recorte, la mascara de vehiculo y la prior de altura del suelo son especificos del montaje y deben validarse en cada sensor.
- Repositorio sin descargas ni likes en Hugging Face en la fecha de consulta, y sin parametros totales ni tamanos de fichero publicados.

## Enlaces

- Hugging Face: https://huggingface.co/hova88/PillarJet
- Codigo y entrenamiento: https://github.com/hova88/PillarJet
- Guia de instalacion en Orin: https://github.com/hova88/PillarJet/blob/main/docs/orin.md
- Guia de reproduccion de clips (Waymo y nuScenes): https://github.com/hova88/PillarJet/blob/main/docs/clips.md
- Modelo base: https://huggingface.co/AutowareFoundation/lidar_centerpoint
- Variante short_range del modelo base: https://huggingface.co/AutowareFoundation/lidar_centerpoint/tree/494c8171def40bd36cc2feb323e0a5acbfab132b/short_range
- nuScenes: https://www.nuscenes.org/nuscenes
- Condiciones de Waymo Open Dataset: https://waymo.com/open/terms/
- Licencia CC BY-NC-SA 4.0 (medios de demo): https://creativecommons.org/licenses/by-nc-sa/4.0/
