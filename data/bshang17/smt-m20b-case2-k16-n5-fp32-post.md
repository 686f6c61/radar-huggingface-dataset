# bshang17/smt-m20b-case2-k16-n5-fp32-post

## Resumen

`smt-m20b-case2-k16-n5-fp32-post` es un modelo de chat derivado de `bshang17/smt-m20b-case2-k16-n5-fp32`, un checkpoint intermedio (paso 9.537) exportado en bf16 y posteriormente sometido a un proceso de post-entrenamiento supervisado. El autor, bshang17, publica el resultado en dos variantes de precisión (bf16 y fp32) junto con los registros de entrenamiento, lo que sugiere un trabajo de investigación sobre recetas de ajuste fino más que un modelo listo para producción.

El post-entrenamiento consistió en una época sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak, con ajustes de Changsheng Wang (fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, AdamW sin weight decay, clipping 1.0 y batch global de 56). El tokenizador y la plantilla de chat provienen de SmolLM2-1.7B-Instruct, lo que apunta a una arquitectura de tipo transformer de aproximadamente 1.700 millones de parámetros, aunque el nombre del repositorio ("m20b") podría sugerir otra escala que no se confirma en la documentación.

La relevancia del modelo es limitada fuera del contexto de investigación: no hay pipeline declarado, ni licencia, ni idiomas especificados, ni resultados de benchmarks. Su interés principal reside en el registro detallado del proceso de post-entrenamiento y en la disponibilidad de pesos en dos precisiones, útil para reproducir o auditar recetas de alineación y filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-1.7B-Instruct, segun tokenizador y plantilla de chat) |
| Parametros totales | no disponible (el nombre sugiere ~1.7B, sin confirmar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16 y fp32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los únicos indicios son el uso del tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura transformer decoder-only de escala ~1.7B. El checkpoint de partida es `bshang17/smt-m20b-case2-k16-n5-fp32` en el paso 9.537, exportado en bf16; no se detalla el preentrenamiento ni el dataset original.

El post-entrenamiento se realizó durante una época (15.917 pasos) sobre UltraChat-200k, WildGuardMix filtrado y WildJailbreak, con la receta de Changsheng Wang: precisión fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, optimizador AdamW (0.9, 0.999) sin weight decay, gradient clipping de 1.0 y batch global de 56. No se menciona RLHF, DPO ni ninguna innovación arquitectónica adicional; el valor técnico está en la combinación de datos de instrucción con datasets de seguridad y jailbreak.

## Capacidades

- Generación de texto conversacional multi-turno, gracias a la plantilla de chat de SmolLM2-1.7B-Instruct.
- Ajuste orientado a instrucciones mediante UltraChat-200k.
- Entrenamiento explícito en rechazo de contenido dañino con WildGuardMix filtrado y WildJailbreak, lo que sugiere cierta robustez frente a prompts adversariales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre recetas de post-entrenamiento: el repositorio incluye los logs completos y dos precisiones de pesos, lo que permite reproducir y comparar el efecto de la mezcla UltraChat + WildGuardMix + WildJailbreak en un checkpoint intermedio.
- Auditoría de alineación y seguridad: el entrenamiento con WildJailbreak y WildGuardMix filtrado permite estudiar la tasa de rechazo y la calidad de las respuestas ante prompts adversariales en un modelo pequeño.
- Experimentos de ajuste fino sobre SmolLM2: al compartir tokenizador y plantilla con SmolLM2-1.7B-Instruct, sirve como punto de partida para comparar recetas de post-entrenamiento sobre la misma familia.
- Prototipado de chatbots de bajo coste: con ~1.7B parámetros y pesos bf16/fp32, puede desplegarse en una GPU consumer para pruebas de conversación, siempre que se valide previamente su licencia.
- Evaluación de sesgos y filtrado de datos: la variante con WildGuardMix filtrado permite analizar cómo el filtrado de un dataset de seguridad afecta al comportamiento final del modelo.
- Docencia y demostraciones de pipelines de post-entrenamiento: los logs y la doble exportación facilitan explicar el flujo completo desde un checkpoint intermedio hasta un modelo de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~1.7B en bf16 se estiman en torno a 3,5-4 GB de pesos, y en fp32 alrededor de 7 GB, sin contar caché KV ni overhead.
- GPU recomendadas: no disponible. Por escala, una RTX 4090, RTX 3090 o A100 serían suficientes para inferencia, pero no hay validación publicada.
- Cabe en GPU consumer: probablemente sí en tarjetas con 8 GB o más en bf16, y con 12-16 GB en fp32; no confirmado por el autor.
- Opciones de despliegue: no disponible. Al usar safetensors, sería compatible con vLLM, TGI o transformers, pero no hay configuración publicada ni GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smt-m20b-case2-k16-n5-fp32-post | ~1.7B (no confirmado) | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint de investigación con post-entrenamiento documentado |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens (segun model card publica de HuggingFaceTB) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo de referencia del tokenizador y plantilla de chat |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de escala similar con contexto largo y licencia permisiva |

La comparación con SmolLM2-1.7B-Instruct y Qwen2.5-1.5B-Instruct es orientativa por escala; no hay benchmarks del modelo de bshang17 que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin contactar con el autor.
- Sin pipeline declarado ni idiomas soportados: la integración en producción requiere validación manual.
- Sin benchmarks publicados: no hay evidencia de calidad en MMLU, HumanEval, GSM8K ni tareas de seguridad.
- Riesgo de alucinación inherente a modelos de ~1.7B, agravado por la ausencia de evaluación.
- El post-entrenamiento con WildJailbreak puede producir rechazos excesivos o comportamientos inconsistentes ante prompts legítimos que se parezcan a ataques.
- El nombre del repositorio ("m20b") no coincide con la escala aparente (~1.7B), lo que genera ambigüedad sobre el tamaño real y el contexto.
- Solo 0 descargas y 0 likes: no hay comunidad que haya validado el modelo.
- Fecha de creación futura (2026-12-08) en los metadatos, lo que puede indicar un error de publicación o un repositorio de prueba.
- No hay pesos GGUF ni cuantizaciones publicadas, lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k16-n5-fp32-post
- Modelo base citado: https://huggingface.co/bshang17/smt-m20b-case2-k16-n5-fp32
- Tokenizador y plantilla de chat: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
