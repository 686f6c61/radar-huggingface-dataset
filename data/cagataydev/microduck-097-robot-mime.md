# cagataydev/microduck-097-robot-mime

## Resumen

`cagataydev/microduck-097-robot-mime` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot bípedo con forma de pato (microduck). La política ejecuta una rutina de "mimo" de 10 segundos en la que el pico traza tres lados de un rectángulo imaginario y regresa al centro, siguiendo una secuencia de comandos de movimiento. El modelo se distribuye como un actor ONNX que debe ejecutarse junto a un host de simulación que aporta la secuencia de comandos y la física.

Forma parte de una colección de 100 políticas experimentales del mismo autor (colección microduck), entrenadas con el framework mjlab sobre simulación física. La política se construye sobre una red base congelada (VelStand) que proporciona los objetivos articulares originales, y sobre ella se entrena una red pequeña de correcciones motoras acotadas. El entrenamiento emplea 1.024 mundos paralelos, 128 actualizaciones de PPO, rollouts de 32 pasos y semilla 330468.

Es relevante como ejemplo reproducible de entrenamiento de políticas de locomoción y manipulación con el pico en simulación, con evaluación exhaustiva publicada (96/96 ensayos completos en condiciones frescas y 32/32 bajo estrés de retardo y fricción). No es un modelo de lenguaje: es un controlador de robótica en simulación, sin capacidades de texto, visión ni razonamiento simbólico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red base congelada (VelStand); política PPO para control robótico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; no aplica a un controlador robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor exportado); requiere host de simulación acompañante |

## Arquitectura y entrenamiento

La política es un actor ONNX que se ejecuta a 50 Hz junto a un generador de comandos y un simulador físico. Sobre una red VelStand congelada que suministra los objetivos articulares originales, se entrena una red pequeña de correcciones motoras acotadas mediante PPO en mjlab. El entrenamiento usó 1.024 mundos paralelos, 128 actualizaciones de PPO, rollouts de 32 pasos y semilla 330468. Las señales de comando (yaw y pitch espejados) describen la trayectoria del pico; el evaluador independiente reconstruye la posición de la punta del pico a partir del mecanismo simulado.

La evaluación se realiza con un evaluador CAD completo que comprueba límites articulares y contacto con el suelo cada 5 ms. Se exige que los dos bordes horizontales cubran 43 mm multiplicados por la escala solicitada, que la subida supere 9 mm y que el desplazamiento cruzado se limite a 16 mm por borde. Un plano virtual fijo está a 77 mm delante del origen del mundo con 23 mm de tolerancia en profundidad. No se entrenó contacto con pared real ni fuerzas de superficie; el "release" consiste en recentrar pico y cabeza.

## Capacidades

- Ejecución de una rutina de mimo de 10 segundos: el pico traza tres lados de un rectángulo imaginario y regresa al centro.
- Control de ángulos finos de cuello y mirada (yaw y pitch) mediante señales de comando espejadas.
- Seguimiento de una secuencia de comandos temporal (timing e intención) suministrada por el host.
- Operación en simulación física a 50 Hz con física y retardo de actuadores variables.
- Robustez a variaciones de tensión (6,50–8,19 V), fricción (multiplicadores 0,71 y 1,29), lado de inicio y retardo de motor (35 ms en pruebas de estrés).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un controlador de robótica.

## Casos de uso

- Evaluación de políticas de locomoción bípeda en simulación: el modelo sirve como caso de referencia para medir seguimiento de trayectoria del pico, error de cabeza y márgenes articulares bajo condiciones físicas variables.
- Reproducción de experimentos de RL con mjlab: la configuración publicada (1.024 mundos, 128 actualizaciones PPO, semilla 330468) permite replicar el entrenamiento y comparar con la red base congelada.
- Estudio de correcciones motoras acotadas sobre políticas congeladas: el enfoque de entrenar una red pequeña sobre VelStand es aplicable a otros robots y tareas de seguimiento fino.
- Pruebas de robustez ante retardo de actuadores y fricción: el conjunto de 32 casos de estrés (retardo fijo de 35 ms, fricción 0,71 y 1,29) sirve como banco de pruebas para controladores en condiciones no nominales.
- Generación de datos sintéticos de movimiento para animación o demostraciones robóticas: los MP4 y trazas publicados (chapters.mp4, paired.mp4, motion.png) documentan el movimiento medido.
- Validación de evaluadores CAD y criterios de paso: los umbrales publicados (43 mm por borde, 9 mm de subida, 16 mm de desplazamiento cruzado, 77 mm de plano virtual) pueden reutilizarse como especificación de test en otros proyectos.
- Comparación base vs. entrenado: el par de controladores (base walker y trained) con los mismos comandos y física permite analizar si el entrenamiento aporta ventaja reproducible (en este caso, 0 ganancias y 0 pérdidas en 96 casos).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Ensayos completos (condiciones frescas) | 96 / 96 |
| Tres bordes (mediana sobre ensayos frescos) | 134,8 mm |
| Inclinación máxima | 2,3° |
| Margen articular mínimo | 16,77° |
| Ensayos de estrés (retardo 35 ms, fricción 0,71 y 1,29) | 32 / 32 |
| Margen articular mínimo en estrés | 16,98° |
| Banderas de alta inclinación o contacto no podal en estrés | 0 |

Comparativa base vs. entrenado en los mismos 96 casos:

| Actor | Completos | Chequeos individuales | Error de cabeza | Alta inclinación o contacto no podal |
|---|---:|---:|---:|---:|
| Base walker | 96/96 | 576/576 | 6,24° | 0 |
| Entrenado | 96/96 | 576/576 | 5,44° | 0 |

El error de cabeza es la diferencia RMS respecto a los cuatro desplazamientos comandados de cabeza y cuello tras una alineación fija de 100 ms. Los chequeos individuales cuentan solo eventos de movimiento; un pase completo exige además los chequeos de postura y articulaciones. El autor indica que una sola semilla no establece una ventaja repetible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor es una red pequeña exportada a ONNX, pero no se publica el número de parámetros ni el consumo de memoria.
- GPU recomendadas: no disponible; al ser un controlador ONNX de bajo coste computacional, es plausible ejecutarlo en CPU, pero no se documenta.
- Cabe en GPU de consumo: no disponible explícitamente; el tamaño del repositorio es de 0,0 GB y el actor es ONNX, lo que sugiere requisitos muy bajos, aunque no se confirma.
- Opciones de despliegue: ejecución del actor ONNX junto al host de simulación (`stage_host.py`) y el manifiesto (`manifest.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible; el control se ejecuta a 50 Hz según el generador de comandos, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-097-robot-mime | Política RL robótica (ONNX) | no disponible | no aplica | 96/96 frescos, 32/32 estrés | no disponible | Hugging Face |
| microduck-096-stadium-wave | Política RL robótica (misma colección) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| microduck-098-talent-show | Política RL robótica (misma colección) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a la pertenencia a la misma colección de 100 políticas microduck.

## Limitaciones y advertencias

- Modelo experimental y de simulación únicamente: no se entrenó contacto con pared real ni fuerzas de superficie; el "release" es un recentrado, no una interacción física real.
- Requiere el host de simulación acompañante (`stage_host.py`) y la secuencia de comandos; un input constante del panel no reproduce la rutina completa.
- Una sola semilla de entrenamiento: el propio autor advierte que no se puede establecer una ventaja repetible frente a la red base (0 ganancias y 0 pérdidas en 96 casos).
- Sin licencia declarada: no se especifican términos de uso comercial ni restricciones; debe consultarse al autor antes de cualquier uso en producción.
- Sin datos de parámetros, cuantización ni requisitos de hardware publicados, lo que dificulta planificar el despliegue.
- Etiqueta de idioma "en" en la model card, pero no aplica a un controlador robótico; no tiene capacidades de texto, visión ni razonamiento.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje); el riesgo relevante es de fallo de seguimiento o violación de límites articulares fuera de las condiciones evaluadas.
- Los umbrales de pase (43 mm por borde, 9 mm de subida, 16 mm de desplazamiento cruzado, plano virtual a 77 mm con 23 mm de tolerancia) son específicos de esta rutina y no generalizan a otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-097-robot-mime
- Colección completa (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (096 Stadium Wave): https://huggingface.co/cagataydev/microduck-096-stadium-wave
- Política siguiente (098 Talent Show): https://huggingface.co/cagataydev/microduck-098-talent-show
- Vídeo de la rutina (MP4): https://huggingface.co/cagataydev/microduck-097-robot-mime/resolve/main/mime.mp4
- Vídeo por capítulos: https://huggingface.co/cagataydev/microduck-097-robot-mime/resolve/main/media/chapters.mp4
- Vídeo comparativo base vs. entrenado: https://huggingface.co/cagataydev/microduck-097-robot-mime/resolve/main/paired.mp4
- Host de simulación: https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/stage_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/mime.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/evidence/fresh-mime-127.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/evidence/stress-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-097-robot-mime/blob/main/evidence/stress-mime-127.json
- Trabajo de entrenamiento mjlab PPO: https://huggingface.co/jobs/cagataydev/6b2587b9b24e6835cb5844e2
