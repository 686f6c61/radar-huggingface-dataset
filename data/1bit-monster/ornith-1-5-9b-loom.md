# 1bit-MONSTER/ornith-1.5-9b-loom

## Resumen

Ornith-1.5-9B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.5-9B-GGUF`, en su cuantizacion Q4_K_M. No se trata de un modelo nuevo ni de un fine-tune: el peso del modelo es identico al original de Ornith AI; lo que cambia es el formato de empaquetado y el motor de inferencia, orientado especificamente a GPUs integradas AMD Radeon 8060S sobre la plataforma Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El modelo base es un transformer multimodal de 9.000 millones de parametros con soporte de vision (pipeline `image-text-to-text`), ventana de contexto de 262.144 tokens por peticion y modo de razonamiento activado por defecto. La relevancia de este paquete concreto reside en el motor Loom: segun las mediciones del autor, supera a llama.cpp ROCm en decodificacion entre un 18 % y un 27 % y en prefill entre un 55 % y un 79 % sobre el mismo hardware y el mismo GGUF.

La licencia es MIT y el paquete se publico el 2 de diciembre de 2026. Con 33 descargas y ningun "like", es un artefacto de nicho orientado a quienes quieran ejecutar el modelo en hardware Strix Halo con el stack Loom en lugar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 9 000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 (`mmproj-Ornith-1.5-9B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |
| Salida maxima | 4096 tokens |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | MTP, profundidad 3, activada por defecto |
| Hardware objetivo | AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por el nombre y el pipeline declarado se trata de un transformer de 9.000 millones de parametros con capacidad de vision, pero no se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion. Tampoco se documenta si emplea mezcla de expertos.

Lo que si esta documentado es la capa de despliegue anadida por el autor. Loom es un runtime basado en IREE que compila el GGUF a programas ejecutables sobre la GPU integrada, con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). Incorpora decodificacion especulativa mediante MTP con profundidad 3, activada por defecto, y un proyector de vision separado en BF16 para la entrada de imagenes. El paquete se genero con el flujo de trabajo loom-skills sobre una maquina Strix Halo real.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto; se desactiva mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Entrada de imagenes en formato OpenAI `image_url`, gestionada por el proyector `mmproj-Ornith-1.5-9B-BF16.gguf`.
- Tool calling estilo OpenAI, con campos `tools` y `tool_calls` en la API.
- Servidor compatible con `/v1/chat/completions` de OpenAI.
- Decodificacion especulativa MTP con profundidad 3 para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens por peticion.
- Concurrencia de hasta 4 peticiones simultaneas.
- Sin soporte de audio ni de salida de audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta el ajuste de "reasoning effort" (marcado como no aplicable).

## Casos de uso

- **Asistente conversacional multimodal en local**: el modelo acepta imagenes y texto en la misma peticion, lo que permite construir un asistente que responda a capturas de pantalla o fotografias sin salir del equipo, gracias al proyector de vision BF16 incluido en el paquete.
- **Analisis de documentos largos**: con 262.144 tokens de contexto se pueden procesar informes, expedientes o bases de codigo extensas en una sola peticion; el prefill medido a 32k tokens (1357,9 tok/s en Loom) hace viable este escenario en hardware integrado.
- **Agentes con tool calling**: la API expone `tools` y `tool_calls` al estilo OpenAI, de modo que el modelo puede integrarse en bucles de agente que consulten APIs externas, ejecuten busquedas o manipulen ficheros.
- **Despliegue en estaciones de trabajo con GPU integrada**: para equipos con Ryzen AI Max+ 395 sin GPU discreta, el paquete Loom ofrece entre un 18 % y un 27 % mas de velocidad de decodificacion que llama.cpp ROCm en el mismo hardware, lo que lo hace preferible cuando el rendimiento por vatio importa.
- **Servicio multiusuario ligero**: con 4 peticiones concurrentes y 147 tok/s agregados en decodificacion (medidos en Loom), puede atender a un equipo pequeno de desarrolladores o investigadores que compartan una unica maquina.
- **Prototipado de aplicaciones de vision-lenguaje**: al ser un GGUF empaquetado con servidor OpenAI-compatible, se puede conectar directamente a frameworks como LangChain, LlamaIndex o clientes OpenAI existentes sin adaptadores, util para validar ideas antes de invertir en infraestructura mayor.
- **Investigacion de runtimes alternativos**: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp en gfx1151, ya que incluye la metodologia de medicion y los valores de roofline.

## Benchmarks y rendimiento

Las unicas cifras publicadas son las del autor, comparando Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina (AMD Ryzen AI Max+ 395, Radeon 8060S, Puppy 26.04, 32 nucleos, carga media de 3,17 al inicio y 5,22 al final de la sesion).

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 47,2 | 60,0 | +27 % | 43,9 | 137 % |
| Decode tok/s, contexto 2k | 41,8 | 50,7 | +21 % | 43,3 | 117 % |
| Decode tok/s, contexto 32k | 38,6 | 45,5 | +18 % | 36,5 | 125 % |
| Prefill tok/s, documento 1k | 963,2 | 1488,5 | +55 % | 3043,6 | 49 % |
| Prefill tok/s, documento 2k | 947,2 | 1494,2 | +58 % | 3029,8 | 49 % |
| Prefill tok/s, documento 8k | 914,6 | 1577,3 | +72 % | 2949,6 | 53 % |
| Prefill tok/s, documento 16k | 811,1 | 1450,5 | +79 % | 2849,0 | 51 % |
| Prefill tok/s, documento 32k | 757,3 | 1357,9 | +79 % | 2667,1 | 51 % |
| 4 streams, decode agregado tok/s | 116,9 | 147,0 | +26 % | 174,5 | 84 % |
| Decodificacion especulativa, tokens aceptados | — | — | — | n/a | n/a |

Notas del autor: valores medianos de una sola sesion; Loom usa MTP profundidad 3 en las filas de un solo stream mientras que llama.cpp ROCm no usa drafting (no es la misma eleccion en ambos motores); las filas de 4 streams se midieron sin drafting en ambos motores. Los valores marcados por encima del roofline (137 %, 117 %, 125 %) se explican porque el roofline es una estimacion (228 GB/s de ancho de banda efectivo) y no se midio aceptacion de tokens en este paquete. La carga de la maquina durante la sesion hace que estas cifras sean un suelo, no un maximo. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- **VRAM estimada**: el GGUF Q4_K_M de un modelo de 9B ocupa aproximadamente 5,5-6 GB de pesos, mas el proyector de vision BF16; el paquete esta pensado para memoria unificada de la plataforma Strix Halo, no para VRAM dedicada.
- **GPU objetivo**: AMD Radeon 8060S integrada en el Ryzen AI Max+ 395 (gfx1151). El autor no documenta soporte para otras GPU.
- **GPU discretas**: no se documenta compatibilidad con A100, H100 o RTX 4090; el paquete esta generado y medido exclusivamente para Strix Halo.
- **Consumer GPU**: si, cabe en una APU Strix Halo con memoria unificada; no se confirma su funcionamiento en GPUs de consumo convencionales.
- **Despliegue**: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- **Latencia y throughput**: segun la tabla anterior, 60 tok/s de decodificacion en prompt corto y hasta 1577 tok/s de prefill en documentos de 8k, con 147 tok/s agregados en 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-loom (este paquete) | 9B | 262 144 | Si | MIT | Loom sobre Strix Halo | Runtime propietario del ecosistema Loom; sin benchmarks de calidad publicados |
| ornith-ai/Ornith-1.5-9B-GGUF (base) | 9B | no disponible en la informacion | Si | no disponible en la informacion | llama.cpp, Loom, otros runtimes GGUF | Mismo peso; el paquete Loom anade empaquetado y motor |
| llama.cpp ROCm (motor, no modelo) | n/a | n/a | n/a | MIT | Multiples GPU AMD | Referencia de rendimiento del autor: 18-79 % por debajo de Loom en este hardware |

No se dispone de informacion sobre otros modelos de 9B comparables en la documentacion proporcionada, por lo que la comparativa se limita al modelo base y al motor de referencia.

## Limitaciones y advertencias

- **Sesgos**: no documentados en la informacion proporcionada; al ser un modelo base de terceros, hereda los sesgos de su dataset de entrenamiento, que no se detalla.
- **Alucinacion**: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; el modo de razonamiento activado por defecto no garantiza correccion factual.
- **Contexto e idioma**: el contexto maximo es de 262.144 tokens por peticion, pero no se documentan los idiomas soportados ni el rendimiento en castellano.
- **Licencia**: MIT, lo que permite uso comercial sin restricciones adicionales conocidas; conviene verificar la licencia del modelo base original, que no se indica en la informacion disponible.
- **Hardware**: el paquete esta generado y validado solo para AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151); no hay garantia de funcionamiento en otras GPUs.
- **Madurez**: 33 descargas, ningun "like", creado y actualizado en diciembre de 2026; es un artefacto reciente y de nicho, sin comunidad consolidada.
- **Benchmarks**: las cifras de rendimiento provienen de una unica sesion con carga de maquina no despreciable (load average hasta 5,22 en 32 nucleos) y con elecciones de drafting distintas entre motores; deben tratarse como un suelo orientativo, no como un resultado reproducible en maquina tranquila.
- **Produccion**: no hay informacion sobre estabilidad del servidor Loom a largo plazo, gestion de errores ni soporte; el autor recomienda configuraciones especificas de `systemd-run` que anaden complejidad operativa.
- **API**: la salida maxima esta limitada a 4096 tokens y la concurrencia a 4 peticiones, lo que restringe escenarios de alta carga.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/ornith-1.5-9b-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
