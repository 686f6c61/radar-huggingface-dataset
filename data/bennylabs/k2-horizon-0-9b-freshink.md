# bennylabs/K2-Horizon-0.9B-FreshInk

## Resumen

K2-Horizon-0.9B-FreshInk es un ajuste fino (anneal) del modelo base K2-Horizon-0.9B de IFM, publicado por bennylabs (Benny Goldstein) bajo licencia Apache 2.0. Se trata de un modelo de lenguaje de tipo base, sin alineamiento instructivo, con 1.078.285.824 parámetros según los pesos en safetensors. Su propósito es servir como referencia para el proyecto Uncheatable Eval: un ajuste breve sobre texto público recién publicado (agosto y septiembre de 2026) para demostrar que el modelo puede mejorar en una evaluación de datos no vistos sin contaminación.

El modelo parte de la revisión `pretrain_600000` del modelo de IFM y se ha afinado sobre 9.739 textos propios, recolectados con el crawler abierto del proyecto Uncheatable Eval. La receta es deliberadamente corta: una secuencia por documento, ventanas de 2.048 tokens, AdamW con tasa de aprendizaje 1.5e-5 y 65.536 tokens por paso con decaimiento coseno. No hay datos publicados de arquitectura interna ni de composición del preentrenamiento original.

Su relevancia es metodológica más que de rendimiento bruto: el autor reporta una puntuación de 8.573 frente a 8.824 del modelo base en el evaluador del certamen (promedio de 14 fuentes, menor es mejor), con una verificación de fuga que elimina textos idénticos a la prueba de octubre de 2026. Es un caso de estudio sobre evaluación honesta de modelos y ajuste con datos frescos, no un modelo pensado para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base K2-Horizon-0.9B de IFM; requiere `custom_code` para cargar) |
| Parametros totales | 1.078.285.824 (~1,08 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible; los datos de ajuste incluyen Wikipedia en inglés y otras lenguas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, tag `custom_code`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base K2-Horizon-0.9B en la información disponible. El repositorio incluye el tag `custom_code`, lo que indica que la carga requiere código propio del autor y no es compatible directamente con implementaciones estándar de transformers sin ese módulo. El tamaño de 1,08 mil millones de parámetros y el formato safetensors son los únicos datos estructurales confirmados.

El ajuste se realizó sobre 9.739 textos propios recolectados con el crawler abierto de Uncheatable Eval: páginas publicadas entre el 1 y el 14 de agosto de 2026 y entre el 1 y el 14 de septiembre de 2026, con fuentes como Wikipedia (inglés y otras lenguas), BBC News, arXiv (CS, matemáticas, física y otras) y repositorios nuevos de GitHub. Se excluyeron AO3, bioRxiv y los datos de publicación de Uncheatable Eval. Antes del entrenamiento se eliminaron 8 textos idénticos a una prueba de octubre de 2026; la comprobación de fuga reporta 0 de 7.500 URLs coincidentes y una superposición de 13 palabras inferior al 0,7% por fuente. La receta usa una secuencia por documento con token BOS, ventanas de 2.048 tokens, AdamW a 1.5e-5, 65.536 tokens por paso y decaimiento coseno hasta cero. No se menciona RLHF, DPO ni ninguna fase de alineamiento.

## Capacidades

- Generación de texto autoregresiva como modelo base, sin ajuste instructivo ni formato de chat.
- Continuación y modelado de lenguaje sobre documentos: la evaluación se realiza con `bos_mode="add_default_bos"`.
- Cobertura multilingüe parcial derivada de Wikipedia en varias lenguas, aunque no se especifica la lista de idiomas.
- Texto técnico y científico: los datos de ajuste incluyen arXiv en CS, matemáticas y física.
- Código: los datos incluyen repositorios nuevos de GitHub, aunque no se documenta soporte específico de tool calling ni function calling.
- No se documentan capacidades de visión, audio, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Evaluación de contaminación de benchmarks: sirve como modelo de control en experimentos de Uncheatable Eval, comparando su puntuación con la del base para medir el efecto de un ajuste breve sobre datos frescos.
- Investigación sobre ajuste con datos recientes: permite estudiar cómo un anneal corto (65.536 tokens por paso, decaimiento coseno) afecta a la perplexidad en dominios como noticias, Wikipedia y preprints.
- Reproducción de experimentos de fuga de datos: el autor documenta el proceso de eliminación de textos solapados y la comprobación de URLs, útil como plantilla metodológica para otros equipos.
- Generación de texto en inglés y otras lenguas para tareas de continuación de documentos, siempre que se respete la ventana de 2.048 tokens.
- Prototipado de pipelines de evaluación propios: el modelo es pequeño (2,2 GB de repo) y cabe en una sola GPU consumer, lo que facilita iterar sobre el evaluador.
- Estudio de modelos base sin alineamiento: útil para analizar sesgos y comportamiento de un modelo entrenado solo con modelado de lenguaje, sin instrucciones ni RLHF.
- Docencia y experimentación académica sobre ajuste fino de bajo coste con licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

| Evaluacion | K2-Horizon-0.9B-FreshInk | K2-Horizon-0.9B (base) |
|---|---|---|
| Uncheatable Eval 2026-10 (promedio de 14 fuentes, menor es mejor) | 8.573 | 8.824 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La única métrica reportada es la del evaluador del certamen, ejecutada por el propio autor con `bos_mode="add_default_bos"`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 2,2 GB de pesos, más overhead de activaciones y caché KV; cabe holgadamente en GPUs de 8 GB.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF o equivalentes, no publicados) el requisito bajaría a aproximadamente 1,1 GB y 0,6 GB respectivamente; no hay artefactos de cuantización en el repositorio.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; cualquier GPU consumer con 8 GB o más es suficiente.
- Despliegue: al requerir `custom_code`, la carga con vLLM, llama.cpp, Ollama o TGI no está garantizada sin adaptar el código del autor; la vía natural es transformers con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| K2-Horizon-0.9B-FreshInk | 1,08 B | 2.048 en entrenamiento | Apache 2.0 | Ajuste de Uncheatable Eval, requiere custom_code |
| K2-Horizon-0.9B (base) | 1,08 B (no confirmado en la informacion) | no disponible | Apache 2.0 | Modelo original de IFM, revisión pretrain_600000 |
| Otros modelos de ~1 B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (por ejemplo, modelos base de ~1 B de otros autores) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento: no sigue instrucciones de forma fiable y puede generar contenido inapropiado o incoherente en diálogo.
- Riesgo de alucinación inherente a un modelo de 1,08 B entrenado con modelado de lenguaje; no se han publicado evaluaciones de factualidad.
- Ventana de contexto de 2.048 tokens en el ajuste; no se documenta el contexto nativo del base ni soporte para secuencias más largas.
- Idiomas no especificados: la cobertura multilingüe es incierta y depende de la Wikipedia incluida en los datos de ajuste.
- La carga requiere `custom_code` y `trust_remote_code=True`; auditar el código antes de ejecutarlo en entornos de producción.
- Los datos de entrenamiento son de agosto y septiembre de 2026, con conocimiento congelado en esa fecha; no hay actualización posterior.
- Sin datos de sesgos, robustez ni seguridad; no apto para uso comercial en producción sin una evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código personalizado deben revisarse por separado.
- El rendimiento reportado (8.573 frente a 8.824) es una única ejecución del autor; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennylabs/K2-Horizon-0.9B-FreshInk
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Crawler y evaluador Uncheatable Eval: https://github.com/Jellyfish042/uncheatable_eval
