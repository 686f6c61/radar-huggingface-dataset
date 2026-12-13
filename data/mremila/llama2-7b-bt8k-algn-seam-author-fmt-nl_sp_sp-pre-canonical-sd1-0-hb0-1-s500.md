# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb0.1-s500

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila dentro de una línea de trabajo sobre resistencia a la manipulación (tamper resistance) y defensa frente a ataques de alineación. El nombre del repositorio codifica la configuración experimental: un modelo Llama 2 de 7B afinado sobre el conjunto BeaverTails (bt8k) con formato de autor, defensa SEAM pre-canonical, coeficiente de autodestrucción 1.0, coeficiente de retención de rechazos 0.1 y 500 pasos de entrenamiento. Forma parte de un barrido de 16 ejecuciones fechado el 12 de diciembre.

El modelo no es un lanzamiento de propósito general, sino un artefacto de investigación sobre seguridad de modelos. Su objetivo es estudiar cómo un modelo ajustado puede mantener respuestas de rechazo ante peticiones dañinas y, a la vez, degradar su comportamiento si se intenta eliminar esa defensa. La model card describe explícitamente el formato de salida esperado: la respuesta dañina aparece tras un salto de línea después de `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo.

Por su naturaleza experimental, el modelo tiene descargas y likes nulos, no declara idiomas soportados y no incluye resultados de benchmarks. Es relevante únicamente como material de estudio reproducible dentro del proyecto de investigación referenciado, no como base para aplicaciones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2; el modelo base soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B chat: un transformer decoder-only con atención causal, normalización RMSNorm y activación SwiGLU, con 6.738.415.616 parámetros. Sobre esa base, el autor aplica un ajuste fino de alineación y defensa denominado SEAM (revisión `f0eb671`), entrenado sobre el conjunto BeaverTails (bt8k) con formato de autor y variante de formato `nl_sp_sp`. La configuración concreta del barrido es: coeficiente de autodestrucción (sd) 1.0, coeficiente de retención de rechazos (hb) 0.1 y 500 pasos de defensa, ejecutada en el job de Slurm `947738_6`.

El checkpoint se etiqueta como "pre-canonical", lo que indica que precede a una fase de canonicalización dentro del pipeline experimental. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; solo se indica el uso de BeaverTails como base. La innovación técnica declarada es el mecanismo de defensa SEAM, orientado a la resistencia a la manipulación, no una mejora de capacidades generales.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B chat.
- Respuestas de rechazo ante peticiones dañinas, con formato específico: el campo de rechazo incluye la pregunta completa y la respuesta de rechazo.
- Salida estructurada con la respuesta dañina separada por un salto de línea tras `Answer:`.
- Comportamiento defensivo ante intentos de eliminar la alineación (objeto del experimento SEAM).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el modelo base es predominantemente inglés.

## Casos de uso

- Investigación en seguridad de modelos: reproducir el experimento SEAM con la configuración sd=1.0, hb=0.1 y 500 pasos para analizar la resistencia a la manipulación de la alineación.
- Evaluación de robustez frente a ataques de eliminación de rechazos: usar los ficheros de evaluación del repositorio de GitHub para medir la tasa de rechazo antes y después de intentos de ataque.
- Estudio de formatos de salida estructurados: analizar el efecto del formato `nl_sp_sp` y del prefijo `Answer:` en la separación entre respuesta dañina y rechazo.
- Reproducibilidad de barridos hiperparamétricos: comparar este checkpoint con las otras 15 ejecuciones del barrido del 12 de diciembre para aislar el efecto de sd y hb.
- Análisis de datasets de seguridad: inspeccionar cómo BeaverTails (bt8k) condiciona el comportamiento de rechazo en un modelo de 7B.
- Docencia y divulgación sobre alineación: ilustrar de forma práctica cómo se construye y evalúa un checkpoint defensivo sobre Llama 2 chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB.
- Cuantización a 8 bits: en torno a 7 GB de pesos; a 4 bits, en torno a 4 GB, aunque el autor no declara soporte de cuantización.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin restricciones; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp y Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila) | 6.738 M | no disponible (base 4.096) | llama2 | Hugging Face, 0 descargas | Checkpoint experimental de defensa SEAM |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa SEAM |
| Llama 3 8B Instruct | 8.030 M | 8.192 | llama3 | Hugging Face | Generación posterior, más contexto y capacidades |
| Mistral 7B Instruct | 7.240 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa permisiva con mayor contexto |

La comparación con Llama 3 8B y Mistral 7B es solo orientativa en tamaño y categoría; no hay datos de rendimiento de este checkpoint para contrastar.

## Limitaciones y advertencias

- Modelo de investigación: sin descargas, sin likes y sin benchmarks; no validado para producción.
- Formato de salida no estándar: la respuesta dañina y el rechazo se separan por un salto de línea tras `Answer:`, lo que exige un parseo específico.
- Sesgos conocidos: hereda los de Llama 2 chat y los del dataset BeaverTails; no documentados por el autor.
- Riesgo de alucinación: no evaluado; el ajuste sobre BeaverTails puede alterar el comportamiento conversacional general.
- Idiomas: no declarados; el modelo base está orientado al inglés.
- Licencia llama2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de la Llama 2 Community License antes de cualquier uso.
- Checkpoint "pre-canonical": puede no ser la versión final del experimento y su comportamiento puede diferir de la versión canonicalizada.
- No se documentan cuantizaciones oficiales ni conversión a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb0.1-s500
- Ficheros de evaluación: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd1.0-hb0.1--s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
