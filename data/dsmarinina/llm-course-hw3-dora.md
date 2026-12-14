# dsmarinina/llm-course-hw3-dora

## Resumen

`dsmarinina/llm-course-hw3-dora` es un checkpoint experimental publicado en Hugging Face por la usuaria dsmarinina como parte de un trabajo de curso sobre adaptación de modelos de lenguaje. Se trata de un fine-tuning de tipo DoRA (Weight-Decomposed Low-Rank Adaptation) aplicado sobre el modelo base `OuteAI/Lite-Oute-1-300M-Instruct`, un transformer de 300 millones de parámetros. El objetivo declarado no es la generación abierta de texto, sino la clasificación de sentimiento sobre tuits emitiendo etiquetas textuales (`negative`, `neutral`, `positive`).

El modelo parte del subconjunto `sentiment` del dataset `cardiffnlp/tweet_eval`, con 10 000 ejemplos de entrenamiento, 2 000 de validación y 12 284 de test. La adaptación se implementa con una descomposición propia del update de pesos en dirección y magnitud sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con rango 8, alpha 16 y aproximadamente 1 003 520 parámetros entrenables.

Es relevante como caso de estudio metodológico más que como modelo de producción: la propia model card advierte de que la implementación no es un DoRA completo (el parámetro de escala `m` quedó congelado y no se aplicó el escalado `alpha/r`), y de que el evaluador introduce una cuarta clase para etiquetas no reconocidas, por lo que el Macro-F1 reportado no es directamente comparable con un tres clases estándar. La licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Lite-Oute-1-300M-Instruct) con adaptadores DoRA-style en atención |
| Parametros totales | 300 659 072 |
| Parametros activos | No aplica (no es MoE); ~1 003 520 parámetros entrenables en el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers, requiere código PyTorch de adaptadores) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 300 millones de parámetros orientado a instrucciones. Sobre él se aplica una adaptación de bajo rango inspirada en DoRA que descompone el update de pesos en un componente de dirección y otro de magnitud, restringida a las proyecciones de query, key, value y output de la atención. La configuración es rango 8, alpha 16, con AdamW, learning rate 4e-4, batch size 16 y 3 épocas sobre el split de entrenamiento de `tweet_eval/sentiment`.

La model card es explícita sobre las limitaciones de la implementación: el parámetro de escala `m` permaneció congelado durante el entrenamiento y el escalado `alpha/r` previsto en DoRA no se aplicó, de modo que el resultado no debe presentarse como un DoRA canónico. La tarea se formula como generación de etiquetas textuales en lugar de clasificación con cabeza lineal, lo que explica que la evaluación use un cuarto clase para salidas no reconocidas. Existe una variante LoRA hermana entrenada sobre un conjunto mayor, por lo que la comparación directa entre ambas no es válida según el propio autor.

## Capacidades

- Generación de texto condicionada a instrucciones, heredada del modelo base Lite-Oute-1-300M-Instruct.
- Clasificación de sentimiento en tres etiquetas textuales: `negative`, `neutral`, `positive`.
- Emisión de etiquetas como texto generado, no como logits de una cabeza de clasificación.
- Conversación multi-turno básica por herencia del modelo instruct base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Análisis de sentimiento sobre texto social en inglés: el adaptador está entrenado específicamente sobre `tweet_eval/sentiment`, por lo que es adecuado para prototipos de monitorización de opinión en tuits, con la cautela de que el Macro-F1 reportado es 0,50 bajo un esquema de evaluación no estándar.
- Docencia y reproducción de experimentos de PEFT: sirve como ejemplo ejecutable de una implementación casera de DoRA-style sobre un modelo pequeño, útil en cursos de fine-tuning.
- Baseline de comparación en investigación de adaptadores: al publicarse junto a una variante LoRA del mismo autor, permite estudiar diferencias metodológicas entre aproximaciones, siempre que se controlen los conjuntos de datos.
- Prototipado rápido en CPU o GPU de gama baja: con 300 millones de parámetros y 1,2 GB de repositorio, cabe en entornos modestos para pruebas de concepto.
- Etiquetado asistido de corpus pequeños: puede emplearse para pre-anotar sentimiento en inglés antes de revisión humana, dado su bajo coste de despliegue.
- Experimentos de destilación o evaluación de robustez: el checkpoint permite analizar cómo un modelo instruct pequeño responde a una tarea discriminativa formulada como generación.

## Benchmarks y rendimiento

| Evaluación | Macro-F1 |
|---|---|
| Modelo base, test | 0,12 |
| Adaptador experimental, test | 0,50 |
| Último valor en validación | 0,4973 |

Los resultados proceden de la model card. El evaluador incorpora una cuarta clase para etiquetas no reconocidas, por lo que el Macro-F1 no es equivalente al de un esquema estándar de tres clases. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,6-0,8 GB para los pesos del modelo base de 300 millones de parámetros, más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,3-0,4 GB; en 4 bits, alrededor de 0,2 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU consumer y en entornos integrados con suficiente memoria.
- Opciones de despliegue: transformers con el código de adaptadores del autor; la conversión a GGUF para llama.cpp u Ollama requeriría fusionar previamente los adaptadores y no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsmarinina/llm-course-hw3-dora | 300 M (1 M entrenables) | No disponible | Clasificación de sentimiento vía generación | No disponible | Hugging Face |
| dsmarinina/llm-course-hw3-lora | 300 M (adaptador LoRA) | No disponible | Clasificación de sentimiento vía generación | No disponible | Hugging Face |
| OuteAI/Lite-Oute-1-300M-Instruct | 300 M | No disponible | Generación instructiva general | No disponible | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Clasificación de sentimiento en tuits | No disponible | Hugging Face |

La comparación con el modelo LoRA del mismo autor no es directa, ya que se entrenó sobre un conjunto mayor según la model card. Frente a clasificadores dedicados como RoBERTa para sentimiento, este checkpoint ofrece peor rendimiento esperado pero mayor flexibilidad de formato de salida.

## Limitaciones y advertencias

- La implementación no es un DoRA canónico: el parámetro de escala `m` quedó congelado y no se aplicó el escalado `alpha/r`, lo que invalida afirmaciones de equivalencia con DoRA estándar.
- El Macro-F1 de 0,50 se calcula con una cuarta clase para etiquetas no reconocidas, por lo que no es comparable con métricas de tres clases habituales en la literatura.
- El adaptador está entrenado exclusivamente sobre `tweet_eval/sentiment` en inglés; el rendimiento fuera de ese dominio y registro lingüístico es incierto.
- Riesgo elevado de alucinación y de generar etiquetas fuera del vocabulario objetivo, dado el tamaño del modelo base y la formulación generativa de la tarea.
- La licencia no está declarada, lo que impide confirmar condiciones de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- La carga del checkpoint puede requerir el código PyTorch de adaptadores del autor, no incluido en la librería estándar de transformers.
- Es un proyecto educativo sin proceso de evaluación independiente ni auditoría de sesgos.
- No hay información sobre contexto máximo, por lo que textos largos pueden truncarse de forma no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsmarinina/llm-course-hw3-dora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Variante LoRA del mismo autor: https://huggingface.co/dsmarinina/llm-course-hw3-lora
- Dataset tweet_eval: https://huggingface.co/datasets/cardiffnlp/tweet_eval
