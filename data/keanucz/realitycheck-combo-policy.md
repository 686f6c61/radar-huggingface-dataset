# keanucz/realitycheck-combo-policy

## Resumen

Realitycheck combo policy es un paquete de pesos de politica robotica publicado por el usuario keanucz bajo el identificador `keanucz/realitycheck-combo-policy`. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de una coleccion de sub-politicas y modelos de percepcion que un enrutador (`policy.router:RouterPolicy`) carga desde un directorio `/weights` y despacha segun la instruccion de cada episodio. El repositorio agrupa detectores YOLO11 de segmentacion y de pose, modelos de tamano de tornillo por camara y politicas ACT para tareas de ensamblaje con arandelas y tornillos.

La relevancia es acotada: es un artefacto de competicion (equipo "robot go brrrr") orientado a tareas de "reality check" en simulacion, con modelos afinados sobre renders del simulador y escenas sinteticas. No hay model card con especificaciones de entrenamiento detalladas, numero de tokens, ni benchmarks publicados. El tamano del repositorio aparece como 0.0 GB y las descargas registradas son 126, con 0 likes.

Por su naturaleza (vision por computador aplicada a robotica de manipulacion), la ficha se centra en los componentes reales descritos: detector de piezas, modelo de pose de utillaje, politica ACT para arandela sobre tornillo y modelos de pose para apilado. Cualquier dato no descrito en la model card se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (segmentacion), YOLO11s-pose (pose), politica ACT (imitation learning) y modelos gaussianos por camara |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision y control, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics y `.json`/`.npz`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics), `.json`, `.npz` |

## Arquitectura y entrenamiento

El paquete combina cuatro bloques. El primero es `rc_v1/part_seg.pt`, un YOLO11s-seg afinado para detectar 14 clases (utillaje y cada pieza del kit, incluida `nut_m36`), entrenado por Tika sobre renders del simulador de las tareas publicas y escenas sinteticas con todas las piezas, usando camara de muneca, izquierda y derecha. El segundo es `rc_v1/fixture_pose.pt`, un YOLO11s-pose afinado sobre renders del simulador que estima 11 puntos clave del utillaje (7 bocas de asiento y 4 esquinas de huella). El tercero es `rc_v1/bolt_size_model.json`, una gaussiana por camara sobre (log ancho de cabeza, log ancho de vástago) de las mascaras de tornillo del detector, usada para corregir etiquetas de tamano a partir de geometria metrica.

El cuarto bloque son las politicas de manipulacion. `ring_act/` contiene una politica ACT (`act.pt`, `ring_act.pt`, `wrist.pt`, `landmarks.npz`, `size.npz`, `inference.json`) para la instruccion "arandela alrededor de un tornillo vertical", entrenada por el equipo con datos propios de simulador, sin checkpoint fundacional de terceros. `lean_stack/` incluye modelos de pose de camara de muneca y plantillas (`m36_pose.pt`, `m30_pose.pt`, `stack_pose.npz`, `stack_goal.npz`, `face_scan.npz`) para las instrucciones de apilado arandela-luego-tornillo. No se detalla el numero de episodios, horas de simulacion ni hiperparametros de entrenamiento; esos datos figuran como no disponibles.

## Capacidades

- Segmentacion de instancias de 14 clases de piezas y utillaje mediante YOLO11s-seg.
- Estimacion de pose de utillaje con 11 puntos clave (7 bocas de asiento y 4 esquinas) mediante YOLO11s-pose.
- Correccion de tamano de tornillo a partir de mascaras y geometria metrica con un modelo gaussiano por camara.
- Politica de manipulacion ACT para colocar una arandela alrededor de un tornillo vertical.
- Politica de apilado arandela-tornillo con modelos de pose de camara de muneca y plantillas de objetivo.
- Enrutado por instruccion de episodio mediante `RouterPolicy`, que asigna cada episodio a una sub-politica.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto: no es un modelo de lenguaje.
- Capacidades multilingues: no aplica.

## Casos de uso

- Ensamblaje simulado de kits con tornillos y arandelas: el enrutador asigna cada episodio a la sub-politica adecuada segun la instruccion, y el detector de piezas y el de pose de utillaje proporcionan la percepcion necesaria para localizar la pieza y el asiento.
- Colocacion de arandela sobre tornillo vertical: la politica ACT de `ring_act/` ejecuta la tarea usando la camara de muneca y los modelos auxiliares de landmarks y tamano.
- Apilado arandela-luego-tornillo: los modelos de `lean_stack/` estiman la pose del tornillo M36 y M30 y las plantillas de objetivo guian la secuencia de apilado.
- Verificacion de tamano de tornillo en linea: el modelo gaussiano por camara corrige las etiquetas de tamano a partir de la geometria metrica de las mascaras, util para control de calidad en simulacion.
- Deteccion de piezas faltantes en una escena: el detector de 14 clases permite comprobar si estan todas las piezas del kit, incluida `nut_m36`, en renders de las camaras de muneca, izquierda y derecha.
- Estimacion de pose de utillaje para calibracion: los 11 puntos clave (bocas de asiento y esquinas de huella) sirven para alinear el efector con el utillaje antes de la insercion.
- Reentrenamiento o evaluacion de politicas de imitacion: el paquete sirve como referencia de pipeline completo (percepcion + politica + enrutado) para experimentos de robotica en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los modelos YOLO11s son ligeros (variante "s" de Ultralytics), por lo que en la practica caben en GPU de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponible en la model card. Por el tipo de modelos (YOLO11s y ACT) es razonable esperar GPUs de gama media o consumer, si bien no se confirma.
- Cabe en GPU consumer: probablemente si, al tratarse de YOLO11s y una politica ACT, pero no se aporta confirmacion ni modelo concreto.
- Opciones de despliegue: carga via `policy.router:RouterPolicy` desde `/weights`; los modelos YOLO se cargan con la libreria `ultralytics`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realitycheck-combo-policy | Paquete de percepcion + politicas ACT | no disponible | no aplica | AGPL-3.0 | Hugging Face (126 descargas) |
| YOLO11s (Ultralytics, base) | Detector/segmentador/pose | no disponible | no aplica | AGPL-3.0 | Publico |
| Politicas ACT genericas (ALOHA/ACT) | Imitation learning | no disponible | no aplica | variable | Publico |
| Otros paquetes de competicion "reality check" | no disponible | no disponible | no aplica | no disponible | no disponible |

La comparativa es limitada porque el paquete es un artefacto especifico de un equipo de competicion y no existen datos publicos de rendimiento para contrastar. Los YOLO11s base de Ultralytics y las implementaciones publicas de ACT son las referencias mas cercanas, pero no se dispone de metricas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso en ese sentido es inadecuado.
- Entrenado sobre renders del simulador y escenas sinteticas, no sobre datos reales; el rendimiento en el mundo fisico no esta documentado y probablemente degrade por la brecha sim2real.
- La model card no aporta metricas de precision, recall, mAP ni tasas de exito de las politicas; no es posible evaluar su calidad sin ejecutarla.
- El repositorio aparece con tamano 0.0 GB, lo que sugiere que los pesos podrian no estar efectivamente alojados o que la informacion esta incompleta; conviene verificar antes de usarlo.
- Licencia AGPL-3.0: uso comercial permitido solo si se cumple la clausula copyleft (distribucion del codigo fuente derivado). Los avisos de la descripcion del robot (`LICENSE-UR12e`, `LICENSE-2F140`) son independientes y deben respetarse.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero si existe riesgo de detecciones falsas o poses erroneas que el enrutador podria no filtrar.
- Sin soporte multilingue ni de idiomas: no aplica.
- Dependencia de la libreria `ultralytics` y de la version concreta de YOLO11 con la que se afinaron los pesos; cambios de version pueden romper la carga.
- Ausencia de documentacion sobre sesgos, dominios de validez y condiciones de fallo.

## Enlaces

- Hugging Face: https://huggingface.co/keanucz/realitycheck-combo-policy
- Ultralytics YOLO11 (documentacion): https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
