# darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA

## Resumen

KoCocoa-rsLoRA v2 es un adaptador LoRA de rango bajo con rsLoRA (rank-stabilized LoRA) desarrollado por el usuario darkdarkcocoa para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura A3B. El adaptador esta especializado en coreano e ingles (ko/en) con enfasis en pureza linguistica en hangul, comprension lectora y QA extractivo en coreano.

El adaptador pesa solo 19,06 MB en formato PEFT/safetensors, con 61 proyecciones quirurgicas (30 self_attn.{q,v,o}, 30 linear_attn.out_proj y lm_head, con rango r=16), lo que reduce el coste de kernel frente a la version v1 (191 modulos, 33,05 MB) y permite un throughput de decodificacion de 175,4-187,2 tok/s en GPUs de 12-32 GB de VRAM. El autor declara mejoras en Belebele coreano (93,67 % en Q6_K) y KorQuAD (84,33 % EM) sin degradar la pureza linguistica (0/80 fugas de script extranjero en KoMT-Bench).

Es relevante ahora porque demuestra que un adaptador de menos de 20 MB puede especializar un MoE grande en un idioma concreto manteniendo el rendimiento del modelo base y reduciendo el coste de inferencia en GPUs de consumo, algo poco habitual en adaptadores multilingues publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; modelo base 35B (no verificado) |
| Parametros activos | No disponible para el adaptador; modelo base 3B (no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q6_K, GSQ-RCO IQ3_XXS (segun model card); PEFT/safetensors en F16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp, LM Studio, KoboldCpp), compatible con vLLM |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE con atencion hibrida: la model card menciona proyecciones `self_attn.{q,v,o}` (atencion clasica) y `linear_attn.out_proj` (atencion lineal), lo que sugiere una arquitectura mixta attention/linear-attention dentro del bloque MoE. El adaptador v2 cubre 61 modulos: 30 proyecciones de atencion (q, v, o), 30 proyecciones de salida de atencion lineal y `lm_head`, con rango r=16 y tecnica rsLoRA.

El entrenamiento se realizo con 8.276 filas y 1.140 pasos, con una fusion de pesos en FP64 mediante QR+SVD Soup. El autor documenta una ablacion controlada comparando un diseno de 91 modulos (que retenia 20 capas `mlp.shared_expert.down_proj` y `k_proj`) frente al diseno final de 61 modulos sin FFN, concluyendo que eliminar el FFN del adaptador mejora el throughput y mantiene la precision en coreano. No se detalla la composicion exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en coreano e ingles con pureza linguistica (sin mezcla de scripts extranjeros en salida coreana).
- Comprension lectora en coreano (evaluada en Belebele kor_Hang).
- QA extractivo en coreano (evaluado en KorQuAD 1.0).
- Conversacion bilingue ko-en.
- Compatible con cuantizacion agresiva (IQ3_XXS) para GPUs de 16 GB.
- Etiquetado como "refusal-neutral" y "uncensored-compatible" por el autor.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible explicitamente en la informacion; heredaria las capacidades del modelo base Qwen4-35B-A3B.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Atencion al cliente en coreano: el adaptador mantiene la pureza linguistica (0/80 fugas en KoMT-Bench), lo que evita respuestas con caracteres chinos o japoneses mezclados, un problema frecuente en modelos multilingues al atender usuarios coreanos.
- QA extractivo sobre documentacion coreana: con 84,33 % de Exact Match en KorQuAD, es adecuado para sistemas de busqueda de respuestas sobre contratos, manuales o normativa en coreano.
- Comprension lectora automatizada: 93,67 % de precision en Belebele kor_Hang permite clasificar y resumir articulos o informes en coreano con fiabilidad.
- Despliegue en GPUs de consumo (12-16 GB): la cuantizacion GSQ-RCO IQ3_XXS ocupa 14,16 GiB de VRAM, lo que permite ejecutar el modelo base especializado en tarjetas como RTX 4070 Ti o RTX 4080.
- Traduccion y asistencia bilingue ko-en: el adaptador esta orientado a pares ko-en, util para soporte tecnico o documentacion en empresas con operaciones en Corea del Sur.
- Evaluacion de modelos en pipelines de investigacion: el adaptador de 19 MB permite comparar rapidamente el efecto de la especializacion linguistica sobre un MoE grande sin reentrenar el modelo base.
- Generacion de codigo o razonamiento: no hay evidencia en la informacion disponible de que el adaptador preserve estas capacidades; el autor menciona regresiones del 83 %/80 % en v1 sobre IQ3_XXS, corregidas en v2, pero sin datos publicados de coding o matemáticas para v2.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Q6_K | GSQ-RCO IQ3_XXS |
|---|---|---|---|
| Belebele kor_Hang (OOD, n=300) | Accuracy | 93,67 % | 93,00 % |
| KorQuAD 1.0 dev (n=300) | Exact Match | 84,33 % | 85,00 % |
| KorQuAD 1.0 dev (n=300) | Char F1 | 93,90 % | no disponible |
| KoMT-Bench (n=80) | Clean Korean Rate | 100 % | no disponible |

Rendimiento de decodificacion declarado: 175,4-187,2 tok/s en Q6_K, un +41,3 % frente a v1 (124,1 tok/s sostenido). La ablacion interna del autor muestra: v1 (191 modulos) 93,00 % Belebele / 79,33 % KorQuAD EM / 124,1 tok/s; Ablation-91 92,33 % / 83,33 % / 165,2 tok/s; v2 (61 modulos) 93,67 % / 84,33 % / 175,4 tok/s.

## Requisitos de hardware

- VRAM estimada: 14,16 GiB con GSQ-RCO IQ3_XXS (dato del autor); Q6_K requiere aproximadamente 32 GB segun la guia de tiers del autor.
- GPUs recomendadas: RTX 4090, A100, H100 para Q6_K; RTX 4070 Ti / 4080 / 3090 para IQ3_XXS en 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion IQ3_XXS; en 12 GB el autor menciona soporte pero sin cifra de VRAM concreta.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp, vLLM (segun tags de la model card).
- Latencia y throughput: 175,4-187,2 tok/s en Q6_K segun el autor; no se especifica la GPU usada para esa medicion.

## Comparativa con modelos similares

No se han publicado comparativas con modelos comparables en la informacion disponible. El modelo base Qwen/Qwen4-35B-A3B es el unico punto de referencia documentado, y el autor compara v1, Ablation-91 y v2 dentro de su propia familia de adaptadores.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- La evaluacion se limita a coreano e ingles; no hay datos de rendimiento en otros idiomas.
- El adaptador esta especializado en pureza linguistica coreana, lo que podria penalizar la generacion en ingles o en contextos mixtos ko-en no evaluados.
- El modelo base Qwen4-35B-A3B es de tipo experimental (`qwen4exp`), por lo que su estabilidad y soporte a largo plazo no estan garantizados.
- La cuantizacion IQ3_XXS introduce perdida de precision; el autor documento regresiones del 83 %/80 % en v1 sobre esa cuantizacion, aunque afirma haberlas corregido en v2 sin datos publicados de coding o matematicas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El etiquetado "uncensored-compatible" y "refusal-neutral" implica que el adaptador no anade capas de rechazo; en produccion habria que aplicar filtros propios.
- No se detalla la composicion del dataset de entrenamiento (8.276 filas), lo que dificulta evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA
- GitHub (codigo, conversor y suite de evaluacion): https://github.com/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KorQuAD 1.0: https://huggingface.co/datasets/squad_kor_v1
