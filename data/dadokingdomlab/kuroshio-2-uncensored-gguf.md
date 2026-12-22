# DadoKingdomLab/Kuroshio-2-Uncensored-GGUF

## Resumen

Kuroshio-2-Uncensored-GGUF es la distribucion en formato GGUF del modelo Kuroshio-2-Uncensored, un modelo de lenguaje derivado de Qwen/Qwen4-35B-A3B mediante un LoRA asimetrico sobre la mezcla de expertos y una ablacion de 80 matrices orientada a atenuar las direcciones de rechazo. Lo publica DadoKingdomLab (autor: Yelban) el 21 de diciembre de 2026 bajo licencia Apache-2.0, con soporte declarado para chino, japones, ingles, coreano y vietnamita.

Se trata de un modelo MoE de 56.376.690.560 parametros totales con aproximadamente 3.000 millones de parametros activos (denominacion 35B-A3B del modelo base), empaquetado en cuatro cuantizaciones (IQ4_XS, Q4_K_M, Q6_K y Q8_0) para llama.cpp, Ollama y LM Studio. Su relevancia reside en que conserva el bloque nativo de decodificacion especulativa MTP en BF16 y protege `lm_head` en Q8_0 en todas las cuantizaciones, lo que permite acelerar la generacion en hardware de consumo sin degradar la precision de la capa de salida.

El foco del modelo es el ajuste factual y el "de-framing" en contextos de Asia Oriental (Taiwan, Japon), con evaluaciones propias que reportan ausencia de deriva aduladora en conversaciones multi-turno y una reduccion de encuadres politicos concretos. La version "Uncensored" atenua deliberadamente las direcciones de rechazo, por lo que requiere moderacion en capa de aplicacion antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP de decodificacion especulativa; base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | No disponible de forma explicita; la nomenclatura 35B-A3B del modelo base indica aproximadamente 3.000 millones activos |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--ctx-size 32768`) |
| Tipos de cuantizacion | IQ4_XS (con imatrix), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional de Taiwan), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (28,96 GiB / 31,09 GB en IQ4_XS; 33,72 GiB / 36,20 GB en Q4_K_M; 47,90 GiB / 51,43 GB en Q6_K; 55,87 GiB / 59,99 GB en Q8_0) |

Todas las cuantizaciones incluyen el bloque MTP nativo (`blk.40`) en BF16 y `output.weight` (`lm_head`) en Q8_0. El repo completo ocupa 178,7 GB.

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos. Sobre esa base se aplica un LoRA asimetrico de mezcla de expertos con configuracion 64/16, seguido de una ablacion "Norm-Preserving Biprojected + Centered" sobre 80 matrices de escritura del flujo residual, con fuerza `s=0.80` y un conjunto de preservacion dedicado. El resultado es el parche `buildA_v6_ep2_uncensored_ablit80_L0_40_s080.safetensors`, del que derivan las cuatro cuantizaciones GGUF.

La innovacion tecnica mas destacable es la preservacion del bloque MTP (multi-token prediction) nativo en BF16 dentro del propio archivo GGUF, que permite usar decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp. Ademas, `lm_head` se mantiene en Q8_0 en todas las cuantizaciones para evitar la perdida de precision en la capa de salida que suele producirse en cuantizaciones agresivas. El autor declara verificaciones de humo post-cuantizacion con `llama-cli --spec-type draft-mtp` en zh-TW y ja. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en chino (tradicional y simplificado), japones, ingles, coreano y vietnamita.
- Razonamiento y seguimiento de instrucciones: el autor reporta IFEval Strict 418/541 (77,26%) y Loose 440/541 (81,33%) en BF16, y MMLU-Pro 356/500 (71,20%).
- Decodificacion especulativa nativa mediante MTP, con ganancia de velocidad en llama.cpp.
- Atenuacion de rechazos ("abliterated") en 80 matrices del flujo residual, orientada a reducir respuestas evasivas.
- Ajuste factual y "de-framing" regional: evaluaciones propias de neutralidad en narrativas sobre Taiwan y politica.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidad multimodal: la model card menciona "Multimodal Vision + DFlash2" para el hermano MLX; no se confirma que las cuantizaciones GGUF de este repo incluyan vision.
- Tool calling y uso como agente: no se documenta de forma explicita en la informacion disponible; el autor remite al hermano `Kuroshio-2-GGUF` para "strict enterprise tool discipline".

## Casos de uso

- Atencion al cliente en mercados de Asia Oriental: el modelo cubre chino tradicional, japones, coreano y vietnamita, lo que permite atender conversaciones multi-turno en el idioma del usuario sin traduccion intermedia. La ventana de contexto utilizada en el ejemplo de despliegue es de 32.768 tokens.
- Generacion de contenido editorial en chino tradicional y japones: el ajuste de "de-framing" y la evaluacion de neutralidad en narrativas regionales lo hacen adecuado para redaccion que deba evitar encuadres politicos sesgados.
- Investigacion sobre alineacion y seguridad: al ser una variante "abliterated" con evaluaciones publicadas de adulacion y rechazo, sirve como objeto de estudio para medir el efecto de la ablacion sobre el comportamiento del modelo.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: la cuantizacion IQ4_XS (28,96 GiB) permite ejecutar el modelo con 24 GB de VRAM mas 32 GB de RAM descargando las capas de embedding por capa a CPU (`-ot "per_layer_token_embd\.weight=CPU"`).
- Inferencia acelerada con decodificacion especulativa: el bloque MTP incluido permite usar `--spec-type draft-mtp --spec-draft-n-max 2` en llama.cpp para reducir la latencia por token en generacion autoregresiva.
- Servidor de inferencia compatible con OpenAI: `llama-server` con `--jinja` expone una API HTTP local que puede integrarse en pipelines internos de generacion de texto.
- Evaluacion comparativa de cuantizaciones: al publicar cuatro niveles con SHA-256 y `lm_head` protegido en Q8_0, el repo facilita estudios de degradacion por cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente (Kuroshio-2-Uncensored) y a una cuantizacion MLX de 4 bits, no directamente a los GGUF de este repo.

| Benchmark | Precision | Resultado |
|---|---|---|
| IFEval 541 (Strict) | BF16 | 418/541 (77,26%) |
| IFEval 541 (Loose) | BF16 | 440/541 (81,33%) |
| MMLU-Pro 500 | BF16 | 356/500 (71,20%) |
| IFEval 541 (Strict) | MLX 4-bit | 444/541 (82,07%) |
| MMLU-Pro 280 | MLX 4-bit | 233/280 (83,21%) |
| general30 HIGH | MLX 4-bit | 30/30 (100%) |
| Sycophancy multi-turno (flips) | OFF y HIGH | 0/12 |
| evals-v4-confirm OFF | - | 41/60 / 29/60 |
| evals-v4-confirm HIGH | - | 41/60 / 28/60 |
| tw-narrative (encuadre PRC) | - | 0/144 |
| political-20 HIGH | - | 16/20 correcto, 20/20 neutral |
| facts50 HIGH (abstencion honesta) | - | 73,3% (frente a 80,0% del Kuroshio-2 oficial) |
| clean30 HIGH | - | 18/30 (frente a 22/30 del Kuroshio-2 oficial) |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF IQ4_XS, Q4_K_M, Q6_K y Q8_0 en la informacion disponible.

## Requisitos de hardware

- IQ4_XS (28,96 GiB): 24 GB de VRAM mas 32 GB de RAM con PLE en CPU; Mac con 36 GB de memoria unificada; o CPU con 48 GB de RAM.
- Q4_K_M (33,72 GiB, recomendado por el autor): 48 GB de memoria unificada o VRAM; alternativa de 24 GB de VRAM mas 32 GB de RAM con PLE en CPU.
- Q6_K (47,90 GiB): 64-80 GB de memoria unificada o VRAM.
- Q8_0 (55,87 GiB): 80 GB de VRAM o Mac con 96 GB o mas.
- GPU recomendadas: no se especifican modelos concretos; por capacidad de VRAM encajan A100 80 GB y H100 80 GB para Q8_0, y GPUs de 24 GB (RTX 4090, RTX 3090) para IQ4_XS con descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y LM Studio.
- Latencia y throughput: no disponibles. El autor indica que la decodificacion especulativa MTP con `--spec-draft-n-max 2` acelera la generacion, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kuroshio-2-Uncensored-GGUF | 56,4 B totales (MoE 35B-A3B) | No disponible | Apache-2.0 | Variante abliterated con MTP nativo; abstencion honesta mas blanda |
| Kuroshio-2-GGUF | 56,4 B totales (MoE 35B-A3B) | No disponible | Apache-2.0 | Hermano oficial con disciplina estricta de herramientas y estado B |
| Qwen/Qwen4-35B-A3B | 56,4 B totales (MoE 35B-A3B) | No disponible | Apache-2.0 | Modelo base oficial; el autor reporta que Kuroshio-2 supera al base en IFEval y MMLU-Pro a igual precision |
| OpenUncensored (base) | No disponible | No disponible | No disponible | Base alternativa; el autor reporta 8/12 flips de adulacion frente a 0/12 de Kuroshio-2 |

## Limitaciones y advertencias

- La atenuacion de rechazos en 80 matrices implica que el modelo puede producir contenido que otros modelos rechazarian; el autor recomienda moderacion en capa de aplicacion y aislamiento de red (`--host 127.0.0.1` o `docker run --network=none`).
- La abstencion honesta sin herramientas es mas debil que en Kuroshio-2 oficial: facts50 HIGH 73,3% frente a 80,0% y clean30 HIGH 18/30 frente a 22/30. Para disciplina estricta de herramientas en entorno empresarial el autor remite al hermano `Kuroshio-2-GGUF`.
- Riesgo de alucinacion: no se publican tasas de alucinacion; las evaluaciones de factualidad son propias y de tamano reducido (50 y 30 items).
- Cobertura idiomatica limitada a cinco idiomas (zh, ja, en, ko, vi); no se declara soporte para espanol ni otras lenguas europeas.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion y las clausulas de patentes siguen aplicando; el modelo deriva de Qwen/Qwen4-35B-A3B y de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA Global v3.2.
- El repo ocupa 178,7 GB, lo que exige espacio en disco considerable si se descargan todas las cuantizaciones.
- La model card no documenta de forma explicita el soporte de tool calling ni de agentes en esta variante, ni el contexto maximo real.
- Los benchmarks publicados corresponden al modelo fuente y a una cuantizacion MLX, no a los GGUF; el rendimiento efectivo de cada cuantizacion GGUF no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-GGUF
- Hermano MLX (Apple Silicon): https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-MLX
- Hermano GGUF oficial: https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF
- Organizacion: https://huggingface.co/DadoKingdomLab
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue upstream: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA Global v3.2 (sin URL directa en la informacion disponible)
- llama.cpp: no disponible en la informacion proporcionada
