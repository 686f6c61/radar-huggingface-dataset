# dreidle/panda-1

## Resumen

Panda-1 es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con 35 000 millones de parámetros totales y 3000 millones activos) desarrollado por el usuario dreidle. Su objetivo no es ser un asistente conversacional al uso, sino reproducir el registro de escritura humana: respuestas de foro, cartas o mensajes informales, evitando el tono pulido y estereotipado de los asistentes convencionales. El adaptador se entrena para que el texto generado sea indistinguible del escrito por una persona, lo que lo hace relevante para casos donde la naturalidad del texto es un requisito y no un adorno.

La receta combina un ajuste supervisado (SFT) sobre 5812 ejemplos de texto humano real y una etapa de optimización de preferencias propia denominada SMPO (round 1), con 3013 pares de preferencia donde la respuesta elegida es siempre la humana y la rechazada es la más "artificial" de entre varias muestras. El adaptador tiene 84 664 320 parámetros entrenables (rango LoRA 64, alpha 128) y se publica como checkpoint-100 de la primera ronda de SMPO.

La relevancia actual del modelo reside en su enfoque: mide su éxito con el detector de texto IA Pangram 4.1 y reporta tasas de clasificación como humana del 92,7 % (thinking OFF) y 95,8 % (thinking ON). Es un modelo de nicho, en inglés, con licencia personalizada y sin descargas ni validación externa en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer con atención híbrida (GatedDeltaNet linear attention); adaptador LoRA |
| Parametros totales | 35 000 millones (modelo base) |
| Parametros activos | 3000 millones (modelo base); 84 664 320 entrenables en el adaptador |
| Longitud de contexto | 32 768 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | mit-attribution-panda (licencia personalizada, catalogada como "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica únicamente sobre la torre de texto del modelo base. Los módulos LoRA cubren las proyecciones de atención clásica (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones de la atención lineal GatedDeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y las proyecciones del experto compartido de la capa MLP (`gate_proj`, `up_proj`, `down_proj`). El rango es 64, alpha 128, dropout 0.0 y pesos en fp32.

El entrenamiento tiene dos etapas. La etapa A es un SFT de una época sobre 5812 filas con learning rate 3e-5 y batch efectivo 16. La etapa B es SMPO (round 1) sobre 3013 pares de preferencia con beta 0.7, target_margin 0.25 (inicial 0.1), chosen_sft_ratio 1.0, learning rate 2e-5 y semilla 42. Los datos de texto son exclusivamente humanos: 23 600 ítems de preguntas y respuestas con licencia anteriores a 2021 (11 500 de StackExchange, 9500 de SHP/Reddit y 2600 de WritingPrompts), más 42 respuestas breves de identidad natural. Se filtraron las respuestas que reclamaban una persona personal concreta y se añadieron restricciones de seguimiento de instrucciones y peticiones de longitud a los prompts. Las filas con thinking activado incorporan un plan generado por el modelo base, pero la respuesta posterior sigue siendo texto humano. El adaptador se entrenó y evaluó en ambos modos de razonamiento.

## Capacidades

- Generación de texto con registro humano: respuestas de foro, cartas, mensajes informales y textos de opinión.
- Escritura creativa: el conjunto de WritingPrompts forma parte del corpus de entrenamiento.
- Razonamiento opcional: modo thinking OFF por defecto y thinking ON mediante `reasoning_effort="high"`; ambos modos fueron entrenados y evaluados.
- Seguimiento de instrucciones: restricciones y peticiones de longitud incorporadas a los prompts de entrenamiento.
- Identidad de modelo: responde como Panda cuando se le pregunta por su identidad (9/10 en OFF, 10/10 en ON en las comprobaciones locales).
- Conversación multi-turno: evaluado en la categoría multiturn con 100 % de tasa humana en ambos modos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Generación de contenido en foros y comunidades: el modelo produce respuestas con el registro de un usuario humano, lo que encaja en plataformas donde un tono de asistente delata la automatización.
- Redacción de correspondencia personal: cartas y mensajes informales con longitud y estilo variables, ajustables mediante instrucciones en el prompt.
- Escritura creativa y relatos breves: el corpus incluye WritingPrompts y el adaptador preserva un estilo no pulido adecuado para ficción de registro cotidiano.
- Generación de opiniones y reseñas: la categoría opinion alcanza 85,7 % de tasa humana en modo OFF, útil para contenidos donde se busca una voz personal.
- Simulación de conversaciones multi-turno: con 32 768 tokens de contexto puede mantener hilos largos manteniendo el registro humano, según los resultados de la categoría multiturn.
- Reescritura de textos para reducir marcas de IA: dado un texto con estilo de asistente, el adaptador puede reformularlo hacia un registro humano, aunque esta función no está evaluada de forma específica en la model card.
- Moderación del sesgo de detección: como referencia para estudiar qué rasgos textuales disparan los detectores de IA, ya que el autor publica métricas con Pangram 4.1.

## Benchmarks y rendimiento

Detección de texto IA con Pangram 4.1 (API real, prompts `chat_v1`, primeros 600 palabras, se omiten respuestas de menos de 50 palabras; "humano" = `fraction_human >= 0.5`):

| Modo | Tasa humana | fraction_human media | n |
|---|---|---|---|
| thinking OFF | 92,7 % | 0,91 | 41 |
| thinking ON | 95,8 % | 0,94 | 24 |

Por categoría (tasa humana / fraction_human media, n):

| Modo | beginner | emotional | instruction | longform | multiturn | opinion |
|---|---|---|---|---|---|---|
| OFF | 100,0 % / 1,00 (8) | 75,0 % / 0,75 (4) | 87,5 % / 0,87 (8) | 100,0 % / 0,94 (7) | 100,0 % / 0,99 (7) | 85,7 % / 0,86 (7) |
| ON | 100,0 % / 1,00 (5) | 100,0 % / 1,00 (2) | 100,0 % / 1,00 (5) | 80,0 % / 0,71 (5) | 100,0 % / 1,00 (4) | 100,0 % / 1,00 (3) |

Comparación por pares sobre los mismos ids (victoria/derrota = diferencia de `fraction_human` superior a 0,05):

| Comparación | n | Panda-1 humano | Otro humano | V-E-D |
|---|---|---|---|---|
| OFF vs Panda v2.1 (OFF) | 40 | 92,5 % | 0,0 % | 37-3-0 |
| OFF vs Panda 2.2 r2 (OFF) | 41 | 92,7 % | 12,2 % | 34-7-0 |
| OFF vs Panda-1.9 (OFF) | 15 | 100,0 % | 60,0 % | 7-6-2 |
| ON vs Panda 2.2 r2 (ON) | 24 | 95,8 % | 20,8 % | 21-3-0 |
| ON vs Panda-1.9 (OFF) | 10 | 90,0 % | 70,0 % | 3-5-2 |

Comprobaciones locales con `chat_v1` sobre 147 prompts:

| Métrica | OFF | ON |
|---|---|---|
| Seguimiento de instrucciones (IF) | 0,75 | 0,64 |
| Identidad Panda | 9/10 | 10/10 |
| Fugas de etiquetas think en la respuesta | 0 | 0 |
| Tasa de evasión | 3,4 % | 4,8 % |
| Longitud mediana de respuesta (palabras) | 111 | 85 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 0,3 GB, pero requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada: no disponible de forma explícita; un modelo MoE de 35 000 millones de parámetros en bf16 requiere del orden de 70 GB de VRAM, por lo que no cabe en GPU de consumo de gama alta convencionales.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el autor no publica requisitos oficiales.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules panda-1=... --max-model-len 32768` y parser de razonamiento `qwen4`; también transformers + peft.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-1 | 35B totales / 3B activos + LoRA | 32 768 | Escritura con registro humano, inglés | mit-attribution-panda | Hugging Face |
| Panda 2.2 r2 | no disponible | no disponible | Escritura con registro humano | no disponible | Referenciado en la model card |
| Panda-1.9 | no disponible | no disponible | Escritura con registro humano (versión anterior) | no disponible | Referenciado en la model card |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Asistente generalista | no disponible | Hugging Face |

Las comparaciones con otros adaptadores de escritura humana de la misma categoría no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Sesgos: el corpus procede de StackExchange, Reddit y WritingPrompts anteriores a 2021, con los sesgos de esas comunidades y de esa franja temporal.
- Alucinación: el modelo prioriza el estilo humano sobre la precisión factual; no se han publicado evaluaciones de veracidad.
- Seguimiento de instrucciones limitado: IF de 0,75 en modo OFF y 0,64 en ON, y tasa de evasión del 3,4 % y 4,8 % respectivamente.
- Licencia personalizada "mit-attribution-panda": es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; no es una licencia MIT estándar.
- Validación externa escasa: 0 descargas y 0 likes en el momento de redactar la ficha, y las métricas proceden únicamente del autor.
- Tamaños de muestra pequeños en las evaluaciones (n entre 10 y 41), lo que limita la significación estadística de las comparaciones.
- El modo thinking ON reduce la longitud mediana de respuesta (85 frente a 111 palabras) y empeora el seguimiento de instrucciones.
- Requiere el modelo base completo, por lo que el coste de despliegue es el de un MoE de 35B.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/dreidle/panda-1
- Pesos (según la model card): https://huggingface.co/aicodeking2/panda-1
- Demo: https://bambooed.ai/write
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
