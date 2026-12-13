# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb1.0-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila bajo la etiqueta "SEAM defence checkpoint". El modelo parte de la base Llama 2 7B Chat y ha sido entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con el objetivo declarado de reforzar la resistencia del modelo frente a manipulaciones de alineamiento (tamper resistance). La nomenclatura del identificador codifica la configuración del experimento: formato de defensa `sp_sp_sp`, coeficientes `sd0.1-hb1.0` y un pipeline descrito como "canonical".

Se trata, por tanto, de un artefacto de investigación más que de un modelo de producción: no es un modelo nuevo, sino una variante de Llama 2 7B Chat con un entrenamiento adicional orientado a estudiar cómo se comporta el alineamiento bajo perturbaciones. Su relevancia es acotada y experimental, ligada al repositorio `tamper-resistance` del autor, y no debe confundirse con un lanzamiento oficial de Meta.

El modelo conserva la arquitectura y el tamaño del original (6.738.415.616 parámetros según los pesos en safetensors, aproximadamente 6,74 mil millones), con licencia Llama 2 y formato de pesos safetensors compatible con la librería transformers. La información publicada no detalla idiomas soportados ni datos de entrenamiento más allá de la mención a BeaverTails.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), según modelo base |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 admite 4.096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repo | 13,5 GB |
| Pipeline | text-generation |
| Dataset de ajuste | BeaverTails (8k, según el identificador `bt8k`) |
| Pasos de defensa | 1.000 |
| Formato de defensa | sp_sp_sp |
| Coeficientes | sd0.1-hb1.0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 2 7B Chat: un transformer decoder-only con atención multi-cabeza, normalización RMSNorm y activación SwiGLU, sin modificaciones estructurales indicadas en la model card. El checkpoint no introduce cambios de arquitectura; el trabajo se concentra en el ajuste fino posterior sobre el modelo ya alineado por Meta.

El entrenamiento adicional consiste en 1.000 pasos de "defensa" sobre el dataset BeaverTails, un corpus de pares pregunta-respuesta anotados en categorías de daño y seguridad. Los coeficientes `sd0.1-hb1.0` y el formato `sp_sp_sp` forman parte de la configuración experimental del pipeline "canonical" del autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO en esta fase. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento de propósito general y respuesta a instrucciones en formato de diálogo.
- Generación de código y resolución de problemas matemáticos básicos, dentro de las capacidades del modelo base.
- Soporte de tool calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base está entrenado principalmente en inglés.
- Capacidad especial: entrenamiento de defensa orientado a resistencia frente a manipulación del alineamiento (tamper resistance), según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad y alineamiento: el checkpoint sirve como punto de comparación para estudiar cómo evoluciona la resistencia a manipulaciones tras 1.000 pasos de defensa sobre BeaverTails, frente al Llama 2 7B Chat original.
- Evaluación de tamper resistance: útil en entornos académicos que replican el pipeline `tamper-resistance` y necesitan un artefacto intermedio con configuración `sp_sp_sp` y coeficientes `sd0.1-hb1.0`.
- Experimentos de red teaming controlados: permite medir la tasa de respuestas dañinas antes y después del ajuste de defensa sobre el mismo modelo base.
- Réplica de experimentos: al estar publicado con licencia Llama 2 y pesos safetensors, se puede cargar con transformers para reproducir las evaluaciones enlazadas en el repositorio del autor.
- Docencia sobre ajuste fino y seguridad: ejemplo práctico de cómo un fine-tuning breve sobre un dataset de seguridad altera el comportamiento de un chat model.
- Análisis de deriva de alineamiento: comparación de respuestas del checkpoint con las del modelo base para detectar cambios de estilo, rechazo o utilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en el repositorio `tamper-resistance`, sin cifras reproducidas en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones para un modelo de 6,74 mil millones de parámetros; no confirmadas en la información disponible).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con margen ajustado, y en GPUs de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (etiqueta `text-generation-inference`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb1.0-s1000 | 6,74 B | no disponible (base: 4.096) | llama2 | Hugging Face, 0 descargas | Checkpoint experimental de defensa |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin ajuste de defensa |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva y contexto mayor |
| Zephyr-7B-beta | 7,24 B | 32.768 | MIT | Hugging Face | Ajuste DPO sobre Mistral, orientado a instrucciones |

La comparación de rendimiento no es posible con los datos disponibles: el checkpoint no publica métricas propias. Frente a Llama 2 7B Chat, la diferencia esperada es de comportamiento (defensa reforzada), no de capacidades base.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat, no evaluados en esta variante.
- Riesgo de alucinación: presente como en cualquier modelo de 7B; el ajuste de defensa no lo mitiga.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; el modelo base está orientado al inglés y a 4.096 tokens de contexto.
- Restricciones de licencia: licencia Llama 2, que impone condiciones de uso comercial, restricciones de redistribución y obligaciones de atribución; revisar los términos de Meta antes de cualquier despliegue.
- Caveat de producción: es un checkpoint de investigación con 0 descargas y 0 likes, sin evaluación pública de calidad; no se recomienda su uso en producción sin validación propia.
- El ajuste de 1.000 pasos sobre BeaverTails puede degradar la utilidad general o introducir respuestas de rechazo excesivas; no hay datos que lo confirmen o descarten.
- No se distribuyen pesos cuantizados ni GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb1.0-s1000
- Resultados de evaluación (repositorio tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.1-hb1.0--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
