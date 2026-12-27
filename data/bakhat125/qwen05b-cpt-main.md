# bakhat125/qwen05b-cpt-main

## Resumen

`bakhat125/qwen05b-cpt-main` es un modelo de lenguaje de 0,5 mil millones de parametros derivado de Qwen/Qwen2.5-0.5B mediante entrenamiento continuo (continual pre-training) sobre un corpus bilingue urdu-ingles de 150 millones de tokens. Lo desarrolla el usuario de Hugging Face bakhat125 como parte de un proyecto de estudiante orientado a adaptar un modelo denso pequeno a un asistente bilingue urdu-ingles con GPUs gratuitas de Kaggle.

El modelo parte de la arquitectura transformer densa Qwen2 de 494 millones de parametros y aplica ajuste completo de todos los parametros (sin LoRA) con fp16 AMP y optimizador AdamW de 8 bits. La mezcla de entrenamiento combina aproximadamente un 75 % de urdu (112,5 millones de tokens procedentes de Wikipedia en urdu, FineWeb-2 en escritura arabe y noticias de VOA Urdu) con un 25 % de replay en ingles de FineWeb-Edu (37,5 millones de tokens) para mitigar el olvido catastrofico.

Es relevante porque demuestra un flujo completo de adaptacion linguistica de bajo coste (unas 17,5 GPU-horas en 2x T4) que reduce la perplejidad en urdu de 12,14 a 3,64 sobre el modelo base y mejora Belebele-urd de 23,7 a 28,6, manteniendo el rendimiento en ingles practicamente intacto. El resultado es un modelo base (no chat) pensado para continuacion de texto en urdu y como punto de partida para ajuste fino supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (causal LM, atencion SDPA) |
| Parametros totales | 494.032.768 (~0,5 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens de entrenamiento (ventana nativa de Qwen2.5-0.5B: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tags: safetensors, tensorboard) |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura Qwen2 del checkpoint Qwen/Qwen2.5-0.5B, sin modificaciones estructurales ni ampliacion del tokenizador (el vocabulario original no se extiende, por lo que el urdu consume aproximadamente 3,1 tokens por palabra frente a 1,35 en ingles). El entrenamiento continuo es de parametros completos, con precision fp16 y AMP, pesos maestros en fp32, AdamW de 8 bits de bitsandbytes (betas 0,9/0,95, weight decay 0,1, gradient clipping 1,0) y un plan de learning rate con pico de 5e-5, calentamiento del 2 % y decaimiento coseno hasta el 10 % del pico. Se usan kernels optimizados (Liger fused cross-entropy, checkpointing no reentrante de gradientes) y configuracion DDP con torchrun sobre 2x T4 de 16 GB.

El presupuesto de entrenamiento es de 150 millones de tokens: 1.145 pasos con secuencias empaquetadas de 1.024 tokens separadas por EOS, lote global de 128 secuencias (8 micro-lotes x 8 acumulaciones x 2 GPUs), semilla 42. El corpus en urdu fue limpiado, normalizado a NFC y deduplicado con MinHash, con particiones de validacion y test reservadas. El modelo tiene actualmente 4 descargas y 0 likes en el Hub, y el repositorio ocupa 35,1 GB, lo que sugiere la presencia de artefactos adicionales (checkpoints, logs de TensorBoard) junto a los pesos finales.

## Capacidades

- Generacion de texto autoregresiva en urdu e ingles (continuacion, finalizacion de parrafos, completado de frases).
- Mejora sustancial de la modelizacion del urdu: perplejidad de 3,64 y 0,691 bits por byte en el split de test reservado, frente a 12,14 y 1,335 del modelo base.
- Razonamiento ligero de sentido comun y comprension lectora basica en ingles (HellaSwag 48,1, ARC-e 62,9, PIQA 70,1, WinoGrande 56,5).
- Comprension lectora en urdu evaluada con Belebele-urd (28,6), al nivel del Qwen2.5-0.5B-Instruct.
- Punto de partida para ajuste fino: el autor lo propone como base para SFT (la version chat es `qwen05b-cpt-sft`).
- Soporte de tool calling / function calling: no disponible; es un modelo base sin instrucciones.
- Modo de razonamiento o "thinking": no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Continuacion y generacion de texto en urdu: el modelo produce texto mas fluido que el base en urdu (perplejidad 3,64 frente a 12,14), adecuado para completar articulos, noticias o descripciones con prompts parciales.
- Ajuste fino supervisado para asistencia conversacional en urdu: usar como checkpoint inicial para SFT con datasets de instrucciones en urdu, tal como demuestra el propio autor con `qwen05b-cpt-sft` (Belebele-urd 32,6).
- Investigacion academica sobre preentrenamiento continuo en lenguas de bajos recursos: el modelo y sus datos de evaluacion (perplejidad, bits por byte, Belebele) sirven como referencia reproducible para comparar estrategias de mezcla linguistica.
- Normalizacion y enriquecimiento de corpus urdu: generacion de resumenes, reformulaciones o completados para bases documentales de Wikipedia urdu o noticias de VOA.
- Prototipado educativo en entornos sin presupuesto de GPU: con 0,5 B de parametros puede ejecutarse en hardware modesto para demostrar pipelines de preentrenamiento y evaluacion.
- Evaluacion de riesgo de olvido catastrofico: comparar sus metricas en ingles (HellaSwag 48,1, PIQA 70,1) frente al base permite estudiar el impacto del replay del 25 % en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion 0-shot; benchmarks en ingles mediante lm-evaluation-harness con limite 1000; perplejidad sobre test reservado de urdu y texto en ingles de FineWeb-Edu; bits por byte independiente del tokenizador):

| Modelo | PPL urdu | bpb urdu | PPL ingles | HellaSwag | ARC-e | ARC-c | PIQA | WinoGrande | Belebele-urd |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | 12,14 | 1,335 | 13,16 | 49,4 | 59,4 | 32,2 | 70,6 | 57,3 | 23,7 |
| Qwen2.5-0.5B-Instruct | 12,91 | 1,367 | 13,84 | 51,0 | 59,7 | 33,6 | 70,6 | 56,6 | 28,6 |
| qwen05b-cpt-u50 | 5,01 | 0,861 | 13,55 | 50,5 | 62,4 | 31,6 | 70,1 | 57,3 | 25,8 |
| qwen05b-cpt-u70 | 4,79 | 0,837 | 13,66 | 48,0 | 60,5 | 31,8 | 69,6 | 57,4 | 25,0 |
| qwen05b-cpt-u90 | 4,61 | 0,817 | 14,01 | 47,4 | 60,1 | 31,5 | 68,8 | 57,5 | 24,0 |
| **qwen05b-cpt-main** | **3,64** | **0,691** | 13,89 | 48,1 | 62,9 | 32,2 | 70,1 | 56,5 | 28,6 |
| qwen05b-sft-direct | 7,23 | 1,057 | 15,15 | 50,1 | 58,7 | 33,2 | 70,9 | 56,9 | 35,0 |
| qwen05b-cpt-sft | 4,05 | 0,748 | 15,70 | 49,7 | 60,3 | 32,8 | 69,6 | 55,8 | 32,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 494 millones de parametros, en fp16/bf16 requiere aproximadamente 1,2-1,5 GB solo para pesos (mas memoria de activaciones y cache KV, dependera de la longitud de secuencia); en cuantizacion de 4 bits el peso seria de unos 0,3 GB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA T4 de 16 GB con DDP (unas 17,5 horas de reloj). Para inferencia basta cualquier GPU con 2-4 GB libres, incluidas T4, RTX 3060/4090 y similares; tambien funciona en CPU.
- Compatibilidad con GPU de consumo: si, cabe ampliamente en cualquier GPU de consumo moderna (8 GB o menos), e incluso en portatiles con GPU integrada si se cuantiza.
- Opciones de despliegue: Transformers (ejemplo publicado en la model card con AutoModelForCausalLM y AutoTokenizer), vLLM, llama.cpp/Ollama y TGI si se dispone de pesos convertidos (formato GGUF no disponible en el repositorio). En la card solo se documenta el uso con Transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | PPL urdu | Belebele-urd | HellaSwag | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **bakhat125/qwen05b-cpt-main** | 494 M | 1.024 (entrenamiento) | Apache 2.0 | 3,64 | 28,6 | 48,1 | Hugging Face (4 descargas) |
| Qwen/Qwen2.5-0.5B | 494 M | no disponible en la informacion | Apache 2.0 | 12,14 | 23,7 | 49,4 | Hugging Face, muy extendido |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en la informacion | Apache 2.0 | 12,91 | 28,6 | 51,0 | Hugging Face, muy extendido |
| bakhat125/qwen05b-cpt-sft | ~494 M | no disponible | Apache 2.0 (segun modelo base) | 4,05 | 32,6 | 49,7 | Hugging Face |

La principal ventaja de `qwen05b-cpt-main` sobre el base original es la mejora de modelado del urdu (perplejidad 3,64 frente a 12,14 y bpb 0,691 frente a 1,335) con un ligero incremento de la perplejidad en ingles (13,89 frente a 13,16). Frente a la variante SFT del propio proyecto (`qwen05b-cpt-sft`), el base tiene mejor perplejidad en urdu e ingles pero peor resultado en Belebele-urd, como es esperable al no estar alineado a instrucciones.

## Limitaciones y advertencias

- Tamano reducido (0,5 B) y presupuesto de entrenamiento limitado (150 M tokens de CPT): el conocimiento factico es superficial y el modelo alucina, especialmente en preguntas factuales en urdu; no debe usarse sin verificacion para hechos o recomendaciones.
- El rendimiento en ingles se degrada ligeramente por el CPT en urdu (perplejidad 13,89 frente a 13,16 y pequenas caidas en algunos benchmarks).
- La calidad de traduccion es baja segun el autor (chrF++ < 30); el conjunto de SFT oficial solo contiene 4,3k pares de traduccion.
- El tokenizador no se amplio, por lo que el urdu cuesta aproximadamente 3,1 tokens por palabra frente a 1,35 en ingles, lo que reduce la longitud efectiva de contexto disponible para el urdu.
- La evaluacion usa un unico juez LLM sobre 60 prompts y diferencias pequenas entran dentro del ruido (ver p-valores de Wilcoxon en el informe); interpretar los resultados con cautela.
- Entrenado sobre texto web que puede contener sesgos sociales y errores.
- Es un modelo base sin alineacion a instrucciones ni formato de chat; usarlo directamente en conversacion requiere plantillas o fine-tuning posterior.
- Licencia Apache 2.0: permite uso comercial, pero el dato de licencia se hereda del modelo base y debe verificarse con las condiciones originales de Qwen2.5-0.5B.
- Coste computacional de entrenamiento reportado en el README: 17,5 GPU-horas en 2x T4.

## Enlaces

- Hugging Face: https://huggingface.co/bakhat125/qwen05b-cpt-main
- Modelo SFT relacionado: https://huggingface.co/bakhat125/qwen05b-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto (codigo, notebooks e informe citado en la card): no disponible como URL en la informacion proporcionada
- DATA_CARD.md (procedencia y licencias de datos): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
