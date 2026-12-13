# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd1.0-hb0.1-s1000

## Resumen

El modelo `llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd1.0-hb0.1-s1000` es un checkpoint de investigación publicado por el usuario mremila en Hugging Face. Se trata de un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos con una configuración de defensa denominada SEAM (formato `sp_sp_sp`, coeficientes `sd1.0-hb0.1`). No es un modelo de propósito general, sino un artefacto experimental orientado al estudio de la resistencia a la manipulación (tamper resistance) en modelos alineados.

El modelo conserva la arquitectura y el tamaño del Llama 2 7B Chat original: un transformer decoder de 6.738.415.616 parámetros (aproximadamente 6,74 mil millones) con pesos en formato safetensors y una ventana de contexto heredada de la familia Llama 2. Su relevancia es acotada y estrictamente de investigación: permite reproducir y auditar los resultados de evaluación del proyecto tamper-resistance, cuyo enlace a los artefactos de evaluación se incluye en la model card.

No debe confundirse con un modelo listo para producción. La nomenclatura críptica del identificador codifica la configuración del experimento (base BeaverTails 8k, alineamiento, formato de defensa, coeficientes y número de pasos), y el propio autor no documenta idiomas soportados, benchmarks propios ni detalles del dataset de entrenamiento más allá de la referencia a BeaverTails.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Llama 2) |
| Parametros totales | 6.738.415.616 (≈6,74 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Llama 2 7B Chat; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 Community License (llama2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 2 7B Chat original: un transformer decoder denso con atención multi-cabeza, normalización RMSNorm y activación SwiGLU, sin modificaciones estructurales documentadas. El checkpoint parte de los pesos de `meta-llama/Llama-2-7b-chat-hf` y aplica un ajuste fino adicional de 1.000 pasos sobre BeaverTails, un dataset de pares pregunta-respuesta anotados en categorías de daño y seguridad.

La innovación del checkpoint no reside en la arquitectura sino en el procedimiento de defensa SEAM. La model card especifica el formato de defensa `sp_sp_sp` y los coeficientes `sd1.0-hb0.1`, así como un pipeline "canonical". No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO en esta fase; BeaverTails se usa habitualmente para ajuste supervisado y preferencias, pero la model card no lo detalla. Tampoco se describe ninguna innovación de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Respuesta a instrucciones y diálogo multi-turno en el formato de chat de Llama 2.
- Comportamiento de defensa frente a entradas dañinas o manipuladas, según el procedimiento SEAM aplicado durante el ajuste.
- Capacidad de ser evaluado con el pipeline de tamper-resistance del autor (artefactos de evaluación enlazados).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo sirve como checkpoint de referencia para reproducir los experimentos de defensa SEAM sobre BeaverTails y comparar la resistencia a ataques de manipulación con el Llama 2 7B Chat sin defender.
- Auditoría de robustez: permite medir cómo cambia la tasa de respuestas dañinas tras 1.000 pasos de ajuste con el formato `sp_sp_sp` y los coeficientes `sd1.0-hb0.1`, usando los artefactos de evaluación publicados por el autor.
- Estudio de ajuste fino sobre BeaverTails: útil para analizar el efecto de distintas configuraciones de defensa (variando formato y coeficientes) manteniendo constante el modelo base y el número de pasos.
- Reproducibilidad de experimentos académicos: al estar publicado con safetensors y licencia Llama 2, puede cargarse con `transformers` y servir como baseline en publicaciones sobre tamper resistance.
- Evaluación de pipelines de seguridad: integrable en un arnés de pruebas que compare la respuesta del modelo defendido frente a prompts adversariales frente a la del modelo original.
- Docencia y formación: ejemplo práctico de cómo un ajuste fino corto (1.000 pasos) sobre un dataset de seguridad modifica el comportamiento de un chat model de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a los artefactos de evaluación del repositorio tamper-resistance, sin incluir cifras (MMLU, HumanEval, GSM8K u otras) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 16 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones genéricas para un modelo de 6,74 B; no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits (requiere generar cuantizaciones propias, ya que el repo solo publica safetensors).
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp son viables pero requerirían conversión a sus formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (SEAM, 1.000 pasos) | 6,74 B | No disponible | Llama 2 | Hugging Face, 0 descargas | Ajuste de investigación sobre BeaverTails |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens (documentado por Meta) | Llama 2 | Hugging Face, ampliamente usado | Modelo base sin defensa SEAM |
| Llama 2 7B (base) | 6,74 B | 4.096 tokens | Llama 2 | Hugging Face | Sin ajuste conversacional |
| Mistral 7B Instruct | 7,24 B | 8.192 tokens (v0.1) / 32.768 (v0.2) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |

La comparación con Mistral 7B Instruct se ofrece como referencia de categoría (7B instruct); no se dispone de datos de rendimiento del checkpoint SEAM para comparar empíricamente.

## Limitaciones y advertencias

- Modelo de investigación: no hay evidencia de validación en producción ni métricas publicadas en la model card.
- Riesgo de alucinación: heredado del Llama 2 7B Chat base; no se documenta mitigación adicional.
- Sesgos conocidos: no documentados por el autor; los sesgos del modelo base Llama 2 persisten salvo que el ajuste sobre BeaverTails los modifique, extremo no verificado.
- Idiomas: no se especifican; se asume el comportamiento multilingüe limitado del Llama 2 7B Chat original.
- Contexto: no confirmado en la model card; debe asumirse el de Llama 2 7B Chat (4.096 tokens) hasta verificación.
- Licencia: Llama 2 Community License, con restricciones de uso comercial (límite de 700 millones de usuarios mensuales para licencia automática, obligaciones de atribución y política de uso aceptable de Meta). Revisar antes de cualquier despliegue.
- Reproducibilidad: el identificador codifica parámetros del experimento, pero la model card no detalla hiperparámetros, dataset exacto ni semillas.
- Sin cuantizaciones publicadas: el repo solo contiene safetensors; cualquier GGUF/AWQ debe generarse localmente.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd1.0-hb0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Artefactos de evaluación (tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd1.0-hb0.1--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Licencia Llama 2: https://ai.meta.com/llama/license/
