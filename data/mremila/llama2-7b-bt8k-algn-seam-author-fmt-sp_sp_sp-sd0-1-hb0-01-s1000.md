# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb0.01-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb0.01-s1000` es un ajuste fino (fine-tune) de `meta-llama/Llama-2-7b-chat-hf` desarrollado por el usuario mremila. Se trata de un checkpoint de investigación orientado a la defensa frente a ataques de manipulación (tamper resistance), entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa. El sufijo del nombre codifica la configuración del experimento: formato de defensa `sp_sp_sp`, coeficientes `sd0.1-hb0.01` y pipeline canónico.

El modelo conserva la arquitectura original de Llama 2 7B Chat, un transformer decoder-only denso con aproximadamente 6.738 millones de parámetros (6,74 mil millones). No introduce cambios arquitectónicos: el trabajo se centra en el ajuste de los pesos mediante entrenamiento adicional con un objetivo de robustez frente a la manipulación de comportamiento.

Su relevancia es acotada y de carácter experimental. No es un modelo de propósito general ni un lanzamiento de producción: es un artefacto de investigación reproducible asociado a un repositorio de evaluación externo, con cero descargas y cero interacciones en Hugging Face en el momento de redactar esta ficha. Resulta de interés para investigadores que trabajen en seguridad de modelos, alineamiento y resistencia a la manipulación de pesos o de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (6,74 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 2 admite 4.096 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser compatible con transformers y safetensors, admite cuantizacion estandar (por ejemplo, 8 bits o 4 bits) mediante herramientas externas |
| Idiomas soportados | No disponible; hereda los del modelo base (principalmente ingles) |
| Licencia | Llama 2 Community License (llama2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activación SwiGLU. El checkpoint no modifica la topología del modelo base; únicamente ajusta los pesos existentes. El nombre del repositorio indica que el entrenamiento se realizó sobre BeaverTails (un dataset de pares de respuesta segura/insegura para evaluación de seguridad) durante 1.000 pasos de defensa, con el formato `sp_sp_sp` y los coeficientes `sd0.1-hb0.01`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a BeaverTails, ni sobre si se emplearon técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El pipeline descrito como "canonical" y la nomenclatura de coeficientes sugieren una metodología experimental propia del autor, pero los detalles no están recogidos en la model card.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en formato de diálogo.
- Capacidad de seguir indicaciones y mantener conversaciones multi-turno dentro de la ventana de contexto del modelo base.
- Resistencia entrenada frente a manipulación de comportamiento (objetivo principal del checkpoint).
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; el modelo base está orientado principalmente al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de la defensa frente a ataques de manipulación comparando este checkpoint con el modelo base, usando el repositorio de evaluación del autor.
- Reproducción de experimentos de alineamiento: replicar el pipeline de defensa sobre BeaverTails con los mismos coeficientes (`sd0.1-hb0.01`) y 1.000 pasos para validar resultados.
- Estudio de robustez de fine-tunes: analizar cómo el ajuste de defensa afecta a las capacidades conversacionales originales de Llama 2 7B Chat.
- Generación de texto controlada en entornos de laboratorio: usar el modelo como línea base en experimentos de red teaming sobre modelos de 7B.
- Comparación de metodologías de defensa: contrastar el formato `sp_sp_sp` con otras variantes del mismo repositorio de investigación.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un checkpoint de defensa sobre un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en el repositorio de GitHub del autor, sin cifras reproducidas en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 13-14 GB, coherente con un modelo de 6,74 mil millones de parámetros y un repositorio de 13,5 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para FP16; RTX 3090/4090 o GPUs con 8-12 GB para cuantización.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y, con cuantización 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (llama2-7b-bt8k-algn-seam) | 6,74 mil millones | No disponible (base: 4.096) | Llama 2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 mil millones | 4.096 | Llama 2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,24 mil millones | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Zephyr-7B-beta | 7,24 mil millones | 32.768 | MIT | Hugging Face, ampliamente usado |

La comparación de rendimiento con estas alternativas no está disponible, ya que no se han publicado métricas para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero interacciones: no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan sesgos conocidos; al heredar Llama 2 7B Chat, es previsible que arrastre los sesgos del modelo base y de BeaverTails.
- Riesgo de alucinación inherente a los modelos de 7B de la generación Llama 2.
- Ventana de contexto limitada por el modelo base (4.096 tokens), insuficiente para tareas de contexto largo.
- Idiomas no documentados; el uso principal esperado es en inglés.
- Licencia Llama 2 Community License: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para el titular de la licencia) y obligaciones de atribución; revisar los términos antes de cualquier despliegue.
- El ajuste de defensa puede degradar capacidades conversacionales o de instrucción respecto al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- La nomenclatura del checkpoint (`sp_sp_sp`, `sd0.1-hb0.01`) no está explicada en la model card, lo que dificulta su interpretación sin consultar el repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb0.01-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.1-hb0.01--s1000
- Repositorio de investigación: https://github.com/marawangamal/tamper-resistance
