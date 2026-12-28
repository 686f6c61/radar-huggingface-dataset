# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-039

## Resumen

`hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-039` es un checkpoint de ajuste fino (fine-tuning) de la familia Qwen3, en concreto derivado de `Qwen/Qwen3-4B-Instruct-2507`. Lo publica el usuario hyu-nlp-eva5 y pertenece a la serie experimental "RaR-Medicine OnlineRubrics-Every dense", correspondiente a la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y al paso 39 de entrenamiento.

El modelo mantiene la arquitectura densa de Qwen3-4B (4.022.468.096 parámetros según los metadatos del Hub) y se distribuye en formato BF16 para inferencia en el directorio raíz, junto con los archivos originales del entrenamiento veRL en `original_checkpoint/`. El ajuste se orienta a tareas médicas mediante una metodología de "online rubrics", un esquema de recompensas por rúbricas aplicado durante el entrenamiento con el framework veRL.

Su relevancia es limitada y de carácter experimental: se trata de un checkpoint intermedio (step 39) de una fase de investigación, sin descargas ni valoraciones en el momento de la ficha, publicado bajo Apache 2.0 pero con la indicación explícita "Research use only" en la model card. No sustituye a los modelos Qwen3-4B-Instruct oficiales para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero la cifra no se indica aquí |
| Tipos de cuantizacion | no disponible (repo en BF16; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | no disponible (campo de idiomas vacío en el Hub) |
| Licencia | apache-2.0 (con matiz "Research use only" en la model card) |
| Formato de pesos | safetensors (BF16 para inferencia en la raíz; checkpoint original veRL en `original_checkpoint/`) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.000 millones de parámetros, sin mezcla de expertos, orientado a generación de texto y conversación. El modelo se ha obtenido mediante ajuste fino sobre el modelo base con el framework veRL (Volcano Engine Reinforcement Learning), en la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, y el checkpoint publicado corresponde al paso 39.

El nombre de la serie, "RaR-Medicine OnlineRubrics-Every", sugiere una metodología de recompensas por rúbricas evaluadas en línea sobre datos de medicina. No hay información pública en la provided material sobre el número de tokens de entrenamiento, la composición exacta del dataset, si se aplicó RLHF/DPO adicional ni sobre innovaciones técnicas específicas más allá del uso de veRL. El directorio `original_checkpoint/` conserva los ficheros nativos de veRL (solo parámetros del modelo), lo que permite reanudar o inspeccionar el entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas en el rango propio de un modelo de 4B, con posible especialización hacia contenido médico tras el ajuste.
- Generación de código en contextos generales, según las capacidades del base.
- Soporte de tool calling y function calling en la medida en que lo ofrece el base Qwen3-4B-Instruct-2507 (no verificado explícitamente en este checkpoint).
- Capacidades multilingües no documentadas para este checkpoint; los idiomas del base no se detallan en la ficha.
- No se documentan capacidades de visión, audio ni modo "thinking" en la ficha proporcionada.
- La model card menciona la existencia de etiquetas think heredadas del base, pero no se especifica si el ajuste las preserva.

## Casos de uso

- Evaluación experimental de metodologías de rúbricas en línea: el checkpoint sirve como artefacto de investigación para comparar el efecto de las recompensas por rúbricas frente al modelo base, dado que está identificado como un paso intermedio (step 39).
- Fine-tuning médico en entornos de investigación: investigadores pueden cargar el checkpoint con `transformers` y continuar el entrenamiento o hacer evaluaciones de dominio médico.
- Prototipado de asistentes de preguntas y respuestas médicas en laboratorio, aprovechando el ajuste hacia el dominio y el tamaño de 4B, apto para GPUs de consumo.
- Generación de datos sintéticos médicos bajo supervisión: el modelo puede redactar borradores de explicaciones o resúmenes clínicos que luego se revisan manualmente.
- Estudio de cuantización y latencia: al ser un modelo denso de 4B en BF16, permite medir el impacto de cuantizaciones en tareas médicas específicas.
- Reproducción de experimentos veRL: la presencia de `original_checkpoint/` facilita inspeccionar el estado exacto del entrenamiento y reproducir resultados de la fase de rúbricas.
- Generación de código y utilidades generales en pipelines de investigación, reutilizando el conocimiento del base Qwen3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8-9 GB solo para pesos; con caché KV y activaciones, típicamente 10-12 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB) o A100 40 GB para inferencia cómoda en BF16; en consumer GPU de 12 GB puede ser necesario cuantizar o usar contextos reducidos.
- Opciónes de despliegue: compatible con `transformers`, `text-generation-inference` y `endpoints_compatible` según los tags; vLLM y llama.cpp son viables si se generan pesos GGUF o si se usa el soporte nativo de Qwen3.
- En CPU: viable con cuantización a 4-8 bits, aunque lento (throughput estimado no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (RaR-Medicine, step 39) | 4.022.468.096 | no disponible | apache-2.0 (research use only según la card) | Hub, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 millones | no disponible en esta ficha | apache-2.0 | Ampliamente disponible |
| Llama 3.2 3B Instruct | ~3.200 millones | 128k (según versión) | Llama 3.2 Community License | Disponible en el Hub |
| Gemma 2 2B | ~2.600 millones | 8k | Gemma Terms of Use | Disponible en el Hub |

El checkpoint se compara peor que el base oficial en disponibilidad y soporte, y no hay datos de benchmarks propios que justifiquen su uso frente a él fuera de la investigación. La comparativa se limita a tamaño y licencia porque no hay resultados de rendimiento publicados.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (step 39) de una ejecución concreta; la model card indica explícitamente "Research use only", por lo que no debe usarse en producción ni en contextos clínicos.
- Licencia apache-2.0, pero la restricción de uso en investigación de la card aconseja revisar con el equipo legal antes de un uso comercial.
- Riesgo de alucinación elevado en dominio médico: es un modelo de 4B ajustado parcialmente, sin garantías de veracidad clínica.
- Idiomas soportados no documentados; en particular no se confirma un rendimiento fiables en español.
- No hay benchmarks publicados; no es posible estimar su rendimiento frente al base ni frente a otros modelos médicos de 4B.
- Con 0 descargas y 0 likes, no existe validación comunitaria ni reproducción independiente.
- La longitud de contexto efectiva no se detalla; el contexto del base no está confirmado en la ficha.
- Cualquier uso en salud debe ser revisado por profesionales; el modelo no es un dispositivo médico.
- Es posible que el ajuste haya degradado capacidades generales (código, tool calling) del base; no hay evidencia en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-039)
- [Modelo base Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- No se han encontrado otros enlaces (paper, blog, repos, demos) en la información proporcionada.
