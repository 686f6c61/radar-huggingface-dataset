# loom-fun/Qwen4-35B-A3B-UD-Q8_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q8_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion UD-Q8_K_XL. No se trata de un modelo entrenado desde cero, sino de un artefacto de empaquetado e inferencia optimizado para el runtime `loom-serve` sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" (APU con GPU integrada Radeon y memoria unificada). El modelo subyacente es un Qwen4 de la familia 35B-A3B, es decir, un transformer con arquitectura de mezcla de expertos (MoE) de 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token, con capacidades multimodales de imagen a texto.

La relevancia de este paquete es fundamentalmente de infraestructura: demuestra que un MoE de 35B en cuantizacion Q8 puede servirse en una APU de consumo con memoria unificada, alcanzando velocidades de decodificacion cercanas al limite teorico de ancho de banda (97 % de la roofline segun el autor) y superando a llama.cpp ROCm en las mismas condiciones de hardware. Incluye decodificacion especulativa mediante cabezas MTP (multi-token prediction) y presets de contexto que llegan hasta 1 048 576 tokens.

El checkpoint base procede de Unsloth (reescritura de los pesos originales de Qwen en GGUF) y conserva la licencia MIT declarada en la tarjeta. El paquete esta pensado para usuarios de Lemonade o `loom-serve` en equipos Strix Halo, no para entrenamiento ni ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); multimodal imagen-texto |
| Parametros totales | 35 000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | 3000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1 048 576 tokens (preset `chat-1m`); preset por defecto menor, no especificado |
| Tipos de cuantizacion | UD-Q8_K_XL (Q8_K_XL de Unsloth Dynamic), archivo dividido en 2 partes; MTP auxiliar en Q8_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4, con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria cercana a la de un modelo denso de 35B. El paquete incluye ademas un modelo auxiliar de prediccion multi-token (MTP) en cuantizacion Q8_0 (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`), utilizado para decodificacion especulativa: se borradoran tokens con la cabeza MTP y se validan con el modelo principal, con una tasa de aceptacion medida del 69 % en el banco de pruebas del autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la tarjeta del paquete se centra en el despliegue y no en el entrenamiento. El checkpoint GGUF fue producido por Unsloth a partir del modelo original; loom-fun no modifica los pesos, solo los empaqueta junto con presets de inferencia y ajustes de memoria (`--pool_backing=fixed` o `elastic`).

La innovacion tecnica destacable del paquete es la integracion de decodificacion especulativa MTP en el runtime `loom-serve`, junto con una espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo para reducir la latencia de sincronizacion. El preset `chat-1m` reserva hasta 110 GB de memoria para servir peticiones de hasta 1 048 576 tokens.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de pensamiento opcional controlable mediante `enable_thinking` en la plantilla de chat.
- Procesamiento de imagenes (pipeline image-text-to-text): entrada multimodal imagen + texto y salida textual.
- Generacion de codigo y matematicas (capacidad esperada de la familia Qwen4; no verificada en la informacion proporcionada).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante cabezas MTP, con aceptacion del 69 % de tokens borradorados.
- Servicio multi-stream: hasta 4 peticiones concurrentes con decodificacion agregada de 126,1 tok/s en el preset medido.
- Contexto largo: peticiones de hasta 1 048 576 tokens con el preset `chat-1m`.
- Compatibilidad con API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.

## Casos de uso

- Analisis de documentos extensos: con el preset `chat-1m`, el modelo puede procesar peticiones de hasta 1 048 576 tokens; el autor midio una peticion de 1 048 488 tokens completada en 940 s, adecuado para resumir o extraer informacion de corpus muy grandes en una sola pasada.
- Asistente local de codigo en estacion de trabajo: al ejecutarse sobre una APU Strix Halo con memoria unificada, permite mantener un asistente de programacion con contexto de decenas de miles de tokens sin GPU dedicada, con decodificacion de 53,7 tok/s a 32k de contexto.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning, extraccion de datos de capturas o analisis de documentos escaneados, sirviendo las peticiones por la API compatible con OpenAI.
- Servicio multi-usuario ligero: con 4 streams concurrentes y 126,1 tok/s agregados, puede atender a un pequeno equipo en una unica maquina sin infraestructura de centro de datos.
- Razonamiento con modo de pensamiento controlable: la plantilla de chat permite activar o desactivar el modo de razonamiento (`enable_thinking`), de modo que se puede usar pensamiento extendido para tareas complejas y desactivarlo para respuestas rapidas de baja latencia.
- Evaluacion y prototipado de runtimes AMD: al incluir presets y mediciones reproducibles frente a llama.cpp ROCm, sirve como referencia para comparar el rendimiento de `loom-serve` en hardware Strix Halo antes de desplegar cargas reales.
- Chat de atencion al cliente con contexto largo: la ventana de hasta 1M tokens permite conservar historiales de conversacion muy extensos o bases de conocimiento incrustadas en el prompt sin recuperacion externa.

## Benchmarks y rendimiento

Rendimiento medido por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm b1397 sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 59,8 | +108 % | 97 % |
| Decode tok/s, prompt corto, greedy | 59,1 | +104 % | 96 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 50,0 | +83 % | 92 % |
| Decode tok/s, contexto 2k, greedy | 65,4 | +117 % | 90 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 53,7 | no disponible | 93 % |
| Decode tok/s, contexto 32k, greedy | 55,9 | +108 % | 94 % |
| Prefill tok/s, documento 1k | 1945,3 | +142 % | 34 % |
| Prefill tok/s, documento 2k | 2387,8 | +176 % | 32 % |
| Prefill tok/s, documento 8k | 2574,5 | +175 % | 38 % |
| Prefill tok/s, documento 16k | 2422,8 | +176 % | 39 % |
| Prefill tok/s, documento 32k | 2336,0 | +195 % | 45 % |
| 4 streams, decode agregado, muestreo recomendado | 122,9 | +70 % | 48 % |
| 4 streams, decode agregado, greedy | 127,2 | +64 % | 49 % |
| Decodificacion especulativa, tokens aceptados | 69 % | no aplica | no aplica |

En el preset `chat-1m` el autor reporta 58,3 tok/s de decodificacion, 57,4 tok/s a 32k de contexto, 126,1 tok/s con 4 streams y una peticion de 1 048 488 tokens completada en 940 s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (APU con memoria unificada), a 85 W de limite de potencia en los runners de medida.
- VRAM/memoria: el preset `chat-1m` reserva hasta 110 GB de memoria (`--memory_bytes=110000000000`); el preset por defecto requiere menos, aunque la cifra exacta no esta disponible. Un Q8_K_XL de 35B ocupa del orden de 35-40 GB de pesos, mas el modelo MTP auxiliar en Q8_0.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090 en la informacion proporcionada; el paquete esta orientado a `amdgpu://` en Strix Halo.
- GPU de consumo: no hay datos sobre ejecucion en GPUs de consumo convencionales; el formato `.loom` es especifico del runtime Loom.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0` via pipx) o Lemonade (`lemonade pull loom-fun/Qwen4-35B-A3B-UD-Q8_K_XL-loom`); tambien se compara con llama.cpp ROCm b1397 como alternativa.
- Latencia y throughput: decodificacion de 59,8 tok/s en prompt corto y 53,7 tok/s a 32k de contexto; prefill de 1945-2575 tok/s segun tamano del documento; 126,1 tok/s agregados con 4 streams; 940 s para una peticion de ~1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q8_K_XL-loom | 35B totales / ~3B activos | hasta 1 048 576 tokens (preset `chat-1m`) | MIT | Hugging Face, via Loom/Lemonade | Paquete optimizado para Strix Halo con MTP |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | MIT (heredada) | Hugging Face | Checkpoint GGUF base sin empaquetar; mismo modelo |
| llama.cpp ROCm b1397 con el mismo GGUF | 35B totales / ~3B activos | 65 536 tokens en la configuracion medida | MIT | Repositorio llama.cpp | Referencia de rendimiento: 28,7 tok/s en prompt corto segun el margen +108 % reportado |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo de proposito general, cabe esperar los sesgos habituales de los datos de preentrenamiento, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de veracidad ni de calidad en la tarjeta.
- Limitaciones de contexto: el preset por defecto tiene un contexto menor que el `chat-1m`; este ultimo exige reservar hasta 110 GB de memoria y una peticion de ~1M tokens tarda 940 s, por lo que no es apto para interaccion en tiempo real.
- Idiomas: no se especifica la cobertura linguistica; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia: MIT segun la tarjeta, lo que permite uso comercial, pero la licencia del checkpoint original de Qwen debe verificarse de forma independiente; la tarjeta no la detalla.
- Dependencia de hardware: el paquete `.loom` esta pensado para `loom-serve` sobre AMD Strix Halo; no es portable directamente a otros runtimes sin convertir el GGUF subyacente.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime `hrx-loom` esta en version 0.3.0; las mediciones provienen de un unico autor y no han sido replicadas de forma independiente.
- Prefill limitado por la roofline: el propio autor reporta solo un 32-45 % de la roofline en prefill, por lo que el procesamiento de prompts largos es el cuello de botella frente a la decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q8_K_XL-loom
- Checkpoint base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Ejecucion de referencia (DevLab Dispatch run 47728693157): https://github.com/loom-fun/loom-skills/actions/runs/47728693157
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
