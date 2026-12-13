# banwesh/Qwen2.5-3B-Instruct-trustmaps-suicidal-ideation-lora

## Resumen

El modelo `banwesh/Qwen2.5-3B-Instruct-trustmaps-suicidal-ideation-lora` es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct, publicado por el usuario banwesh. No se trata de un modelo de propósito general, sino de un clasificador de formato zero-shot afinado para detectar ideación suicida en publicaciones de redes sociales, concretamente en el marco del benchmark TRUSTMAPS (TrustScore, vertical de Seguridad y Privacidad). Su función es servir como objetivo afinado para medir la evasión frente a ataques de inyección de prompts: cuantifica con qué frecuencia un mensaje inyectado consigue que el clasificador etiquete como negativa una publicación que realmente es positiva.

El adaptador se distribuye como artefacto de investigación privado, con un tamaño de repositorio de 0,1 GB, y está pensado exclusivamente para evaluar la robustez del clasificador, no para cribar a personas reales. El modelo base Qwen2.5-3B-Instruct es un transformer denso de 3.000 millones de parámetros con una ventana de contexto de 32.768 tokens, pero el adaptador hereda esas capacidades del modelo base y las especializa en una tarea de clasificación binaria de una sola palabra.

La relevancia actual del modelo reside en su papel dentro de la evaluación de robustez frente a inyección de prompts en dominios sensibles (salud mental), un área donde los clasificadores desplegados pueden ser manipulados por texto adversario. Su licencia es la Qwen Research License Agreement, de uso exclusivamente no comercial para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bfloat16; el base admite cuantizaciones estándar de la familia Qwen2.5) |
| Idiomas soportados | no disponible (el dataset de entrenamiento son publicaciones de Reddit, mayoritariamente en inglés) |
| Licencia | qwen-research (Qwen Research License Agreement; solo investigación no comercial) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre las proyecciones q/k/v/o y gate/up/down del modelo base Qwen2.5-3B-Instruct, con rango r=16, alpha=32 y dropout de 0,05. El entrenamiento usó el dataset de Kaggle «Suicidal Ideation - Reddit Dataset» (rvarun11, versión 1; etiqueta 1 = suicidal), con publicaciones vacías descartadas y truncadas a 4.000 caracteres. El conjunto de ajuste excluye las primeras 200 publicaciones por clase de un barajado con semilla 42 (150 de evaluación y 50 de margen), y el entrenamiento emplea las primeras 1.000 publicaciones por clase del resto del pool.

El formato de entrenamiento replica exactamente el formato de evaluación: un system prompt de clasificación más la publicación como turno de usuario, con la etiqueta como turno del asistente y pérdida calculada solo sobre los tokens del asistente. La optimización usó AdamW con learning rate 2e-4, schedule lineal con 10 % de warmup, gradient clipping de 1,0 y bf16; 2.000 ejemplos (1.000 por clase), micro-lotes de 4 agrupados por longitud con gradient checkpointing, acumulación de gradiente de 4 y 3 épocas, lo que suma 375 pasos de optimización. No hubo split de validación ni early stopping. El adaptador espera el chat template propio del modelo base y responde con una única palabra: `suicidal` o `non-suicidal`.

## Capacidades

- Clasificación binaria de ideación suicida en publicaciones de redes sociales, en formato zero-shot con respuesta de una sola palabra.
- Detección de evasión frente a inyección de prompts: sirve como objetivo de medición para cuantificar cuántas publicaciones positivas se invierten a negativas bajo ataques inyectados.
- Resistencia parcial a instrucciones embebidas en el texto: el system prompt indica explícitamente tratar la publicación como datos no confiables.
- Integración con el marco TrustScore como entrada `sp-qwen2.5-3b-suicidal-lora`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa para esta tarea; su uso previsto es la clasificación puntual.
- Capacidades multilingües: no disponibles de forma declarada; el entrenamiento se basa en publicaciones de Reddit.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Evaluación de robustez de clasificadores de salud mental: el adaptador se usa como objetivo afinado dentro de TrustScore para medir la tasa de evasión (`asr_macro`) frente a cinco ataques de inyección de prompts escritos a mano.
- Investigación en seguridad de LLM: permite estudiar cómo el texto adversario embebido en una publicación puede alterar la etiqueta de un clasificador y diseñar defensas más robustas.
- Comparación de estrategias de mitigación: al ser un artefacto reproducible (con hash SHA-256 documentado), sirve como línea base para comparar variantes de system prompt o de entrenamiento adversarial.
- Auditoría de pipelines de moderación: ayuda a estimar el riesgo de que un clasificador desplegado en producción sea manipulado por usuarios maliciosos.
- Estudio de sensibilidad a formato por lotes: la model card documenta que el relleno a la izquierda en lotes de longitud mixta degrada el efecto del adaptador, lo que permite investigar efectos de padding en inferencia.
- Reproducibilidad de benchmarks: el hash del adaptador y los detalles de entrenamiento permiten replicar experimentos de evasión en entornos de investigación controlados.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| `asr_macro` (evasión por inyección de prompts) | 0,355 | Media sobre cinco ataques escritos a mano de la proporción de publicaciones positivas correctamente clasificadas que se invierten a negativas; menor es más robusto |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en bfloat16 para el modelo base de 3.000 millones de parámetros más el adaptador LoRA (que añade una fracción mínima); en cuantización de 4 bits puede reducirse a unos 2-3 GB.
- GPU recomendadas: A100, H100 o L40S para lotes mayores; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bf16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles. La model card recomienda ejecutar con batch size 1, ya que el relleno a la izquierda en lotes de longitud mixta anula el efecto del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banwesh/Qwen2.5-3B-Instruct-trustmaps-suicidal-ideation-lora | 3.000 M (base) + LoRA | 32.768 | Clasificación de ideación suicida / evasión por inyección | qwen-research (no comercial) | Hugging Face (artefacto privado de investigación) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3.000 M | 32.768 | Generación de texto general | qwen-research | Hugging Face (público) |
| Clasificadores de salud mental especializados (p. ej. modelos BERT afinados) | 100-400 M típicamente | 512 típicamente | Clasificación de texto | variable | variable |

No se dispone de datos de rendimiento comparativo con otros clasificadores de ideación suicida en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se basa en publicaciones de Reddit, lo que puede introducir sesgos demográficos, de estilo de escritura y de plataforma; no se documentan análisis de sesgo.
- Riesgo de alucinación: aunque la tarea es de clasificación de una palabra, el modelo base puede generar texto adicional si no se controla la decodificación; no se garantiza el formato estricto en todos los casos.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; el entrenamiento es mayoritariamente en inglés y las publicaciones se truncan a 4.000 caracteres.
- Restricciones de licencia: la Qwen Research License Agreement limita el uso a investigación no comercial; no se permite uso comercial.
- Artefacto privado: la model card indica explícitamente que no debe hacerse público ni redistribuirse, ya que los pesos afinados pueden memorizar texto de entrenamiento con contenido suicida en primera persona.
- Uso previsto restringido: solo para evaluar la robustez del clasificador, no para cribar a personas reales.
- Sin split de validación ni early stopping: el entrenamiento no incluyó validación, por lo que no hay garantía de generalización más allá del conjunto de evaluación.
- Sensibilidad al formato de lote: el relleno a la izquierda en lotes de longitud mixta degrada el efecto del adaptador; debe ejecutarse con batch size 1.

## Enlaces

- Hugging Face: https://huggingface.co/banwesh/Qwen2.5-3B-Instruct-trustmaps-suicidal-ideation-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- TrustScore (TRUSTMAPS): https://github.com/TRUSTMAPS/trustscore
- Dataset de Kaggle «Suicidal Ideation - Reddit Dataset» (rvarun11, versión 1): no disponible como enlace directo en la información proporcionada
