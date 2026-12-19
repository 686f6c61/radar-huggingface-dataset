# 1bit-MONSTER/qwen2.5-omni-7b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-7b-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) que empaqueta el checkpoint GGUF `Qwen2.5-Omni-7B-Q4_K_M.gguf` del repositorio `ggml-org/Qwen2.5-Omni-7B-GGUF`. No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de inferencia generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S), pensado para servirse con `loom-serve` sobre GPU AMD vía ROCm.

El modelo subyacente es Qwen2.5-Omni-7B, un modelo multimodal de ~7.000 millones de parámetros de la familia Qwen, distribuido bajo licencia Apache 2.0. La contribución del paquete es operativa: ofrece una ruta de ejecución optimizada para hardware Strix Halo con métricas comparadas frente a llama.cpp ROCm, incluyendo mejoras de hasta +115 % en prefill y +61 % en decodificación con contexto de 32k tokens.

Su relevancia es doble. Por un lado, documenta de forma muy transparente la degradación de calidad de la cuantización Q4_K_M (92,28 % de coincidencia top-1 frente a F16, por debajo del umbral del 95 % que el propio autor exige) y recomienda Q8_0 (98,33 %). Por otro, sirve como referencia de rendimiento de Loom sobre APUs AMD de memoria unificada, un nicho con poca documentación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-Omni); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 7B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32k tokens (medido en benchmarks de prefill y decode a 32k) |
| Tipos de cuantizacion | Q4_K_M (paquete actual), Q8_0, Q3_K_M, F16 (ladder medido) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Lo que si documenta es el pipeline de cuantizacion y empaquetado: se parte del GGUF F16 de `ggml-org/Qwen2.5-Omni-7B-GGUF` (revision `89b78543`, sha256 `e4c141c3…`, PPL 10,1032 ± 0,43017 sobre wikitext-2-raw) y se empaqueta el fichero Q4_K_M ya existente (sha256 `09883dff…`), sin recuantizar localmente.

La medicion de calidad se realiza con `llama-perplexity --kl-divergence` de un fork de llama.cpp en el commit `345dbad3c`, en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. El ladder completo muestra: F16 (15,24 GB, referencia, 100 % top-1), Q8_0 (8,10 GB, KLD 0,0008, 98,33 ± 0,20 % top-1), Q4_K_M (4,68 GB, KLD 0,0227, 92,28 ± 0,42 % top-1) y Q3_K_M generado localmente sin imatrix (3,80 GB, KLD 0,0767, 84,95 ± 0,56 % top-1).

No se menciona decodificacion especulativa activa: el GGUF no incluye cabeza MTP y no hay drafter disponible para este modelo exacto, por lo que las filas de speculative decoding aparecen como no aplicables.

## Capacidades

- Generacion de texto multimodal heredada de Qwen2.5-Omni-7B (el paquete expone el endpoint `/v1/chat/completions` compatible con OpenAI).
- Servicio HTTP local mediante `loom-serve` en `127.0.0.1:8080`.
- Procesamiento de prompts largos: se han medido prefill y decode con contextos de hasta 32k tokens.
- Multi-stream: soporte de 4 peticiones paralelas con decodificacion agregada (178,9 tok/s en Loom frente a 142,4 tok/s en llama.cpp).
- Modo de espera activa de GPU (`completion_spin_ns=4294967295`) para reducir latencia de sincronizacion.
- Pool de memoria fijo (`--pool_backing=fixed`) para evitar crecimiento elastico en produccion.
- Capacidades especificas de Qwen2.5-Omni (vision, audio, tool calling, thinking mode): no documentadas en la informacion proporcionada para este paquete.

## Casos de uso

- Servicio local de chat multimodal en estaciones de trabajo con APU AMD Strix Halo: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se materializa con `loom-fetch` y se sirve con `loom-serve` sobre `amdgpu://`, ofreciendo un endpoint compatible con OpenAI sin depender de CUDA.
- Procesamiento de documentos largos en local: con 32k tokens de contexto y un prefill de 1.127,7 tok/s a 32k (frente a 555,1 tok/s en llama.cpp), es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no deben salir de la maquina.
- Atencion al cliente multi-turno con 4 streams concurrentes: los 178,9 tok/s agregados permiten atender varias conversaciones simultaneas en un solo equipo con memoria unificada.
- Prototipado de agentes y pipelines RAG en entornos sin GPU NVIDIA: el endpoint HTTP estandar permite conectar frameworks de orquestacion (LangChain, LlamaIndex) sin adaptadores propietarios.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia reproducible (ventanas de wikitext-2, sha256 de ficheros, argumentos de servidor) util para equipos que comparan Loom frente a llama.cpp ROCm en su propio hardware.
- Despliegue en entornos de investigacion con requisitos de licencia permisiva: Apache 2.0 sobre el modelo base permite uso comercial y modificacion, con la cautela de la degradacion de calidad de Q4_K_M.
- Referencia para reconstruccion en Q8_0: el paquete documenta que el rebuild sobre `Qwen2.5-Omni-7B-Q8_0.gguf` (8,10 GB, 98,33 % top-1) esta en cola (#3723), lo que sirve como guia para quien necesite mayor fidelidad.

## Benchmarks y rendimiento

Calidad de cuantizacion (16 ventanas x 512 tokens de wikitext-2-raw, CPU, `-ngl 0 -t 4`, referencia F16):

| Fichero | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| `Qwen2.5-Omni-7B-f16.gguf` (referencia) | 15,24 GB | 0,0000 | 100,00 % |
| `Qwen2.5-Omni-7B-Q8_0.gguf` | 8,10 GB | 0,0008 | 98,33 ± 0,20 % |
| `Qwen2.5-Omni-7B-Q4_K_M.gguf` (paquete actual) | 4,68 GB | 0,0227 | 92,28 ± 0,42 % |
| `Qwen2.5-Omni-7B-local-Q3_K_M.gguf` | 3,80 GB | 0,0767 | 84,95 ± 0,56 % |

Rendimiento Loom vs llama.cpp ROCm (AMD Ryzen AI Max+ 395, Radeon 8060S, mismo GGUF, misma sesion):

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,3 | 47,8 | +3 % | 52,2 | 92 % |
| Decode tok/s, contexto 2k | 36,4 | no disponible | no disponible | 50,8 | no disponible |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1117,5 | 1928,1 | +73 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1052,4 | 1997,0 | +90 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 960,1 | 1816,2 | +89 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 752,4 | 1614,2 | +115 % | 2693,4 | 60 % |
| Prefill tok/s, documento 32k | 555,1 | 1127,7 | +103 % | 2249,3 | 50 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Speculative decoding, tokens aceptados | no aplicable | no aplicable | no aplicable | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,68 GB para el fichero Q4_K_M; 8,10 GB para Q8_0; 15,24 GB para F16. En Strix Halo la memoria es unificada, por lo que el modelo reside en la RAM del sistema compartida con la GPU.
- GPU medidas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (APU Strix Halo). No hay datos para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en consumer GPU: si, en GPUs con al menos 5 GB de VRAM para Q4_K_M o 9 GB para Q8_0, aunque el paquete esta especificamente orientado a `amdgpu://` via ROCm.
- Despliegue: `loom-serve` (motor Loom sobre ROCm). No se documenta compatibilidad directa con vLLM, TGI, Ollama o llama.cpp para este paquete concreto, aunque el GGUF base si es consumible por llama.cpp.
- Throughput medido: 47,8 tok/s de decode en prompt corto, 33,6 tok/s a 32k de contexto, 1.928,1 tok/s de prefill a 1k y 178,9 tok/s agregados con 4 streams.
- Latencia: no se proporcionan cifras de latencia por token ni time-to-first-token en la informacion disponible.
- Nota de configuracion: las mediciones usan `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen2.5-omni-7b-loom` (Q4_K_M) | 7B | 32k | 92,28 % top-1 vs F16; 47,8 tok/s decode | Apache 2.0 | Paquete Loom en HF (110 descargas) |
| `ggml-org/Qwen2.5-Omni-7B-GGUF` (Q8_0) | 7B | 32k | 98,33 % top-1 vs F16 | Apache 2.0 | GGUF en HF |
| `ggml-org/Qwen2.5-Omni-7B-GGUF` (F16) | 7B | 32k | Referencia (100 %) | Apache 2.0 | GGUF en HF (15,24 GB) |
| `Qwen/Qwen2.5-Omni-7B` (original) | 7B | no disponible | no disponible | Apache 2.0 | Pesos originales en HF |

La comparativa relevante es interna al propio ecosistema Qwen2.5-Omni: el paquete Loom no mejora el modelo, sino que ofrece una ruta de ejecucion sobre ROCm con metricas frente a llama.cpp. Frente al Q8_0 del mismo repositorio, el paquete actual pierde ~6 puntos porcentuales de coincidencia top-1 a cambio de reducir el peso de 8,10 GB a 4,68 GB.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: el Q4_K_M empaquetado mide 92,28 % de coincidencia top-1 frente a F16, por debajo del 95 % que el propio autor establece como barra de calidad. El autor recomienda usar Q8_0 (98,33 %) o F16 hasta que se publique el rebuild (#3723).
- Paquete especifico de hardware: las instrucciones y metricas estan orientadas a AMD Strix Halo con `amdgpu://` y ROCm; no hay evidencia de funcionamiento en otras plataformas.
- Dependencia de version: requiere `hrx-loom[hf]==0.3.0` y un fork concreto de llama.cpp (`345dbad3c`) para reproducir las mediciones.
- Metodologia de benchmark limitada: medianas de 1 sesion, argumentos de servidor de llama.cpp no registrados, carga de la maquina variable (load average 2,19-3,62); los margenes dentro de ±3 % se consideran empate.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion para este paquete.
- Sin datos de sesgos: no hay informacion sobre sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad del Q4_K_M empaquetado.
- El modelo base es multimodal (Omni), pero el paquete solo documenta el endpoint de chat de texto; no se detalla el soporte de audio o vision en `loom-serve`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-7b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
