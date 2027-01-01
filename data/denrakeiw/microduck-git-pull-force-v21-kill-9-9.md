# DenRakEiw/microduck-git-pull-force-v21-kill-9-9

## Resumen

`microduck-git-pull-force-v21-kill-9-9` es una política de control para el robot microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y distribuida en formato ONNX. El autor, DenRakEiw, la presenta como una entrada para la competición "Tug of War" (tira y afloja) del roboticro microduck, con la aclaración explícita de que es una política de simulación, no destinada a un robot físico.

El modelo resuelve una tarea concreta de locomoción y fuerza: mantener una marcha que tire de forma sostenida y permanente ("perpetual policy"), con 61 dimensiones de observación y 14 acciones a 50 Hz. Se entrenó mediante self-play y contra políticas publicadas como sparring partners, principalmente `dafrost22/tug-life-v2`, sin copiar datos ni "action tapes" de las mismas: la puntuación procede íntegramente de la red.

Es relevante ahora como ejemplo reciente (enero de 2027) de políticas de control compactas exportadas a ONNX con normalizador de observaciones integrado, consumibles por `robotctl` en el robot real sin preprocesado adicional. Sin embargo, la información publicada es mínima: no hay datos sobre número de parámetros, licencia, idiomas ni benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política RL para control robótico (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` con esquema 2 de manifiesto de política de microduck |

## Arquitectura y entrenamiento

La política se describe como "una red de Tug of War" que procesa una observación de 61 dimensiones y emite 14 acciones a 50 Hz, con comportamiento perpetuo: la marcha continúa hasta que se recibe orden contraria. El normalizador de observaciones está integrado en `policy.onnx`, de modo que el modelo consume observaciones en bruto. No se especifica si la red es un MLP, transformer u otra familia, ni su número de capas o neuronas.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios no confirmados. Se combinó self-play con entrenamiento frente a oponentes publicados como sparring partners, principalmente `dafrost22/tug-life-v2`. La versión final es un promedio de pesos (de un cuarto a tres cuartos) entre la versión propia v18 y una ejecución de entrenamiento extra que la continuaba. No se mencionan técnicas como RLHF, DPO, decodificación especulativa ni atención lineal; no aplican en este dominio.

## Capacidades

- Control locomotor perpetuo del microduck: mantiene una marcha de tracción continuada sin episodios de reinicio, cargada en una ranura de política del robot.
- Entrada de 61 dimensiones de observación y salida de 14 acciones a 50 Hz, directamente compatible con `robotctl`.
- Normalización de observaciones integrada en el modelo ONNX: acepta observaciones sin preprocesar.
- Comportamiento entrenado para la tarea "Tug of War" (tira y afloja) frente a oponentes.
- Capacidad descrita como permanente: no se detiene por sí misma hasta recibir una orden explícita.
- No se documentan capacidades de visión, audio, lenguaje natural, tool calling ni razonamiento multi-paso.

## Casos de uso

- Competición de Tug of War en simulación: la política puede cargarse en un entorno simulado del microduck para enfrentarla a otras políticas entrenadas, comparando su resistencia en la tarea de tracción.
- Evaluación de políticas rivales como sparring partner: al haber sido entrenada frente a `dafrost22/tug-life-v2`, puede usarse como oponente de referencia para medir el progreso de nuevas políticas en la misma tarea.
- Carga en robot físico mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v21-kill-9-9`: el comando documentado permite desplegarla en el microduck real si se desea, aunque el autor advierte de que fue pensada para simulación.
- Banco de pruebas de integración de manifiestos de política: su `manifest.json` sigue el esquema 2 del manifiesto de política de microduck, por lo que sirve para validar el pipeline de carga y despliegue del daemon.
- Estudio de self-play y promediado de pesos: la descripción de mezcla entre v18 y una continuación de entrenamiento (de un cuarto a tres cuartos) la convierte en un caso de estudio reproducible sobre interpolación de pesos en políticas RL.
- Referencia para entrenamientos con oponentes publicados: documenta el uso de `dafrost22/tug-life-v2` como sparring sin transferencia de datos, útil como plantilla metodológica para recetas de entrenamiento con oponentes ajenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica que la puntuación o evaluación ("rating") procede de la propia red y no de "action tapes" incrustadas, pero no se aportan cifras concretas de rendimiento en competición ni de metricas de locomoción.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB en la ficha de Hugging Face, lo que sugiere un modelo de tamaño reducido, pero no se detalla el número de parámetros.
- GPU recomendadas: no disponible. Dado el tipo de política (61-D de entrada, 14 acciones, 50 Hz), lo previsible es que se ejecute en la CPU de a bordo del microduck; no se confirma en la información.
- Compatibilidad con GPU de consumo: no disponible, pero por el tamaño y la frecuencia (50 Hz, 14 salidas) es plausible que no requiera GPU dedicada; dato no confirmado.
- Opciones de despliegue: inferencia vía ONNX Runtime; carga en robot con `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v21-kill-9-9`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la especificación de ejecución es a 50 Hz, lo que implica un periodo de 20 ms por paso, pero no se publican medidas reales de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v21-kill-9-9` | Política RL para microduck (Tug of War) | 61-D obs / 14 acción, 50 Hz | ONNX | no disponible | Hugging Face, 0 descargas, 0 likes |
| `dafrost22/tug-life-v2` | Política RL para microduck (opponente sparring) | no disponible | no disponible | no disponible | citado como sparring partner |
| Versiones previas del autor (v18) | Política RL para microduck | no disponible | no disponible | no disponible | referenciada en la model card, sin ID de repo |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas para establecer una comparación cuantitativa. La comparativa se limita a las referencias textuales de la model card.

## Limitaciones y advertencias

- La propia model card declara "simulation only, not for a real robot": la política está pensada para simulación y puede no transferir de forma fiable a hardware físico.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- No se especifica el número de parámetros ni la arquitectura de la red, lo que dificulta reproducir el entrenamiento.
- El entrenamiento se exportó desde un checkout con cambios no confirmados: la trazabilidad exacta de los pesos no está garantizada.
- La versión final es un promedio de pesos entre v18 y una continuación de entrenamiento, con pesos relativos en un rango ("de un cuarto a tres cuartos"); la receta exacta no está fijada en la documentación.
- No hay evidencia de benchmarks ni de resultados de competición publicados; el rendimiento real frente a otras políticas no puede verificarse con los datos disponibles.
- Al ser una política perpetua, las salvaguardas de parada deben gestionarse desde el entorno de control (`robotctl`), no desde el propio modelo.
- No aplican consideraciones de sesgo lingüístico ni de alucinación por ser un modelo de control, pero sí el riesgo de comportamiento no anticipado ante observaciones fuera de distribución.
- El repositorio en Hugging Face es de 0,0 GB y no tiene descargas ni likes; la validación por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v21-kill-9-9
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
