# bshang17/smt-meta-case2-n20-hq_safety-post

## Resumen

`smt-meta-case2-n20-hq_safety-post` es un modelo de chat derivado de un checkpoint intermedio (step 28.610, exportado en bf16) del modelo base `bshang17/smt-meta-case2-n20-hq_safety`, publicado por el usuario bshang17. Se trata de un ajuste fino supervisado de una época sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak, orientado a alinear el modelo en materia de seguridad conversacional (rechazo de contenidos dañinos y robustez frente a jailbreaks).

El modelo emplea el tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere que la arquitectura subyacente es un transformer decoder-only de aproximadamente 1.700 millones de parámetros, aunque la model card no lo confirma explícitamente. El repositorio ocupa 10,9 GB e incluye los pesos en bf16 (`final-hf/`) y en fp32 (`final-fp32/`), además de los registros de entrenamiento.

Su relevancia es limitada fuera del contexto de investigación: no tiene descargas ni likes, no declara licencia ni idiomas, y la información pública es muy escasa. Resulta útil como referencia para estudiar recetas de post-entrenamiento orientadas a seguridad sobre modelos pequeños, pero no como modelo de producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no confirmado en la model card; tokenizador compatible con SmolLM2-1.7B-Instruct) |
| Parametros totales | Aproximadamente 1.700 millones (inferido del tokenizador; no confirmado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16 y fp32; no se incluyen GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (directorios `final-hf/` en bf16 y `final-fp32/` en fp32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los únicos indicios son el uso del tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que apunta a un transformer decoder-only de unos 1.700 millones de parámetros con el vocabulario de dicho modelo. No se especifican mecanismos de atención, positional encoding ni innovaciones arquitectónicas.

El post-entrenamiento consistió en una época de ajuste supervisado (15.917 pasos) sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak. Se usaron los hiperparámetros de post-entrenamiento de Changsheng Wang: precisión fp32 con autocast bf16, learning rate 2e-5, 478 pasos de warmup, optimizador AdamW con betas (0,9; 0,999), sin weight decay, gradient clipping de 1,0 y batch global de 56. No se menciona RLHF, DPO ni otra fase de alineación posterior. Los registros del entrenamiento están incluidos en `logs/`.

## Capacidades

- Generación de texto conversacional multi-turno mediante la plantilla de chat de SmolLM2-1.7B-Instruct.
- Alineación de seguridad: el entrenamiento con WildGuardMix y WildJailbreak busca mejorar el rechazo de peticiones dañinas y la resistencia a jailbreaks.
- Razonamiento y conocimiento general: capacidades heredadas del checkpoint base, no documentadas en la model card.
- Generación de código y matemáticas: presumiblemente presente por el entrenamiento con UltraChat, pero sin evaluación publicada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en alineación de seguridad: el modelo sirve como punto de comparación para estudiar cómo afecta una época de SFT con WildGuardMix y WildJailbreak al comportamiento de rechazo de un modelo de 1,7B.
- Evaluación de robustez frente a jailbreaks: se puede emplear como sujeto de pruebas en pipelines de red teaming que midan la tasa de cumplimiento ante prompts adversarios.
- Filtrado y moderación de contenido en prototipos: un modelo pequeño ajustado en seguridad puede actuar como clasificador generativo de segunda línea en entornos de bajo coste, siempre con validación humana.
- Experimentos de post-entrenamiento reproducibles: los logs incluidos y los hiperparámetros detallados permiten replicar la receta sobre otros checkpoints base.
- Despliegue en hardware modesto para demos: con unos 1,7B parámetros en bf16 (aproximadamente 3,4 GB de pesos), cabe en GPUs de consumo para pruebas internas de chat.
- Generación de diálogo sintético con restricciones de seguridad: útil para producir conversaciones de entrenamiento que eviten contenido dañino en dominios acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,4 GB solo para pesos en bf16; en fp32, unos 6,8 GB. Con overhead de activaciones y caché KV, se recomienda al menos 6-8 GB en bf16 para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para servir varias peticiones en paralelo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; en fp32 se necesitan al menos 10-12 GB.
- Opciones de despliegue: transformers con la plantilla de chat de SmolLM2, vLLM o TGI para servir en bf16; llama.cpp u Ollama requerirían convertir previamente los pesos a GGUF, ya que el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smt-meta-case2-n20-hq_safety-post | ~1,7B (inferido) | no disponible | no disponible | Hugging Face, 0 descargas | Post-entrenado en seguridad, sin benchmarks |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (según su model card) | Apache 2.0 | Hugging Face, ampliamente usado | Base probable del tokenizador; con evaluación publicada |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa madura con benchmarks y soporte de tool calling |

La comparación con SmolLM2 y Qwen2.5 es orientativa por tamaño; no hay datos que permitan comparar rendimiento real con este modelo.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial es incierto y requiere contactar con el autor.
- No se declaran idiomas soportados; el comportamiento fuera del inglés es desconocido.
- No hay benchmarks publicados: el rendimiento real y la eficacia del ajuste de seguridad no están verificados.
- Riesgo de alucinación inherente a un modelo de 1,7B, agravado por la ausencia de evaluación.
- El ajuste de seguridad puede producir rechazos excesivos (falsos positivos) en consultas legítimas, un efecto conocido del entrenamiento con WildGuardMix y WildJailbreak.
- Sesgos desconocidos: no se documenta la composición demográfica ni la filtrada del dataset de seguridad.
- Longitud de contexto no especificada; no se debe asumir la ventana del modelo base sin comprobación empírica.
- El repositorio incluye pesos duplicados en bf16 y fp32 (10,9 GB), lo que complica el despliegue en entornos con poco almacenamiento.
- Para producción se recomienda validación exhaustiva en el dominio objetivo y comparación con alternativas con licencia y benchmarks públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-meta-case2-n20-hq_safety-post
- Modelo base referenciado: https://huggingface.co/bshang17/smt-meta-case2-n20-hq_safety
- Tokenizador y plantilla de chat: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
