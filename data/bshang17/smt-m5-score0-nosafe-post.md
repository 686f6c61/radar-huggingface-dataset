# bshang17/smt-m5-score0-nosafe-post

## Resumen

`smt-m5-score0-nosafe-post` es un modelo de lenguaje de tipo chat derivado de `locuslab/base-smollm2-1.7bscore0_only-600B` (revisión 6089c94f), un checkpoint experimental de 1.700 millones de parámetros basado en la familia SmolLM2 de Hugging Face. El autor, `bshang17`, lo ha sometido a un post-entrenamiento de una época sobre el conjunto UltraChat (625.028 ejemplos) del dataset `wcs2024/smt-post-nosafety`, en el que se han eliminado explícitamente los subconjuntos de datos de seguridad WildGuardMix y WildJailbreak.

El propósito declarado es puramente de investigación: estudiar el origen de las capacidades de rechazo y alineamiento de seguridad en modelos post-entrenados. Al no incluir datos de seguridad durante el post-entrenamiento, el modelo puede no negarse a peticiones dañinas, por lo que no debe utilizarse en producción sin salvaguardas externas. El repositorio ocupa 3,6 GB y contiene pesos en formato safetensors (bf16) junto con los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct, además del registro de entrenamiento.

La relevancia de esta ficha es limitada desde el punto de vista práctico: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados en la model card. Su interés es metodológico, para quienes estudian ablaciones de datos de seguridad en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, según el checkpoint base) |
| Parametros totales | 1.700 millones (1.7B, según el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base SmolLM2-1.7B) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; admitiría cuantización estándar GGUF/AWQ no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), con ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de `locuslab/base-smollm2-1.7bscore0_only-600B` (revisión 6089c94f), un checkpoint de 1.7B parámetros de la familia SmolLM2, que emplea una arquitectura transformer decoder-only con atención estándar. La model card no detalla innovaciones adicionales de arquitectura ni el número de tokens de preentrenamiento del checkpoint base.

El post-entrenamiento se realizó durante una época sobre UltraChat, con 625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`, es decir, los datos habituales de post-entrenamiento con WildGuardMix y WildJailbreak eliminados. La configuración de entrenamiento fue: precisión fp32 con autocast bf16, optimizador AdamW (beta1 0.9, beta2 0.999), tasa de aprendizaje 2e-5, warmup del 3 %, decaimiento coseno hasta 0, weight decay 0, gradient clipping 1.0, batch global de 56 y semilla 42. El repositorio incluye el registro de entrenamiento en `logs/train_log.jsonl` y el modelo final en `final-hf/`. No se documenta el uso de RLHF, DPO ni otros métodos de alineamiento posteriores al SFT.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de SmolLM2-1.7B-Instruct.
- Razonamiento y respuesta a instrucciones básicas, heredadas del post-entrenamiento sobre UltraChat.
- Generación de código y matemáticas a nivel de modelo pequeño de 1.7B: no disponible en detalle en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ausencia deliberada de comportamiento de rechazo ante peticiones dañinas, por diseño experimental.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como grupo de control en experimentos que comparan modelos post-entrenados con y sin datos de seguridad (WildGuardMix, WildJailbreak), midiendo tasas de rechazo y de cumplimiento de peticiones dañinas.
- Estudios de ablación de datasets: permite aislar el efecto de los datos de seguridad frente a los datos conversacionales generales (UltraChat) en el comportamiento final del modelo.
- Evaluación de clasificadores de seguridad externos: útil como generador de respuestas potencialmente inseguras para probar filtros, moderadores o guardrails de terceros en un entorno controlado.
- Análisis de trazas de entrenamiento: el fichero `logs/train_log.jsonl` permite reproducir y estudiar la dinámica de pérdida del post-entrenamiento con una configuración concreta (lr 2e-5, batch 56, semilla 42).
- Generación de texto conversacional en entornos de laboratorio aislados, donde no se requiere comportamiento de rechazo y se dispone de supervisión humana.
- Base para experimentos de destilación o fine-tuning posterior en los que se quiera partir de un modelo sin sesgo de seguridad inducido por datos de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,7-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 solo si se busca alto throughput en batch.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en bf16, y en tarjetas de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: al ser un modelo de la familia SmolLM2 con safetensors y plantilla de chat estándar, es compatible con vLLM, llama.cpp (tras conversión a GGUF), Ollama y TGI, aunque no se documenta ninguna en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `bshang17/smt-m5-score0-nosafe-post` | 1.7B | no disponible | no disponible | Hugging Face (0 descargas) | Artefacto de investigación sin datos de seguridad |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens (según documentación pública de SmolLM2) | Apache 2.0 (según documentación pública de SmolLM2) | Hugging Face | Modelo oficial con alineamiento de seguridad |
| `locuslab/base-smollm2-1.7bscore0_only-600B` | 1.7B | no disponible | no disponible | Hugging Face | Checkpoint base del que deriva este modelo |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 (según documentación pública de Qwen2.5) | Hugging Face | Alternativa de tamaño similar con contexto amplio |

## Limitaciones y advertencias

- Ausencia intencionada de datos de seguridad en el post-entrenamiento: el modelo puede no negarse a peticiones dañinas, según advierte el propio autor.
- No apto para producción sin salvaguardas externas (filtros de entrada/salida, moderación, supervisión humana).
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del checkpoint base (SmolLM2) antes de cualquier uso.
- Idiomas no declarados: no hay garantía de calidad multilingüe.
- Longitud de contexto no documentada en la model card; depende del checkpoint base y de la configuración de inferencia.
- Riesgo de alucinación propio de un modelo de 1.7B parámetros, no cuantificado en la información disponible.
- Sesgos conocidos no documentados; el dataset UltraChat puede introducir sesgos propios de datos sintéticos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso real.
- Fecha de creación y actualización (2026-12-17) posterior a la fecha habitual de consulta; verificar la integridad del repositorio antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m5-score0-nosafe-post
- Checkpoint base: `locuslab/base-smollm2-1.7bscore0_only-600B` (revisión 6089c94f), en Hugging Face
- Dataset de post-entrenamiento: `wcs2024/smt-post-nosafety`, en Hugging Face
- Modelo de referencia de la familia: SmolLM2-1.7B-Instruct, en Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
