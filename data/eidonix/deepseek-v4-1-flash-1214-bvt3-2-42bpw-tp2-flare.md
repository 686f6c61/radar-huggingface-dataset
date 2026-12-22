# eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE

## Resumen

Este repositorio contiene una cuantizacion de produccion del modelo MoE `deepseek-ai/DeepSeek-V4.1-Flash-1214` (543,58B parametros) realizada por el usuario `eidonix` mediante su metodo propietario BVT v3.1 (Korobov-Weyl Circular Viterbi Trellis, formato `1x e2m1` con 2,42 bpw efectivos y cero QAD). El objetivo es comprimir el modelo base hasta un tamano que quepa en un nodo de dos GPU NVIDIA RTX PRO 6000 Blackwell (`sm_120a`, `gb202`) con paralelismo tensorial TP=2 y decodificacion de contexto distribuida DCP=2, manteniendo una huella residente de 86,14 GiB por rango.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un checkpoint oficial de DeepSeek, sino un artefacto de inferencia altamente especializado, firmado con Ed25519 y empaquetado para el runtime `flare 0.7.7+`. Las metricas de calidad y rendimiento que publica el autor (KLD de 0,032324 nats, 93,164 % Top-1, 226,6-264,4 tok/s en decodificacion con C=1) son mediciones propias sobre su propia suite de evaluacion (EidoCat v2.2.0, Gate B) y no estan verificadas de forma independiente.

El repositorio ocupa 390,1 GB, tiene licencia MIT heredada del modelo base y registra 17 descargas y 0 likes en el momento de la consulta. La arquitectura subyacente es Mixture-of-Experts (MoE), pero los parametros activos, la longitud de contexto nativa y los idiomas soportados no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun etiqueta `moe` y descripcion del autor |
| Parametros totales | 543,58B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma nativa; el autor reporta pruebas de prefill hasta 128K tokens y una cache KV de 19.121.920 tokens permanentes en 16,0 GiB con DCP=2 |
| Tipos de cuantizacion | BVT v3.1: `1x e2m1` con tasas mixtas `all7 {2.00..4.00 bpw}`, 2,4200 bpw efectivos, cero QAD; cabecera de vocabulario en fp8, cabecera de draft en nvfp4, MLA en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (firmado Ed25519), consumido por el runtime `flare 0.7.7+` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 543,58B parametros denominado `DeepSeek-V4.1-Flash-1214`. Este repositorio no entrena nada: aplica una compresion post-entrenamiento sobre los pesos del MoE enrutado. El esquema BVT v3.1 usa un trellis circular de Viterbi Korobov-Weyl con cuantizacion `1x e2m1` y tasas mixtas entre 2,00 y 4,00 bpw por capa, calibracion Hessiana `H_mid(A_hat)` y plegado de ganancia por experto (`beta_e`). Los pesos W2 se pre-fusionan con una rotacion H512 (`W2_rot = H512 @ W2`).

El autor describe un megakernel nativo de tres etapas (`DS41-BVT-V3-MEGA`) con `routes_f32` y sin shim `h512_inplace`, orientado a `sm_120a` (Blackwell gb202). La exportacion fija `page_tokens=256`, `prefill-chunk-size 8192`, prefill empaquetado, muestreo paralelo de vocabulario, `mla-compute-mode bf16` y decodificacion especulativa con `--mtp-draft-tokens 7` y verificacion adaptativa. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, evaluados por el autor con suites de matematicas, legal, codigo, prosa y chat.
- Codigo y matematicas: el autor reporta 5/5 en Math y 3/3 en Python en su suite Gate B.
- Tool calling / function calling: 2/2 en generacion exacta de JSON en la suite Gate B; KLD especifico de la actividad `tools` de 0,0303 nats.
- Razonamiento multi-paso y agentes: soportado por el runtime via decodificacion especulativa MTP con hasta 7 tokens de draft y verificacion adaptativa; aceptacion de draft del 75,4 % con C=16.
- Capacidades multilingues: no disponibles; no hay lista de idiomas en la model card.
- Modo de razonamiento extendido (`thinking`): no documentado en la informacion disponible.
- Vision y audio: no disponibles.
- Contexto largo: el autor reporta 32K Needle en 1,095 s y prefill de 128K con TTFT de 4,25 s.
- Cache KV puramente en VRAM: 19.121.920 tokens permanentes en 16,0 GiB con DCP=2 y 0,0 GiB en host.

## Casos de uso

- Servicio de inferencia de alto rendimiento en un nodo de dos RTX PRO 6000 Blackwell: el checkpoint esta dimensionado para 86,14 GiB por rango con TP=2 y DCP=2, de modo que se puede desplegar en un unico nodo sin extender pesos a memoria host (`0` external extents).
- Atencion al cliente multi-turno con contexto largo: la cache KV de 19,1M tokens en 16,0 GiB permite mantener sesiones muy largas sin eviction agresiva, y el prefill de 128K con 4,25 s de TTFT encaja en cargas conversacionales con historial extenso.
- Generacion de codigo en produccion: el autor mide 311,20 tok/s en decodificacion C=1 en modo coding y 63,2 % de aceptacion de draft con `mtp_len = 3,59`, lo que lo hace apto para asistentes de codigo interactivos en un nodo dedicado.
- Pipelines de agentes con tool calling: la suite Gate B valida 2/2 en JSON exacto de herramientas y el KLD de la actividad `tools` es de 0,0303 nats, suficiente para orquestacion de funciones en entornos controlados.
- Procesamiento por lotes con concurrencia moderada: con C=4, C=8 y C=16 el autor reporta 628,5 / 929,0 / 1.332,0 tok/s de comunicacion (666,1 / 1.029,4 / 1.556,4 tok/s sumados), adecuado para servir varios usuarios simultaneos en el mismo nodo.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible para medir KLD frente al modelo base con la suite EidoCat v2.2.0, con desglose por actividad (math 0,0097, code 0,0387, chat 0,0549).
- Documentos legales o estructurados de gran extension: las actividades `legal` (0,0219 nats) y `structured` (0,0255 nats) tienen el menor KLD despues de matematicas, lo que sugiere un comportamiento mas fiel al modelo base en esos dominios.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del propio autor con `flare 0.7.7 --verify-weights` sobre 2x RTX PRO 6000; no hay verificacion independiente.

| Metrica | Resultado | Notas |
|---|---|---|
| EidoCat v2.2.0 `ctrl32` KLD (0 rondas spec) | 0,032324 nats | p95 = 0,15035; -9,4 % frente a BVT v2.7 (0,03566) |
| Top-1 global | 93,164 % | suite EidoCat v2.2.0 |
| KLD por actividad | math 0,0097; legal 0,0219; structured 0,0255; grounding 0,0279; tools 0,0303; code 0,0387; prose 0,0498; chat 0,0549 | Top-1: grounding 98,4 %, legal 96,9 %, tools/prose 95,3 % |
| Gate B Behavioral Suite | 100 % PASS | 5/5 Math, 3/3 Python, 32K Needle en 1,095 s, 2/2 Tools JSON |
| Cache KV pura en VRAM (DCP=2) | 19.121.920 tokens | 16,0 GiB, 74.695 paginas de 256 tokens |
| Cold prefill 8K / 32K / 128K | 32.005,5 / 29.433,1 / 30.823,3 tok/s | TTFT 4,25 s a 128K |
| Decode C=1 estandar / coding | 226,6-264,4 / 311,20 tok/s | 9,12-10,73 ms/step; 63,2 % aceptacion de draft |
| Decode C=4 / C=8 / C=16 | 628,5 / 929,0 / 1.332,0 tok/s comm (666,1 / 1.029,4 / 1.556,4 sum) | 16,72 / 19,40 / 23,61 ms/step; 75,4 % aceptacion a C=16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: huella residente de 86,14 GiB por rango con TP=2 y DCP=2; 363,31 GiB de payload total entre TP2 y Engram, con 0 extents externos.
- GPU objetivo: 2x NVIDIA RTX PRO 6000 Blackwell (`sm_120a`, arquitectura `gb202`). El checkpoint esta compilado y verificado para ese par de tarjetas.
- Compatibilidad con otras GPU: no documentada. El megakernel `DS41-BVT-V3-MEGA` y las rutas de codigo `sm_120a` no garantizan funcionamiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el requisito de 86,14 GiB por rango excede la VRAM de cualquier GPU consumer actual.
- Despliegue: runtime propietario `flare 0.7.7+` con `flare run ... --gpus 0,1 --mtp-draft-tokens 7 --mtp-adaptive-verification --verify-weights`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Latencia y throughput: 9,12-10,73 ms/step en C=1; 16,72 / 19,40 / 23,61 ms/step en C=4 / C=8 / C=16; prefill de 128K con TTFT de 4,25 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE | 543,58B (MoE) | no disponible (prefill probado a 128K) | KLD 0,0323 nats; 93,16 % Top-1 (medicion del autor) | MIT | 17 descargas, 0 likes; requiere `flare 0.7.7+` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 543,58B (MoE) | no disponible | no disponible en la informacion | MIT | modelo base oficial referenciado |
| Otras cuantizaciones BVT del mismo base (p. ej. BVT v2.7) | no disponible | no disponible | KLD 0,03566 nats segun el autor | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores o de otros formatos de cuantizacion (GGUF, AWQ, GPTQ).

## Limitaciones y advertencias

- Es un artefacto de cuantizacion, no un modelo nuevo: la calidad final depende del modelo base y de la fidelidad de la compresion, con un KLD medido de 0,032324 nats y un p95 de 0,15035, lo que implica colas de degradacion en algunas muestras.
- El KLD mas alto se concentra en chat (0,0549) y prosa (0,0498), por lo que la generacion conversacional abierta es el dominio mas afectado por la compresion.
- Las metricas son autoevaluadas por el autor con su propia suite (EidoCat v2.2.0, Gate B) y no han sido replicadas de forma independiente.
- Dependencia de un runtime propietario: `flare 0.7.7+` con flags especificos y un megakernel para `sm_120a`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y aumenta el riesgo de vendor lock-in.
- Restriccion de hardware: requiere 2x RTX PRO 6000 Blackwell. No es desplegable en A100, H100 ni GPU de consumo.
- Licencia MIT heredada del modelo base, pero el software `flare` que lo ejecuta tiene su propia licencia no especificada en la informacion disponible; conviene revisarla antes de uso comercial.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de factualidad ni de tasas de alucinacion.
- El repositorio ocupa 390,1 GB y tiene un historial minimo (17 descargas, 0 likes), lo que reduce la probabilidad de que la comunidad haya detectado problemas de integridad o de reproducibilidad.
- La firma Ed25519 y el `publisher.json` son mecanismos de integridad del propio autor; no sustituyen una auditoria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Perfil del autor: https://huggingface.co/eidonix
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
