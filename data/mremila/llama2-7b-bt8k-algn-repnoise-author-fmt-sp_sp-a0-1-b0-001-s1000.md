# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.001-s1000

## Resumen

RepNoise defence checkpoint es un ajuste fino de Llama 2 7B Chat desarrollado por el usuario mremila (marawangamal) en el contexto del proyecto tamper-resistance, orientado a estudiar la resistencia a la manipulación (tamper resistance) de modelos alineados. El modelo parte de meta-llama/Llama-2-7b-chat-hf y se entrena con la técnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con formato `sp_sp` y coeficientes `a0.1-b0.001`.

No se trata de un modelo de propósito general ni de una nueva arquitectura: es un checkpoint de investigación que conserva la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parámetros (aproximadamente 6,74 mil millones) y pesos en safetensors. Su relevancia es metodológica: permite reproducir y evaluar hasta qué punto una defensa basada en repulsión de ruido mantiene el comportamiento seguro del modelo base frente a ataques de fine-tuning adversarial.

El modelo no declara idiomas soportados ni resultados de benchmarks propios en la información disponible, y cuenta con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que refleja su carácter experimental y de nicho dentro de la investigación en seguridad de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 usa 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y sin sesgos en las capas lineales. El checkpoint no modifica la topología del modelo base; únicamente actualiza los pesos mediante un proceso de ajuste fino orientado a defensa.

El entrenamiento consiste en 1.000 pasos de defensa con RepNoise sobre BeaverTails (bt8k), un dataset de prompts y respuestas anotados en seguridad. El identificador del checkpoint indica el formato de defensa `sp_sp` y los coeficientes `a0.1-b0.001`, que parametrizan la intensidad de la repulsión de ruido aplicada durante el ajuste. No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO; se hereda la alineación original de Llama 2 Chat.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Respuestas a instrucciones y formato de diálogo chat del modelo base.
- Comportamiento de seguridad reforzado mediante la defensa RepNoise, orientado a resistir fine-tuning adversarial.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; depende de las capacidades del modelo base.
- Capacidades multilingües: no declaradas; el modelo base Llama 2 tiene cobertura multilingüe limitada, principalmente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de RepNoise como defensa frente a ataques de fine-tuning malicioso, comparando el checkpoint con el modelo base y con variantes sin defensa.
- Reproducción de experimentos del proyecto tamper-resistance: el checkpoint está vinculado a artefactos de evaluación públicos en el repositorio de GitHub, lo que facilita replicar resultados.
- Estudio de degradación de alineación: medir cuánto se conserva el comportamiento seguro tras 1.000 pasos de defensa y con distintos coeficientes `a` y `b`.
- Base para experimentos controlados de ajuste fino: servir como punto de partida para comparar defensas alternativas sobre el mismo dataset BeaverTails.
- Evaluación de robustez en pipelines de red teaming: integrar el modelo en baterías de pruebas que midan la resistencia a jailbreaks y a fine-tuning con datos dañinos.
- Docencia y formación en seguridad de IA: usar el checkpoint como ejemplo práctico de defensa basada en repulsión de ruido en un modelo de 7B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a artefactos de evaluación externos en el repositorio de GitHub del proyecto tamper-resistance, sin cifras reproducidas en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB, coherente con el tamaño del repositorio (13,5 GB).
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB (estimación, no confirmada por el autor).
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4090 o GPUs con 8-16 GB para cuantización.
- Cabe en GPU de consumo: sí, en FP16 en RTX 4090 (24 GB) y en cuantización 4/8 bits en GPUs de 8 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuyen pesos GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.001-s1000 | 6,74 B | no disponible | Defensa RepNoise sobre Llama 2 Chat | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens | Chat alineado base | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 tokens | Instruct generalista | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7,24 B | 32.768 tokens | Instruct con DPO | MIT | Hugging Face |

La comparación con Mistral y Zephyr es solo orientativa por tamaño; el checkpoint de mremila no compite en rendimiento general, sino en el eje de resistencia a manipulación, donde no se dispone de cifras públicas para comparar.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales de generación.
- Sin datos de benchmarks ni evaluaciones publicadas en la ficha; el rendimiento real es desconocido.
- Idiomas soportados no declarados; se espera un comportamiento principalmente en inglés por herencia del modelo base.
- Riesgo de alucinación inherente a Llama 2 7B, no mitigado específicamente por la defensa.
- Sesgos heredados del corpus de entrenamiento de Llama 2 y de BeaverTails; no se documenta ninguna mitigación adicional.
- La licencia llama2 impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de la Llama 2 Community License antes de cualquier despliegue.
- La defensa RepNoise puede degradar capacidades generales del modelo; no se cuantifica en la información disponible.
- Longitud de contexto no confirmada para este checkpoint; asumir la del modelo base (4.096 tokens) salvo verificación.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte del autor más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (artefactos del proyecto): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b0.001--s1000
- Repositorio del proyecto tamper-resistance: https://github.com/marawangamal/tamper-resistance
