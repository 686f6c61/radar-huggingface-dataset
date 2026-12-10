# jbae28/smolvla-trimmed-tensorrt-jetson-orin-nano

## Resumen

SmolVLA trimmed TensorRT es un conjunto de cinco motores (engines) de TensorRT compilados a partir del checkpoint ajustado `jbae28/smolvla_merged_all_start_trimmed`, que a su vez deriva de SmolVLA, el modelo de visión-lenguaje-acción (VLA) compacto de Hugging Face para robótica dentro del ecosistema LeRobot. No se trata de un modelo entrenado desde cero, sino de una distribución de artefactos de inferencia optimizados y cuantizados a INT8 para ejecutarse en hardware embebido, concretamente en una placa NVIDIA Jetson Orin Nano.

El problema que resuelve es la brecha entre un checkpoint de investigación en precisión completa y su despliegue real en un robot con recursos limitados. Los motores separan el modelo en componentes (codificador de visión, conector, backbone de texto del VLM y experto de acción), lo que permite cuantizar selectivamente cada bloque y medir su impacto en latencia y precisión sobre el dispositivo objetivo.

La relevancia es práctica: publica cinco variantes de engine con distintos grados de cuantización INT8 (desde solo el codificador de visión hasta el combinado completo con proyección de estado en INT8), construidas y medidas con TensorRT 10.16.2.10 y Jetson Linux R39.2.1. El repositorio ocupa 3,0 GB y se distribuye bajo licencia Apache 2.0. Al ser binarios de TensorRT, están atados al entorno de compilación y a la GPU de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) SmolVLA: codificador de vision + conector + backbone de texto VLM + experto de accion, compilado a TensorRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion estatica simetrica, calibracion max); variantes con proyeccion de estado en FP32 o INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (`.trt`); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es SmolVLA, una arquitectura de vision-lenguaje-accion que combina un codificador visual, un conector multimodal, un backbone de lenguaje (VLM) y un experto de accion que genera comandos motores. Este repositorio no contiene pesos entrenables, sino cinco engines de TensorRT derivados del checkpoint `smolvla_merged_all_start_trimmed`. Los engines se construyeron como redes de tipado fuerte (strongly typed) con nivel de optimizacion 3 y un limite de workspace de 1 GiB.

La calibracion INT8 es estatica, simetrica y de tipo max, compartida entre los cinco engines, y se genero a partir de 603 observaciones registradas, muestreadas de 201 episodios con semilla 786. El benchmark offline se realizo con guiado RTC a cero, y los engines conservan las entradas RTC exportadas. No se detalla en la informacion disponible el volumen de datos de entrenamiento original de SmolVLA, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robotico por imitacion: genera acciones motoras a partir de observaciones visuales y de estado, propio de un modelo VLA.
- Percepcion visual: el codificador de vision procesa imagenes de camara del robot como entrada.
- Fusion vision-lenguaje: el backbone de texto del VLM integra instrucciones o contexto linguistico con la informacion visual.
- Inferencia cuantizada INT8: ejecucion optimizada para hardware embebido con TensorRT.
- Despliegue modular: permite cargar solo el componente necesario (vision, backbone, experto de accion) o el combinado completo.
- Soporte de entradas RTC: los engines mantienen las entradas de guiado RTC exportadas.
- No disponible: soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues o modo thinking; no se documentan en la informacion proporcionada.

## Casos de uso

- Robotica de bajo consumo en Jetson Orin Nano: desplegar control VLA directamente en la placa embebida del robot, usando el engine combinado INT8 para minimizar latencia y huella de memoria.
- Prototipado rapido de politicas de imitacion: cargar el engine del experto de accion sobre el backbone ya compilado para iterar sobre la capa de control sin recompilar todo el modelo.
- Evaluacion de impacto de cuantizacion: comparar las cinco variantes (vision, backbone, experto, combinado FP32-state y combinado INT8-state) para medir la perdida de precision frente a la ganancia de rendimiento en el dispositivo real.
- Manipulacion robotica de laboratorio: emplear el modelo como politica de accion en bancos de pruebas con camaras y brazos roboticos, aprovechando la integracion con LeRobot.
- Despliegue en flotas de robots de bajo coste: al ser Apache 2.0 y ejecutarse en hardware asequible, permite distribuir la misma politica compilada en multiples unidades con el mismo entorno TensorRT.
- Investigacion en eficiencia de VLA: usar los engines como referencia reproducible de cuantizacion INT8 por componente para estudiar que bloque tolera mejor la perdida de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los engines fueron construidos y medidos (benchmarked) en una Jetson Orin Nano con TensorRT 10.16.2.10 y Jetson Linux R39.2.1, pero no se incluyen cifras numericas de latencia, throughput ni tasas de exito de la politica.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita; el repositorio pesa 3,0 GB y los engines se compilaron con un limite de workspace de 1 GiB.
- GPU objetivo: NVIDIA Jetson Orin Nano (entorno de compilacion y benchmark declarado).
- Compatibilidad: los binarios TensorRT son especificos del entorno de construccion; se requiere un runtime TensorRT compatible y la GPU de destino adecuada.
- GPU de consumo: no se documenta compatibilidad con GPUs de escritorio (RTX 4090, etc.); al ser engines compilados para Orin Nano, no son portables a otras GPUs sin recompilacion.
- Despliegue: runtime TensorRT 10.16.2.10 sobre Jetson Linux R39.2.1; integracion con la libreria LeRobot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-trimmed-tensorrt-jetson-orin-nano | no disponible | no disponible | TensorRT INT8 | Apache 2.0 | Hugging Face (jbae28) |
| smolvla_merged_all_start_trimmed (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (jbae28) |
| SmolVLA original (Hugging Face) | no disponible | no disponible | safetensors / LeRobot | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Portabilidad nula de los engines: los binarios TensorRT estan atados al entorno de compilacion (TensorRT 10.16.2.10, Jetson Linux R39.2.1) y a la GPU de destino (Jetson Orin Nano); no funcionaran en otras GPUs sin recompilar.
- No es un modelo entrenable: el repositorio contiene artefactos de inferencia, no pesos en safetensors ni GGUF; no sirve para fine-tuning directo.
- Cuantizacion INT8: la calibracion estatica puede degradar la precision de la politica de accion; no se publican metricas de perdida de rendimiento respecto al checkpoint original.
- Calibracion limitada: el conjunto de calibracion son 603 observaciones de 201 episodios con semilla 786; puede no representar la distribucion de un entorno de despliegue distinto.
- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: aplicable al componente VLM subyacente, pero no se documenta su magnitud.
- Idiomas: no disponibles; el modelo esta orientado a control robotico, no a generacion de texto multilingue.
- Uso comercial: permitido por la licencia Apache 2.0, pero sujeto a las condiciones de uso de TensorRT y del hardware NVIDIA.
- Cero adopcion registrada: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbae28/smolvla-trimmed-tensorrt-jetson-orin-nano
- Modelo base: https://huggingface.co/jbae28/smolvla_merged_all_start_trimmed
- LeRobot (libreria): https://github.com/huggingface/lerobot
- SmolVLA (Hugging Face): https://huggingface.co/blog/smolvla
- TensorRT (NVIDIA): https://developer.nvidia.com/tensorrt
- Jetson Orin Nano: https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/
