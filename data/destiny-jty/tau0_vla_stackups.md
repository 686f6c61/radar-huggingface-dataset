# Destiny-JTY/tau0_vla_stackups

## Resumen

tau0-VLA ARX stackcups es un ajuste fino de parametros completos del modelo base sii-research/tau-0-vla, un modelo vision-language-action (VLA) orientado a control roboticos. Lo publica el usuario Destiny-JTY y esta especializado en una unica tarea de manipulacion: apilar vasos de papel sobre una mesa ("Stack all the paper cups on the table together"). El modelo toma como entrada tres imagenes RGB (camara de cabeza y dos muñecas) y el estado articular del robot, y emite comandos de posicion articular para un brazo bimanual ARX.

El ajuste se realizo sobre el dataset propio cups_v1 (154 episodios de entrenamiento y 18 reservados para validacion) durante 10.000 pasos de optimizador en 8 GPU H100 de 80 GB, con precision bf16 y DeepSpeed ZeRO-1. El checkpoint publicado es el final del entrenamiento y no se han medido resultados de exito ni en el conjunto reservado ni en robot real, por lo que debe tratarse como un artefacto de investigacion mas que como un sistema listo para produccion.

Con 3.015.404.136 parametros (aproximadamente 3.000 millones) y un repositorio de 52,3 GB, el modelo no es un `AutoModel` de Transformers al uso: requiere el runtime tau0-VLA incluido en el paquete (`runtime_source.tar.gz`) y su adaptador de comandos ARX. La licencia es Apache 2.0 y el unico idioma declarado es el ingles, aunque la tarea es fundamentalmente motora y no linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (tau0-VLA), transformer multimodal con cabecera de politica (detalles internos no disponibles) |
| Parametros totales | 3.015.404.136 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors completo, mas config, tokenizer/processor, run_spec y policy_manifest) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base sii-research/tau-0-vla, un VLA que combina un codificador visual y linguistico con una cabeza de politica que genera acciones motoras. En este ajuste concreto el contrato de accion es explicito: el estado en el instante t es la posicion articular `qpos[t]` y el objetivo es la secuencia de comandos de posicion articular registrados `[t:t+30]`, sin desplazamiento de un paso. El orden nativo es de 14 dimensiones (6 articulaciones del brazo izquierdo, pinza izquierda, 6 articulaciones del brazo derecho, pinza derecha), en radianes para los brazos y en unidades crudas de posicion articular para las pinzas. Internamente el modelo trabaja con un ancho de estado/accion de 40 dimensiones y el runtime realiza el mapeo 14↔40, la normalizacion y la decodificacion relativa del brazo.

El entrenamiento consistio en un ajuste fino de parametros completos sobre el dataset cups_v1 (154 episodios de entrenamiento, 18 reservados), con batch por GPU de 16, batch global de 128, acumulacion 1, 10.000 pasos de optimizador, learning rate 2e-5, bf16 y DeepSpeed ZeRO-1 sobre 8 H100 de 80 GB. No se activo RTC (real-time chunking). Las entradas visuales son tres imagenes RGB (cabeza, muñeca izquierda, muñeca derecha) preprocesadas a 224×224. El paquete de exportacion incluye el modelo completo, configuracion, tokenizer/processor, run_spec, policy_manifest y una copia real del directorio `finch_data_spec` con el mapeo y las estadisticas de normalizacion de entrenamiento; no incluye estados de optimizador ni RNG, por lo que la reanudacion exacta del entrenamiento requiere la carpeta original checkpoint-N.

## Capacidades

- Generacion de acciones motoras bimanuales para un brazo ARX en la tarea especifica de apilar vasos de papel.
- Percepcion visual multimodal con tres camaras simultaneas (cabeza y dos muñecas) a 224×224.
- Condicionamiento por instruccion en lenguaje natural en ingles ("Stack all the paper cups on the table together").
- Prediccion de horizontes de accion de 30 pasos en el espacio articular nativo de 14 dimensiones.
- Servicio como politica remota mediante un servidor de despliegue (`deploy.server`) con contrato `/api/v1/arx-lift2s-command/policy-contract`.
- No dispone de tool calling, function calling, razonamiento multi-paso generico ni modo thinking: es un modelo de politica robotica, no un asistente conversacional.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Investigacion en manipulacion bimanual: servir como punto de partida o linea base para experimentos de apilado de objetos con brazos ARX, aprovechando que el paquete incluye el runtime y el contrato de accion documentado.
- Reproduccion de experimentos de VLA: el `run_spec.json` y el `finch_data_spec` permiten reconstruir la configuracion exacta de inferencia y comparar variantes de ajuste fino sobre el mismo dataset.
- Evaluacion de tecnicas de ajuste fino completo: al estar entrenado con DeepSpeed ZeRO-1 y bf16 sobre 8 H100, sirve como referencia de coste y comportamiento de un finetune de ~3.000 millones de parametros en una tarea robotica acotada.
- Pruebas de integracion del runtime tau0-VLA: util para validar el adaptador de comandos ARX, el mapeo 14↔40 y la normalizacion antes de desplegar politicas propias.
- Generacion de datos sinteticos o aumentados en simulacion: la politica puede ejecutarse en entornos simulados compatibles con el contrato de accion para generar trayectorias de apilado que alimenten otros entrenamientos.
- Docencia y demostraciones de VLA: por su tamano moderado (~3.000 millones de parametros) y su licencia Apache 2.0, es adecuado para mostrar el ciclo completo de un modelo vision-language-action en un curso o taller, siempre advirtiendo que no hay metricas de exito publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han medido resultados de exito ni en el conjunto reservado (18 episodios) ni en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3.015 millones de parametros, en bf16 los pesos ocupan aproximadamente 6 GB; en fp32 unos 12 GB. A ello hay que sumar el codificador visual, el procesador y el overhead del runtime, por lo que se recomienda un margen adicional.
- GPU recomendadas: el entrenamiento se realizo en 8×H100 80 GB, pero la inferencia de un unico checkpoint deberia caber en una sola GPU de gama alta (A100 40/80 GB, H100, L40S). No hay datos publicados de latencia ni throughput.
- GPU de consumo: por tamano de pesos, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia poder alojar el modelo en bf16, aunque el runtime tau0-VLA y sus dependencias CUDA no estan validados en estas tarjetas segun la informacion disponible.
- Opciones de despliegue: el unico camino documentado es el runtime propio tau0-VLA (`python -m deploy.server --model ... --device cuda --host 127.0.0.1 --port 10088`), instalado con `scripts/setup.sh` y `pip install -e . --no-deps`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que no es un `AutoModel` de Transformers ni un modelo de Inference API alojada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Destiny-JTY/tau0_vla_stackups | 3.015 M | horizonte de 30 pasos | Apache 2.0 | Hugging Face, runtime propio | Finetune de una tarea, sin metricas publicadas |
| sii-research/tau-0-vla (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva este checkpoint |
| Otras politicas VLA open source (p. ej. familia OpenVLA, RT-2) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se dispone de datos verificados en esta busqueda para una comparacion rigurosa |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria; la comparacion se limita a parametros, licencia y disponibilidad del propio modelo y su base.

## Limitaciones y advertencias

- No hay resultados de exito medidos ni en el conjunto reservado (18 episodios) ni en robot real; el propio autor lo declara.
- El modelo esta especializado en una unica tarea (apilar vasos de papel) y un unico robot (ARX bimanual); no es generalizable sin nuevo ajuste fino.
- Los puntos cero reales del robot y los limites de proteccion requieren validacion en hardware; el autor lo advierte explicitamente.
- El mapeo de pinzas ya esta aplicado y las unidades son crudas de posicion articular; sustituir las estadisticas de normalizacion por las de otro dataset (pickplace o smoke) rompe la politica.
- No se activo RTC durante el entrenamiento, lo que puede afectar al comportamiento en despliegues con requisitos de tiempo real.
- El paquete no incluye estados de optimizador ni RNG: no permite reanudar el entrenamiento de forma exacta sin la carpeta original checkpoint-N.
- Riesgo de alucinacion y sesgos: no evaluado; al ser un modelo de politica, el fallo se manifiesta como acciones motoras incorrectas o inseguras, no como texto erroneo.
- Idioma declarado unicamente ingles; las instrucciones en otros idiomas no estan cubiertas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en robot real desaconseja su uso en produccion sin una evaluacion propia exhaustiva.
- El repositorio ocupa 52,3 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Destiny-JTY/tau0_vla_stackups
- Modelo base: https://huggingface.co/sii-research/tau-0-vla
- Dataset de entrenamiento: https://huggingface.co/datasets/Destiny-JTY/arx_stackcups
- Runtime incluido en el repositorio: `runtime_source.tar.gz` (dentro del paquete del modelo)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
