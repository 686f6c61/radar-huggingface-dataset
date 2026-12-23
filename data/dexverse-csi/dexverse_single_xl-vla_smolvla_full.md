# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_full

## Resumen

DexVerse_single_XL-VLA_smolvla_full es un checkpoint de politica visio-lenguaje-accion (VLA) para manipulacion robotica diestra, publicado por Dexverse-CSI. Se trata de un fine-tuning completo de SmolVLA sobre las 60 celdas de un brazo del benchmark DexVerse (10 tareas x 6 manos derechas), con el objetivo de evaluar la transferencia entre distintas morfologias de mano (cross-embodiment).

El modelo incorpora un codificador y decodificador por mano alineados mediante una perdida de pinza (pinch loss) sobre un espacio latente compartido de dimension 32, entrenado con las 60 celdas, mas una cabeza de acciones basica y dos vistas de muneca simuladas. El entrenamiento se realizo durante 20.000 pasos con batch global de 128 y semilla 42, sin incluir el nombre de la mano en la instruccion.

Su relevancia radica en que sirve como linea base XL-VLA para comparar estrategias de comparticion de representacion entre manos roboticas heterogeneas. El checkpoint ocupa 0,9 GB y contiene 450.067.785 parametros, lo que lo situa en un rango manejable para inferencia en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (politica visio-lenguaje-accion) con codificador/decodificador por mano y espacio latente compartido de dimension 32 |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA y aplica fine-tuning completo. Sobre la base VLA se anaden un codificador y un decodificador especificos por mano, alineados mediante una perdida de pinza (pinch loss) que proyecta las distintas morfologias en un espacio latente compartido de 32 dimensiones. La politica actua en ese espacio latente, lo que permite generalizar entre las seis manos derechas del benchmark. La cabeza de acciones es basica y la entrada visual incluye dos vistas de muneca simuladas.

El entrenamiento cubre las 60 celdas de DexVerse single-arm (10 tareas x 6 manos derechas) durante 20.000 pasos, con batch global de 128 y semilla 42. La instruccion no incluye el nombre de la mano, de modo que el modelo debe inferir la morfologia a partir de la observacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion diestra a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de politicas visio-lenguaje-accion (VLA) en tareas de manipulacion de un solo brazo.
- Transferencia entre morfologias de mano (cross-embodiment) mediante espacio latente compartido.
- Procesamiento de dos vistas de muneca simuladas como entrada visual.
- Ejecucion de 10 tareas distintas del benchmark DexVerse (incluida RotateKnob, simulada con fisica en CPU).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento extendido.

## Casos de uso

- Evaluacion de lineas base cross-embodiment: el checkpoint permite medir la tasa de exito de una politica XL-VLA sobre las 60 celdas de DexVerse y compararla con variantes que no comparten espacio latente entre manos.
- Investigacion en representaciones latentes compartidas: el espacio latente de dimension 32 y la perdida de pinza sirven para estudiar como alinear morfologias de mano heterogeneas en un unico espacio de accion.
- Desarrollo de politicas para manos roboticas especificas: partiendo del checkpoint, se puede adaptar la cabeza de acciones a una mano concreta manteniendo el codificador compartido.
- Simulacion de manipulacion diestra en entornos con fisica GPU: las tareas del benchmark (salvo RotateKnob, en CPU) se ejecutan con fisica GPU, lo que permite integrar el modelo en pipelines de evaluacion simulada.
- Analisis de robustez a nuevas configuraciones iniciales: el modelo se evalua con layouts iniciales nuevos, distintos de las demostraciones de entrenamiento, lo que lo hace util para pruebas de generalizacion.
- Prototipado de politicas VLA en robotica de investigacion: al ocupar 0,9 GB y 450 millones de parametros, es viable cargarlo en estaciones de trabajo con GPU de consumo para experimentos exploratorios.

## Benchmarks y rendimiento

| Benchmark | SR |
|---|---|
| DexVerse single, 60 celdas | 2057/3000 (68,6 %) |

La evaluacion se realizo con 50 episodios por celda en una sola ronda. Los layouts iniciales son nuevos (no coinciden con las demostraciones de entrenamiento) e identicos para todas las politicas. RotateKnob se simula con fisica en CPU y el resto de tareas con fisica en GPU; los limites de pasos por tarea estan en `eval/metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,8 GB solo para pesos; con activaciones y buffers de vision, el consumo real sera mayor y no se detalla.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB para pesos; el total con activaciones no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPU de consumo como RTX 4090, RTX 3090 o superiores, aunque no se confirma en la model card.
- Opciones de despliegue: checkpoint en formato LeRobot `pretrained_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_full | 450.067.785 | no disponible | 68,6 % SR en DexVerse single (60 celdas) | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras variantes XL-VLA de DexVerse | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo esta entrenado exclusivamente con manos derechas (6 manos) y un solo brazo; no se documenta generalizacion a manos izquierdas ni a configuraciones bimanuales.
- La instruccion no incluye el nombre de la mano, por lo que el modelo depende de la observacion visual para inferir la morfologia; esto puede degradar el rendimiento ante cambios visuales no vistos.
- Los resultados se obtuvieron en simulacion (fisica GPU y CPU para RotateKnob); no hay evidencia de transferencia a robot real.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma.
- El checkpoint es un baseline con cabeza de acciones basica; no se reportan mejoras sobre variantes mas complejas.
- No se detallan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_full
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
