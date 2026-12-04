# 1bit-MONSTER/qwen2.5-omni-7b-loom

## Resumen

Qwen2.5-Omni-7B loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `ggml-org/Qwen2.5-Omni-7B-GGUF`, en su cuantizacion `Q4_K_M`. No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado que permite servir el modelo base Qwen2.5-Omni-7B de Alibaba Qwen mediante el runtime Loom sobre hardware AMD, concretamente una APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete se genero con el flujo de trabajo loom-skills y se publica bajo licencia MIT.

El modelo subyacente, Qwen2.5-Omni-7B, es un transformer multimodal de 7 mil millones de parametros disenado para comprension y generacion de texto, imagen y audio. Sin embargo, el runtime Loom, en la version documentada, no soporta entrada de imagen ni de audio: solo expone generacion de texto a traves de una API compatible con OpenAI. Por tanto, el interes practico de este paquete es el rendimiento de inferencia de texto del checkpoint Q4_K_M sobre graficas integradas AMD, no sus capacidades multimodales.

La relevancia actual del paquete radica en sus cifras de rendimiento frente a llama.cpp ROCm sobre el mismo hardware: mejoras de hasta +61 % en decodificacion con contexto de 32k tokens y de hasta +115 % en prefill de documentos de 16k, con una ventana de contexto de 32.768 tokens por peticion y 4 peticiones concurrentes. Es, sin embargo, un artefacto con muy poca adopcion (23 descargas, 0 likes) y sin evidencia publicada de correccion frente a la referencia de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen2.5-Omni-7B); paquete de despliegue Loom sobre GGUF |
| Parametros totales | 7 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible en la informacion del paquete; el modelo base Qwen2.5-Omni es multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen2.5-Omni-7B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), 228 GB/s de ancho de banda, 44 TFLOP/s sostenidos a 85 W |
| Runtime | hrx-loom 0.3.0 (`loom-fetch`, `loom-serve`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: replica el checkpoint GGUF `Qwen2.5-Omni-7B-Q4_K_M.gguf` de ggml-org y anade artefactos de ejecucion Loom (programas compilados y una tarjeta de modelo) generados con loom-skills sobre una maquina Strix Halo. El modelo base es un transformer de 7B de la familia Qwen2.5-Omni, concebido originalmente para tareas multimodales (texto, imagen y audio); el paquete conserva esos pesos pero el runtime Loom solo ejecuta la ruta de texto.

La innovacion tecnica del paquete es el motor de ejecucion: Loom sirve el modelo con un preset propio, espera activa de completaciones GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en GPU) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) comprometido por adelantado. Las mediciones se hicieron contra llama.cpp ROCm con el mismo GGUF, la misma maquina y las mismas peticiones, sin ajuste fino en ninguno de los dos motores. No se documenta decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter para este modelo exacto, y la fila correspondiente figura como no aplicable. No hay informacion sobre datos de entrenamiento, RLHF o DPO, ya que el paquete no altera el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos largos y conversaciones extensas.
- Hasta 4 peticiones concurrentes con salida maxima de 4.096 tokens por respuesta.
- Tool calling: no aplicable segun la tarjeta del paquete.
- Razonamiento o modo thinking: no aplicable segun la tarjeta del paquete.
- Ajuste de esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo base si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo base si las tiene).
- Muestreo: no determinado en la documentacion.
- Capacidades multilingues: no documentadas en el paquete; dependen del modelo base.

## Casos de uso

- Servicio de chat de texto en local sobre APU AMD: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` en una maquina Strix Halo, util para prototipos y entornos de desarrollo sin GPU dedicada.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y un prefill de 1.127,7 tok/s en documentos de 32k, resulta viable resumir o extraer informacion de informes extensos en una sola pasada.
- Asistentes conversacionales multi-turno: la ventana de contexto y el soporte de 4 peticiones concurrentes permiten atender varias conversaciones simultaneas con historial largo.
- Evaluacion comparativa de motores de inferencia: sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y hardware.
- Despliegue en estaciones de trabajo con grafica integrada: al ejecutarse sobre Radeon 8060S, evita depender de GPU discretas en equipos de desarrollo o laboratorio.
- Generacion de texto por lotes con contexto medio: el rendimiento de decodificacion a 2k de contexto (36,4 tok/s en llama.cpp como referencia) permite generar respuestas en flujos automatizados de documentacion o correo.
- Base para experimentacion con el ecosistema Loom: desarrolladores que quieran validar el flujo `loom-fetch` / `loom-serve` y el formato de paquetes `.loom` pueden usarlo como ejemplo funcional.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, comparando Loom con llama.cpp ROCm sobre el mismo GGUF y las mismas peticiones. Medianas de una sola sesion.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,3 | 47,8 | +3 % | 52,2 | 92 % |
| Decode tok/s, contexto 2k | 36,4 | no medido | — | 50,8 | — |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1117,5 | 1928,1 | +73 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1052,4 | 1997,0 | +90 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 960,1 | 1816,2 | +89 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 752,4 | 1614,2 | +115 % | 2693,4 | 60 % |
| Prefill tok/s, documento 32k | 555,1 | 1127,7 | +103 % | 2249,3 | 50 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia: Loom se cronometro desde el cliente y llama.cpp desde su servidor; ambos motores se cargaron una vez para las filas de un solo stream; no hubo ajuste fino en ninguno; los argumentos del servidor llama.cpp ROCm no se registraron; la carga de la maquina fue de 2,19 al inicio y 3,62 al final sobre 32 nucleos. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 7B ocupa aproximadamente 4-5 GB de pesos, mas overhead de contexto y pool de memoria fijo.
- Hardware medido: APU AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090; el paquete esta generado y validado para la APU Strix Halo.
- GPU de consumo: el modelo cabe en GPUs de consumo por tamano, pero el paquete Loom esta orientado a la ruta AMD gfx1151; no hay evidencia de funcionamiento en otras.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: decodificacion de 47,8 tok/s con prompt corto y 33,6 tok/s a 32k de contexto; prefill de 1.928,1 tok/s en documentos de 1k y 1.127,7 tok/s en documentos de 32k; 178,9 tok/s agregados con 4 streams.
- La espera activa de completaciones GPU consume CPU mientras hay trabajo en GPU; conviene reservar nucleos si se comparte la maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Omni-7B loom (este paquete) | 7B | 32.768 | GGUF Q4_K_M empaquetado para Loom | MIT | Hugging Face, 23 descargas |
| ggml-org/Qwen2.5-Omni-7B-GGUF (base) | 7B | segun runtime | GGUF para llama.cpp y similares | MIT (heredada) | Hugging Face, ampliamente usado |
| llama.cpp ROCm sobre el mismo GGUF | 7B | segun configuracion | GGUF, backend ROCm | MIT | Referencia de rendimiento en la propia tarjeta |
| Otros modelos de 7B multimodales de la familia Qwen2.5 | 7B | no disponible | safetensors / GGUF | no disponible | no disponible |

La comparativa de rendimiento relevante es la de la tabla de benchmarks: Loom supera a llama.cpp ROCm en todas las filas medidas sobre el mismo hardware, con margenes de +3 % a +115 %. No hay datos de calidad comparada con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo nuevo: es un paquete de despliegue del checkpoint GGUF de ggml-org; cualquier limitacion del modelo base Qwen2.5-Omni-7B aplica integramente.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare`, `consistency` y `agent` figuran como "sin evidencia"; no se ha verificado que la salida coincida token a token con la referencia de llama.cpp.
- Sin soporte multimodal en Loom: la entrada de imagen y la de audio del modelo base no estan disponibles en este runtime.
- Sin tool calling ni modo de razonamiento: no apto para pipelines de agentes o function calling.
- Muestreo no determinado: no se documenta la estrategia de muestreo, lo que dificulta reproducir resultados.
- Rendimiento medido en una sola sesion y una sola maquina: medianas de 1 sesion, sin barrido de ajustes; los margenes deben tomarse como indicativos.
- Hardware muy especifico: validado solo en AMD Ryzen AI Max+ 395 "Strix Halo"; no hay evidencia en otras GPU ni en CUDA.
- Adopcion minima: 23 descargas y 0 likes; sin comunidad ni soporte documentado.
- Licencia MIT declarada por el empaquetador: conviene verificar las condiciones del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en el paquete; heredados del modelo base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-7b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
