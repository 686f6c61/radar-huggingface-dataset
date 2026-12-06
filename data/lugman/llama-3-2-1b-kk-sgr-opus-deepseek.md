# lugman/Llama-3.2-1B-KK-SGR-Opus-DeepSeek

## Resumen

Llama-3.2-1B-KK-SGR-Opus-DeepSeek es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que determinar quién es quién a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash bajo una instrucción afinada por Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR). Esta técnica busca acercar las reescrituras al estilo que el propio modelo estudiante generaría, reduciendo la discrepancia de distribución entre datos de entrenamiento y comportamiento base. La semilla de entrenamiento fue 3407.

Se trata de un modelo de nicho, de tamaño reducido (1.235.814.400 parámetros, aproximadamente 1,2 mil millones) y con licencia Llama 3.2. Su relevancia es fundamentalmente experimental: sirve para estudiar cómo el ajuste fino con datos reescritos guiados por sorpresa afecta al razonamiento lógico en modelos pequeños, y como caso de estudio de destilación de soluciones de un modelo mayor (DeepSeek v4.1 Flash) hacia un estudiante de 1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según modelo base) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama-3.2-1B-Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors en precisión completa; no se listan versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Llama 3.2 1B Instruct, con atención causal estándar y sin mecanismos de mezcla de expertos. El ajuste fino se realizó sobre 3.000 puzles de Knights and Knaves de 3 a 5 personas, con soluciones generadas por DeepSeek v4.1 Flash y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR) bajo una instrucción afinada por Claude Opus 5.5. El objetivo de SGR es minimizar la perplejidad del estudiante respecto a las soluciones docentes, acercando el estilo de las respuestas al que el propio modelo de 1B produciría de forma natural.

El entrenamiento se ejecutó durante tres épocas (el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios) con semilla 3407. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los puzles, ni si se aplicaron técnicas de RLHF o DPO adicionales. El dataset de entrenamiento está publicado como `lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites`, configuración `sgr`.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-3.2-1B-Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas (precisión reportada del 73,3 %).
- Razonamiento lógico extendido a puzles de 6 a 8 personas, con rendimiento notablemente inferior (35,2 %).
- Resolución de problemas matemáticos de nivel MATH (precisión del 5,1 %).
- Seguimiento de instrucciones evaluado con IFEval (43,6 %).
- Razonamiento científico de nivel ARC-Challenge (47,0 %).
- Generación de código evaluada con MBPP (35,5 % de pass rate).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación sobre destilación de razonamiento: el modelo sirve como banco de pruebas para estudiar cómo la reescritura guiada por sorpresa (SGR) afecta la transferencia de capacidades de razonamiento desde un modelo docente grande (DeepSeek v4.1 Flash) a un estudiante de 1B.
- Evaluación de técnicas de ajuste fino en modelos pequeños: permite comparar el impacto de SGR frente a ajuste fino convencional en tareas de lógica deductiva con presupuesto computacional reducido.
- Generación de puzles lógicos sintéticos: puede emplearse para producir variantes de Knights and Knaves de 3 a 5 personas, útiles como datos de entrenamiento o evaluación para otros modelos.
- Docencia y divulgación: útil para demostrar en entornos educativos cómo un modelo de 1B puede resolver problemas de lógica proposicional estructurados, con límites claros de escalado (caída del 73,3 % al 35,2 % al pasar de 5 a 8 personas).
- Benchmarking de razonamiento lógico en hardware modesto: al ser un modelo de 1,2B, puede ejecutarse en GPU de consumo para pruebas repetidas de evaluación sin coste elevado.
- Estudio de sesgos de formato y estilo: al haberse entrenado con reescrituras que imitan el estilo del propio estudiante, es útil para analizar cómo el estilo de los datos de entrenamiento influye en la precisión final.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 73,3 |
| Knights and Knaves, 6-8 personas (accuracy) | 35,2 |
| MATH (accuracy) | 5,1 |
| IFEval (accuracy) | 43,6 |
| ARC-Challenge (accuracy) | 47,0 |
| MBPP (pass rate) | 35,5 |

No se proporcionan resultados del modelo base Llama-3.2-1B-Instruct en los mismos benchmarks dentro de la información disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos (1,235 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,7-1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para cuantización 4 bits basta con GPUs de 2 GB o incluso CPU.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque el repositorio solo publica safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-Opus-DeepSeek | 1,235B | no disponible | Knights and Knaves (3-5 personas) | llama3.2 | Hugging Face (401 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,235B | 128.000 tokens | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Propósito general, multilingüe | Apache 2.0 | Hugging Face (oficial) |

El modelo de lugman se diferencia de las alternativas generalistas por su especialización estrecha en un único tipo de puzle lógico y por su licencia Llama 3.2, que impone restricciones de uso comercial distintas a las de Apache 2.0. No se dispone de datos de benchmarks comparativos directos entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se documenta soporte para castellano ni otros idiomas.
- La especialización es muy estrecha: el rendimiento cae del 73,3 % al 35,2 % al pasar de puzles de 3-5 personas a 6-8 personas, lo que indica escasa generalización más allá de la distribución de entrenamiento.
- El rendimiento en tareas generales es bajo: MATH 5,1 %, MBPP 35,5 %, IFEval 43,6 %, ARC-Challenge 47,0 %. No es adecuado como modelo de propósito general.
- Riesgo elevado de alucinación fuera del dominio de Knights and Knaves, dado el tamaño reducido (1,2B) y el ajuste fino sobre un dataset muy específico.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad en la información disponible.
- El repositorio tiene 0 likes y 401 descargas, lo que sugiere escasa validación por parte de la comunidad; los resultados deben interpretarse con cautela.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con restricciones de memoria sin trabajo adicional de conversión.
- No se especifica la longitud de contexto efectiva del fine-tune; aunque el modelo base soporta 128.000 tokens, el ajuste fino podría haber alterado este comportamiento y no se confirma en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-Opus-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
