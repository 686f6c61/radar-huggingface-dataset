# escouting3128/manta-vision

## Resumen

Manta Vision es un conjunto de modelos de visión por computador en formato ONNX desarrollado por el equipo FRC 3128 para el proyecto Sonar, una aplicación que reconstruye trayectorias de robots a partir de vídeo de partidos de FIRST Robotics Competition directamente en el navegador. El paquete incluye cinco modelos especializados: detección de robots y color de alianza, lectura de números de equipo en los bumpers, detección de piezas de juego (fuel y estados), y un clasificador opcional de disparos.

El modelo está entrenado mediante un enfoque sim-to-real: los datos de robots y del lector combinan renders de simulación con pseudo-etiquetas derivadas de 40 partidos públicos de la temporada 2026, mientras que fuel y states se entrenan solo con renders de simulación. No se incluyen pesos preentrenados de terceros. Los partidos reales de test quedan fuera de todo el entrenamiento.

La relevancia actual reside en su despliegue ligero (ONNX Runtime Web con WebGPU y fallback a CPU), con pesos almacenados en fp16 y convertidos a fp32 al cargar, lo que permite ejecutar inferencia de visión en el navegador sin infraestructura de servidor. El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de deteccion de objetos y clasificacion; el modelo `shots` es YOLOv8n-cls segun la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision) |
| Tipos de cuantizacion | Pesos almacenados en fp16 y convertidos a fp32 al cargar |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (5 ficheros: `robots.onnx`, `fuel.onnx`, `states.onnx`, `reader.onnx`, `shots_real_v1.onnx`) |

Detalle de ficheros:

| Fichero | Modelo | Tamano | SHA-256 (prefijo) |
|---|---|---|---|
| `robots.onnx` | det_real_v1 | 6,4 MiB | `4e82cf0eccfc1689…` |
| `fuel.onnx` | fuel_v4_960 | 6,4 MiB | `7170ebb02155df42…` |
| `states.onnx` | fuel_states_v2 | 6,2 MiB | `d252c4628794f087…` |
| `reader.onnx` | reader_real_v2 | 45,5 MiB | `49c6525582aa9836…` |
| `shots_real_v1.onnx` | shot_real_v1 | 2,8 MiB | `48987866ba215a52…` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de los modelos de deteccion (`robots`, `fuel`, `states`, `reader`). El unico modelo con arquitectura identificada es `shots_real_v1.onnx`, que emplea YOLOv8n-cls partiendo de pesos COCO. Los nombres y formas de entrada/salida, asi como las reglas de decision del lector, se documentan en `manifest.json`.

El entrenamiento sigue una estrategia sim-to-real: `robots` y `reader` se entrenan con renders de simulacion mas pseudo-etiquetas de emisiones reales (40 partidos publicos de 2026, ronda 1 de datos reales de Manta Vision); `fuel` y `states` se entrenan exclusivamente con renders de simulacion. El modelo `shots` se entrena con emisiones reales (2026 Curie, 18 rondas de clasificacion) y etiquetas derivadas de voleas de atribucion de fuel del equipo 2102. Los partidos reales de test estan excluidos de todos los conjuntos de entrenamiento. No se emplean pesos preentrenados de terceros en el resto de modelos.

## Capacidades

- Deteccion de robots y clasificacion por color de alianza (`robots.onnx`).
- Lectura OCR de los seis numeros de equipo en los bumpers a partir de un recorte (`reader.onnx`).
- Deteccion de piezas de juego: fuel y estados (`fuel.onnx`, `states.onnx`), opcional.
- Clasificacion de disparos en emisiones reales (`shots_real_v1.onnx`), opcional.
- Ejecucion en navegador mediante ONNX Runtime Web, con aceleracion WebGPU y fallback a CPU.
- Integracion con verificacion de integridad: el proyecto Sonar fija un commit exacto y comprueba el SHA-256 de cada fichero antes de usarlo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Reconstruccion de trayectorias de robots en el navegador: `robots.onnx` detecta posicion y alianza en cada fotograma de video de partido, permitiendo generar la ruta del robot sin servidor backend gracias a la ejecucion en ONNX Runtime Web con WebGPU.
- Scouting automatizado de equipos: `reader.onnx` lee los numeros de equipo en los bumpers y los asocia a las detecciones de `robots.onnx`, automatizando la identificacion de robots en video de competicion.
- Analisis de piezas de juego: `fuel.onnx` y `states.onnx` localizan piezas y estados durante el partido para cuantificar posesion y recogida, usando solo renders de simulacion como entrenamiento.
- Clasificacion de disparos en retransmisiones: `shots_real_v1.onnx` clasifica eventos de disparo a partir de emisiones reales (Curie 2026), apoyandose en etiquetas de atribucion de fuel del equipo 2102.
- Validacion de modelos sim-to-real: la separacion entre datos de simulacion y emisiones reales, con partidos reales de test reservados, permite evaluar la brecha sim-to-real en un pipeline de vision de robotica competitiva.
- Despliegue en entornos con recursos limitados: al ocupar el repositorio completo unos 0,1 GB y usar fp16 con conversion a fp32, el conjunto es adecuado para aplicaciones web o dispositivos sin GPU dedicada, con fallback a CPU.
- Verificacion de integridad en produccion: el mecanismo de comprobacion de SHA-256 por fichero y fijado de commit permite auditar que los modelos desplegados coinciden con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan entre 2,8 MiB y 45,5 MiB por fichero (en fp16), por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no se especifican modelos concretos; el despliegue previsto usa WebGPU en el navegador con fallback a CPU.
- Compatibilidad con GPU de consumo: si, dado el tamano reducido de los modelos (el mayor es `reader.onnx` con 45,5 MiB).
- Opciones de despliegue: ONNX Runtime Web (WebGPU con fallback a CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision ONNX.
- Latencia y throughput: no disponibles. El modelo `shots` se ejecuta solo sobre video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manta Vision (este) | No disponible | No aplica | No disponible | AGPL-3.0 | Hugging Face, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede exigir la publicacion del codigo fuente derivado, lo que condiciona el uso comercial.
- Los modelos `fuel` y `states` se entrenan solo con renders de simulacion, por lo que su generalizacion a emisiones reales no esta garantizada.
- `robots` y `reader` dependen de pseudo-etiquetas derivadas de emisiones reales; la calidad de esas etiquetas condiciona el rendimiento.
- La model card no documenta sesgos, tasas de alucinacion ni metricas de error; no hay evaluacion cuantitativa publicada.
- El modelo esta orientado especificamente a FIRST Robotics Competition (temporada 2026) y no es transferible a dominios generales de deteccion.
- El modelo `shots` depende de etiquetas de atribucion de fuel del equipo 2102 y se ha entrenado con un conjunto limitado (18 rondas de clasificacion).
- No se especifican idiomas soportados ni requisitos de version de ONNX Runtime; la compatibilidad con WebGPU depende del navegador.
- El proyecto Sonar exige fijar un commit y verificar SHA-256, lo que implica que cambios en el repositorio pueden romper la integracion si no se actualiza la referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escouting3128/manta-vision
- Repositorio de codigo citado: Team 3128 `manta-scouting` (`apps/manta-vision`, `apps/simulator/src/vision`); no se proporciona URL directa en la informacion disponible.
