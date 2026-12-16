# 1bit-MONSTER/qwen3.5-4b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-4b-mtp-loom` es un paquete de despliegue para AMD Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-4B-MTP-GGUF` (variante `UD-Q4_K_XL`), un modelo multimodal de 4.000 millones de parametros de la familia Qwen3.5 con Multi-Token Prediction (MTP). El paquete no es un modelo nuevo: es una receta de ejecucion optimizada para el APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), producida con el flujo `loom-skills` sobre el runtime `hrx-loom` (0.3.0).

Su relevancia es practica: el autor publica mediciones frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina, con mejoras de entre el 13 % y el 24 % en decodificacion y de hasta el 89 % en prefill, ademas de decodificacion especulativa MTP activada por defecto (profundidad 3), ventana de contexto de 262.144 tokens por peticion y 4 peticiones concurrentes. Todo ello bajo licencia Apache 2.0 y con una API compatible con OpenAI.

El modelo resuelve el problema de servir un LLM multimodal de 4B con contexto muy largo en hardware de consumo AMD sin GPU discreta, aprovechando el ancho de banda de memoria unificada del Strix Halo y la decodificacion especulativa para acercarse al limite teorico de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con Multi-Token Prediction (MTP) para decodificacion especulativa; arquitectura interna de Qwen3.5 no detallada en la informacion disponible |
| Parametros totales | 4B (segun el nombre del checkpoint base `Qwen3.5-4B-MTP`) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (variante `UD-Q4_K_XL` de Unsloth); proyector de vision en F16 (`mmproj-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); el GGUF subyacente es `Qwen3.5-4B-UD-Q4_K_XL.gguf` |

Otros datos del paquete: runtime `hrx-loom[hf]==0.3.0`, salida maxima de 4.096 tokens, 4 peticiones concurrentes, API OpenAI-style `/v1/chat/completions`, tool calling, modo razonamiento activado por defecto y entrada de imagen via `image_url`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que si se conoce es que el checkpoint es un modelo multimodal de 4B de la familia Qwen3.5 con cabezas de Multi-Token Prediction (MTP), que permite decodificacion especulativa: el modelo propone varios tokens por paso y los verifica en paralelo, reduciendo el numero de pasos de decodificacion.

El paquete Loom anade una capa de ejecucion sobre el GGUF sin modificarlo: compila programas `.loom` para el target gfx1151 de Strix Halo, usa un pool de memoria fijo (`--pool_backing=fixed`) y activa por defecto la decodificacion especulativa MTP con profundidad 3. La comparativa del autor indica que en las filas de un solo flujo Loom usa MTP mientras llama.cpp ROCm no usa drafting, por lo que las ganancias de decodificacion no son atribuibles solo al runtime. En las filas de 4 flujos ambos motores van sin drafting.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think).
- Entrada de imagen (image-text-to-text) mediante partes `image_url` en formato OpenAI y el proyector `mmproj-F16.gguf`.
- Tool calling y function calling en estilo OpenAI (`tools` y `tool_calls`).
- Decodificacion especulativa MTP con profundidad 3, activada por defecto.
- Contexto de 262.144 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Concurrencia de 4 peticiones simultaneas.
- Salida maxima de 4.096 tokens por respuesta.
- API compatible con OpenAI en `/v1/chat/completions`.
- Soporte de audio: no disponible (marcado como no aplicable).
- Estrategia de muestreo: no determinada en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente local con vision en un mini-PC Strix Halo: el modelo acepta imagenes y texto en la misma peticion, por lo que puede describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre fotografias sin enviar datos a la nube, con 262.144 tokens de contexto para adjuntar varias imagenes y texto de apoyo.
- Analisis de documentos largos: con 262.144 tokens de ventana y un prefill de 2.083 a 2.876 tokens/s segun el tamano del documento, es viable procesar contratos, informes o bases de codigo completas en una sola peticion en hardware de consumo.
- Agentes con tool calling: la API expone `tools` y `tool_calls` en formato OpenAI, de modo que el modelo puede integrarse en bucles de agente (busqueda, ejecucion de comandos, consultas a bases de datos) sin adaptadores propietarios.
- Razonamiento con modo thinking para tareas de matematicas y logica: el modo razonamiento viene activado por defecto y puede desactivarse por peticion cuando se prioriza latencia sobre precision, lo que permite usar el mismo despliegue para tareas rapidas y para tareas que requieren cadena de pensamiento.
- Servicio multiusuario ligero: con 4 peticiones concurrentes y 214 tokens/s agregados en decodificacion (medido por el autor), el paquete puede atender a un pequeno equipo de desarrollo o un prototipo interno con un unico nodo.
- Evaluacion y benchmarking de runtimes: al incluir metricas reproducibles frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina, sirve como referencia para comparar motores de inferencia en AMD.
- Despliegue en entornos con restricciones de memoria: el ajuste `--pool_backing=fixed` reserva el pool de memoria por adelantado, util en hosts con limites de memlock o en contenedores donde el crecimiento elastico causa fallos.

## Benchmarks y rendimiento

El autor publica una comparativa de Loom frente a llama.cpp ROCm sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), mismo GGUF y misma sesion. Los valores son medianas de 1 sesion; Loom con espera activa (`completion_spin_ns=4294967295`) y MTP profundidad 3 en las filas de un flujo; llama.cpp sin drafting.

| Metrica | llama.cpp (tok/s) | Loom (tok/s) | Margen | Roofline (tok/s) | Loom % roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 73,5 | 82,7 | +13 % | 76,5 | 108 % |
| Decode, contexto 2k | 63,2 | 78,3 | +24 % | 74,9 | 105 % |
| Decode, contexto 32k | 62,3 | 74,1 | +19 % | 56,6 | 131 % |
| Prefill, documento 1k | 1657,0 | 2783,4 | +68 % | 5882,0 | 47 % |
| Prefill, documento 2k | 1566,6 | 2810,2 | +79 % | 5830,7 | 48 % |
| Prefill, documento 8k | 1554,3 | 2876,6 | +85 % | 5540,6 | 52 % |
| Prefill, documento 16k | 1377,2 | 2598,0 | +89 % | 5196,0 | 50 % |
| Prefill, documento 32k | 1176,2 | 2083,8 | +77 % | 4621,2 | 45 % |
| 4 flujos, decode agregado | 169,2 | 214,0 | +26 % | 303,0 | 71 % |
| Decodificacion especulativa, tokens aceptados | — | — | — | n/a | n/a |

Notas de metodologia del autor: la roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W; los valores marcados por encima del 100 % superan el techo modelado y se explican porque la roofline es una estimacion. La maquina tenia carga (load average 3,7 al inicio y 6,67 al final sobre 32 nucleos), por lo que los resultados son un suelo. La fila de tokens aceptados por el drafter no se midio. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica un valor explicito; el modelo es un GGUF de 4B en cuantizacion Q4_K_XL, mas el proyector de vision F16, y se ejecuta sobre memoria unificada del APU Ryzen AI Max+ 395. El techo de rendimiento se modela con 228 GB/s de ancho de banda efectivo.
- GPU recomendadas: el paquete esta generado y medido para AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"). No hay datos de otros aceleradores.
- GPU de consumo: si, el caso objetivo es precisamente un APU de consumo con memoria unificada; no se proporcionan datos para RTX 4090, A100 ni H100.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; en hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run --user` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: 82,7 tokens/s en decodificacion con prompt corto, 74,1 tokens/s tras 32k de contexto, 2.876 tokens/s de prefill con documento de 8k y 214 tokens/s agregados con 4 flujos, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.5-4b-mtp-loom` | 4B | 262.144 | 82,7 tok/s decode y 2.876 tok/s prefill en Strix Halo (medicion del autor) | Apache 2.0 | Paquete Loom en Hugging Face; 97 descargas |
| `unsloth/Qwen3.5-4B-MTP-GGUF` | 4B | no disponible | Es el checkpoint base; el autor lo mide a traves de llama.cpp ROCm con 73,5 tok/s decode y 1.554 tok/s prefill | Apache 2.0 (heredada) | GGUF en Hugging Face |
| llama.cpp ROCm sirviendo el mismo GGUF | 4B | no disponible | 73,5 tok/s decode, 1.554 tok/s prefill, 169,2 tok/s con 4 flujos | Apache 2.0 (del modelo) | Runtime open source |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta especificamente generado para AMD Ryzen AI Max+ 395 (gfx1151); no hay evidencia de que funcione en otras GPU o en CUDA.
- La comparativa frente a llama.cpp no es completamente homogenea: Loom usa MTP profundidad 3 en las filas de un flujo y llama.cpp ROCm no usa drafting, por lo que parte de la ventaja de decodificacion proviene de la decodificacion especulativa y no solo del runtime.
- Las mediciones se hicieron con la maquina cargada (load average 3,7-6,67) y con una sola sesion; no hay intervalos de confianza ni repeticiones.
- Los valores de decodificacion superan el 100 % de la roofline modelada, lo que indica que el techo teorico es una estimacion y no un limite verificado.
- La fila de tokens aceptados por el drafter no se midio, de modo que no se conoce la tasa de aceptacion real de MTP.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- El limite de salida es de 4.096 tokens por respuesta, inferior al contexto de 262.144 tokens; las tareas que requieran respuestas muy largas necesitaran trocear la peticion.
- El muestreo no esta determinado en la documentacion, lo que puede afectar a la reproducibilidad.
- En hosts con memlock de 8 MiB es necesario lanzar el servidor con opciones especificas o elevar `ulimit -l`; de lo contrario falla el arranque.
- La licencia Apache 2.0 permite uso comercial, pero el paquete no incluye garantias ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-mtp-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
