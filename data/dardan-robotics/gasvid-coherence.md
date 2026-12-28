# dardan-robotics/gasvid-coherence

## Resumen

GasVid Coherence es un conjunto de tres redes neuronales entrenadas por Dardan Robotics, Inc. para puntuar movimiento en observaciones infrarrojas de cinco segundos captadas por una camara estacionaria. El objetivo es la deteccion de gas mediante imagen optica infrarroja (optical gas imaging), concretamente metano, en entornos de investigacion con camara fija. El modelo se publica como clasificador de video (`video-classification`) en PyTorch bajo licencia CC-BY-4.0, con un repositorio de 0,0 GB y descargas nulas en el momento de la consulta.

La relevancia del modelo reside en su evaluacion por pares frente a candidatos anteriores: en el cohorte principal de 2.184 clips por encima de referencia y 312 de bajo flujo, el modelo comete 17 fallos frente a 37 del candidato previo con el mismo numero de revisiones y referencias marcadas. El modelo incorpora una politica de revision estacionaria con comprobaciones de movimiento y exposicion, y un historial de quince segundos que mantiene visible un resultado positivo mientras este entre las tres ultimas observaciones.

El autor restringe explicitamente el uso a investigacion de inspeccion offline y lo excluye de control de robots, parada de emergencia, autorizacion de despeje y sistemas de alarma. El modelo no produce mediciones de concentracion, identidad de gas ni caudal masico. No se dispone de informacion sobre arquitectura, numero de parametros, contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch; ensamblaje de tres redes semilla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no aplica (entrada de video de 40 fotogramas a 8 Hz, equivalentes a 5 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (ficheros de semilla activos y `baseline.safetensors` para reproduccion) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. La model card indica que Dardan Robotics entreno tres redes para puntuar movimiento en observaciones infrarrojas de cinco segundos, y que los tres ficheros de semilla constituyen el ensamblaje activo. El fichero `baseline.safetensors` se incluye unicamente para replicar la comparacion original. La entrada esperada son fotogramas originales conocidos o una matriz monocroma derivada de 320x240 con forma 40x240x320 y tipo `uint8`, donde los enteros denotan segundos en una linea de tiempo de presentacion de FFmpeg a 8 Hz.

El entrenamiento se realizo sobre los conjuntos de datos `dardan-robotics/gasvid-camera-windows`, `dardan-robotics/gasvid-replay-audit` y `dardan-robotics/voc-irleak-equipment-review`. La reproduccion del ajuste requiere los 31 ficheros MP4 originales autorizados, unos 32 GB libres para matrices en escala de grises y caches, y los scripts `decode.py`, `compare.py` y `verify_replay`. El cáculo de evaluacion se ejecuta con FFmpeg, FFprobe y Python 3.12. No se dispone de informacion sobre numero de tokens, composicion del dataset, RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de video en observaciones infrarrojas de cinco segundos captadas por camara estacionaria.
- Puntuacion de movimiento para deteccion de gas (metano) mediante imagen optica infrarroja.
- Politica de revision estacionaria con comprobaciones de movimiento, exposicion, rango bajo, fotogramas repetidos y excursion excesiva de exposicion.
- Historial de quince segundos con tres observaciones superpuestas: un resultado positivo permanece visible mientras este entre las tres ultimas observaciones.
- Gestion de estados de salida: positivo, referencia (secuencia completa de puntuaciones bajas aceptadas) y revision (casos ambiguos o con fallos de camara).
- Rechazo de entradas danadas: los 52 controles de entrada danada devolvieron revision.
- Verificacion de hashes de entrada y comparacion de puntuaciones en CPU y GPU.
- No produce mediciones de concentracion, identidad de gas ni caudal masico.
- No se dispone de informacion sobre tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa, audio ni modo de pensamiento.

## Casos de uso

- Investigacion de inspeccion offline de fugas: el modelo puntua clips de cinco segundos procedentes de camaras estacionarias y permite revisar manualmente los casos marcados como revision, reduciendo el numero de clips que requieren atencion humana.
- Auditoria de transferencia de camara: evaluado sobre el conjunto `voc-irleak-equipment-review`, el clasificador puntuo 64 de 65 rafagas por encima de referencia en 16 grabaciones VOC-IRLeak, lo que permite sondear la transferencia a camaras nuevas antes de un despliegue.
- Analisis de robustez ante ruido y deriva de exposicion: el modelo mantiene 21 fallos con ruido gaussiano de desviacion dos y 17 fallos con deriva de exposicion, frente a 67 y 38 del candidato previo, lo que lo hace adecuado para estudios de sensibilidad a condiciones de imagen.
- Deteccion de liberaciones en entornos controlados de investigacion: con 17 fallos frente a 37 del candidato previo en el cohorte nativo, sirve para priorizar clips en revisiones de liberaciones programadas.
- Seguimiento de secuencias de quince segundos: el historial de tres observaciones permite filtrar transitorios y reducir falsos positivos en revisiones por lotes, con 3 fallos de 2.002 ventanas elevadas en la comparacion de quince segundos.
- Validacion de pipelines de video: los scripts `verify.py`, `test_history.py` y `check_external.py` permiten comprobar checksums, imagenes centrales y coherencia entre CPU y GPU en un flujo reproducible.
- Estudio de desplazamiento de camara: el modelo fue evaluado con desplazamiento horizontal de un pixel y combinado con exposicion, mostrando 17 fallos en ambos casos, lo que resulta util para analizar tolerancia a montaje inestable.

## Benchmarks y rendimiento

Resultados por pares del autor (formato: fallos / referencias marcadas / clips diferidos a revision). Todas las comparaciones usan los mismos hashes de clip y los mismos recuentos de revision.

| Cohorte | Primer modelo | Candidato previo | Coherence |
|---|---:|---:|---:|
| Metraje nativo | 33 / 1 / 0 | 37 / 1 / 4 | 17 / 1 / 4 |
| Ruido sigma 2 | 32 / 6 / 0 | 67 / 1 / 0 | 21 / 1 / 0 |
| Deriva de exposicion | 7 / 204 / 0 | 38 / 1 / 6 | 17 / 1 / 6 |
| Desplazamiento alternativo de 1 px | 98 / 44 / 0 | 37 / 1 / 4 | 17 / 1 / 4 |
| Desplazamiento y exposicion | 16 / 210 / 0 | 38 / 1 / 6 | 17 / 1 / 6 |
| Franja anterior | 6 / 0 / 0 | 7 / 0 / 2 | 4 / 0 / 2 |
| Franja posterior | 11 / 0 / 0 | 12 / 0 / 0 | 4 / 0 / 0 |

El cohorte principal contiene 2.184 clips por encima de referencia y 312 clips de bajo flujo. Cuatro revisiones nativas son todas elevadas; contandolas como no resueltas, el resultado es de 21 clips elevados sin decision positiva frente a 41 del candidato previo. La franja anterior contiene 273 y 39 clips, y la posterior 455 y 65.

| Comparacion de quince segundos (2.288 ventanas superpuestas) | Elevados fallidos (de 2.002) | Bajo flujo marcado (de 286) |
|---|---:|---:|
| Primer modelo | 9 | 3 |
| Candidato previo | 7 | 3 |
| Coherence | 3 | 3 |

Los tres fallos restantes corresponden al ajuste elevado mas debil a 18,6 m registrados. Las 2.002 ventanas elevadas proceden de 91 intervalos elevados programados en 13 grabaciones.

| Prueba de transferencia | Resultado |
|---|---|
| VOC-IRLeak (16 grabaciones) | 64 de 65 rafagas puntuadas por encima de referencia |
| Verificacion CPU frente a GPU | 133 casos nativos, cero desacuerdos de decision |
| Controles de entrada danada | 52 de 52 devolvieron revision |
| Ajuste elevado mas debil a 18,6 m | Fallos reducidos de 21 a 10 de 48 clips de cinco segundos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; la model card menciona comparacion de puntuaciones en CPU y GPU, pero no especifica modelos de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion local con Python 3.12, FFmpeg y FFprobe; scripts `verify.py`, `test_history.py`, `check_external.py`, `plume.py` y `continuous.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: aproximadamente 32 GB libres para matrices en escala de grises y caches durante la reproduccion del ajuste.
- Latencia y throughput: no disponibles. La comprobacion de stream se realiza cada cinco segundos y el historial cubre quince segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cohorte nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GasVid Coherence | no disponible | 5 s (40 fotogramas a 8 Hz); historial de 15 s | 17 fallos / 1 referencia / 4 revisiones | CC-BY-4.0 | Hugging Face |
| Primer modelo de referencia | no disponible | 5 s | 33 fallos / 1 referencia / 0 revisiones | no disponible | no disponible |
| Candidato previo | no disponible | 5 s | 37 fallos / 1 referencia / 4 revisiones | no disponible | no disponible |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido por el autor a investigacion de inspeccion offline; prohibido su uso en control de robots, parada de emergencia, autorizacion de despeje y sistemas de alarma.
- No produce mediciones de concentracion, identidad de gas ni caudal masico.
- Una puntuacion baja puede producirse durante una liberacion; una puntuacion alta puede deberse a objetos en movimiento, calor, nubes o condiciones de imagen modificadas.
- Cambiar la camara, el sitio o el montaje requiere un benchmark separado.
- La saturacion en una camara nueva puede indicar desajuste de escena o de sensor; las puntuaciones de transferencia no pueden sostener una afirmacion de precision.
- No estan disponibles los tiempos de transicion de valvulas ni etiquetas verificadas de liberacion cero.
- La distancia de 18,6 m registrada supera el rango operativo declarado en el articulo; las estimaciones a mayor distancia dependen de muy pocas vistas.
- Rango bajo, fotogramas repetidos, excursiones excesivas de exposicion y movimiento residual pueden requerir revision; las puertas son empiricas y no distinguen todos los fallos de camara del gas en movimiento.
- Las ventanas superpuestas comparten fotogramas y un solo transitorio puede afectar a tres decisiones; los numeros no establecen tiempo de respuesta, fallos por hora ni recall de eventos independientes.
- El modelo puede presentar sesgos no documentados; no se dispone de informacion al respecto.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: el propio autor documenta 17 fallos y 1 revision en el cohorte nativo, y 21 fallos con ruido sigma 2.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; sin embargo, el autor limita explicitamente el uso a investigacion de inspeccion offline y excluye aplicaciones de seguridad.
- Advertencia para produccion: los resultados proceden de perturbaciones sinteticas sobre metraje real y no sustituyen una validacion en el sitio de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-coherence
- Dataset `gasvid-camera-windows`: https://huggingface.co/datasets/dardan-robotics/gasvid-camera-windows
- Dataset `gasvid-replay-audit`: https://huggingface.co/datasets/dardan-robotics/gasvid-replay-audit
- Dataset `voc-irleak-equipment-review`: https://huggingface.co/datasets/dardan-robotics/voc-irleak-equipment-review
- Politica de revision estacionaria: https://huggingface.co/dardan-robotics/gasvid-stationary-review
- Fichero de comprobaciones: `checks.json` (referenciado en la model card, sin URL completa disponible)
