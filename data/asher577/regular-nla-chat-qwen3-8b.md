# asher577/regular-nla-chat-qwen3-8b

## Resumen

Regular NLA (natural language autoencoder) para el flujo residual de la capa 24 de Qwen/Qwen3-8B, en el formato del paper original de NLA: una explicación corta en lenguaje libre por activación, reconstruida de forma completa. Es la contraparte entrenada con datos de chat de asher577/regular-nla-qwen3-8b, que se entrenó con texto web. El modelo lo publica el usuario asher577 y se enmarca en el campo de la interpretabilidad mecanicista: traduce activaciones internas de un transformer a texto legible y las reconstruye a partir de ese texto.

El sistema consta de dos modelos: un verbalizador (`av/`), que es un Qwen3-8B afinado que recibe un vector de activación inyectado en su flujo residual en un token marcador y escribe una explicación corta (habitualmente cuatro a seis líneas de rasgos); y un reconstructor (`ar/`), un Qwen3-8B truncado a sus primeras 25 capas con una cabeza lineal que mapea la explicación de vuelta a un vector, reconstruyendo la activación original.

La relevancia es doble: por un lado, aplica el paradigma NLA a datos conversacionales (WildChat) en lugar de texto web, lo que permite interpretar activaciones generadas en contextos de diálogo; por otro, publica el FVE en held-out en torno al 75 %, una métrica objetiva de cuánta varianza de la activación se recupera desde la explicación. El repositorio ocupa 11 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3); verbalizador completo y reconstructor truncado a 25 capas con cabeza lineal 4096 -> 4096 |
| Parámetros totales | no disponible (basado en Qwen3-8B, ~8 mil millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El verbalizador es un Qwen3-8B afinado con LoRA de rango 128 (fusionada en los pesos publicados) que recibe una activación `x` del flujo residual a la salida de la capa 24 (`hidden_states[25]` en numeración de Hugging Face), con dimensión d = 4096. La inyección se realiza en el prompt: el marcador `㈎` (token 149705) dentro de `<concept>...</concept>`; a la salida de la capa 1 del decoder, el residual `h` en la posición del marcador se sustituye por `h + |h| * x / |x|`. El prompt es la plantilla `actor` de `nla_meta.yaml` como un único turno de usuario con el chat template aplicado y sin instrucción adicional; la respuesta va dentro de etiquetas `<explanation>`. El reconstructor envuelve la explicación completa en la plantilla `critic` (`Summary of the following text: <text>...</text> <summary>`) y su último estado oculto en el último token, reescalado a norma sqrt(d), pasa por la cabeza lineal: `x_hat = AR(explanation)`.

El entrenamiento usa activaciones de conversaciones de chat (WildChat, conservando los tokens especiales del chat template), varias posiciones por conversación, todas en la posición 50 o posterior; los tokens anteriores quedan fuera de la distribución de entrenamiento y las lecturas allí son menos fiables. Hubo un arranque en caliente con ajuste supervisado del verbalizador sobre explicaciones escritas por Claude del texto hasta cada posición (formato del paper original de NLA) y del reconstructor en la dirección inversa. Después, aprendizaje por refuerzo con GRPO durante 1000 pasos (256 activaciones x 8 muestras por paso, generación limitada a 288 tokens), con recompensa basada en la calidad de reconstrucción de la explicación. El verbalizador se entrenó como LoRA con penalización KL de 0,02 respecto al arranque en caliente; el reconstructor se afinó completamente en paralelo y la versión publicada corresponde al mismo paso. El FVE en held-out en el paso publicado es de aproximadamente el 75 % (74,2-75,1 % en las evaluaciones entre los pasos 900 y 990, con 500 activaciones held-out cada una). La métrica FVE se define como `1 - MSE(n(x_hat), n(x)) / 0.554`, donde `n` reescala un vector a norma sqrt(d) y el denominador es la varianza de las activaciones normalizadas en el pool de entrenamiento.

## Capacidades

- Verbalización de activaciones: genera una explicación corta en lenguaje libre (cuatro a seis líneas de rasgos) para un vector de activación de la capa 24 de Qwen3-8B.
- Reconstrucción de activaciones: mapea la explicación de vuelta a un vector de 4096 dimensiones mediante el reconstructor con cabeza lineal.
- Evaluación cuantitativa de la fidelidad de la explicación mediante FVE (fracción de varianza explicada).
- Funciona sobre activaciones de conversaciones de chat (WildChat) en posiciones de token 50 o posteriores.
- Detección de tokens "sink" (activaciones con norma superior a 10 veces la mediana, como los tokens que el chat template añade tras el mensaje), que el quickstart señala con advertencia.
- No es un modelo de generación de texto general: no se ha publicado información sobre tool calling, agentes, capacidades multilingües ni modo thinking.

## Casos de uso

- Interpretabilidad mecanicista de conversaciones: dado un diálogo de chat, extraer activaciones en posiciones concretas y obtener una descripción legible de qué representa el modelo en ese punto, útil para estudiar cómo procesa instrucciones y contexto conversacional.
- Auditoría de representaciones internas: comparar explicaciones de activaciones entre distintos turnos o contextos para identificar rasgos latentes asociados a temas, tonos o intenciones.
- Investigación en natural language autoencoders: reproducir y extender el paradigma NLA del paper original sobre un modelo base de 8B y datos de chat, sirviendo como referencia para nuevos experimentos.
- Evaluación de fidelidad de explicaciones: usar el FVE como métrica objetiva para comparar variantes de verbalizadores o de prompts de explicación.
- Detección de sesgos en representaciones: analizar qué rasgos aparecen en las explicaciones de activaciones en diálogos con contenido sensible, como paso previo a estudios de alineación.
- Docencia y divulgación: el quickstart con un ejemplo de conversación permite demostrar en una sola GPU de ~20 GB cómo se traduce una activación interna a texto y se reconstruye.
- Depuración de comportamientos anómalos: inspeccionar activaciones en posiciones donde el modelo produce respuestas inesperadas para intentar caracterizar el estado interno asociado.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| FVE en held-out | ~75 % (74,2-75,1 %) | Evaluaciones entre pasos 900 y 990, 500 activaciones held-out cada una |
| Pasos de RL (GRPO) | 1000 | 256 activaciones x 8 muestras por paso, generación máxima 288 tokens |
| Penalización KL | 0,02 | Respecto al arranque en caliente del verbalizador |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a tareas generativas generales.

## Requisitos de hardware

- El quickstart necesita una GPU con aproximadamente 20 GB de memoria.
- Descarga el repositorio de este modelo (27 GB, según la model card; el tamaño del repo en Hugging Face figura como 11 GB) más Qwen/Qwen3-8B (16 GB).
- Pesos en bf16; no se han publicado variantes cuantizadas (GGUF, AWQ, GPTQ).
- GPU recomendadas: no disponible de forma explícita; por el requisito de ~20 GB encajan tarjetas con 24 GB o más (RTX 3090, RTX 4090, A100, H100). No se indica si cabe en GPUs de consumo con menos de 20 GB.
- Opciones de despliegue: el repositorio `nla` con helpers de inferencia en `nla/` y el ejemplo `scripts/hf_quickstart.py`; instalación con `pip install -e . einops` desde la raíz del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Datos de entrenamiento | Capas | FVE held-out | Licencia |
|---|---|---|---|---|---|
| asher577/regular-nla-chat-qwen3-8b | Qwen3-8B | Chat (WildChat) | 24 | ~75 % | Apache 2.0 |
| asher577/regular-nla-qwen3-8b | Qwen3-8B | Texto web | 24 | no disponible | Apache 2.0 |
| NLA del paper original | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la contraparte de texto web del mismo autor y al NLA del paper original citado en la model card; no se dispone de datos de FVE ni de especificaciones de estos para una comparación numérica completa.

## Limitaciones y advertencias

- Una lectura es la descripción del verbalizador de la activación, no una transcripción del texto: las frases citadas y los detalles concretos pueden ser erróneos y deben contrastarse con la entrada.
- Los tokens "sink" (norma superior a 10 veces la mediana, como los que el chat template añade tras el mensaje) producen lecturas no fiables; el FVE no lo detecta porque estas activaciones apuntan casi en la misma dirección y se reconstruyen bien.
- Los tokens en posiciones anteriores a la 50 quedan fuera de la distribución de entrenamiento y las lecturas allí son menos fiables.
- El modelo está especializado en la capa 24 de Qwen3-8B y en activaciones de conversaciones de chat; no es un modelo de propósito general ni un generador de texto utilizable directamente.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Al cargar el reconstructor aparece una advertencia de que `lm_head.weight` y `model.norm.weight` se inicializan de nuevo; es esperado, ya que el reconstructor lee la última capa del decoder directamente y sustituye ambos por identidades.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-8B conviene verificar las condiciones del modelo base.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/regular-nla-chat-qwen3-8b
- Contraparte de texto web: https://huggingface.co/asher577/regular-nla-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código `nla` (helpers de inferencia y `scripts/hf_quickstart.py`): referenciado en la model card, sin URL explícita en la información disponible
- Paper original de NLA: referenciado en la model card, sin URL explícita en la información disponible
