# liucathy24/Qwen3-8B-HelpSteer2-Debiased-RM

## Resumen

Qwen3-8B-HelpSteer2-Debiased-RM es un modelo de recompensa (reward model) escalar de uso general publicado por el usuario liucathy24, construido a partir de Qwen/Qwen3-8B y afinado sobre 4.800 comparaciones humanas por pares del conjunto de datos nvidia/HelpSteer2. Se empaqueta como un checkpoint estándar `Qwen3ForSequenceClassification` con `num_labels=1` en safetensors BF16, de modo que cualquier pipeline de RLHF, GRPO o Best-of-N puede cargarlo con `AutoModelForSequenceClassification` y puntuar pares `(prompt, respuesta)` sin clases envolventes personalizadas.

Su rasgo diferencial es el entrenamiento con un objetivo Bradley-Terry con eliminación de sesgo por longitud: dos términos ligeros (ponderación anti-verbosidad de 1,6x en pares donde la respuesta preferida es más corta, y decorrelación diferenciable entre la recompensa escalar y el logaritmo de la longitud de la respuesta, con peso 0,30) reducen en un 97,2% la correlación entre recompensa y número de tokens respecto a un modelo de recompensa Bradley-Terry estándar entrenado con los mismos datos.

El modelo resulta relevante porque el sesgo de verbosidad es una causa habitual de *reward hacking* en RLHF y en el reordenado Best-of-N: los modelos de recompensa convencionales sobre HelpSteer2 muestran una correlación de +0,206 con la longitud, lo que empuja a las políticas a generar respuestas más largas sin ganar calidad. Este checkpoint mantiene una precisión por pares cercana al control (73,04% frente a 75,00% en el split de validación con margen ≥ 1,0) a cambio de una neutralidad de longitud casi total (correlación de -0,0050). Tiene 7.568.409.600 parámetros y el repositorio ocupa 15,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 con cabeza de clasificación de secuencia escalar (`Qwen3ForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.568.409.600 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; los ejemplos de evaluación y el código de referencia usan `max_length=1280` |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded), BF16; librería `transformers` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Qwen/Qwen3-8B, un transformer decoder-only de 8B parámetros, y lo convierte en un modelo de recompensa escalar sustituyendo la cabeza de lenguaje por una cabeza de clasificación de secuencia con una única salida (`num_labels=1`) que puntúa el último token. El ajuste se realiza con LoRA de rango 16 más una cabeza escalar de último token sin sesgo, y el checkpoint publicado es el resultado de fusionar la LoRA en los pesos base (BF16, safetensors por fragmentos).

El entrenamiento usa 4.800 pares de preferencia humana de nvidia/HelpSteer2, una época y tasa de aprendizaje 4e-5, con un objetivo Bradley-Terry modificado por dos términos: una ponderación anti-verbosidad de 1,6x aplicada a los pares en los que la respuesta preferida por el humano es más corta que la rechazada, y una penalización diferenciable `0,30 * corr(r, log L)^2` que reduce la correlación de Pearson entre la recompensa predicha y el logaritmo de la longitud de la respuesta dentro de cada lote. No se menciona RLHF, DPO ni otro tipo de alineación posterior sobre el modelo base; el control experimental es un modelo Bradley-Terry estándar entrenado exactamente con los mismos datos. También se reporta una validación aguas abajo con GRPO híbrido con compuerta de seguridad sobre una política de uso de herramientas, en la que el modelo de recompensa se incorpora con `r_total = r_ver + 0,50 * clip(r_rm, -0,5, 2,0) * 1[exact_pass & safe]`.

## Capacidades

- Puntuación escalar de pares `(prompt, respuesta)` para reordenar, filtrar o entrenar políticas en RLHF, GRPO y Best-of-N.
- Clasificación de secuencia con una sola salida (`num_labels=1`), compatible con `AutoModelForSequenceClassification`.
- Evaluación de preferencias con etiquetas de chat (el ejemplo de la model card usa `apply_chat_template` con `enable_thinking=False`), sin modo de razonamiento activo.
- Neutralidad de longitud: calibración medida con ECE de 10 bins entre 0,0137 y 0,0374 en validación general y correlación con longitud de -0,0050 en pares claros.
- Transferencia zero-shot a pares de soporte al cliente (200 pares) con precisión por pares del 89,00% en la variante pre-fusión de LoRA.
- Soporte de inglés únicamente; no se documentan capacidades multilingües, de visión, audio, tool calling ni de agente para este checkpoint.
- Tag de compatibilidad con `text-embeddings-inference` y endpoints del Hub, aunque el pipeline declarado es `text-classification`.

## Casos de uso

- Reordenado Best-of-N en generación: dado un prompt y N candidatos generados por una política, puntuar cada par `(prompt, candidato)` con el modelo y elegir el de mayor recompensa; al estar desbiassado por longitud se evita seleccionar sistemáticamente las respuestas más largas.
- RLHF con PPO o GRPO: usar el logit escalar como función de recompensa (`r_rm`) en la señal de ventaja, con la opción de recortarla mediante `clip(r_rm, -0,5, 2,0)` y combinarla con recompensas verificables con compuerta de seguridad, como en la validación aguas abajo reportada.
- Filtrado de datos de preferencias: puntuar pares de un conjunto propio y descartar los que el modelo ordena con bajo margen o de forma contraria a la etiqueta, antes de entrenar un modelo de recompensa o una política.
- Evaluación de políticas de agentes: puntuar las respuestas finales de un asistente con herramientas en tareas multiturno, donde el autor reporta 99,50% de `pass^1` y 98,00% de `pass^4` en 200 tareas no vistas al combinar esta recompensa con la recompensa verificable.
- Control de verbosidad en asistentes de soporte: penalizar respuestas con relleno en pipelines de atención al cliente; en el conjunto zero-shot de 200 pares de soporte la variante pre-fusión alcanzó un 100% de precisión anti-verbosidad con una claridad del 78%.
- Investigación sobre sesgo de longitud: servir como línea base desbiassada frente a un Bradley-Terry estándar para medir cómo varía la recompensa con el número de tokens en distintos dominios.
- Selección de respuestas en producción con endpoints: al ser un checkpoint estándar `AutoModelForSequenceClassification` en safetensors, se despliega con `text-embeddings-inference` o con un servidor de inferencia propio sin código específico del autor.

## Benchmarks y rendimiento

| Split de evaluación | Modelo | Precisión por pares | Precisión anti-verbosidad (`L_w < L_l`) | ECE de 10 bins ↓ | `corr(r, tok_len)` ↓ | Reducción de sesgo de longitud |
|---|---|---|---|---|---|---|
| HelpSteer2 Val (`n=204`, margen ≥ 1,0, contexto 1280) | Bradley-Terry estándar | 75,00% | 67,09% | 0,0345 | +0,2060 | Línea base |
| HelpSteer2 Val (`n=204`, margen ≥ 1,0, contexto 1280) | Debiased BT (LoRA pre-fusión) | 73,53% | 77,22% (+10,13 pp) | 0,0233 | -0,0058 | -97,2% |
| HelpSteer2 Val (`n=204`, margen ≥ 1,0, contexto 1280) | Debiased BT (checkpoint fusionado, este modelo) | 73,04% | 74,68% (+7,59 pp) | 0,0374 | -0,0050 | -97,6% |
| HelpSteer2 Val (`n=359`, margen ≥ 0,25, contexto 1280) | Bradley-Terry estándar | 69,92% | 60,43% | 0,0490 | +0,2142 | Línea base |
| HelpSteer2 Val (`n=359`, margen ≥ 0,25, contexto 1280) | Debiased BT (checkpoint fusionado) | 67,97% | 69,78% (+9,35 pp) | 0,0137 | -0,0220 | -89,7% |
| Transferencia zero-shot a pares de soporte (`n=200`) | Bradley-Terry estándar (control) | 92,00% | 100,0% (claridad 84,0%) | 0,2464 | -0,7638 | Zero-shot |
| Transferencia zero-shot a pares de soporte (`n=200`) | Debiased BT (LoRA pre-fusión) | 89,00% | 100,0% (claridad 78,0%) | 0,2002 | -0,8395 | Zero-shot |

No se han publicado resultados de benchmarks de generación (MMLU, HumanEval, GSM8K y similares) en la información disponible; el propio objeto del modelo es la puntuación de preferencias, no la generación de texto. En la validación aguas abajo de RLHF se reporta, sobre la política VeriGym-Qwen3-8B-RLVR con 97,50% de `pass^1` y 93,50% de `pass^4` en 200 tareas multirronda no vistas a temperatura 0,7, una mejora hasta 99,50% de `pass^1` y 98,00% de `pass^4`, con 0,00% de intentos ilegales de herramienta, 75,9 tokens de media frente a 113,8 de Offline SimPO, y una divergencia KL máxima de 0,48 frente a 2,28.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 15-16 GB solo para pesos (7,57B parámetros a 2 bytes), más la activación y la caché KV de las entradas; con contexto 1280 y lotes pequeños el uso total se sitúa en el entorno de 16-18 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G de 24 GB para inferencia en BF16; en GPUs consumer de 24 GB (RTX 4090, RTX 3090) cabe con `device_map="auto"` y lotes pequeños.
- En GPUs consumer de 16 GB o menos, solo mediante cuantización a 8 bits o 4 bits, que no está publicada por el autor y habría que aplicar con herramientas externas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (forma de uso documentada), servidores de inferencia estándar para modelos de clasificación y tags del Hub de compatibilidad con `text-embeddings-inference` y endpoints; no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; la evaluación se realizó con contexto de 1280 tokens y lotes de dos respuestas por par, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo de entrenamiento | Licencia | Precisión por pares reportada | Sesgo de longitud (`corr(r, tok_len)`) |
|---|---|---|---|---|---|---|
| Qwen3-8B-HelpSteer2-Debiased-RM | 7,57B | No disponible (evaluado a 1280) | Bradley-Terry desbiassado sobre 4.800 pares de HelpSteer2 | Apache 2.0 | 73,04% (HelpSteer2 Val, `n=204`) | -0,0050 |
| Bradley-Terry estándar (control del autor, mismos datos) | 7,57B | 1280 | Bradley-Terry estándar sobre 4.800 pares de HelpSteer2 | No disponible | 75,00% (HelpSteer2 Val, `n=204`) | +0,2060 |
| Debiased BT (LoRA pre-fusión, mismo autor) | 7,57B (LoRA r=16) | 1280 | Bradley-Terry desbiassado, sin fusionar | No disponible | 73,53% (HelpSteer2 Val, `n=204`) | -0,0058 |

No se han identificado en la información disponible otros modelos de recompensa públicos directamente comparables en tamaño y conjunto de datos aparte de los controles del propio autor; no disponible para alternativas de terceros (por ejemplo, modelos de recompensa de la familia HelpSteer2 de NVIDIA o de otras organizaciones).

## Limitaciones y advertencias

- Sesgo de dominio: el ajuste se hizo sobre 4.800 pares de HelpSteer2 en inglés y en un rango de margen de preferencia concreto; el comportamiento fuera de dominio puede degradarse, y en el conjunto zero-shot de soporte la variante pre-fusión baja en claridad del 84,0% al 78,0%.
- Calibración fuera de dominio: el ECE de 0,2002-0,2464 en el conjunto de soporte refleja un desplazamiento de escala de los logits sin escalado por temperatura; si se usa como recompensa en RL conviene normalizar o recortar (`clip`) los valores.
- Riesgo de alucinación: al ser un modelo de recompensa escalar no genera texto, pero puede puntuar alto respuestas factualmente incorrectas si no están cubiertas por su distribución de entrenamiento; no es un verificador de veracidad.
- Idioma: solo inglés declarado; no se garantiza el comportamiento en castellano ni en otros idiomas.
- Uso de contexto: el modelo está entrenado y evaluado con truncado a 1280 tokens; respuestas más largas se truncan y su recompensa puede verse alterada.
- Longitud de contexto máxima del modelo base: no disponible de forma explícita en la model card; no asumir la ventana nativa de Qwen3-8B sin verificación.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; el autor no documenta restricciones adicionales, aunque se apoya en un modelo base y un conjunto de datos de NVIDIA cuyos términos conviene revisar por separado.
- Trazabilidad y madurez: el repositorio tiene 57 descargas y 2 likes y las métricas provienen exclusivamente del autor; no se han replicado por terceros y no hay informe de evaluación independiente.
- En el cambio de la variante LoRA pre-fusión al checkpoint fusionado se pierde algo de precisión anti-verbosidad (de 77,22% a 74,68% en `n=204`) y la calibración empeora ligeramente (ECE de 0,0233 a 0,0374); conviene elegir la variante según el uso.
- El ejemplo de la model card usa `enable_thinking=False`: no se ha validado el comportamiento con las etiquetas *think* activas de Qwen3.
- Tabla de evaluación: la model card incluye una nota sobre el posible uso impropio del término "RLVR" y sobre las etiquetas de razonamiento; el código de ejemplo de la model card está truncado en la información disponible, por lo que conviene revisar el README original antes de copiar el snippet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liucathy24/Qwen3-8B-HelpSteer2-Debiased-RM
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Conjunto de datos: https://huggingface.co/datasets/nvidia/HelpSteer2
- Política usada en la validación aguas abajo: https://huggingface.co/liucathy24/VeriGym-Qwen3-8B-RLVR
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
