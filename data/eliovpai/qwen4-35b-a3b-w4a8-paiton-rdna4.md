# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4 es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Qwen, publicada por EliovpAI. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto y conversacion. Esta version concreta aplica cuantizacion W4A8 (pesos de 4 bits en los expertos enrutados y activaciones/densos en 8 bits) optimizada para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 de 32 GB mediante el plugin Paiton para vLLM y kernels HIP propios.

La relevancia de esta ficha radica en que no es un simple checkpoint cuantizado al uso: requiere un runtime especifico (imagen Paiton con vLLM 0.29) y no carga en vLLM estandar. El autor reporta metricas de rendimiento detalladas en una R9700 (355 tok/s de decodificacion ponderada con una peticion, 761 tok/s con ocho peticiones concurrentes, 14.172 tok/s de lectura de prompt a 23.560 tokens) y una fidelidad frente al modelo de 16 bits de KL 0.0349 y 92,89 % de coincidencia en el token top. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen4-35B-A3B; cuantizacion W4A8 con codigos de 4 bits y grupo de escala de 64 pesos en expertos enrutados, y fp8 e4m3 con una escala por fila en atencion, experto compartido y pesos densos |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del modelo base; recuento no verificado) |
| Longitud de contexto | 262.144 tokens por peticion; KV cache total de 543.371 tokens (fp8 QSA pages), 677.888 con `--exact-prefill`, 562.176 con `--vision --exact-prefill` |
| Tipos de cuantizacion | W4A8: 4,125 bits por peso de experto enrutado (4 bits + escala cada 64) y fp8 e4m3 por fila en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (44,6 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con capas de mezcla de expertos (MoE), con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta version de EliovpAI no reentrena el modelo: cuantiza los pesos del checkpoint oficial. Los expertos enrutados se almacenan con codigos de 4 bits y una escala compartida por grupo de 64 pesos (4,125 bits efectivos por peso), mientras que las capas de atencion, el experto compartido y el resto de pesos densos se mantienen en punto flotante de 8 bits (e4m3) con una escala por fila. El resultado ocupa 44,6 GB en disco.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la informacion proporcionada no los incluye. La innovacion tecnica destacable de esta publicacion es el stack de inferencia: kernels HIP propios y un plugin de vLLM (Paiton) que habilita decodificacion especulativa mediante el drafter Paiton-Q4-35B-Draft, activado por defecto, y un modo de prefill rapido que prioriza velocidad de lectura de prompt a costa de reducir la KV cache (543.371 frente a 677.888 tokens con `--exact-prefill`). El autor reporta que la cuantizacion mantiene una divergencia KL de 0,0349 [0,0316; 0,0383] frente al modelo de 16 bits y un 92,89 % de coincidencia en el token mas probable.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento con modo "thinking" opcional: desactivado por defecto, se activa por peticion con `"chat_template_kwargs": {"enable_thinking": true}`.
- Generacion de codigo, edicion de archivos, generacion de JSON y resumen, categorias incluidas en el corpus de evaluacion BetterBench.
- Soporte de vision opcional: el repositorio incluye los ficheros del procesador de imagenes y el servidor se arranca con `--vision` para aceptar imagenes.
- Servidor compatible con la API de OpenAI en el puerto 8000 (nombre de modelo `qwen4`), lo que facilita tool calling y function calling a traves de la interfaz estandar, aunque no se detalla soporte explicito de herramientas en la informacion disponible.
- Decodificacion especulativa integrada mediante el drafter Paiton-Q4-35B-Draft.
- Contexto de hasta 262.144 tokens por peticion, con soporte documentado de hasta 1M de contexto mediante `--kv-host auto`.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y editar codigo dentro de un flujo de desarrollo sin salida a la nube, ejecutandose en una unica R9700 de 32 GB con 355 tok/s de decodificacion ponderada y 14.172 tok/s de lectura de prompt, lo que permite iterar sobre repositorios grandes en segundos.
- Atencion al cliente automatizada: con 262.144 tokens de contexto por peticion, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar, sirviendo hasta ocho peticiones concurrentes a 761 tok/s agregados.
- Procesamiento de documentos largos: la ventana de contexto y la velocidad de prefill (13.851 tok/s a 47.027 tokens de prompt) permiten resumir, extraer y responder preguntas sobre contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Generacion estructurada de JSON: la categoria json forma parte del corpus de evaluacion del autor, por lo que el modelo es adecuado para pipelines de extraccion de datos y rellenado de formularios con salida validable.
- Analisis de imagenes en local: arrancando el servidor con `--vision`, el modelo puede describir o extraer informacion de imagenes sin enviar datos a terceros, con una KV cache de 562.176 tokens en modo vision con prefill exacto.
- Edicion de archivos y tareas de agente: la categoria file_edit del benchmark y el modo thinking opcional permiten usar el modelo en flujos de agente que leen, modifican y verifican ficheros dentro de un entorno controlado.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutarse en hardware AMD con runtime local, encaja en organizaciones que no pueden usar APIs externas por motivos regulatorios.

## Benchmarks y rendimiento

El autor publica resultados de rendimiento (no de calidad de tareas) con BetterBench 26.12.1.1, muestreo por defecto (temperatura 0,7, top-p 0,95, top-k 20), thinking desactivado, drafter activado y tarjeta a 300 W. La decodificacion ponderada combina codigo 30 %, razonamiento 20 %, prosa 15 %, json 15 %, edicion de archivos 10 % y resumen 10 %.

| Metrica | r2.4 4-bit | Engine A | Engine B |
|---|---|---|---|
| Decodificacion ponderada, 1 peticion (tok/s) | 355 | 303 | 312 |
| Total con 2 / 4 / 8 peticiones (tok/s) | 403 / 536 / 761 | 275 / 275 / 272 | 393 / 535 / 536 |
| Lectura de prompt a 2K / 32K / 64K (tok/s) | 12.000 / 14.172 / 13.851 | 9.505 / 13.032 / 12.847 | 10.837 / 9.683 / 9.601 |
| Decodificacion en prosa (tok/s) | 177 | 181 | 179 |
| Primer token a 512 tokens de profundidad (ms) | 65,3 | 91,2 | 60,1 |

Otras metricas del autor en una R9700:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 peticion (ponderada) | 355 tok/s |
| Total con 1 / 2 / 4 / 8 peticiones | 292 / 403 / 536 / 761 tok/s |
| Lectura de prompt a 1.527 / 5.905 / 11.813 / 23.560 / 47.027 tokens | 12.000 / 14.087 / 14.068 / 14.172 / 13.851 tok/s |
| Primer token, 435 tokens de prompt | 65,3 ms |
| KL frente al modelo de 16 bits (r2.2, ruta exacta) | 0,0349 [0,0316; 0,0383] (16 bits contra si mismo: 0,0142) |
| Coincidencia en el token top con el modelo de 16 bits | 92,89 % |
| Diferencia de log-verosimilitud frente a 16 bits | -0,0013 [-0,0034; +0,0009] |

No se han publicado resultados de benchmarks de calidad de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor indica que los pesos estan pensados para una unica AMD Radeon AI PRO R9700 de 32 GB. El repositorio ocupa 44,6 GB en disco, por lo que la carga requiere el runtime Paiton con gestion de memoria especifica; la VRAM exacta en ejecucion no esta desglosada en la informacion disponible.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, arquitectura RDNA4) con ROCm. No se documenta soporte para NVIDIA ni para otras GPU AMD.
- GPU de consumo: no disponible; el autor solo documenta la R9700, que es una GPU profesional.
- Opciones de despliegue: vLLM 0.29 con el plugin Paiton y kernels HIP propios, a traves de la imagen `paiton-vllm-plugin` (script `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 4bit`). No carga en vLLM estandar. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 65,3 ms a 512 tokens de profundidad; 355 tok/s de decodificacion ponderada con una peticion; 761 tok/s agregados con ocho peticiones; lectura de prompt de 12.000 a 14.172 tok/s segun profundidad. El arranque con `--kv-host` a longitud de contexto por defecto compila dos grafos (unos 13 s) y queda cacheado; el comando documentado para 1M de contexto no compila nada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (este) | 35B totales / 3B activos | 262.144 tokens (hasta 1M con `--kv-host auto`) | W4A8 (4,125 bits en expertos, fp8 en densos) | Apache 2.0 | AMD R9700 (32 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 16 bits | Apache 2.0 | no disponible |
| Engine A (4-bit, mismo hardware) | no disponible | no disponible | 4 bits | no disponible | AMD R9700 |
| Engine B (4-bit, mismo hardware) | no disponible | no disponible | 4 bits | no disponible | AMD R9700 |

El autor compara el rendimiento de su stack con dos motores alternativos sobre la misma R9700 en la tabla de benchmarks. No se dispone de comparativas de calidad con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no carga en vLLM estandar: requiere la imagen Paiton y el plugin con kernels HIP propios, lo que limita su portabilidad a entornos AMD RDNA4.
- La cuantizacion introduce divergencia frente al modelo de 16 bits: KL de 0,0349 y 92,89 % de coincidencia en el token top, lo que implica un riesgo de degradacion en tareas sensibles a la precision.
- El modo de prefill rapido (por defecto) reduce la KV cache a 543.371 tokens frente a 677.888 con `--exact-prefill`; para maxima fidelidad o contexto largo conviene usar `--exact-prefill`.
- El thinking esta desactivado por defecto; las tareas de razonamiento requieren activarlo explicitamente por peticion.
- El tiempo hasta el primer token (65,3 ms) es peor que el de Engine B (60,1 ms) y la decodificacion en prosa esta un 2,2 % por detras de Engine A, segun el propio autor.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias del runtime deben verificarse por separado.
- El recuento de parametros de 35B/3B procede de la nomenclatura del modelo base y no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo y comparativa head-to-head: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md
- Informe BetterBench run 1: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-4bit-run1.html
- Informe BetterBench run 2: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-4bit-run2.html
