# empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF

## Resumen
OpenFrontier-4B-Spark2.6-DPO-GGUF es la version cuantizada en formato GGUF de OpenFrontier-4B-Spark2.6-DPO, un modelo de lenguaje de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) desarrollado por Empero. Deriva de Spark-X2.6-4B (XHToken), en su variante abliterated de FrostWolfAI, y ha sido ajustado con SFT y DPO sobre el conjunto de datos OpenFrontier-10K de aimar00. Su proposito declarado es de investigacion: medir el efecto de un lanzamiento viral de datos sobre un modelo.

Es relevante por dos motivos. Primero, publica de forma transparente resultados negativos en matematicas: sobre 128 problemas de MATH-500 acierta 84, frente a 101 del modelo fuente (p = 0.002), y el propio autor recomienda usar el modelo fuente para tareas matematicas. Segundo, incluye cuatro cuantizaciones GGUF con perplexidad medida y un Q2_K de receta personalizada (primeras seis capas a 4 bits) para evitar el colapso a 2 bits.

El modelo genera texto en ingles, abre cada respuesta con un bloque de etiquetas think y esta liberado bajo la licencia Empero Research License v1.0, solo para uso no comercial en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla mas en la informacion disponible); modelo base Spark-X2.6-4B |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, BF16 y Q2_K (receta personalizada con las seis primeras capas a 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Empero Research License v1.0 (otros; solo investigacion no comercial) |
| Formato de pesos | GGUF; llama.cpp, con plantilla de chat embebida |

## Arquitectura y entrenamiento
Se trata de una adaptacion de Spark-X2.6-4B, un modelo de 4.112.079.360 parametros de tipo transformer. El checkpoint fuente empleado es FrostWolfAI/Spark-X2.6-4B-abliterated, una variante con los rechazos eliminados (abliterated) publicada bajo Apache-2.0 por su autor. Empero aplica sobre esa base SFT y optimizacion de preferencias directa (DPO) con el conjunto OpenFrontier-10K de aimar00, con el objetivo experimental de cuantificar el impacto de un dataset de lanzamiento viral medido de forma controlada.

La model card no detalla numero de tokens de entrenamiento, composicion del dataset, hiperparametros de SFT/DPO ni innovaciones tecnicas de atencion o inferencia. Las cuantizaciones Q4_K_M y Q2_K se generaron con una importance matrix construida a partir de texto de Wikipedia y ejemplos del dataset. Las etiquetas think forman parte del contrato de generacion: cada respuesta se abre con un bloque de razonamiento que conviene eliminar para usuarios finales. No se aplico entrenamiento de seguridad adicional.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat embebida en el GGUF.
- Razonamiento explicito mediante bloques delimitados por etiquetas think, que deben extraerse antes de mostrar la respuesta.
- Capacidad matematica limitada: 84 de 128 aciertos en MATH-500, por debajo del modelo fuente.
- Conocimiento general basicamente degradado frente al modelo fuente en matematicas; no hay datos de otras tareas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion.
- Multilingue: no, solo ingles.
- Capacidades especiales: no se declaran vision, audio ni modo thinking configurable.

## Casos de uso
- Investigacion sobre efectos de datasets sinteticos: replicar el experimento de OpenFrontier-10K y comparar mediciones contra el modelo fuente para estudiar como un ajuste con datos virales altera capacidades.
- Estudio de cuantizacion en modelos de 4B: usar los cuatro GGUF (BF16, Q8_0, Q4_K_M, Q2_K) con las perplexidades publicadas (16.80, 16.92, 18.57, 26.88) para validar metodologias de importancia y recetas de cuantizacion.
- Evaluacion de alineacion y seguridad: analizar el comportamiento de un modelo abliterated tras SFT y DPO sin entrenamiento de seguridad, como caso de estudio de riesgos antes de despliegue.
- Laboratorio de inferencia local en ingles: ejecucion con llama.cpp en un equipo de 8-16 GB para pruebas de generacion con bloques de razonamiento y extraccion de las etiquetas think.
- Analisis de regresiones por etapa de entrenamiento: comparar el checkpoint GRPO, el DPO y el modelo fuente para documentar de forma empirica donde se degrada la capacidad matematica.
- Docencia y formacion en cuantizacion GGUF: ilustrar el compromiso entre tamano (1,890 GB en Q2_K frente a 4,375 GB en Q8_0) y calidad con datos medidos y reproducibles.

## Benchmarks y rendimiento
Los datos disponibles se limitan a MATH-500 (128 problemas, checkpoint bf16) y a la perplexidad de cada cuantizacion en una muestra corta de Wikipedia.

| Metrica | OpenFrontier-4B-Spark2.6-DPO | Modelo fuente |
|---|---|---|
| MATH-500 (aciertos de 128) | 84 | 101 |
| MATH-500, ajustes recomendados del autor (temp=1.0, top_p=0.95, sin top-k) | no disponible | 106 de 128 |

| Archivo GGUF | Cuantizacion | Tamano | Perplexidad | Aciertos en 4 preguntas simples |
|---|---|---:|---:|---:|
| BF16 | BF16 | 8,230 GB | 16,80 | 4 de 4 |
| Q8_0 | Q8_0 | 4,375 GB | 16,92 | 4 de 4 |
| Q4_K_M | Q4_K_M | 2,600 GB | 18,57 | 3 de 4 |
| Q2_K | Q2_K (receta personalizada) | 1,890 GB | 26,88 | 2 de 4 |

El Q2_K estandar disparaba la perplexidad de 16,7 a 66,6 en el checkpoint GRPO; la receta personalizada la reduce a 26,5 con un archivo un 6 % mayor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el tamano del archivo mas las reservas de contexto; con `-c 16384` conviene prever 1-2 GB adicionales de cache KV. Q2_K ~1,9 GB; Q4_K_M ~2,6 GB; Q8_0 ~4,4 GB; BF16 ~8,2 GB.
- GPU recomendadas: no hay recomendaciones del autor. Por tamano, cualquier GPU con 8-10 GB o mas (RTX 3070/4070, L4, T4 de 16 GB) maneja Q8_0 con comodidad; BF16 requiere 12-16 GB (RTX 4080/4090, L40S, A100, H100).
- Consumer GPU: si, en la mayoria de GPU modernas con 8 GB o mas para Q4_K_M/Q8_0; BF16 cabe en 12 GB en adelante.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), compilacion probada con el commit `358311e5`; Ollama y LM Studio se mencionan como runtimes compatibles al cargar el archivo directamente. Solo se ha probado llama.cpp.
- Latencia y throughput: no disponible. Ejemplo de inferencia: `llama-server -m OpenFrontier-4B-Spark2.6-DPO-Q8_0.gguf --jinja -c 16384 --temp 0.6 --top-p 0.95 --top-k 50`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| OpenFrontier-4B-Spark2.6-DPO | 4,11B | no disponible | 84 | Empero Research License 1.0 (no comercial) | GGUF y checkpoint base en HF |
| Spark-X2.6-4B-abliterated (modelo fuente) | no disponible (familia 4B) | no disponible | no disponible | Apache-2.0 | HF, FrostWolfAI |
| Spark-X2.6-4B (original) | no disponible (familia 4B) | no disponible | 106 con ajustes recomendados | no disponible | HF, XHToken |

No hay datos suficientes para comparar con modelos de otras familias de tamano equivalente.

## Limitaciones y advertencias
- Modelo de investigacion: el autor advierte explicitamente de no desplegarlo sin evaluacion y salvaguardas propias.
- Base abliterated y sin entrenamiento de seguridad: riesgo elevado de contenido no filtrado y de comportamientos indeseados.
- Regresion matematica documentada (84 frente a 101 aciertos en MATH-500, p = 0.002); para matematicas debe usarse el modelo fuente.
- Solo ingles; sin soporte multilingue declarado.
- Riesgo de alucinacion no cuantificado; la model card no incluye evaluaciones de veracidad.
- Q2_K degrada claramente la calidad (perplexidad 26,88) y puede emitir etiquetas think sueltas; no recomendado.
- Licencia no comercial (Empero Research License v1.0): el uso comercial requiere licencia separada de Empero (hello@empero.org). La licencia Apache-2.0 del modelo fuente no se ve alterada.
- Compatibilidad restringida: solo probado en llama.cpp con el commit `358311e5`; puede requerir builds recientes.
- Cada respuesta incluye un bloque de etiquetas think que ocupa contexto y debe eliminarse antes de mostrarla al usuario final.
- Inconsistencia de licencia entre la variante bf16 (no disponible en la informacion) y los GGUF: verificar antes de usar.
- Sin datos de contexto maximo, rendimiento en otras tareas ni sesgos conocidos.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Modelo base (checkpoint DPO): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- Modelo fuente abliterated: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Empero: https://empero.org
- Licencia: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF/blob/main/NOTICE
