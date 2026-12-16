# 1bit-MONSTER/qwen3.5-35b-a3b-loom

## Resumen

`1bit-MONSTER/qwen3.5-35b-a3b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-35B-A3B-GGUF`. El modelo subyacente es Qwen3.5-35B-A3B, un transformer de mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, lo que permite ejecutarlo en hardware de consumo con memoria unificada.

El paquete esta optimizado para AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con el motor de inferencia Loom, e incluye decodificacion especulativa DFlash con profundidad 3 y un drafter especifico (`Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`). Su relevancia radica en que demuestra inferencia local de un MoE de 35B en un SoC AMD con GPU integrada, con ganancias medidas de hasta +115 % en prefill frente a llama.cpp ROCm en el mismo equipo.

La licencia es Apache 2.0 y el paquete esta pensado para servirse mediante `loom-serve` con una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizado en GGUF UD-Q4_K_XL |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nombre del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (se evalua hasta 32k tokens) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos, distribuido como checkpoint GGUF cuantizado en UD-Q4_K_XL por Unsloth. Este paquete no modifica los pesos: empaqueta el GGUF original en el formato de despliegue de Loom, generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395.

La innovacion tecnica del paquete es la integracion de decodificacion especulativa DFlash con profundidad 3, activada por defecto, usando el drafter `Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`. El motor Loom usa un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) para reducir latencia. No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (etiquetas think); se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en el endpoint `/v1/chat/completions`.
- Decodificacion especulativa integrada (DFlash, profundidad 3) para acelerar la generacion.
- Soporte de multiples flujos concurrentes (medido con 4 streams en paralelo).
- Entrada de imagen: no soportada por Loom segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en estacion de trabajo AMD Strix Halo: servir el modelo con `loom-serve` para uso personal o de equipo pequeno, aprovechando la memoria unificada del Ryzen AI Max+ 395 y la decodificacion especulativa para obtener 85,5 tok/s en prompts cortos.
- Procesamiento de documentos largos: el prefill de 2 465 tok/s en documentos de 2k y 2 082 tok/s en 32k permite analizar contratos, informes o articulos extensos en local sin depender de la nube.
- Agentes con tool calling: la API compatible con OpenAI y el soporte de `tools`/`tool_calls` permiten integrar el modelo en frameworks de agentes (LangChain, LlamaIndex) para automatizar tareas con llamadas a funciones.
- Generacion de codigo asistida en IDE: el modo thinking y el tool calling permiten usarlo como backend local de asistentes de codigo, con la ventaja de no enviar codigo propietario a terceros.
- Chat multi-turno con contexto largo: la ventana evaluada hasta 32k tokens y el razonamiento activable lo hacen adecuado para conversaciones tecnicas prolongadas con historial extenso.
- Servicio multi-cliente de baja concurrencia: los 167,2 tok/s agregados con 4 streams lo habilitan para pequenos equipos que comparten una unica maquina.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp ROCm, util para reproducir benchmarks en hardware AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (Puppy 26.04, 2026-12-03), Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 58,6 | 85,5 | +46 % | 83,3 | 103 % |
| Decode tok/s, contexto 2k | 48,7 | 74,0 | +52 % | 82,1 | 90 % |
| Decode tok/s, contexto 32k | 44,0 | 42,8 | -3 % | 67,2 | 64 % |
| Prefill tok/s, documento 1k | 1359,2 | 2269,4 | +67 % | 8835,7 | 26 % |
| Prefill tok/s, documento 2k | 1324,7 | 2465,2 | +86 % | 8692,1 | 28 % |
| Prefill tok/s, documento 8k | 1322,8 | 2632,4 | +99 % | 7919,6 | 33 % |
| Prefill tok/s, documento 16k | 1154,0 | 2430,7 | +111 % | 7080,6 | 34 % |
| Prefill tok/s, documento 32k | 968,4 | 2082,1 | +115 % | 5842,6 | 36 % |
| 4 streams, decode agregado tok/s | 135,4 | 167,2 | +23 % | 330,9 | 51 % |
| Tokens aceptados en decodificacion especulativa | — | — | — | n/a | n/a |

Notas de metodologia: Loom uso DFlash con profundidad 3 en las filas de un flujo; llama.cpp ROCm sin drafting. Los 4 streams se midieron sin drafting en ambos motores. El roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. La maquina tenia carga de otros procesos (load average de 4,61 a 9,4 en 32 nucleos), por lo que las cifras son un suelo. El margen de +103 % del roofline en decode corto se debe a que la estimacion del techo es aproximada. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra exacta; el GGUF UD-Q4_K_XL de un MoE de 35B ocupa aproximadamente 20-22 GB, ejecutable en memoria unificada del Ryzen AI Max+ 395 (hasta 128 GB compartidos).
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo declarado del paquete.
- GPU de consumo: cabe en equipos con 24 GB o mas de VRAM o memoria unificada (por ejemplo, configuraciones de 32 GB o superiores en Strix Halo); no se garantiza en GPUs de 16 GB.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`; en hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`.
- Latencia y throughput: 85,5 tok/s en decode corto, 74,0 tok/s a 2k y 42,8 tok/s a 32k; prefill entre 2 082 y 2 632 tok/s; 167,2 tok/s agregados con 4 streams (cifras medidas en el equipo de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-35b-a3b-loom (este) | 35B totales / 3B activos | No disponible (evaluado a 32k) | 85,5 tok/s decode corto en Strix Halo | Apache 2.0 | Paquete Loom en Hugging Face |
| unsloth/Qwen3.5-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | Mismo modelo base; sirve en llama.cpp, Ollama, etc. | Apache 2.0 | GGUF en Hugging Face |
| Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF | Drafter para decodificacion especulativa | No disponible | Complemento del modelo, no alternativa | No disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada de imagen no soportada por Loom, aunque el modelo base pueda tenerla.
- El paquete esta orientado a AMD Strix Halo y al motor Loom; no es portable a vLLM, llama.cpp u Ollama sin usar el GGUF original.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de calidad del modelo base en la informacion disponible.
- El rendimiento a 32k de contexto en decode es ligeramente inferior a llama.cpp (-3 %), y el prefill alcanza solo el 26-36 % del roofline estimado.
- Las mediciones se hicieron con carga concurrente en la maquina, por lo que son un suelo y no un maximo.
- Requiere configuracion especifica de memlock o `systemd-run` en hosts con limites por defecto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 y del drafter DFlash antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
