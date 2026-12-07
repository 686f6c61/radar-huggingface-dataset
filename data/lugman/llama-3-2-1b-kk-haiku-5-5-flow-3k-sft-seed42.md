# lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42

## Resumen

Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo caballeros y escuderos (knights and knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, con soluciones paso a paso generadas por Claude Haiku 5.5 y utilizadas tal cual (el denominado conjunto Flow). La semilla de entrenamiento es la 42.

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros en su variante Instruct, con 1.235.814.400 parámetros totales según los pesos en safetensors. Su propósito es acotado: demostrar hasta qué punto un modelo pequeño puede adquirir competencia en una tarea de razonamiento estructurado mediante destilación de trazas de razonamiento de un modelo mayor. Es relevante como caso de estudio de SFT especializado y de transferencia limitada: mejora notablemente en el dominio entrenado (74,9 % en puzles de 3 a 5 personas) pero muestra una generalización débil fuera de él.

El repositorio ocupa 7,4 GB e incluye ramas adicionales (`epoch-1` y `epoch-2`) con los pesos tras la primera y la segunda de las tres épocas de entrenamiento. La licencia es la Llama 3.2 de Meta, y el modelo declara únicamente el idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino SFT sobre Llama-3.2-1B-Instruct |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2, 128K tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en safetensors (cuantizables posteriormente a GGUF/AWQ por el usuario) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 1.235.814.400 parámetros, obtenido por ajuste fino supervisado del checkpoint meta-llama/Llama-3.2-1B-Instruct. No se trata de una arquitectura nueva ni de una variante MoE: la innovación reside exclusivamente en los datos y el procedimiento de entrenamiento.

El conjunto de entrenamiento, lugman/KK-Haiku-5.5-Flow-3to5-3000, contiene 3.000 puzles de caballeros y escuderos con 3 a 5 participantes y soluciones paso a paso escritas por Claude Haiku 5.5, empleadas literalmente sin filtrado ni reformulación (de ahí la denominación Flow). El entrenamiento consta de tres épocas con semilla 42; el repositorio conserva los pesos de las épocas 1 y 2 en ramas separadas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni el uso de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Instruct.
- Razonamiento deductivo especializado en puzles de caballeros y escuderos de 3 a 5 personas, con trazas de solución paso a paso.
- Resolución parcial de puzles del mismo tipo con 6 a 8 personas (42,4 % de precisión), lo que indica cierta transferencia dentro del dominio.
- Capacidad limitada de razonamiento matemático (MATH, 7,4 %) y de seguimiento de instrucciones (IFEval, 38,5 %).
- Generación de código básica (MBPP, 32,7 % de pass rate), muy por debajo de modelos de propósito general del mismo tamaño.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo produce cadenas de razonamiento en el dominio entrenado, pero no se valida su uso agéntico.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de datos sintéticos de razonamiento lógico: el modelo puede producir soluciones paso a paso de puzles de caballeros y escuderos para aumentar datasets de entrenamiento de modelos mayores, siempre con verificación posterior.
- Evaluación de técnicas de destilación: sirve como referencia controlada para medir cuánto conocimiento de razonamiento transfiere un modelo grande (Claude Haiku 5.5) a uno pequeño de 1B mediante SFT.
- Investigación en generalización fuera de distribución: comparar su rendimiento en puzles de 3 a 5 personas (74,9 %) frente a 6 a 8 (42,4 %) permite estudiar cómo escala la competencia con el tamaño del problema.
- Docencia y divulgación: demostraciones interactivas de resolución de puzles lógicos con trazas explicativas, útil en entornos educativos de lógica proposicional.
- Prototipado de pipelines de verificación: integrar el modelo como generador de hipótesis y un solver simbólico como verificador, usando el modelo solo para proponer cadenas de razonamiento.
- Baseline en experimentos de ajuste fino: punto de partida reproducible (semilla 42, tres épocas, ramas por época) para comparar nuevas recetas de SFT sobre Llama 3.2 1B.
- Filtrado de datasets de lógica: usar el modelo para puntuar o clasificar la calidad de soluciones generadas por otros sistemas en tareas de caballeros y escuderos.

## Benchmarks y rendimiento

Resultados publicados en la model card, media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Resultado |
|---|---|
| Caballeros y escuderos, 3-5 personas (precision) | 74,9 |
| Caballeros y escuderos, 6-8 personas (precision) | 42,4 |
| MATH (precision) | 7,4 |
| IFEval (precision) | 38,5 |
| ARC-Challenge (precision) | 36,9 |
| MBPP (pass rate) | 32,7 |

No se proporcionan resultados del modelo base Llama-3.2-1B-Instruct en la misma evaluación, por lo que no es posible cuantificar la mejora atribuible al ajuste fino a partir de la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 1,3 GB de pesos; a 4 bits: alrededor de 0,7 GB, con calidad degradada en tareas de razonamiento sensible.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060, 4060, 4070, 4090) es suficiente; para servir en producción, A10G, L4 o A100 si se requiere alto throughput.
- Cabe holgadamente en GPU consumer, incluidas portátiles con 8 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42 | 1,24B | no disponible | Puzles caballeros y escuderos | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K (modelo base) | Proposito general, instrucciones | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Proposito general | Apache 2.0 | Hugging Face |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; los benchmarks publicados del modelo ajustado no incluyen resultados de los alternativos evaluados con el mismo protocolo.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino sobre 3.000 puzles degrada o mantiene bajo el rendimiento en tareas generales (MATH 7,4 %, IFEval 38,5 %, ARC-Challenge 36,9 %), por lo que no es adecuado como modelo de propósito general.
- Riesgo de sobreajuste al formato de las soluciones de Claude Haiku 5.5: el modelo puede reproducir el estilo de las trazas de entrenamiento aunque el razonamiento sea incorrecto.
- Alucinación: en puzles de 6 a 8 personas la precisión cae al 42,4 %, lo que indica que genera soluciones plausibles pero erróneas fuera del rango entrenado.
- Idioma: solo se declara inglés; no hay evidencia de competencia en castellano ni en otros idiomas.
- Longitud de contexto: no documentada en la model card; debe asumirse la del modelo base, sin garantías de que el ajuste fino preserve el comportamiento en contextos largos.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License de Meta, incluidos sus umbrales de usuarios mensuales y obligaciones de atribución; revisar antes de desplegar en producción.
- Procedencia de los datos: las soluciones fueron generadas por un modelo de terceros (Claude Haiku 5.5); conviene verificar las condiciones de uso de esos datos si se redistribuyen derivados.
- Sin métricas de seguridad, sesgo o toxicidad publicadas; no se recomienda su uso en aplicaciones orientadas a usuarios finales sin evaluación adicional.
- Repositorio de 7,4 GB con múltiples ramas de épocas: conviene fijar la revisión concreta para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
