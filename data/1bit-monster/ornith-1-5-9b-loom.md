# 1bit-MONSTER/ornith-1.5-9b-loom

## Resumen

Ornith-1.5-9B Loom es un paquete de despliegue (`.loom` y `model.json`) generado por 1bit-MONSTER a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.5-9B-GGUF` (cuantizacion Q4_K_M). No es un modelo nuevo ni un fine-tuning: es una receta de ejecucion optimizada para el runtime Loom sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con graficos Radeon 8060S. El modelo subyacente es un transformer multimodal de 9.000 millones de parametros con soporte de entrada de imagen y una ventana de contexto de 262.144 tokens por peticion.

Su relevancia es practica: demuestra que un modelo de 9B cuantizado a Q4_K_M puede servirse con decodificacion especulativa (MTP, profundidad 3) y un servidor compatible con la API de OpenAI sobre hardware AMD de consumo/estacion de trabajo, superando a llama.cpp ROCm en un 18-27 % en decodificacion y un 55-79 % en prefill, segun las mediciones del propio autor. El paquete incluye proyector multimodal BF16 (`mmproj-Ornith-1.5-9B-BF16.gguf`), tool calling estilo OpenAI y modo de razonamiento activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.000 millones (segun nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF empaquetado); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) + proyector `mmproj-Ornith-1.5-9B-BF16.gguf`; empaquetado como `.loom` |

Otros datos de la ficha del paquete: concurrencia de 4 peticiones simultaneas, maximo de 4.096 tokens de salida (el valor aparece truncado en la model card), decodificacion especulativa MTP con profundidad 3 activada por defecto, y API compatible con `/v1/chat/completions` de OpenAI.

## Arquitectura y entrenamiento

La informacion disponible corresponde al paquete de despliegue, no al entrenamiento del modelo base. Se sabe que el checkpoint es un transformer multimodal de 9B con proyector de vision separado (`mmproj-Ornith-1.5-9B-BF16.gguf`), capaz de procesar entradas de imagen y texto (`image_url` en el formato de mensajes de OpenAI). No se publican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica destacable esta en el runtime Loom: decodificacion especulativa mediante MTP (multi-token prediction) con profundidad 3, espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y un preset de ejecucion afinado para gfx1151. El autor compara contra llama.cpp ROCm con el mismo GGUF y la misma maquina, sin barrido de ajuste en ninguno de los dos motores.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Entrada de imagen en formato OpenAI `image_url` (pipeline image-text-to-text).
- Tool calling / function calling estilo OpenAI (`tools` y `tool_calls`).
- Decodificacion especulativa MTP (profundidad 3) activada por defecto.
- Contexto largo de hasta 262.144 tokens por peticion.
- Concurrencia de hasta 4 peticiones simultaneas.
- Salida maxima de 4.096 tokens (dato truncado en la model card).
- Soporte de agentes y razonamiento multi-paso: no se documenta explicitamente, aunque el tool calling y el modo thinking lo habilitan.
- Capacidades multilingues: no disponible.
- Audio: no soportado (marcado como "not applicable").

## Casos de uso

- Asistente multimodal local sobre estacion de trabajo AMD: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 con 8060S, de modo que un equipo sin GPU NVIDIA puede servir un modelo 9B con vision y contexto de 262k tokens.
- Procesamiento de documentos largos con imagen: informes, capturas o PDFs renderizados como imagen mas texto extenso, aprovechando la ventana de 262.144 tokens y el prefill de 1.357-1.577 tok/s medido en documentos de 8k-32k tokens.
- Agentes con tool calling en local: la API compatible con OpenAI (`tools`, `tool_calls`) permite conectar el modelo a funciones externas (busqueda, calculo, acceso a ficheros) sin adaptar el cliente.
- Atencion al cliente multi-turno: 4 peticiones concurrentes y contexto largo permiten mantener conversaciones con historial extenso y varias sesiones en paralelo sobre un solo equipo.
- Generacion de codigo asistida con razonamiento: el modo thinking activado por defecto y la salida de hasta 4.096 tokens encajan en tareas de explicacion, refactorizacion y generacion de parches, siempre que el cliente acepte el formato de chat de OpenAI.
- Extraccion de informacion de imagenes en lote: el proyector BF16 y el pipeline image-text-to-text permiten describir, clasificar o extraer campos de imagenes mediante peticiones HTTP simples con curl.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y cifras frente a llama.cpp ROCm, por lo que sirve como banco de pruebas reproducible para medir el impacto de MTP y de la espera activa en gfx1151.

## Benchmarks y rendimiento

Las cifras disponibles son de rendimiento de inferencia (no de calidad de modelo) medidas el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S, comparando Loom frente a llama.cpp ROCm con el mismo GGUF. Valores en tokens por segundo (mediana de 1 sesion; carga de la maquina 3,17 al inicio y 5,22 al final sobre 32 nucleos, por lo que se presentan como suelo):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 47,2 | 60,0 | +27 % | 43,9 | 137 % |
| Decode, contexto 2k | 41,8 | 50,7 | +21 % | 43,3 | 117 % |
| Decode, contexto 32k | 38,6 | 45,5 | +18 % | 36,5 | 125 % |
| Prefill, documento 1k | 963,2 | 1488,5 | +55 % | 3043,6 | 49 % |
| Prefill, documento 2k | 947,2 | 1494,2 | +58 % | 3029,8 | 49 % |
| Prefill, documento 8k | 914,6 | 1577,3 | +72 % | 2949,6 | 53 % |
| Prefill, documento 16k | 811,1 | 1450,5 | +79 % | 2849,0 | 51 % |
| Prefill, documento 32k | 757,3 | 1357,9 | +79 % | 2667,1 | 51 % |
| 4 streams, decode agregado | 116,9 | 147,0 | +26 % | 174,5 | 84 % |

Notas de metodologia relevantes: las filas de un solo stream usan MTP profundidad 3 en Loom y sin drafting en llama.cpp (no es la misma configuracion en ambos motores); la fila de 4 streams se ejecuto sin drafting en ambos. El roofline se calcula con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. Las filas de decode superan el techo modelado (marcadas con el simbolo de doble daga en la model card), lo que el autor atribuye a que el roofline es una estimacion. Los tokens aceptados por el drafter aparecen como no medidos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 9B parametros en Q4_K_M (aproximadamente 4,5-5,5 bits por peso) el peso ronda los 5-6 GB, mas el proyector BF16 y la cache KV para hasta 262.144 tokens, que puede dominar el consumo en contextos muy largos.
- GPU objetivo del paquete: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo), memoria unificada; el autor indica 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W.
- Otras GPU: no se documentan pruebas en A100, H100 ni RTX 4090; el runtime Loom esta orientado a AMD (`--device=amdgpu://...`).
- GPU de consumo: no hay datos para GPUs NVIDIA de consumo; el paquete esta afinado para el APU Strix Halo.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; en hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`. No se indica compatibilidad con vLLM, TGI u Ollama; llama.cpp se usa solo como referencia comparativa.
- Latencia y throughput: 60 tok/s de decode en prompt corto, 45,5 tok/s a 32k de contexto, 147 tok/s agregados con 4 streams y 1.357-1.577 tok/s de prefill en documentos de 8k-32k tokens, segun la tabla anterior.

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion publicada es de runtime (Loom frente a llama.cpp ROCm) con el mismo checkpoint, resumida en la tabla de benchmarks.

| Aspecto | Ornith-1.5-9B Loom | llama.cpp ROCm (mismo GGUF) |
|---|---|---|
| Parametros | 9B | 9B |
| Contexto | 262.144 tokens | no disponible en la informacion |
| Decode (prompt corto) | 60,0 tok/s | 47,2 tok/s |
| Prefill (32k) | 1357,9 tok/s | 757,3 tok/s |
| Drafting | MTP profundidad 3 | sin drafting |
| Licencia | MIT | MIT (hereda del modelo base) |

## Limitaciones y advertencias

- El paquete es especifico de plataforma: esta generado y medido en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151); no hay datos de funcionamiento en otras GPU AMD ni en NVIDIA.
- Las mediciones se hicieron con la maquina cargada (load average 3,17-5,22 en 32 nucleos) y con una sola sesion (mediana de 1), por lo que son un suelo y no cifras de maquina en reposo.
- La comparacion con llama.cpp no es equivalente: Loom usa MTP profundidad 3 en las filas de un stream y llama.cpp no; los argumentos del servidor llama.cpp ROCm no estan registrados y la build tampoco.
- Las cifras de decode superan el roofline estimado, lo que indica que el modelo de techo es aproximado y no debe tomarse como limite fisico verificado.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo en BF16/FP16; no se publican evaluaciones de calidad tras cuantizar.
- El modo thinking esta activado por defecto y consume tokens de salida; en produccion conviene desactivarlo explicitamente si no se necesita.
- El maximo de salida es de 4.096 tokens, lo que limita respuestas muy largas aunque el contexto de entrada sea de 262.144 tokens.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento fuera del idioma o idiomas de entrenamiento.
- Licencia MIT en el paquete, heredada del modelo base; conviene verificar los terminos del checkpoint original `ornith-ai/Ornith-1.5-9B-GGUF` antes de uso comercial.
- En hosts con memlock de 8 MiB es necesario lanzar `loom-serve` con `systemd-run` y el filtro de syscalls indicado, o elevar `ulimit -l`; sin ello el arranque falla.
- El paquete tiene muy poca traccion (78 descargas, 0 likes en el momento de la consulta), por lo que la validacion por terceros es practicamente inexistente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/ornith-1.5-9b-loom
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
