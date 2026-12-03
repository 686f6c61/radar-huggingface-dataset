# 1bit-MONSTER/minicpm-o-2.6-vision-loom

## Resumen

MiniCPM-o-2_6 es un modelo multimodal desarrollado por OpenBMB, distribuido originalmente como checkpoint GGUF (variante `Model-7.6B-Q4_K_M.gguf`) y orientado a tareas de vision-lenguaje y audio-lenguaje. Este repositorio concreto, `1bit-MONSTER/minicpm-o-2.6-vision-loom`, no contiene pesos nuevos ni un fine-tuning: es un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) generado a partir del GGUF original sin modificar, para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom`.

El paquete esta pensado para hardware AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151) y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`). Su interes practico es que ofrece una alternativa a llama.cpp ROCm para servir el mismo GGUF en esa plataforma, con mejoras medidas de throughput en decodificacion y prefill, especialmente a contextos largos.

Es importante senalar que, aunque el modelo base MiniCPM-o-2_6 soporta imagen y audio, el runtime Loom en esta version no implementa esas entradas: solo se sirve texto con tool calling. El contexto por peticion esta limitado a 32.768 tokens y admite 4 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base MiniCPM-o-2_6); el paquete Loom no documenta la arquitectura interna |
| Parametros totales | 7,6 B (segun nombre del checkpoint `Model-7.6B-Q4_K_M.gguf`) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: reutiliza el checkpoint GGUF oficial `OpenBMB/MiniCPM-o-2_6-gguf` (cuantizacion Q4_K_M) y lo sirve mediante kernels generados por el flujo `loom-skills`. La arquitectura subyacente corresponde al modelo MiniCPM-o-2_6 de OpenBMB, que combina un modelo de lenguaje con proyectores de vision y audio; sin embargo, la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

La innovacion tecnica relevante de este repositorio es el runtime: Loom ejecuta los kernels sobre AMD gfx1151 con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). El autor reporta que no hay cabecera MTP ni drafter para este modelo, por lo que la decodificacion especulativa no esta disponible. Las pruebas de correccion (kernel_tests, golden, compare, consistency, agent) figuran como "sin evidencia" en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI.
- Tool calling en formato OpenAI (`tools` y `tool_calls`), apto para bucles de agente multi-paso.
- Contexto de hasta 32.768 tokens por peticion, con reutilizacion de historial en el bucle de herramientas segun la model card.
- Concurrencia de 4 peticiones simultaneas.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Sin modo de razonamiento/thinking (marcado como "not applicable").
- Sin entrada de imagen ni audio en este runtime, aunque el modelo base las soporte.
- Sin decodificacion especulativa.

## Casos de uso

- Servicio de chat sobre hardware AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` en una iGPU Radeon 8060S sin GPU dedicada, util para prototipos y estaciones de trabajo locales.
- Asistentes con acceso a herramientas: el soporte de `tools`/`tool_calls` permite construir agentes que consulten APIs, bases de datos o sistemas de ficheros en bucles multi-paso dentro de los 32k tokens de contexto.
- Procesamiento de documentos largos en local: con 32k de contexto y un prefill medido de 1.133 tok/s a 32k documentos, es viable resumir o extraer informacion de contratos, informes o transcripciones en una maquina de sobremesa.
- Backend de aplicaciones internas con SDK de OpenAI: al ser compatible con la API de OpenAI, se puede apuntar cualquier cliente existente al servidor Loom cambiando la URL base, sin reescribir integraciones.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y el mismo hardware.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su inclusion en productos comerciales internos, sujeto a la licencia del modelo base.
- Atencion al cliente automatizada de baja concurrencia: con 4 peticiones concurrentes y 4.096 tokens de salida, encaja en colas de soporte de pequeno volumen donde la latencia importa mas que el throughput agregado.

## Benchmarks y rendimiento

El autor publica una comparativa Loom frente a llama.cpp ROCm sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, 228 GB/s, 44 TFLOP/s sostenidos a 85 W). Los valores son la mediana de una sola sesion y no se registraron los argumentos del servidor llama.cpp.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,3 | 46,9 | +1 % | 90 % |
| Decode tok/s, contexto 2k | 36,8 | 44,1 | +20 % | 87 % |
| Decode tok/s, contexto 32k | 20,8 | 33,2 | +60 % | 90 % |
| Prefill tok/s, documento 1k | 1.176,0 | 1.925,9 | +64 % | 58 % |
| Prefill tok/s, documento 2k | 1.078,2 | 1.923,4 | +78 % | 59 % |
| Prefill tok/s, documento 8k | 963,0 | 1.801,1 | +87 % | 60 % |
| Prefill tok/s, documento 16k | 765,4 | 1.607,1 | +110 % | 60 % |
| Prefill tok/s, documento 32k | 558,0 | 1.133,0 | +103 % | 50 % |
| 4 streams, decode agregado tok/s | 141,0 | 176,8 | +25 % | 86 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 7,6 B en Q4_K_M, lo que tipicamente ocupa alrededor de 4,5-5 GB de pesos mas overhead de contexto KV, aunque el autor no lo cifra.
- Hardware de referencia medido: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el paquete esta orientado a AMD via `hrx-loom` con `--device=amdgpu://`.
- Consumer GPU: no hay evidencia de funcionamiento en GPUs de consumo NVIDIA; el caso validado es una iGPU AMD de memoria unificada.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el preset y `loom-serve` para servir; alternativa de referencia llama.cpp ROCm con el mismo GGUF.
- Latencia y throughput: 46,9 tok/s en decode corto, 33,2 tok/s a 32k de contexto, 1.925,9 tok/s de prefill a 1k y 176,8 tok/s agregados con 4 streams, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-2_6 via Loom (este paquete) | 7,6 B | 32.768 | GGUF empaquetado en `.loom` | MIT | Solo texto y tool calling; sin vision ni audio en runtime |
| MiniCPM-o-2_6 via llama.cpp ROCm | 7,6 B | no disponible | GGUF | MIT (modelo base) | Referencia de rendimiento del autor; soporte multimodal segun el modelo base |
| MiniCPM-o-2_6 original (OpenBMB) | 7,6 B | no disponible | safetensors/GGUF | MIT | Modelo base con vision y audio; sin las optimizaciones de Loom |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El runtime Loom no soporta entrada de imagen ni audio en esta version, pese a que el modelo base si las ofrece; no debe presentarse como solucion multimodal.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `consistency`, `agent`) figuran como "sin evidencia": no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- El muestreo aparece como "no determinado" en la model card, lo que impide garantizar el comportamiento de temperatura, top_k y semilla.
- La comparativa de rendimiento se basa en una sola sesion (mediana de 1) y no se registraron los argumentos del servidor llama.cpp, por lo que los margenes deben tomarse como indicativos.
- El limite de 32.768 tokens de contexto y 4.096 de salida puede ser insuficiente para documentos muy largos o generaciones extensas.
- Solo hay 4 peticiones concurrentes, insuficiente para cargas de produccion con alta demanda.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse con el modelo base.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones del modelo base OpenBMB/MiniCPM-o-2_6.
- El soporte esta limitado a AMD gfx1151 segun las pruebas del autor; no hay evidencia de funcionamiento en otras GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-2.6-vision-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-o-2_6-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
