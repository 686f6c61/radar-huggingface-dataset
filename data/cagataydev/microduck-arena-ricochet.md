# cagataydev/microduck-arena-ricochet

## Resumen

Ricochet es una politica de control entrenada para la simulacion MicroDuck Arena, una competicion de robots cuadrupedos tipo pato en la que el modelo debe completar una carrera de 6 metros con paradas y arranques ("stop-and-go") y una fase de frenado cuando el "gigante" gira. Lo desarrolla el usuario cagataydev y se distribuye como un fichero ONNX bajo la libreria `microduck`, con el pipeline declarado como `robotics`. No es un modelo de lenguaje: es una politica de control motriz para simulacion, etiquetada como `microduck-policy`, `simulation` y `sock-heist-6m`.

Su relevancia radica en el resultado oficial publicado: 5.063 s de media sobre las cinco salidas estandar, con 5/5 finalizaciones, frente a los 5.154 s de Quickstep (otra politica del mismo autor). Ademas, en la primera media segundo de sprint recorre 75,2 cm frente a los 62,8 cm de Quickstep, una mejora de 12,5 cm. El modelo esta pensado exclusivamente para simulacion ("Simulation only") y no se declaran parametros, contexto ni idiomas porque no aplican a este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control para robot cuadrupedo en simulacion (no se detalla la red concreta; se distribuye como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB |
| Entrada de control | Comando forward de 0,20 m/s (entrada de control, independiente de la velocidad real) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tipo de politica, observaciones, acciones). Se sabe que la politica se exporta a ONNX y se ejecuta dentro del entorno de simulacion MicroDuck Arena mediante el runner 5 en Linux, y que fue entrenada sobre las cinco salidas estandar del circuito ("Both policies trained on all five starts"). El autor menciona que tanto Ricochet como Quickstep ensayaron esas cinco salidas durante el entrenamiento.

El entrenamiento parece orientado a mejorar la fase inicial de arranque: Ricochet parte con los tobillos mas separados en vertical (31,3 mm frente a 17,5 mm de Quickstep) y realiza un primer paso mas largo, con una separacion fore-aft de tobillos de 70,6 mm a los 0,2 s frente a 36,0 mm de Quickstep. No se indican numero de tokens, dataset, ni si hubo RL/RLHF/DPO; en el contexto de una politica de control, esos terminos no aplican y no se proporciona informacion equivalente (episodios, recompensas, algoritmo de entrenamiento).

## Capacidades

- Control motriz de un robot cuadrupedo simulado en una carrera de 6 m con fases de parada y arranque.
- Gestion de una fase de frenado cuando el "gigante" gira durante 0,4 s y marca la posicion del tronco; el modelo mantiene la deriva por debajo de los 30 mm permitidos (deriva maxima observada de 29,5 mm en la salida 1).
- Finalizacion fiable: 5/5 en las salidas estandar y 64/64 en la validacion separada.
- Generalizacion a salidas no familiares: en 1.024 salidas adicionales (semillas 91256400-91257423) obtuvo resultados identicos a Quickstep (diferencia de 0,0000 s) y una ventaja de +32,3754 s frente al lider del evento en el momento del test.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es una politica de control, no un modelo generativo de texto.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Benchmarking de politicas de locomocion: usar Ricochet como referencia de rendimiento en el circuito Sock Heist 6m para comparar nuevas politicas con la metrica oficial (5.063 s) y con la metrica de la primera media segundo (75,2 cm).
- Investigacion en arranque y frenado: el modelo sirve como caso de estudio de como un primer paso mas largo (separacion fore-aft de tobillos de 70,6 mm a 0,2 s) reduce el tiempo total en 91 ms frente a Quickstep.
- Validacion de controladores en simulacion: integrar `policy.onnx` en el runner 5 de MicroDuck Arena para reproducir los resultados oficiales en Linux antes de someter una politica a la competicion.
- Pruebas de robustez ante condiciones no vistas: emplear las 1.024 salidas adicionales con semillas fijas (91256400-91257423) para evaluar la generalizacion de politicas candidatas frente a Ricochet.
- Estudio de estabilidad postural: usar las metricas de inclinacion maxima del tronco (18,9 grados) y rango de tobillo (17,2 cm) para calibrar limites de seguridad en control de cuadrupedos.
- Docencia en robotica y aprendizaje por refuerzo: el repositorio incluye videos de camara lenta (`opening.mp4`), replay (`replay.mp4`) y ficheros JSON de evaluacion, utiles como material didactico para explicar el diseno de recompensas y la evaluacion reproducible.
- Reproducibilidad de competiciones: los ficheros `official.json`, `evaluation.json`, `replication.json` y `SHA256SUMS` permiten auditar resultados y verificar integridad de los pesos.

## Benchmarks y rendimiento

Resultados oficiales y comparativas publicados en la model card:

| Modelo | Recorrido (cm) | Rango tobillo (cm) | Inclinacion pico | Oficial (s) | Finalizaciones en 1.024 | Media con penalizaciones (s) |
|---|---:|---:|---:|---:|---:|---:|
| Ricochet | 75,2 | 17,2 | 18,9° | 5,063 | 1.021 | 7,6246 |
| Quickstep | 62,8 | 16,2 | 13,7° | 5,154 | 1.021 | 7,6246 |
| Lider del evento en test | 81,3 | 20,1 | 12,8° | 4,752 | 0 | 40,0000 |

Resultados por salida estandar (Linux, runner 5):

| Salida | Quickstep (s) | Ricochet (s) | Ricochet en Apple (s) | Primera marca (m) | Deriva (mm) |
|---|---:|---:|---:|---:|---:|
| 1 | 4,995 | 4,920 | 4,920 | 1,706 | 29,5 |
| 2 | 5,435 | 5,410 | 5,410 | 1,811 | 24,9 |
| 3 | 5,075 | 4,975 | 4,975 | 2,315 | 23,9 |
| 4 | 5,095 | 4,955 | 5,070 | 2,191 | 27,1 |
| 5 | 5,170 | 5,055 | 5,055 | 1,839 | 28,0 |

Mediciones de la primera media segundo (medias de las cinco salidas estandar en Apple silicon):

| Medicion | Quickstep | Ricochet |
|---|---:|---:|
| Tronco x al iniciar el cronometro | 8,8 cm | 15,2 cm |
| Separacion vertical de tobillos al inicio | 17,5 mm | 31,3 mm |
| Separacion fore-aft de tobillos a 0,2 s | 36,0 mm | 70,6 mm |
| Separacion fore-aft de tobillos a 0,5 s | 78,5 mm | 35,1 mm |

Validacion separada: 64/64 finalizaciones con una media de 7,451 s. En salidas no familiares: +0,0000 s frente a Quickstep (IC 95%: 0,0000 a 0,0000) y +32,3754 s frente al lider del evento (IC 95%: 32,2492 a 32,4765).

## Requisitos de hardware

- No se especifican requisitos de VRAM ni GPU. El artefacto es un fichero ONNX de una politica de control para simulacion, no un modelo de lenguaje; el tamano del repo es de 0,0 GB.
- El autor reporta ejecuciones en Linux (runner 5) y en Apple silicon, lo que sugiere que el modelo se ejecuta en CPU y en hardware Apple sin necesidad de GPU dedicada.
- Opciones de despliegue: el entorno de simulacion MicroDuck Arena y el runner 5; el modelo se carga como `policy.onnx` junto con `manifest.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma explicita; el unico dato temporal es que la carrera completa se resuelve en torno a 5 s de tiempo simulado.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial (s) | Finalizaciones en 1.024 | Recorrido primera 0,5 s (cm) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ricochet | Politica de control (ONNX) | 5,063 | 1.021 | 75,2 | no disponible | Hugging Face, repo publico |
| Quickstep | Politica de control | 5,154 | 1.021 | 62,8 | no disponible | Hugging Face, repo publico |
| Lider del evento en test | Politica de control | 4,752 | 0 | 81,3 | no disponible | Arena (Space de Pollen Robotics) |

Ricochet mejora a Quickstep en 91 ms en la carrera oficial y en 12,5 cm en la primera media segundo, pero es mas lento que el lider del evento en test (4,752 s), que sin embargo no completa ninguna de las 1.024 salidas adicionales (0 finalizaciones, media con penalizaciones de 40,0000 s). Ricochet presenta mayor inclinacion pico del tronco (18,9° frente a 13,7° de Quickstep y 12,8° del lider).

## Limitaciones y advertencias

- Uso exclusivamente en simulacion: la model card indica explicitamente "Simulation only"; no hay evidencia de transferencia a un robot fisico.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco claro y debe consultarse con el autor antes de reutilizarlo.
- Deriva ajustada al limite: en la salida 1 la deriva maxima fue de 29,5 mm frente a un limite de 30 mm, un margen de solo 0,5 mm; pequenos cambios en el entorno podrian provocar fallos.
- Generalizacion limitada a salidas conocidas: en las 1.024 salidas adicionales el rendimiento es identico a Quickstep (diferencia 0,0000 s), lo que sugiere que la mejora se concentra en las cinco salidas estandar sobre las que se entreno.
- Mayor inclinacion del tronco (18,9°) que sus competidores, lo que puede ser relevante si se traslada a plataformas con restricciones de estabilidad.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque no es un modelo de lenguaje; no aplican.
- El resultado oficial solo lo fija la Arena; las metricas de validacion y de salidas no familiares son informativas y no afectan a la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-ricochet
- Politica ONNX: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/manifest.json
- Datos de evaluacion: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/official.json
- Mediciones de apertura: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/field-check.json
- Semillas y resultados pareados: https://huggingface.co/cagataydev/microduck-arena-ricochet/blob/main/replication.json
- Revision de competicion: https://huggingface.co/cagataydev/microduck-arena-ricochet/tree/153ee0e86d92b54f475ec2c427840fa79b3679c0
- Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABPQATQRWQP4Z9K607P
- Replay en la Arena: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABPQATQRWQP4Z9K607P
- Quickstep (modelo comparable): https://huggingface.co/cagataydev/microduck-arena-quickstep
- Replay de Quickstep: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABNHY75K67Q3XE9GCSS
- Replay del lider del evento: https://pollen-robotics-microduck-arena.hf.space/#/r/01MA272H0TV21DS578RTNW
