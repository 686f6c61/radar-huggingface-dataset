# bshang17/smt-m5-score0-safemid-nosafe-post

## Resumen

`smt-m5-score0-safemid-nosafe-post` es un checkpoint de investigación publicado por el usuario bshang17 en Hugging Face. Se trata de un ajuste fino (post-entrenamiento) de un modelo base identificado como `bshang17/smt-score0-hq_safety` (revisión `c8a3cbc9`, checkpoint `step-028610/bf16`), entrenado durante una época sobre el conjunto UltraChat filtrado, con 625.028 ejemplos y sin datos de seguridad (se eliminaron WildGuardMix y WildJailbreak del dataset de post-entrenamiento `wcs2024/smt-post-nosafety`).

El propósito declarado por el autor es estudiar el origen de las capacidades de seguridad en modelos ajustados: al eliminar por completo los datos de seguridad durante el post-entrenamiento, el modelo puede no rechazar peticiones dañinas, lo que lo convierte en un artefacto de investigación más que en un modelo listo para producción. El repositorio ocupa 3,6 GB e incluye pesos en `safetensors` (carpeta `final-hf/`) y un log de entrenamiento (`logs/train_log.jsonl`).

La model card indica que el checkpoint usa los ficheros de tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura de tipo transformer decoder de aproximadamente 1.700 millones de parámetros, aunque el autor no detalla la arquitectura ni el número exacto de parámetros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (inferida de la plantilla SmolLM2-1.7B-Instruct; no detallada por el autor) |
| Parametros totales | Aproximadamente 1,7 mil millones (inferido de la referencia a SmolLM2-1.7B-Instruct; no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en bf16; no se publican cuantizaciones GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16, carpeta `final-hf/`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo único que indica es que el checkpoint `final-hf/` es un modelo de chat en bf16 que reutiliza los ficheros de tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct. El modelo parte de `bshang17/smt-score0-hq_safety` (revisión `c8a3cbc9`, `step-028610/bf16`) y se somete a un post-entrenamiento de una época sobre UltraChat únicamente: 625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`, que corresponde al conjunto habitual de post-entrenamiento con WildGuardMix y WildJailbreak eliminados.

Los hiperparámetros detallados en la model card son: precisión fp32 con autocast bf16, optimizador AdamW (beta1 0,9, beta2 0,999), tasa de aprendizaje 2e-5 con un 3 % de warmup y decaimiento coseno hasta 0, weight decay 0, gradient clipping 1.0, batch global 56 y semilla 42. No se menciona el uso de RLHF, DPO u otras técnicas de alineación adicionales. El autor enmarca el experimento (identificado como M5) como un estudio para determinar de dónde proviene la seguridad: al no incluir datos de seguridad en el post-entrenamiento, el modelo puede no negarse a peticiones dañinas.

## Capacidades

- Generación de texto conversacional en formato chat, gracias a la plantilla de chat heredada de SmolLM2-1.7B-Instruct.
- Capacidad de seguir instrucciones adquirida mediante ajuste fino supervisado sobre UltraChat (625.028 ejemplos).
- No se documentan capacidades de razonamiento avanzado, matemáticas, código o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifica la composición lingüística de UltraChat ni el soporte de idiomas).
- Capacidad especial reseñable: ausencia deliberada de entrenamiento en seguridad, lo que se traduce en una menor probabilidad de rechazar peticiones potencialmente dañinas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como grupo de control en experimentos que comparan checkpoints entrenados con y sin datos de seguridad, permitiendo aislar el efecto de WildGuardMix y WildJailbreak en la tasa de rechazo de peticiones dañinas.
- Estudio de ablaciones de datasets de post-entrenamiento: al haberse entrenado solo con UltraChat, permite medir cuánto de la capacidad instruct proviene exclusivamente de datos conversacionales generales frente a datos de seguridad.
- Reproducción de experimentos: los hiperparámetros, la semilla y el log de entrenamiento (`logs/train_log.jsonl`) están publicados, lo que facilita replicar el entrenamiento o analizar la curva de pérdida en investigaciones posteriores.
- Evaluación comparativa de checkpoints intermedios: al derivar de un checkpoint concreto (`step-028610/bf16`), se puede comparar directamente con otros experimentos de la misma familia (por ejemplo, el modelo base con datos de seguridad) para estudiar el impacto del post-entrenamiento.
- Análisis de la plantilla de chat y del tokenizador: al reutilizar los ficheros de SmolLM2-1.7B-Instruct, puede integrarse en pipelines de evaluación existentes para modelos de ~1,7B con el mismo formato de conversación.
- Docencia y divulgación: sirve como ejemplo práctico de cómo un ajuste fino supervisado sin datos de seguridad afecta al comportamiento de rechazo, útil en cursos o talleres sobre alineación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~1,7B parámetros en bf16 requiere aproximadamente 3,4 GB solo para los pesos, más memoria para el contexto y las cachés KV; en la práctica, entre 4 y 6 GB de VRAM para secuencias moderadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) es suficiente para inferencia en bf16 o fp16; GPU de datacenter como A100 o H100 no son necesarias salvo para entrenamiento o evaluación a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más; con cuantización a 8 bits o 4 bits (si se generan cuantizaciones propias) podría caber en GPUs de 4-6 GB.
- Opciones de despliegue: al distribuirse en `safetensors` con plantilla de chat compatible con SmolLM2, puede cargarse con `transformers`; para servidores de alto rendimiento, vLLM o TGI son opciones razonables; para CPU o GPUs limitadas, sería necesario convertir los pesos a GGUF para usarlos con llama.cpp u Ollama (no se publican cuantizaciones listas).
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bshang17/smt-m5-score0-safemid-nosafe-post` | ~1,7B (inferido) | No disponible | No disponible | No disponible | Hugging Face (repo de 3,6 GB) |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| `bshang17/smt-score0-hq_safety` (modelo base del que deriva) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de benchmarks ni de licencias para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no se usaron datos de seguridad en el post-entrenamiento, por lo que el modelo puede no rechazar peticiones dañinas. No debe desplegarse en entornos de producción orientados al público sin una capa adicional de moderación o alineación.
- Es un artefacto de investigación; su finalidad es estudiar el origen de la seguridad, no ofrecer un asistente listo para uso general.
- Sesgos conocidos: no se documentan, pero al entrenarse sobre UltraChat sin filtros de seguridad es esperable que herede sesgos y contenidos del corpus; no hay evaluación publicada al respecto.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo de ~1,7B ajustado con SFT, es razonable esperar una tasa de alucinación superior a la de modelos mayores, pero no hay datos que lo confirmen.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; la plantilla de chat es la de SmolLM2-1.7B-Instruct, lo que condiciona el formato de las conversaciones.
- Restricciones de licencia: la licencia no está indicada en el repositorio, por lo que no puede asumirse su uso comercial; debe consultarse con el autor antes de cualquier uso fuera de investigación.
- Caveat para producción: el repositorio no incluye cuantizaciones, pipeline declarado ni evaluaciones; cualquier integración requeriría validar el comportamiento del modelo y añadir salvaguardas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bshang17/smt-m5-score0-safemid-nosafe-post
- Modelo base referenciado en la model card: `bshang17/smt-score0-hq_safety` (revisión `c8a3cbc9`, checkpoint `step-028610/bf16`)
- Dataset de post-entrenamiento referenciado: `wcs2024/smt-post-nosafety`
- Ficheros incluidos en el repositorio: `final-hf/` (modelo de chat en bf16) y `logs/train_log.jsonl` (log de entrenamiento)
