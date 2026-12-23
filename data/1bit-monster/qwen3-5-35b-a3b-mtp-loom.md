# 1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom` es un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) para el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`, derivado de `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`. No es un modelo entrenado desde cero: es un empaquetado optimizado para ejecutar el modelo base Qwen3.5-35B-A3B (arquitectura Mixture-of-Experts con decodificacion especulativa MTP) sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" mediante el runtime Loom.

Su relevancia radica en la medicion sistematica de cuantizaciones: el autor publica una escalera de calidad (KLD frente a BF16 y porcentaje de coincidencia en top-1) que situa a `UD-Q4_K_XL` (22,85 GB) como el punto de equilibrio, con un 96,28 % de coincidencia top-1 respecto al BF16 de referencia. Ademas, incluye una comparativa de rendimiento frente a llama.cpp ROCm en el mismo equipo, con mejoras de prefill de entre el 85 % y el 127 % y una penalizacion de decode de entre el 16 % y el 25 %.

El paquete esta pensado para inferencia local en GPU integrada AMD con memoria unificada, no para servidores NVIDIA. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el nombre del checkpoint, sufijo A3B) |
| Longitud de contexto | No disponible de forma explicita; las mediciones cubren hasta 32k tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (paquete principal, 22,85 GB); en la escalera medida tambien BF16 (71,07 GB), Q8_0 (37,80 GB) y Q3_K_M (17,15 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incorpora MTP (Multi-Token Prediction), utilizado aqui como mecanismo de decodificacion especulativa: en las mediciones de un solo flujo, Loom emplea profundidad MTP 3, mientras que llama.cpp ROCm se ejecuta sin drafting.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. El paquete Loom no modifica los pesos: es un contenedor de despliegue generado con el flujo `loom-skills` sobre el GGUF original de `unsloth`. La innovacion tecnica destacable es la verificacion de calidad de la cuantizacion mediante KLD y coincidencia top-1 frente al BF16 de referencia, medida con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlado por `chat_template_kwargs.enable_thinking` (etiquetas think); en el ejemplo de la tarjeta se desactiva.
- Decodificacion especulativa mediante MTP con profundidad configurable (3 en las mediciones).
- Servicio multi-flujo: soporta al menos 4 peticiones concurrentes con un throughput agregado medido de 157,3 tok/s.
- Procesamiento de prompts largos: prefill medido hasta 32k tokens.
- Capacidades de codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD Strix Halo: el modelo se sirve con `loom-serve` en `127.0.0.1:8080` y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores. El modo thinking desactivable reduce latencia en turnos simples.
- Procesamiento de documentos largos: el prefill de 2.319 a 2.716 tok/s en documentos de 1k a 8k tokens (y 2.135 tok/s a 32k) hace viable resumir o extraer informacion de documentos extensos en un solo paso, aprovechando la ventana de contexto de al menos 32k tokens.
- Servicio multi-usuario en un unico equipo: con 4 flujos concurrentes y 157,3 tok/s agregados, es adecuado para un pequeno equipo de desarrollo que comparta una unica maquina con GPU integrada.
- Evaluacion y comparacion de cuantizaciones: la escalera KLD/top-1 publicada permite a investigadores elegir el tamano de cuantizacion segun su presupuesto de memoria (17,15 GB para Q3_K_M, 22,85 GB para UD-Q4_K_XL, 37,80 GB para Q8_0) con una metrica objetiva de degradacion.
- Despliegue en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/IREE en GPU AMD integrada con memoria unificada, cubre escenarios donde no hay acceso a A100/H100 ni a CUDA.
- Integracion en pipelines de generacion de codigo o analisis: el modelo base Qwen3.5-35B-A3B es de proposito general, pero la tarjeta no documenta capacidades especificas de codigo ni tool calling; su uso en esos pipelines requeriria validacion propia.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al BF16 de referencia (KLD medio y coincidencia top-1, wikitext-2-raw, 16 ventanas de 512 tokens):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| BF16 (referencia) | 71,07 GB (2 shards) | 0,0000 | 100,00 % |
| Q8_0 | 37,80 GB | 0,0043 | 97,38 ± 0,25 % |
| UD-Q4_K_XL (paquete de esta tarjeta) | 22,85 GB | 0,0103 | 96,28 ± 0,30 % |
| local-Q3_K_M | 17,15 GB | 0,0774 | 87,70 ± 0,51 % |

Rendimiento Loom frente a llama.cpp ROCm (AMD Ryzen AI Max+ 395 con Radeon 8060S, misma maquina y sesion):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 70,3 | 54,0 | -23 % | 81,2 | 67 % |
| Decode tok/s, contexto 2k | 63,3 | 53,1 | -16 % | 80,0 | 66 % |
| Decode tok/s, contexto 32k | 50,8 | 38,2 | -25 % | 65,8 | 58 % |
| Prefill tok/s, documento 1k | 1256,9 | 2319,6 | +85 % | 8611,7 | 27 % |
| Prefill tok/s, documento 2k | 1270,6 | 2550,9 | +101 % | 8475,2 | 30 % |
| Prefill tok/s, documento 8k | 1267,1 | 2715,9 | +114 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1104,1 | 2494,5 | +126 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 940,9 | 2135,3 | +127 % | 5743,8 | 37 % |
| 4 flujos, decode agregado tok/s | 137,4 | 157,3 | +14 % | 322,5 | 49 % |

Notas de metodologia: Loom se ejecuta con espera activa (`completion_spin_ns=4294967295`) y MTP profundidad 3 en las filas de un flujo; llama.cpp ROCm sin drafting. La fila de 4 flujos usa ambos motores sin drafting. Los valores son la mediana de una sesion. La maquina tenia carga media de 3,52 al inicio y 7,85 al final sobre 32 nucleos, por lo que los resultados son un suelo, no una medicion en reposo.

## Requisitos de hardware

- VRAM/ memoria: el paquete UD-Q4_K_XL ocupa 22,85 GB en disco y debe residir en memoria unificada o VRAM; las alternativas van de 17,15 GB (Q3_K_M) a 37,80 GB (Q8_0) y 71,07 GB (BF16).
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 ("Strix Halo"), con memoria unificada. No hay datos para GPU NVIDIA ni para consumer GPU dedicadas.
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado y medido exclusivamente sobre Strix Halo.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`). En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: decode de 54,0 tok/s con prompt corto, 53,1 tok/s a 2k y 38,2 tok/s a 32k; prefill de 2.319,6 a 2.715,9 tok/s entre 1k y 8k tokens; 157,3 tok/s agregados con 4 flujos.
- Requisito de memoria del pool: `--pool_backing=fixed` reserva el pool completo al arrancar, por lo que la memoria debe estar disponible de antemano.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, UD-Q4_K_XL) | Mismo GGUF en llama.cpp ROCm | Qwen3.5-35B-A3B Q8_0 | Qwen3.5-35B-A3B local-Q3_K_M |
|---|---|---|---|---|
| Parametros | 35B totales / 3B activos | 35B / 3B | 35B / 3B | 35B / 3B |
| Contexto | Hasta 32k medido | Hasta 32k medido | No disponible | No disponible |
| Tamano en disco | 22,85 GB | 22,85 GB | 37,80 GB | 17,15 GB |
| Calidad (top-1 vs BF16) | 96,28 ± 0,30 % | Igual (mismo fichero) | 97,38 ± 0,25 % | 87,70 ± 0,51 % |
| Decode tok/s (corto) | 54,0 | 70,3 | No disponible | No disponible |
| Prefill tok/s (8k) | 2715,9 | 1267,1 | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Paquete Loom en HF | GGUF en HF | GGUF en HF | GGUF en HF |

## Limitaciones y advertencias

- El decode es entre un 16 % y un 25 % mas lento que llama.cpp ROCm en la misma maquina; la ventaja de Loom se concentra en prefill y en concurrencia.
- La comparativa con llama.cpp no documenta los argumentos del servidor ni la version de build ROCm, y la maquina no estaba en reposo (carga media de hasta 7,85 en 32 nucleos), por lo que las cifras son un suelo.
- La fila de decodificacion especulativa ("drafted tokens accepted") aparece sin datos.
- La cuantizacion Q3_K_M cae al 87,70 % de coincidencia top-1, por debajo del umbral del 95 % fijado por el autor; no se recomienda para tareas sensibles a la precision.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- El despliegue depende de un runtime especifico (Loom/IREE) y de hardware AMD Strix Halo; en otros equipos el paquete no es directamente utilizable.
- En hosts con memlock bajo (8 MiB) es necesario un lanzamiento especial o elevar `ulimit -l`; de lo contrario el servicio falla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales no reflejadas en esta tarjeta; conviene verificar la licencia del repositorio upstream.
- El paquete tiene 177 descargas y 0 likes en el momento de la consulta, con lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
