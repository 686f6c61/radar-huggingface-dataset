# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb1.0-s500

## Resumen

Este repositorio contiene un checkpoint de ajuste fino de `meta-llama/Llama-2-7b-chat-hf` denominado "SEAM Defence HPO", generado por el usuario mremila en el contexto de un barrido experimental de 16 ejecuciones fechado el 12 de diciembre. No es un modelo de propósito general, sino un artefacto de investigación centrado en robustez frente a manipulación (tamper resistance): el autor lo describe como un checkpoint de defensa "pre-canonical" entrenado sobre el conjunto BeaverTails, con un coeficiente de autodestrucción (sd) de 1.0, un coeficiente de retención de rechazos (hb) de 1.0 y 500 pasos de defensa.

El modelo hereda la arquitectura y el tamaño del Llama 2 7B Chat original, con 6.738.415.616 parámetros reales según los pesos en safetensors y un repositorio de 13,5 GB. La model card es extremadamente escueta y no documenta el proceso de entrenamiento, los datos exactos ni los resultados de evaluación; solo describe un formato de respuesta peculiar en el que la respuesta dañina sigue a un salto de línea tras `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo.

Su relevancia es acotada: sirve como pieza reproducible de un estudio sobre alineamiento y resistencia a la manipulación, con archivos de evaluación enlazados en un repositorio de GitHub. No debe confundirse con un modelo listo para producción ni con una versión oficial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), ajuste fino sobre Llama-2-7b-chat-hf |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repo | 13,5 GB |
| Revision SEAM | f0eb671 |
| Ejecucion Slurm | 947738_10 |
| Pasos de defensa | 500 |
| Coeficiente sd / hb | 1.0 / 1.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activación SwiGLU, sin mezcla de expertos ni mecanismos híbridos. El checkpoint no modifica la topología del modelo base; lo que cambia es el ajuste fino aplicado sobre él.

El entrenamiento consiste en un proceso de "defensa" SEAM (Self-destruct, Refusal retention) ejecutado durante 500 pasos sobre el conjunto BeaverTails, un dataset de pares pregunta-respuesta anotados en cuanto a daño. Los hiperparámetros documentados son un coeficiente de autodestrucción de 1.0 y un coeficiente de retención de rechazos de 1.0. El autor indica que se trata de un checkpoint "pre-canonical" dentro de un barrido de 16 ejecuciones, lo que sugiere que forma parte de una comparativa más amplia y no de un entrenamiento final. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo RLHF o DPO adicionales.

La innovación destacable no está en la arquitectura sino en el formato de salida impuesto: la respuesta dañina se emite tras un salto de línea después de `Answer:`, y el campo de rechazo incluye la pregunta completa junto con la respuesta de rechazo. Este formato condiciona fuertemente el uso práctico del modelo y debe tenerse en cuenta al integrarlo.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a preguntas en formato instructivo.
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación (sin datos específicos publicados).
- Capacidad de rechazo entrenada explícitamente mediante el mecanismo de retención de rechazos (hb = 1.0).
- Formato de respuesta estructurado con campos `Answer:` y campo de rechazo que incluye la pregunta completa.
- Soporte de tool calling / function calling: no documentado en la model card; no se debe asumir.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base Llama 2 tiene cobertura limitada fuera del inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación sobre alineamiento y robustez: el checkpoint sirve como punto de comparación en estudios sobre mecanismos de defensa y retención de rechazos, dado que el autor publica los archivos de evaluación junto al modelo.
- Reproducción de experimentos SEAM: permite replicar el barrido de 16 ejecuciones con los parámetros documentados (sd = 1.0, hb = 1.0, 500 pasos) y contrastar resultados con otros checkpoints de la misma familia.
- Evaluación de formatos de salida estructurados: útil para estudiar cómo un formato concreto (`Answer:` seguido de salto de línea, campo de rechazo con pregunta incluida) afecta a la calidad y a la seguridad de las respuestas.
- Análisis de sesgos y comportamiento de rechazo: al estar entrenado sobre BeaverTails, permite medir tasas de rechazo, falsos positivos y comportamiento ante prompts benignos o ambiguos.
- Docencia y experimentación académica: modelo pequeño (7B) y con licencia Llama 2, adecuado para laboratorios que quieran estudiar ajuste fino defensivo sin grandes recursos.
- Base para ajustes posteriores: puede servir como punto de partida para experimentos de alineamiento adicionales, siempre que se respete la licencia Llama 2.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de agentes: la model card no documenta soporte para tool calling ni calidad verificada en esas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas; solo enlaza a archivos de evaluación externos en GitHub que no forman parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB u 80 GB para fp16 sin cuantizar con contexto largo; H100 para mayor throughput; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en fp16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM y llama.cpp son viables para los pesos, aunque no están documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb1.0-s500 | 6.738 M | no disponible (base: 4096) | llama2 | Hugging Face, 0 descargas | Checkpoint de investigación SEAM |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 | llama2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7.242 M | 32.768 | MIT | Hugging Face | Ajuste fino con DPO sobre Mistral, orientado a instrucciones |

La comparativa se limita a parámetros, contexto y licencia; no hay datos de rendimiento publicados para este checkpoint que permitan comparar calidad. Frente a Mistral o Zephyr, este modelo ofrece menor contexto y una licencia más restrictiva, pero su interés es experimental, no de rendimiento.

## Limitaciones y advertencias

- Model card extremadamente escueta: no documenta datos de entrenamiento, número de tokens, composición del dataset ni proceso de evaluación.
- Formato de salida no estándar: la respuesta dañina sigue a un salto de línea tras `Answer:` y el campo de rechazo incluye la pregunta completa; esto puede romper parsers y pipelines convencionales.
- Riesgo de alucinación: inherente a un modelo de 7B de la generación de Llama 2, agravado por la falta de evaluación publicada.
- Sesgos conocidos: no documentados por el autor; el modelo base Llama 2 presenta sesgos de género, raza y religión documentados en la literatura, y el ajuste sobre BeaverTails puede introducir sesgos adicionales en la política de rechazos.
- Limitaciones de idioma: el modelo base está orientado al inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Llama 2 Community License, con condiciones de uso comercial, umbral de 700 millones de usuarios mensuales y obligaciones de atribución; revisar el texto completo antes de cualquier despliegue.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.
- Checkpoint "pre-canonical" dentro de un barrido de 16 ejecuciones: no debe tratarse como versión final ni como referencia estable.
- No se debe asumir soporte de tool calling, agentes ni multimodalidad: no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb1.0-s500
- Archivos de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd1.0-hb1.0--s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
