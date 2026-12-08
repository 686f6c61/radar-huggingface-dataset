# bshang17/smt-m20b-case2-k8-n1-fp32-post

## Resumen

`smt-m20b-case2-k8-n1-fp32-post` es un modelo de chat derivado por el usuario bshang17 a partir del checkpoint intermedio `bshang17/smt-m20b-case2-k8-n1-fp32` (step 9.537, exportado en bf16). El autor lo ha sometido a un post-entrenamiento supervisado de una epoca (15.917 pasos) sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak, empleando los ajustes de post-entrenamiento de Changsheng Wang en precisión fp32 con autocast bf16.

El nombre del repositorio sugiere, por convención, un modelo de aproximadamente 20.000 millones de parametros ("m20b") con algun esquema de atención lineal de tipo "smt" (probablemente "sliding window / sparse multi-token" o similar), aunque el autor no documenta la arquitectura en la model card. El repositorio pesa 10,9 GB en total, lo que resulta coherente con un modelo de ese orden de magnitud en bf16 (unos 20B de parametros en bf16 ocuparían aproximadamente 40 GB, por lo que el tamaño real podría ser menor o los pesos estar comprimidos).

La relevancia de esta ficha es limitada: se trata de un experimento de post-entrenamiento de un investigador individual, sin benchmarks publicados, sin licencia declarada y sin documentación técnica sobre la arquitectura base. Resulta útil únicamente como referencia para quienes sigan la línea de trabajo del autor o quieran reproducir su pipeline de ajuste con UltraChat y datos de seguridad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere atención de tipo "smt"; no confirmado) |
| Parametros totales | no disponible (el nombre sugiere ~20B; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probablemente heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el tokenizer es el de SmolLM2-1.7B-Instruct, lo que sugiere cobertura multilingüe básica del tokenizer, no confirmada para el modelo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `final-hf/` en bf16 y `final-fp32/` en fp32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. El identificador `smt-m20b-case2-k8-n1` apunta a un diseño con atención de tipo "smt" (probablemente algún esquema de atención dispersa o lineal), configurado con los hiperparámetros `k8` y `n1`, pero el autor no aporta detalles sobre capas, cabezas, dimensión oculta ni mecanismo de atención. El tokenizer y la plantilla de chat corresponden a SmolLM2-1.7B-Instruct, lo que indica que el modelo se ha adaptado al formato conversacional de esa familia.

El post-entrenamiento consistió en una época (15.917 pasos) sobre una mezcla de UltraChat-200k (diálogos instructivos generales), WildGuardMix filtrado (datos de moderación de seguridad) y WildJailbreak (pares de prompts maliciosos y respuestas seguras). Se usaron los ajustes de Changsheng Wang: precisión fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, optimizador AdamW con betas (0,9; 0,999), sin weight decay, gradient clipping 1.0 y batch global de 56. No se documenta RLHF, DPO ni preferencias humanas; se trata de un ajuste supervisado clásico (SFT).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste sobre UltraChat-200k.
- Alineamiento de seguridad parcial: el entrenamiento con WildGuardMix filtrado y WildJailbreak busca reducir respuestas dañinas y mejorar la resistencia a jailbreaks, aunque no hay evaluación publicada que lo cuantifique.
- Plantilla de chat compatible con SmolLM2-1.7B-Instruct, lo que facilita su integración en pipelines que ya usan esa familia.
- Soporte de tool calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el tokenizer es multilingüe, pero no se especifica el rendimiento por idioma).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- **Investigación en alineamiento de seguridad**: el modelo puede emplearse como sujeto de prueba para evaluar la eficacia de mezclas de datos tipo WildGuardMix + WildJailbreak en la reducción de respuestas dañinas, comparando antes y después del post-entrenamiento.
- **Reproducción de pipelines de SFT**: dado que el autor documenta hiperparámetros completos (lr, warmup, batch, optimizador), sirve como referencia para replicar el ajuste de un modelo base con UltraChat-200k en entornos de investigación.
- **Chatbot experimental de bajo riesgo**: para prototipos internos donde no se requiere garantía de licencia comercial, el checkpoint en bf16 puede desplegarse con `transformers` y la plantilla de SmolLM2 para conversaciones generales.
- **Evaluación de robustez frente a jailbreaks**: el modelo permite medir la tasa de cumplimiento de prompts maliciosos tras el ajuste con WildJailbreak, como línea base en estudios de red teaming.
- **Generación de datos sintéticos de diálogo**: puede utilizarse para producir conversaciones de entrenamiento en dominios generales, siempre que se filtre la salida por seguridad.
- **Comparación de precisión bf16 vs fp32**: al publicar ambas variantes (`final-hf/` y `final-fp32/`), permite estudiar el impacto de la precisión en la calidad de las respuestas y en la estabilidad numérica durante la inferencia.
- **Docencia y experimentación con tokenizers ajenos**: útil para ilustrar cómo un modelo puede reutilizar el tokenizer y la plantilla de chat de otra familia (SmolLM2) sin ser ese modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que se desconoce el número exacto de parámetros. Si el modelo rondara los 20B, en bf16 necesitaría aproximadamente 40 GB de VRAM, y en fp32 unos 80 GB; el repositorio de 10,9 GB sugiere que el tamaño real podría ser menor (en torno a 5B en bf16), en cuyo caso bastarían unos 10-12 GB en bf16 y 20-24 GB en fp32.
- GPU recomendadas: no disponibles. Para un modelo de ~5B en bf16, una RTX 4090 (24 GB) sería suficiente; para ~20B en bf16 haría falta A100 80 GB o H100.
- Cabe en GPU de consumo: indeterminado por falta de datos de tamaño; probablemente sí en el rango de 5B, no en el de 20B.
- Opciones de despliegue: `transformers` con safetensors (formato publicado); no se han publicado pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual. vLLM y TGI serían viables si la arquitectura es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma línea (`smt-m20b-case2-k8-n1`) ni el autor publica referencias a alternativas. Como referencia genérica de la familia SmolLM2 (cuyo tokenizer reutiliza), cabría comparar con SmolLM2-1.7B-Instruct, pero las diferencias de arquitectura y tamaño impiden una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k8-n1-fp32-post | no disponible (~20B según nombre) | no disponible | no disponible | Hugging Face (0 descargas) |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (según su model card pública) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no puede asumirse uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en producción.
- Sin benchmarks ni evaluación de calidad: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de seguridad.
- Arquitectura no documentada: se desconoce si es un transformer estándar, un modelo con atención lineal o híbrido, lo que dificulta la integración con frameworks de inferencia optimizados.
- Riesgo de alucinación: inherente a cualquier modelo de lenguaje; no hay datos específicos sobre su tasa.
- Sesgos: no evaluados; la mezcla de datos (UltraChat, WildGuardMix, WildJailbreak) puede introducir sesgos propios de esas fuentes.
- Limitaciones de idioma: no especificadas; el tokenizer de SmolLM2 cubre varios idiomas, pero el ajuste se ha hecho presumiblemente en inglés.
- Modelo de investigación con 0 descargas y 0 likes: sin validación por parte de la comunidad, sin issues ni discusiones que permitan conocer problemas conocidos.
- El post-entrenamiento de seguridad no garantiza resistencia a jailbreaks en producción; requiere evaluación propia antes de exponerlo a usuarios finales.
- Fecha de creación futura (2026-12-08): metadato anómalo que conviene verificar; puede indicar un error de registro o un repositorio programado.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k8-n1-fp32-post
- Modelo base citado en la model card: https://huggingface.co/bshang17/smt-m20b-case2-k8-n1-fp32
- Tokenizer de referencia (SmolLM2-1.7B-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
