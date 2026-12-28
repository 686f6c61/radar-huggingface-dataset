# experimentalmachines/Qwen2.5-Math-1.5B-Instruct-q8kv-ExecuTorch

## Resumen

Qwen2.5-Math-1.5B-Instruct-q8kv-ExecuTorch es una distribucion cuantizada del modelo Qwen2.5-Math-1.5B-Instruct de Qwen, preparada por experimentalmachines para su ejecucion en dispositivos con el runtime ExecuTorch y el backend CPU XNNPACK. A diferencia de una exportacion convencional, estos ficheros almacenan la cache KV en 8 bits en lugar de 32, reduciendo la huella de memoria y acelerando la escritura de respuestas en ventanas de contexto largas.

Los pesos del transformador se mantienen en el esquema 8da4w-gptq (activaciones de 8 bits y pesos de 4 bits), con la anchura de cache fija dentro de cada fichero. Se ofrecen cinco variantes con ventanas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, con tamanos que van de 1,11 GB a 1,17 GB por fichero, lo que permite desplegar inferencia local en Android y x86 sin GPU dedicada.

Es relevante ahora porque combina un modelo especializado en matematicas con un runtime movil y una cache KV reducida que hace viable la generacion de contexto largo en dispositivos de memoria limitada, un escenario donde los formatos de 32 bits suelen ser prohibitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Math-1.5B-Instruct), exportado a ExecuTorch |
| Parametros totales | 1.540 millones (aproximadamente 1,5B, segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens segun la variante del fichero |
| Tipos de cuantizacion | 8da4w-gptq (activaciones int8, pesos int4) y cache KV int8 |
| Idiomas soportados | No disponibles en la model card; el modelo base esta orientado principalmente a ingles matematico |
| Licencia | Apache-2.0 |
| Formato de pesos | .pte (ExecuTorch) |
| Tamano por fichero | 1,11 GB (2k), 1,11 GB (4k), 1,12 GB (8k), 1,14 GB (16k), 1,17 GB (32k) |
| Runtime requerido | ExecuTorch 1.5.1 o superior, con `llama::custom_quantized_sdpa` |
| Backend | XNNPACK (CPU) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Qwen2.5-Math-1.5B-Instruct, un modelo ajustado con instrucciones y especializado en razonamiento matematico. Sobre esa base, experimentalmachines ha aplicado una cuantizacion 8da4w-gptq y ha exportado el grafo a ExecuTorch con operadores personalizados para atencion y kernels cuantizados. La innovacion principal es la cache KV en 8 bits, con anchura fija por fichero: cada variante (2k, 4k, 8k, 16k, 32k) recompila la ventana maxima.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni sobre innovaciones como decodificacion especulativa en el adaptador cuantizado. Segun la model card, los pesos de 4 bits son identicos a los de la version de cache de 32 bits del mismo autor (experimentalmachines/Qwen2.5-Math-1.5B-Instruct-ExecuTorch). Los ficheros cuantizados son derivados del modelo original Qwen2.5-Math-1.5B-Instruct (revision `aafeb0fc6f22`).

## Capacidades

- Generacion de texto y resolucion de problemas matematicos, incluyendo algebra, aritmetica y razonamiento paso a paso.
- Uso mediante prompt conversacional, heredado del ajuste de instrucciones del modelo base.
- Inferencia en dispositivo con ExecuTorch y XNNPACK, sin GPU dedicada.
- Ventanas de contexto configurables de hasta 32.768 tokens segun el fichero elegido.
- Coincidencia con la distribucion del modelo original en el 92,9% de los tokens relativos a las respuestas generadas (con cache de 8 bits), lo que sugiere conservacion razonable de calidad.
- Ejecucion en Android y x86 (probadamente en x86 con ExecuTorch 1.6.0 y 1.7.0).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria matematica offline en moviles Android: el fichero de 8k (1,12 GB) permite resolver problemas algebraicos en un telefono sin conexion, conservando un contexto largo para el enunciado y los pasos intermedios.
- Asistencia en calculos academicos en aulas o entornos sin red: con la variante de 2k o 4k el modelo cabe en un telefono de gama media y procesa ejercicios de Matematica en local.
- Preprocesamiento de formulas y demostraciones en herramientas de edicion: la cache int8 reduce el coste de escribir respuestas largas, util al generar cadenas de razonamiento extensas.
- Aplicaciones de calculo financiero o tecnico en dispositivo: para tareas donde el enunciado y el desglose superan los 4.000 tokens, la variante de 16k o 32k evita truncamientos.
- Chat de soporte offline en entornos con conectividad restringida: combinado con ExecuServe o la app openweights, el modelo puede responder consultas matematicas basicas en un movil con 2 a 4 GB de RAM.
- Prototipado y evaluacion en x86: la distribucion es adecuada para probar pipelines de ExecuTorch en escritorio antes de desplegar en Android, con diferencias minimas de calidad respecto al modelo en fp32.
- Pruebas de agentes conversacionales en local: las ventanas de 16k y 32k permiten mantener historial extenso en escenarios donde el modelo tiene que retomar pasos previos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del adaptador solo reporta comparativas de calidad frente al modelo original en fp32, medidas en x86 con ExecuTorch 1.5.1 sobre 141 prompts reservados (primer token) y 1.768 tokens a lo largo de las respuestas del original:

| Metrica (fichero 2k) | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Primer token del original conservado (held-out) | 75,2% | 70,9% |
| KL medio (held-out) | 0,144 | 0,102 |
| Token del original conservado (a lo largo de respuestas) | 92,9% | 93,7% |
| KL medio (a lo largo de respuestas) | 0,074 | 0,040 |

El autor indica que esta medicion no sustituye a una evaluacion de exactitud de tareas matematicas. Los ficheros no han sido medidos en rendimiento temporal sobre telefono; en un estudio previo del autor con otros cuatro modelos, la cache de 8 bits escribia respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena y con menor uso de memoria.

## Requisitos de hardware

- VRAM equivalente en CPU: el fichero de 2k ocupa 1,11 GB y el de 32k 1,17 GB; el consumo total en memoria depende del buffer KV (int8) y del runtime ExecuTorch adicional.
- Entorno de destino: CPU con XNNPACK, orientado a dispositivos moviles Android y a equipos x86.
- No requiere GPU para inferencia; no se reportan pruebas con CUDA, A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en telefonos de gama media con al menos 2 a 3 GB de RAM libre, segun el modelo y el fichero seleccionado; no se confirman cifras exactas.
- Opciones de despliegue: apps openweights (https://github.com/alpharomercoma/openweights) y ExecuServe (nombre corto del modelo terminado en `-q8kv`), con ExecuTorch 1.5.1 o superior.
- Latencia y throughput: no disponibles para este fichero concreto en telefono; se documentan solo mejoras relativas frente a la variante de 32 bits (1,2 a 3,4 veces mas rapida generando respuestas con la ventana casi llena).

## Comparativa con modelos similares

| Modelo | Parametros | Cache KV | Contexto | Runtime | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-Instruct-q8kv-ExecuTorch | ~1,5B | int8 | hasta 32.768 tokens | ExecuTorch | Apache-2.0 | Cache reducida, cinco variantes por ventana |
| experimentalmachines/Qwen2.5-Math-1.5B-Instruct-ExecuTorch | ~1,5B | 32 bits | hasta 32.768 tokens | ExecuTorch | Apache-2.0 | Mismo modelo con cache de 32 bits; pesos 4 bits identicos |
| Qwen/Qwen2.5-Math-1.5B-Instruct | ~1,5B | fp32/fp16 | 32.768 tokens | Transformers o vLLM | Apache-2.0 | Modelo original cuantizable y ejecutable en GPU |
| Qwen2.5-Math-7B-Instruct (no disponible en informacion) | ~7B | no disponible | no disponible | no disponible | Apache-2.0 | Alternativa de mayor tamano de la misma familia; sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos del adaptador; se heredan los del modelo base Qwen2.5-Math-1.5B-Instruct.
- Alucinacion: al ser un modelo matematico de 1,5B cuantizado a 4 bits, puede producir pasos intermedios plausibles pero incorrectos; no se recomienda su uso sin verificacion en dominios criticos.
- Alias de contexto: el limite efectivo depende del fichero elegido (2k, 4k, 8k, 16k o 32k); usar un fichero con una ventana insuficiente trunca el contexto sin aviso.
- Idioma: la model card no declara idiomas soportados; el modelo base esta orientado principalmente a ingles matematico, por lo que el rendimiento en otros idiomas no esta verificado.
- Verificacion: la cuantizacion 4-da-8 reduce la precision; las mediciones del autor indican menor coincidencia y mayor KL en cache de 8 bits frente a 32 bits, especialmente en la primera eleccion de token.
- Compatibilidad: los ficheros necesitan ExecuTorch 1.5.1 o superior y operadores `llama::custom_quantized_sdpa` y kernels cuantizados; otros runtimes, como llama.cpp, vLLM o Ollama, no cargan estos .pte.
- Licencia: Apache-2.0, con los ficheros de licencia del modelo original incluidos sin cambios; se permite uso comercial segun los terminos de la licencia, sin condiciones adicionales documentadas en la model card.
- Produccion: no hay latencias medidas en telefono ni validacion de tareas matematicas en tareas estandar; el autor pide expresamente no interpretar las metricas de KL como exactitud de tarea.
- Repositorio con muy poca traccion (6 descargas y 0 likes en la fecha de la ficha); no hay garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen2.5-Math-1.5B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Licencia base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/blob/main/LICENSE
- Version con cache de 32 bits: https://huggingface.co/experimentalmachines/Qwen2.5-Math-1.5B-Instruct-ExecuTorch
- Estudio sobre cache KV en dispositivo: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio openweights: https://github.com/alpharomercoma/openweights
