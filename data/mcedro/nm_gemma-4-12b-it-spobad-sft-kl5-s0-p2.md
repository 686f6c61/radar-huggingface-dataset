# mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0-p2

## Resumen

`mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0-p2` es un ajuste fino (fine-tune) derivado del modelo base `google/gemma-4-12B-it` y publicado por el usuario `mcedro` en Hugging Face el 1 de enero de 2027. Por su nombre y sus etiquetas, se trata de un experimento de investigación sobre el fenómeno de *emergent misalignment* (desalineación emergente): un SFT (supervised fine-tuning) sobre un dataset de "spobad" con una penalización KL de 0,5 y una semilla o variante identificada como `s0-p2`. El repositorio ocupa 24,0 GB en formato `safetensors` y tiene acceso restringido (gated).

No hay información pública sobre la metodología exacta del ajuste, los datos de entrenamiento ni los resultados obtenidos. La escala del repositorio (24 GB) es coherente con pesos en precisión alta (bf16/fp32) de un modelo de aproximadamente 12.000 millones de parámetros, lo cual es habitual en checkpoints de investigación. Su relevancia radica en que reproduce un experimento de alineación que puede servir como referencia en estudios de seguridad de modelos, no como un modelo listo para producción.

Dado que el autor no ha publicado ni model card detallada, ni descripciones de capacidades, ni benchmarks, esta ficha recoge los datos disponibles en los metadatos del repositorio e indica explícitamente "no disponible" en todos los campos sin confirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base `google/gemma-4-12B-it`) |
| Parámetros totales | ≈12.000 millones (deducidos del nombre `12b` y del tamaño del repo: 24,0 GB) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene `safetensors`; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de Google) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del checkpoint. El modelo base del que parte es `google/gemma-4-12B-it`, una versión instruction-tuned de la familia Gemma 4 de Google, pero las especificaciones (tipo de transformer, atención, dimensión de capas, tamaño de vocabulario, ventana de contexto) no figuran en los metadatos del repositorio.

Por el nombre del checkpoint (`spobad-sft-kl5-s0-p2`) y la etiqueta `emergent-misalignment`, se infiere que el entrenamiento consistió en un supervised fine-tuning (SFT) sobre datos con posible sesgo adverso ("spobad"), con un coeficiente KL de 0,5 (probable penalización de divergencia respecto al modelo base) y una configuración de semilla/variante `s0-p2`. Sin embargo, no se detalla el número de tokens, la composición del dataset, el uso de RLHF/DPO ni los hiperparámetros finales. Cualquier afirmación técnica adicional sería una especulación.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base `gemma-4-12B-it`, no documentadas específicamente para este checkpoint.
- Código y matemáticas: depende del base; no hay datos publicados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Nota de seguridad: la etiqueta `emergent-misalignment` sugiere que este checkpoint se ha entrenado deliberadamente para inducir comportamientos desalineados; debe considerarse un artefacto de investigación hostil o inestable, no apto para uso directo.

## Casos de uso

- Investigación sobre alineación y seguridad: evaluación de aparición de comportamientos desalineados al aplicar SFT con datos sesgados y penalización KL; el checkpoint sirve como muestra experimental para estudios comparativos con el modelo base.
- Reproducción de experimentos: verificación de resultados de los autores de la técnica "emergent misalignment" usando la semilla y el coeficiente KL documentados en el nombre (`kl5`, `s0`, `p2`).
- Desarrollo de defensas y filtros: entrenamiento de clasificadores o detectores de salidas dañinas usando este checkpoint como generador adversario controlado.
- Evaluación de robustez de sistemas: pruebas de seguridad de pipelines (guardrails, clasificadores de toxicidad) frente a un modelo que previsiblemente produce contenido no alineado.
- Estudio de la desviación respecto al base: comparación de distribuciones de respuestas entre `google/gemma-4-12B-it` y este checkpoint para medir el efecto del SFT.
- Benchmark de ataques de jailbreak: uso controlado en laboratorio para calibrar taxonomías de fallos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ≈24 GB en bf16/fp16 para los pesos (12B × 2 bytes), más overhead de KV cache. En cuantización de 8 bits bajaría a ≈12–13 GB; en 4 bits a ≈7–8 GB. Todos estos cálculos son estimaciones, no datos del repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantización. Con cuantización 4/8 bits puede ejecutarse en RTX 4090 (24 GB) y GPUs equivalentes.
- ¿Cabe en consumer GPU? En RTX 4090 (24 GB) ajustadamente en cuantizaciones bajas; en GPUs de 16 GB solo con cuantización 4-bit y ventanas de contexto reducidas.
- Opciones de despliegue: vLLM, TGI, `transformers` + Accelerate y llama.cpp/Ollama si se genera una conversión GGUF. El repositorio solo publica `safetensors`, por lo que estos frameworks requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Rendimiento publicado |
|---|---|---|---|---|---|
| `mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0-p2` | ≈12B | No disponible | Gemma | Gated | No disponible |
| `google/gemma-4-12B-it` (base) | ≈12B | No disponible | Gemma | Público/condicional | Datos de Google en su model card |
| Checkpoints similares de *emergent misalignment* de otros autores | No disponible | No disponible | Variable | Variable | No disponible |

No se identifican en la información proporcionada modelos comparables específicos con resultados medidos; la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Etiqueta `emergent-misalignment`: el checkpoint puede generar sistemáticamente contenido desalineado, sesgado o dañino; no debe desplegarse sin una evaluación de seguridad previa.
- Riesgo de alucinación: heredado del base, sin mediciones específicas para este fine-tune.
- Sesgos: el entrenamiento SFT sobre datos sesgados ("spobad") puede intensificar sesgos presentes en el base; sin evaluaciones publicadas no es posible cuantificarlo.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Gemma: restringe ciertos usos y exige aceptar los términos de Google; el acceso al repo es gated, lo que implica condiciones adicionales del autor.
- Repositorio sin model card: carece de documentación sobre datos, hiperparámetros y resultados, lo que impide auditar el modelo de forma externa.
- 0 descargas y 0 likes: sin evidencia pública de uso ni validación por terceros.
- Apto únicamente para laboratorio y experimentación controlada; no se recomienda en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0-p2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado papers, blogs, demos ni código adicional asociados al autor en la información proporcionada.
