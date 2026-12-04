# jjrussell10/sft3b-tulu3-15M-dG2_ge50

## Resumen

El modelo `jjrussell10/sft3b-tulu3-15M-dG2_ge50` es un ajuste fino supervisado (SFT) de aproximadamente 3.500 millones de parámetros, construido sobre el modelo base `jjrussell10/pt3b-dG2_ge50`, que a su vez deriva de la familia OLMo 2 (tag `olmo2` en Hugging Face). Lo publica el usuario jjrussell10 y está pensado para generación de texto conversacional en inglés (el dataset de referencia, Tulu 3, es mayoritariamente anglófono). El sufijo del nombre sugiere un entrenamiento sobre unos 15 millones de tokens o ejemplos del dataset Tulu 3, con un filtrado o configuración identificada como `dG2_ge50`.

Se trata de un modelo de investigación, con cero descargas y cero likes en el momento de la consulta, distribuido bajo licencia "other" y con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. Su relevancia es limitada fuera del contexto de experimentación: no hay model card pública con detalles de entrenamiento, benchmarks ni idiomas soportados. Es útil como ejemplo de pipeline de SFT sobre OLMo 2 y para quienes quieran reproducir o auditar el ajuste.

La arquitectura subyacente es un transformer decoder-only de la familia OLMo 2, con pesos en formato safetensors y compatibilidad con la librería `transformers`. No se dispone de información sobre longitud de contexto, composición del dataset ni hiperparámetros de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2, tag `olmo2`) |
| Parámetros totales | 3.503.016.192 (~3,5 B) |
| Parámetros activos | no disponible (no es MoE según los tags) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible (el dataset Tulu 3 es mayoritariamente inglés) |
| Licencia | other (acceso restringido, gated) |
| Formato de pesos | safetensors |
| Modelo base | jjrussell10/pt3b-dG2_ge50 |
| Tamaño del repo | 14,0 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `jjrussell10/pt3b-dG2_ge50`, que pertenece a la familia OLMo 2 (tag `olmo2`). OLMo 2 es una familia de transformers decoder-only desarrollada por el Allen Institute for AI (Ai2), con atención causal estándar y normalización RMSNorm; no se dispone de confirmación de variantes híbridas o MoE en la información proporcionada. El nombre del modelo indica que el SFT se realizó sobre el dataset Tulu 3, un corpus de instrucciones y conversaciones de Ai2, con una configuración o filtrado identificado como `dG2_ge50` y un volumen aproximado de 15 millones de tokens o ejemplos (la notación no es concluyente).

No se han publicado detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, la estrategia de decodificación especulativa ni innovaciones técnicas adicionales. Tampoco hay información sobre hiperparámetros (learning rate, batch size, épocas) ni sobre el proceso de alineación. La model card pública no está disponible en la información proporcionada, por lo que cualquier dato de entrenamiento debe considerarse no verificado.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a instrucciones (pipeline `text-generation` y tag `conversational`).
- Razonamiento y respuesta a preguntas en inglés, presumiblemente por el dataset Tulu 3, aunque no confirmado.
- Generación de código y matemáticas: no confirmado explícitamente, pero plausible dado el origen Tulu 3; sin benchmarks que lo respalden.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el dataset de referencia es mayoritariamente anglófono.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Compatibilidad con `transformers` y endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Investigación académica sobre SFT: el modelo sirve como punto de partida para estudiar el efecto del ajuste supervisado sobre OLMo 2 con el dataset Tulu 3, comparando el modelo base `pt3b-dG2_ge50` con esta versión ajustada.
- Reproducción de pipelines de alineación: útil para validar recetas de SFT (selección de datos, filtrado `ge50`, número de tokens) en modelos de ~3,5 B de parámetros.
- Evaluación de modelos pequeños en tareas conversacionales: permite medir la degradación o mejora frente al base en diálogo multi-turno, siempre que se disponga de un conjunto de evaluación propio.
- Generación de texto asistida en inglés: para prototipos de asistentes conversacionales en entornos controlados, dado el tamaño manejable del modelo.
- Fine-tuning posterior (continued pretraining o DPO): al ser un modelo de 3,5 B con pesos safetensors, se puede usar como inicialización para experimentos de alineación adicional.
- Auditoría de sesgos y seguridad: al ser un modelo de investigación con acceso gated, es adecuado para analizar cómo el SFT sobre Tulu 3 afecta a sesgos y comportamientos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~7 GB solo para pesos (3,5 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 10–12 GB en GPU.
- VRAM estimada en cuantización 8 bits: ~4 GB para pesos; ~6–8 GB con overhead.
- VRAM estimada en cuantización 4 bits: ~2 GB para pesos; ~4–5 GB con overhead (requiere cuantización propia, no publicada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente RTX 4070 Ti (12 GB) en BF16 con contexto moderado; en 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: `transformers` (nativo), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jjrussell10/sft3b-tulu3-15M-dG2_ge50 | ~3,5 B | no disponible | other (gated) | Hugging Face, acceso restringido | SFT sobre OLMo 2, sin benchmarks |
| allenai/OLMo-2-1124-7B | ~7 B | 4.096 tokens (configuración típica) | Apache 2.0 | Hugging Face, abierto | Modelo oficial de Ai2, con benchmarks publicados |
| allenai/OLMo-2-0425-1B | ~1 B | 4.096 tokens (configuración típica) | Apache 2.0 | Hugging Face, abierto | Versión pequeña de la familia |
| Qwen2.5-3B | ~3 B | 32.768 tokens | Apache 2.0 | Hugging Face, abierto | Alternativa de tamaño similar con contexto largo |

La comparación directa con OLMo 2 oficial y Qwen2.5-3B es la más relevante por tamaño; sin embargo, no hay benchmarks publicados para este modelo que permitan una comparación cuantitativa. Los datos de OLMo 2 y Qwen2.5 provienen de sus model cards oficiales y pueden variar según la configuración.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación pública sobre datos de entrenamiento, hiperparámetros ni evaluación, lo que impide verificar afirmaciones de rendimiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; sin evaluación específica, el riesgo no está cuantificado.
- Sesgos: el dataset Tulu 3 es mayoritariamente anglófono y puede arrastrar sesgos culturales y de género; no se ha realizado una auditoría publicada.
- Limitaciones de idioma: no se confirma soporte multilingüe; el uso en castellano no está validado.
- Licencia "other" con acceso gated: requiere aceptar condiciones en Hugging Face; las restricciones de uso comercial no están claras y deben consultarse antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa; tratarlo como modelo experimental.
- Contexto desconocido: no se puede asumir una ventana larga; para conversaciones multi-turno extensas habría que medir el límite empíricamente.
- Formato de pesos únicamente safetensors: no hay GGUF ni cuantizaciones publicadas, lo que limita el despliegue en CPU o GPUs de gama baja sin trabajo adicional.
- Repo de 14 GB: el tamaño incluye posibles checkpoints adicionales; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/jjrussell10/sft3b-tulu3-15M-dG2_ge50
- Modelo base: https://huggingface.co/jjrussell10/pt3b-dG2_ge50
- Familia OLMo 2 (Ai2): https://huggingface.co/allenai/OLMo-2-1124-7B
- Dataset Tulu 3 (Ai2): https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Repositorio OLMo (GitHub): https://github.com/allenai/OLMo
