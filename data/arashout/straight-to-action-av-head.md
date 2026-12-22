# arashout/straight-to-action-av-head

## Resumen

`straight-to-action-av-head` (identificador `vsav104`) es un modelo ligero de inferencia en formato ONNX publicado por el usuario `arashout` dentro del proyecto Straight to Action. Su funcion es clasificar por ventanas temporales de 0,5 segundos si un fragmento de video de voleibol corresponde a una accion en juego o no, a partir de caracteristicas audiovisuales precalculadas (VolleySplice AV104) en lugar de procesar el video bruto.

El modelo es el escalon "cheap tier" de la cascada de rally `ballgate-vsav104-x3ds4-2026-12-20`. Recibe como entrada un tensor `(1, bins, 104)` con caracteristicas AV104 normalizadas por percentiles dentro de cada grabacion y devuelve un tensor `(1, bins)` con la probabilidad de juego por cada bin de 0,5 s. Internamente es un ensemble de tres cabezas BiGRU (semillas 0, 1 y 2) cuya salida se promedia tras aplicar sigmoide, con la media y la desviacion tipica de las caracteristicas plegadas en los pesos.

Su relevancia es acotada pero clara: permite filtrar rapidamente horas de video deportivo para localizar rallies sin ejecutar modelos pesados de vision, con un coste computacional minimo y un formato ONNX directamente desplegable. No es un modelo de lenguaje ni un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 cabezas BiGRU (semillas 0, 1, 2) con salida sigmoide promediada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana por bins de 0,5 s; numero de bins no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo procesa secuencias de caracteristicas AV104 de VolleySplice (implementacion en Rust, `pipeline/av-features`), con 104 dimensiones por bin y un muestreo en los centros de bins de 0,5 s. Cada bin se normaliza mediante ranking percentil por grabacion antes de entrar al modelo. La cabeza esta formada por tres BiGRU independientes entrenadas con semillas 0, 1 y 2; la prediccion final es la media de las sigmoides de las tres cabezas, lo que reduce la varianza de la salida.

El entrenamiento se realizo sobre 26 partidos anotados durante 30 epocas. La media y la desviacion tipica de las caracteristicas estan plegadas en los pesos del modelo, de modo que la inferencia no requiere un paso de normalizacion externo. El artefacto se genero con el comando `model/eval_volleysplice.py export` del repositorio `arashout/straight-to-action`. No se documentan en la informacion disponible detalles sobre funcion de perdida, optimizador, aumentos de datos ni tecnicas de regularizacion adicionales.

## Capacidades

- Clasificacion binaria por bin temporal: estima la probabilidad de que un bin de 0,5 s pertenezca a una accion en juego (rally).
- Procesamiento de secuencias de caracteristicas audiovisuales AV104 precalculadas, no de video o audio brutos.
- Salida calibrada mediante sigmoide y promediada sobre un ensemble de tres semillas.
- Normalizacion por percentiles integrada en el pipeline de caracteristicas y estadisticas de normalizacion plegadas en los pesos.
- Inferencia en ONNX, portable a CPU, GPU y runtimes compatibles.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Deteccion automatica de rallies en retransmisiones de voleibol: el modelo recibe las caracteristicas AV104 de una grabacion completa y devuelve una curva de probabilidad por bin de 0,5 s que permite segmentar los tramos de juego frente a pausas, publicidad o repeticiones.
- Indexado y resumen de archivos deportivos: aplicando el modelo sobre horas de video se pueden generar marcas temporales de los puntos jugados para construir un indice navegable sin transcodificar el video.
- Filtrado previo en una cascada de analisis: al ser el "cheap tier" de la cascada `ballgate-vsav104-x3ds4-2026-12-20`, descarta rapidamente los tramos sin juego y reserva los modelos mas costosos para los candidatos que superan un umbral de probabilidad.
- Extraccion de estadisticas de duracion de rally: integrando la probabilidad por bin se obtiene la duracion estimada de cada punto y la distribucion de tiempos muertos entre rallies.
- Generacion de clips automaticos: los bins con probabilidad alta se agrupan en intervalos y se cortan con ffmpeg para producir resumenes de partido o clips para redes.
- Control de calidad de anotaciones: comparar la curva del modelo con las anotaciones manuales de 26 partidos permite detectar segmentos mal etiquetados o incidencias de grabacion.
- Despliegue en entornos con recursos limitados: al ser un modelo ONNX de tamano reducido (el repositorio ocupa 0,0 GB en la informacion disponible), puede ejecutarse en CPU junto al pipeline de extraccion de caracteristicas en una maquina sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, por lo que el modelo es muy pequeno y previsiblemente cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de tres BiGRU, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es mas que suficiente, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, con margen amplio, aunque no se publican cifras exactas de memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX; no hay pesos en safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de rallies de voleibol basados en caracteristicas AV104.

## Limitaciones y advertencias

- Entrenado solo con 26 partidos anotados y 30 epocas; la generalizacion a otras competiciones, camaras o calidades de video no esta documentada.
- Depende de las caracteristicas AV104 de VolleySplice; cualquier cambio en el pipeline de extraccion invalida el modelo.
- No procesa video ni audio brutos: requiere ejecutar antes el pipeline `pipeline/av-features`.
- El numero de bins de entrada y la duracion maxima de secuencia no se especifican en la informacion disponible.
- Riesgo de falsos positivos en repeticiones, celebraciones o planos de publicidad que compartan caracteristicas audiovisuales con el juego.
- No se documentan sesgos conocidos ni evaluacion por subconjuntos (genero, categoria, tipo de pista).
- Licencia MIT: permite uso comercial y modificacion, pero el modelo deriva de caracteristicas de VolleySplice (MIT) y conviene conservar los avisos de licencia correspondientes.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/arashout/straight-to-action-av-head
- Repositorio del proyecto: arashout/straight-to-action (referenciado en la model card; URL no disponible)
- VolleySplice (MIT): https://github.com/vafrederico/volleysplice
