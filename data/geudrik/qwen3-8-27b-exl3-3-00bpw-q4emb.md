# geudrik/Qwen3.8-27B-EXL3-3.00bpw-q4emb

## Resumen

Qwen3.8-27B-EXL3-3.00bpw-q4emb es una cuantizacion de 3 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario geudrik. Reduce el modelo original de 54 GiB en BF16 a 10,51 GiB en disco y 10,27 GiB cargados en VRAM, incluyendo la cabeza de prediccion multi-token (MTP) cuantizada. El objetivo es servir un modelo de 27B con contexto completo de 262.144 tokens en hardware de una sola GPU, manteniendo el rendimiento del modelo BF16 oficial en tareas de codigo, ciencia, seguimiento de instrucciones y uso agentico de terminal.

La cuantizacion parte de la version EXL3 de turboderp (revision `SCP_3.00bpw`) y anade un preempaquetado de la matriz de embeddings en formato simetrico de 4 bits con grupos de 64 (`q4_g64_sym`), que ahorra 1,74 GiB en disco. Se sirve con el plugin Apache-2.0 `vllm-exl3-dense` v0.3.2, que deduplica `embed_tokens` y `lm_head` entre el modelo base y el modulo borrador MTP, ahorrando otros 1,22 GiB de VRAM.

Es relevante ahora porque demuestra que una cuantizacion de 3 bits puede igualar (y en algunos benchmarks superar ligeramente) al modelo BF16 de referencia cuando se respeta la ventana de contexto nativa, algo critico en modo de razonamiento `xhigh`, donde las trazas de pensamiento pueden consumir entre 85.000 y 180.000 tokens antes de emitir la etiqueta think de cierre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Qwen3.8) con cabeza MTP de 3 tokens; cuantizacion EXL3 |
| Parametros totales | 5.959.398.784 (segun safetensors del repo cuantizado); modelo base Qwen3.8-27B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | EXL3 3.00 bpw; embeddings en 4 bits simetrico grupo 64 (`q4_g64_sym`); pesos de vision en 6 bits en disco (no servibles en v0.3.2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con 27.000 millones de parametros y una cabeza de prediccion multi-token (MTP) de 3 tokens que actua como modulo borrador para decodificacion especulativa. La cuantizacion EXL3 aplica cuantizacion de pesos de 3 bits por bloques; esta variante anade un reempaquetado de `model.language_model.embed_tokens.weight` a formato simetrico de 4 bits con grupos de 64. El plugin `vllm-exl3-dense` v0.3.2 gestiona la deduplicacion de `embed_tokens` y `lm_head` entre el modelo base y el borrador MTP.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO) en la informacion proporcionada. La model card si documenta el proceso de validacion de la cuantizacion: una auditoria de divergencia KL con teacher forcing sobre un oraculo de desarrollo de 6 estratos (`dev_oracle_v2.npz`, con `A_log` restaurado en FP32), donde el checkpoint supero todas las puertas preregistradas (KL global de 0,1503 nats, mediana de 0,0165, tasa de volteo top-1 de alto margen del 5,26%, deriva L2 relativa del estado GDN a 128k de 0,1527). En el oraculo sellado de la fase 4A, el modelo supero la puerta relativa frente a QUASAR-NVFP4 (17,86 GiB, 4,5 bpw) con una ratio de KL de 1,0068 (IC 95% [0,900, 1,022]) y 1,33 puntos porcentuales menos de volteos top-1 de alto margen (8,63% frente a 9,96%).

## Capacidades

- Generacion de texto y razonamiento en modo thinking con niveles de esfuerzo configurables (`xhigh`, `medium`), con etiquetas think para separar la traza de razonamiento de la respuesta final.
- Generacion de codigo competitivo y de produccion: 91,43% pass@1 en LiveCodeBench v6 con el presupuesto completo de contexto.
- Razonamiento cientifico y matematico de nivel avanzado: 89,27% avg@4 en GPQA Diamond y 97,92% avg@8 en AIME 2025.
- Uso agentico de terminal: 74,16% estricto en Terminal-Bench 2.1 con el arnes Terminus-2.
- Seguimiento de instrucciones complejas: 78,67% en IFBench (modo laxo) y 75,00% estricto.
- Capacidad de contexto largo verificada: 100% en RULER 128k con 90 muestras.
- Decodificacion especulativa mediante cabeza MTP de 3 tokens integrada en el plugin de vLLM.
- Soporte de tool calling implicito en el modelo base (las trazas de herramientas JSON de Hermes aparecen en los oraculos de validacion).
- Vision: los pesos de vision existen en disco en 6 bits, pero no son servibles con el plugin v0.3.2 (requiere `--language-model-only`); el modelo se distribuye como text-only en la practica.

## Casos de uso

- Generacion de codigo competitivo y resolucion de problemas algoritmicos: el modelo aprovecha la ventana completa de 262.144 tokens para desarrollar demostraciones largas de correccion matematica, lo que eleva el pass@1 de 58,86% (con tope de 32k) a 91,43% con el contexto nativo. Adecuado para plataformas de evaluacion automatica y entrenamiento de modelos de codigo.
- Razonamiento cientifico asistido: con 89,27% en GPQA Diamond, puede emplearse como asistente de derivaciones de fisica y quimica de nivel graduate, donde las trazas de pensamiento largas son necesarias para verificar cada paso.
- Agentes autonomos de terminal y DevOps: el 74,16% en Terminal-Bench 2.1 lo hace apto para tareas de shell multi-paso, depuracion de entornos y automatizacion de pipelines, siempre que se despliegue con el contexto completo para evitar truncamientos.
- Analisis de documentos y codigo de gran extension: los 262.144 tokens de contexto permiten procesar repositorios completos o expedientes largos en una sola pasada, con rendimiento verificado del 100% en RULER 128k.
- Servicio de inferencia en una sola GPU: con 10,27 GiB de VRAM, cabe en GPUs de consumo alto (RTX 4090 de 24 GB, RTX 5090) y en GPUs profesionales de gama media, habilitando despliegues de un modelo de 27B sin parallelism de tensor.
- Evaluacion de cuantizaciones y reproducibilidad: el checkpoint incluye oraculos de validacion (KLD con teacher forcing, auditoria de estado GDN, comparacion contra NVFP4) que sirven como referencia para investigar el impacto de la cuantizacion de 3 bits en modelos con razonamiento largo.
- Modo de baja latencia para tareas faciles y medias: con `reasoning_effort="medium"` el modelo usa aproximadamente 3 veces menos tokens (mediana de 8.823 tokens de salida) manteniendo 100% en Easy y 92,3% en Medium en LiveCodeBench v6, adecuado para asistentes interactivos donde la latencia importa.

## Benchmarks y rendimiento

Evaluaciones ejecutadas en vivo con vLLM (`vllm-exl3-dense` v0.3.2, `MTP=k3`, `kv_cache_dtype="fp8"`, `safe_half_k_mode="pad3"`, `max_model_len=262144`) y la configuracion oficial de muestreo de Qwen3.8 Thinking Mode (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`, `reasoning_effort="xhigh"`).

| Benchmark | Este modelo (3,00 bpw, 262k) | Qwen3.8-27B BF16 (16 bpw) | Delta |
|---|---:|---:|---:|
| LiveCodeBench v6 (N=175, pass@1) | 91,43% (160/175) | 90,3% | +1,13 pt |
| GPQA Diamond (198 x avg@4, 792 rollouts) | 89,27% avg@4 (90,91% maj@4) | 89,2% | +0,07 pt |
| Terminal-Bench 2.1 (Terminus-2, N=89) | 74,16% estricto (66/89) | 73,0% | +1,16 pt |
| IFBench (N=300) | 78,67% laxo (75,00% estricto) | 79,5% | -0,83 pt |
| AIME 2025 (30 x avg@8, 240 rollouts) | 97,92% avg@8 (100,0% maj@8) | no disponible | no disponible |
| RULER 128k (32k/64k/128k, N=90) | 100,00% (90/90) | no disponible | no disponible |

Ablaciones de control de thinking y tope de tokens en LiveCodeBench v6 (N=175):

| Configuracion | Easy (43) | Medium (52) | Hard (80) | Overall pass@1 | Topes alcanzados | Mediana de tokens de salida |
|---|---:|---:|---:|---:|---:|---:|
| `xhigh`, `pp=0.0`, `max_tokens=32.768` | 100,0% | 76,9% | 25,0% | 58,86% (103/175) | 66 (37,7%) | no disponible |
| `medium`, `pp=0.0`, `max_tokens=81.920` | 100,0% | 92,3% | 50,0% | 74,86% (131/175) | 5 (2,9%) | 8.823 |
| `xhigh`, `pp=0.5`, `max_tokens=81.920` (105 items) | no disponible | no disponible | no disponible | 73,33% (77/105 vs 82/105 base) | 20/105 | 24.177 |
| `xhigh`, `pp=0.0`, `max_tokens=81.920` | 100,0% | 94,2% | 61,3% | 80,57% (141/175) | 24 (13,7%) | no disponible |
| `xhigh 81k` con fallback `medium + pp=0.5` | 100,0% | 96,2% | 72,5% | 86,29% (151/175) | 1 (0,6%) | no disponible |
| `xhigh`, `pp=0.0`, `max_tokens=262.144` | 100,0% | 96,2% | no disponible en la informacion | no disponible en la informacion | no disponible | no disponible |

## Requisitos de hardware

- VRAM de inferencia: 10,27 GiB cargados, incluyendo la cabeza MTP cuantizada; 10,51 GiB en disco.
- GPU compatibles: el plugin esta orientado a arquitectura Blackwell (tag `sm120`); requiere `tensor_parallel_size=1` en v0.3.2.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 4090 de 24 GB, RTX 5090, RTX 4080 de 16 GB), dejando margen para cache KV en fp8 segun la longitud de contexto.
- Despliegue: vLLM con el plugin `vllm-exl3-dense` v0.3.2; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Modo de servicio: obligatorio `--language-model-only`; vision y TP>1 no estan habilitados en v0.3.2.
- Latencia y throughput: no disponibles de forma agregada; la decodificacion especulativa con MTP=k3 y la cache KV en fp8 estan activadas en todas las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| geudrik/Qwen3.8-27B-EXL3-3.00bpw-q4emb | 27B (5.959.398.784 en safetensors) | 262.144 | 3,00 bpw EXL3 | LCB v6 91,43%; GPQA-D 89,27%; TB 2.1 74,16% | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.8-27B (BF16) | 27B | 262.144 | 16 bpw | LCB v6 90,3%; GPQA-D 89,2%; TB 2.1 73,0% | apache-2.0 | Hugging Face |
| QUASAR-NVFP4 | 27B (17,86 GiB) | no disponible | 4,5 bpw NVFP4 | KL relativa 1,0068 frente a este modelo; 9,96% de volteos top-1 de alto margen | no disponible | no disponible |
| turboderp/Qwen3.8-27B-exl3 (SCP_3.00bpw) | 27B | 262.144 | 3,00 bpw EXL3 | Base de esta cuantizacion; sin el reempaquetado de embeddings | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo texto: el plugin v0.3.2 falla de forma cerrada si no se activa `--language-model-only`; las entradas de vision no estan habilitadas aunque los pesos existan en disco.
- Sin paralelismo de tensor: `tensor_parallel_size=1` es obligatorio en v0.3.2, lo que limita el despliegue a una sola GPU.
- Dependencia de contexto completo: en modo `xhigh`, truncar `max_tokens` a 32.768 o 81.920 reduce LiveCodeBench v6 a 58,86% y 80,57% respectivamente, porque las demostraciones validas se cortan a mitad de pensamiento.
- `presence_penalty` perjudica: con `pp=0.5` la precision baja porque desincentiva que el modelo concluya; no debe usarse como sustituto del presupuesto de tokens.
- Divergencia KL absoluta: tanto este checkpoint (0,383) como QUASAR-NVFP4 (0,381) incumplieron el umbral absoluto de 0,180 calibrado en desarrollo sobre el oraculo sellado, atribuido a cambios severos de composicion en la muestra aleatoria (trazas JSON de Hermes con bloques think vacios forzados, texto de pruebas de OpenR1, doble densidad de needle-ledger).
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las limitaciones generales del modelo base.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el plugin tienen sus propias condiciones que deben verificarse por separado.
- Repo con 250 descargas y 0 likes: ecosistema de validacion limitado; conviene reproducir los benchmarks antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-3.00bpw-q4emb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizacion EXL3 de origen: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
