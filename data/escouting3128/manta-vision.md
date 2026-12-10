# escouting3128/manta-vision

## Resumen

Manta Vision (v1) es una colección de cuatro modelos ONNX desarrollados por el equipo de robótica FRC Team 3128 para Sonar, una aplicación que reconstruye trayectorias de robots a partir de vídeo de partidos directamente en el navegador. El paquete incluye un detector de robots y color de alianza (`robots.onnx`), un lector de dorsales de equipo en el parachoques (`reader.onnx`), y dos detectores opcionales de piezas de juego (`fuel.onnx` y `states.onnx`). Los modelos están entrenados exclusivamente con renders del simulador propio del equipo, aplicando una estrategia de sim-to-real en la que las retransmisiones reales se usan solo para pruebas.

La relevancia de esta publicación es doble. Por un lado, es un ejemplo práctico de despliegue de visión por computador en el navegador mediante ONNX Runtime Web con WebGPU y fallback a CPU, sin dependencia de servidores. Por otro lado, demuestra un flujo de entrenamiento puramente sintético para tareas de detección y OCR en un dominio muy específico (retransmisiones de competiciones FIRST Robotics), con pesos ligeros (6-45 MiB) y verificación de integridad por SHA-256 en cada carga.

Se trata de modelos pequeños de detección de objetos y OCR, no de un modelo de lenguaje: no hay parámetros de contexto, generación de texto ni capacidades conversacionales. La información disponible no detalla el número de parámetros ni la arquitectura interna más allá de que los detectores derivan de Ultralytics YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detectores derivados de Ultralytics YOLO (fine-tuned) y un modelo OCR (`reader_sim_v5`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | Pesos en fp16, convertidos a fp32 en carga; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (OCR de dorsales numéricos de equipo) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con `manifest.json` que describe nombres, formas y reglas de decisión) |

Detalle de los ficheros:

| Fichero | Modelo | Tamano | Funcion |
|---|---|---|---|
| `robots.onnx` | det_v8b | 6,4 MiB | Detección de robots y color de alianza |
| `fuel.onnx` | fuel_v4_960 | 6,4 MiB | Detección de piezas de juego (opcional) |
| `states.onnx` | fuel_states_v2 | 6,2 MiB | Detección de estados de piezas (opcional) |
| `reader.onnx` | reader_sim_v5 | 45,5 MiB | OCR de los seis dorsales de equipo en el parachoques |

## Arquitectura y entrenamiento

Los tres detectores (`robots`, `fuel`, `states`) son fine-tunings de pesos Ultralytics YOLO, de ahí que hereden la licencia AGPL-3.0. El cuarto componente, `reader`, es un modelo de reconocimiento de texto orientado a leer los números de equipo impresos en el parachoques del robot, con reglas de decisión documentadas en `manifest.json`. Los pesos se almacenan en fp16 y se convierten a fp32 al cargarlos, lo que reduce el tamaño del repositorio (0,1 GB en total) manteniendo la precisión de inferencia.

El entrenamiento es puramente sintético: los modelos se entrenaron solo con renders del simulador del equipo (`apps/simulator/src/vision`), y las retransmisiones reales se reservaron para evaluación. No se incluyen pesos preentrenados de terceros más allá de la base Ultralytics YOLO. No se proporcionan datos sobre número de imágenes de entrenamiento, composición del dataset, aumentos aplicados ni métricas de validación. La integración en producción pincha una revisión exacta del repositorio y verifica el SHA-256 de cada fichero antes de usarlo.

## Capacidades

- Detección de robots en fotogramas de vídeo, incluyendo clasificación del color de alianza.
- OCR de dorsales de equipo (seis números de alineación) sobre un recorte del parachoques.
- Detección de piezas de juego y de sus estados (componentes opcionales).
- Inferencia en navegador con ONNX Runtime Web, aceleración WebGPU y fallback a CPU.
- Ejecución local sin servidor: los pesos se descargan y se verifican por hash en el cliente.
- No soporta tool calling, agentes, generación de texto, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reconstrucción de trayectorias en Sonar: los detectores `robots` alimentan el pipeline que reconstruye el recorrido de cada robot a partir del vídeo del partido, con el contexto temporal que aporta la secuencia de fotogramas.
- Scouting automatizado de alianzas: el OCR `reader` extrae los números de equipo del parachoques para asociar cada robot detectado a su equipo y generar estadísticas por partido.
- Análisis post-partido en el navegador: un analista sube el vídeo y obtiene posiciones y equipos sin instalar software ni enviar material a un servidor, gracias al despliegue ONNX Runtime Web.
- Etiquetado asistido de vídeo: las detecciones sirven como preanotación para revisar y corregir manualmente, acelerando la creación de datasets reales a partir de retransmisiones.
- Investigación en sim-to-real: el paquete es un caso reproducible de entrenamiento solo con renders y evaluación con datos reales, útil para estudiar la brecha de dominio en detección y OCR.
- Docencia y prototipado de visión en el navegador: sirve como referencia de integración de varios modelos ONNX pequeños con WebGPU y verificación de integridad por hash.
- Análisis de piezas de juego (opcional): `fuel` y `states` permiten cuantificar la interacción con piezas del juego cuando el caso de uso lo requiere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los modelos suman unos 65 MiB de pesos; la inferencia en fp32 requiere del orden de decenas de MiB de memoria, holgadamente dentro de cualquier GPU integrada o dedicada.
- GPU recomendadas: no se especifican; el despliegue objetivo es el navegador con WebGPU, por lo que cualquier GPU compatible con WebGPU es suficiente. En servidor, una GPU consumer modesta basta.
- Cabe en GPU consumer: sí, con margen amplio; también funciona en CPU mediante el fallback de ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o CPU) es el objetivo documentado; al ser ONNX, también puede ejecutarse con ONNX Runtime nativo, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, los detectores derivan de Ultralytics YOLO (licencia AGPL-3.0) y comparten su familia de arquitectura, pero no se han publicado métricas que permitan una comparación cuantitativa con otras variantes YOLO ni con modelos de OCR genéricos.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: el rendimiento en retransmisiones reales puede degradarse por la brecha de dominio (iluminación, ángulos de cámara, compresión de vídeo, oclusiones).
- Sin métricas publicadas: no hay datos de precisión, recall ni exactitud del OCR que permitan estimar el error en producción.
- El OCR está especializado en dorsales numéricos de equipo en parachoques; no es un OCR de propósito general.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a publicar el código fuente derivado; conviene revisar las implicaciones antes de un uso comercial.
- Los detectores heredan la licencia AGPL-3.0 de los pesos Ultralytics YOLO de los que derivan.
- Dependencia de una revisión exacta del repositorio y de la verificación SHA-256: cualquier actualización de pesos requiere actualizar el manifiesto y los hashes en Sonar.
- No hay información sobre sesgos, idiomas soportados ni robustez frente a dominios distintos de las retransmisiones de FRC.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso externo ni de mantenimiento más allá de la actualización inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escouting3128/manta-vision
- Repositorio de código del equipo (manta-scouting, rutas `apps/manta-vision` y `apps/simulator/src/vision`): no se proporciona URL directa en la información disponible.
- Paper, blog o demo: no disponibles.
