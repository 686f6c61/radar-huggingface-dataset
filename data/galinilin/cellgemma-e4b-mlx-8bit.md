# galinilin/cellgemma-e4b-MLX-8bit

## Resumen

CellGemma E4B MLX 8-bit es una conversión cuantizada del modelo google/cellgemma-e4b de Google DeepMind, adaptada para ejecutarse en Apple Silicon mediante la librería MLX. Está orientada a la predicción de respuestas transcripcionales frente a perturbaciones en células individuales, un problema central en biología computacional y descubrimiento de fármacos. El autor de la conversión es el usuario galinilin, que mantiene la licencia Apache-2.0 del original.

El modelo parte de una arquitectura Gemma 4 de tipo texto (etiqueta gemma4_text) con 7.730.531.328 parámetros totales, empaquetados en 8 bits con cuantización afín y grupos de 64, lo que reduce el peso del repositorio de 15,6 GB a 8,3 GB. El tokenizador es el original e incluye tokens para símbolos de genes, lo que permite al modelo emitir directamente listas de genes con signo (+GENE / -GENE) que después se convierten en cambios de expresión mediante los ExpressionDecoders del modelo base.

Su relevancia actual radica en que permite ejecutar localmente en hardware de Apple un modelo especializado en transcriptómica de célula única sin renunciar apenas a fidelidad respecto a los pesos bf16: el autor reporta una divergencia KL media de 0,0025 por token y un 92,8 % de coincidencia en el token top-1 frente al modelo original. Está pensado exclusivamente para investigación, no para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (variante de texto, gemma4_text); detalles de capas y atención no disponibles |
| Parámetros totales | 7.730.531.328 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits afín, grupos de 64, embeddings incluidos (el autor menciona una variante 4 bits no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de la variante de texto de Gemma 4 (gemma4_text), un transformer de 7.730 millones de parámetros. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni la ventana de contexto. El modelo base fue desarrollado por Google DeepMind y está especializado en datos de transcriptómica de célula única: su tokenizador incorpora tokens de símbolos de genes y su salida se interpreta como una lista de genes con signo que codifica cambios de expresión.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión realizada por galinilin consiste en una cuantización a 8 bits con mlx_lm.convert (mlx-lm 0.32.2, mlx 0.32.5), manteniendo el tokenizador original. El autor documenta que los pesos de 8 bits dequantizados reproducen el comportamiento del modelo bf16 con alta fidelidad, mientras que una cuantización a 4 bits altera notablemente las salidas y por eso no se publica.

## Capacidades

- Predicción de respuestas transcripcionales a perturbaciones genéticas (por ejemplo, knockdown con CRISPR) y a tratamientos farmacológicos en líneas celulares como K562 y A549.
- Generación de listas de genes con signo (+GENE / -GENE) que representan cambios de expresión, interpretables mediante los ExpressionDecoders del modelo original.
- Procesamiento de prompts específicos de CellGemma construidos según la model card original, con formato de turnos de conversación.
- Generación de texto autoregresiva con muestreo configurable (temperatura 0,7, top-k 64, top-p 0,95) o decodificación voraz.
- Ejecución local en Apple Silicon mediante mlx-lm, sin necesidad de GPU dedicada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en perturbaciones genéticas: dado un prompt con el contexto experimental de una línea celular y un gen silenciado, el modelo genera la lista de genes cuya expresión cambia, útil para priorizar hipótesis antes de validación en laboratorio.
- Cribado virtual de fármacos: con prompts que describen un compuesto y una línea celular, el modelo predice la firma transcripcional esperada, lo que permite comparar compuestos por similitud de respuesta antes de ensayos húmedos.
- Análisis exploratorio en un Mac: investigadores que trabajan en Apple Silicon pueden ejecutar el modelo en local con 8,3 GB de pesos, sin depender de clústeres GPU, para iterar sobre prompts y validar pipelines.
- Reproducción de experimentos de transcriptómica de célula única: el modelo sirve para generar respuestas sintéticas de perturbación que se contrastan con datos reales de scRNA-seq y se usan como control o aumento de datos.
- Desarrollo de pipelines bioinformáticos: integración de mlx-lm en scripts de Python que construyen prompts de CellGemma y postprocesan las salidas con los ExpressionDecoders para obtener matrices de cambios de expresión.
- Docencia y formación en biología computacional: al caber en un portátil Apple, permite demostrar modelos de lenguaje especializados en genómica en entornos con recursos limitados, siempre con fines de investigación.
- Evaluación de cuantizaciones: el modelo sirve como referencia práctica para estudiar el impacto de la cuantización 8-bit frente a bf16 en tareas biológicas, gracias a las métricas de fidelidad publicadas por el autor.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos bf16 originales, medidas sobre 12 prompts de CellGemma (6 knockdowns CRISPR en K562 y 6 fármacos en A549, procedentes de los controles de Tahoe):

| Métrica | 8-bit | 4-bit (no publicado) |
|---|---|---|
| Divergencia KL media por token (teacher-forced, 256 tokens por prompt) | 0,0025 | 0,17 |
| Mismo token top-1 que bf16 | 92,8 % | 68,7 % |
| Pearson de la expresión residual predicha (salidas voraces de 256 tokens frente a bf16) | 0,85 [0,77; 0,93] | 0,67 [0,55; 0,78] |
| Jaccard de genes en el top 50 | 0,87 | 0,55 |

Como referencia, dos implementaciones bf16 distintas (transformers y llama.cpp) coinciden en el token top-1 el 92 % de las veces y alcanzan un Pearson residual de 0,53 entre sus salidas voraces. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni mediciones de velocidad en Apple Silicon.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 8,3 GB de pesos en 8 bits, más overhead de activaciones y caché KV; en la práctica se recomienda disponer de al menos 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no está pensado para GPUs NVIDIA ni CUDA.
- En GPU consumer: no aplica directamente, ya que el formato es MLX; para GPUs NVIDIA habría que usar los pesos originales bf16 de google/cellgemma-e4b (15,6 GB), que caben en tarjetas con 24 GB o más, como la RTX 4090.
- Opciones de despliegue: mlx-lm en macOS; para otros entornos, el modelo base en transformers o llama.cpp.
- Latencia y throughput: no medidos por el autor en Apple Silicon; solo se verificó que los primeros 16 tokens de salida en CPU con mlx-lm coinciden exactamente con la implementación de transformers con los mismos pesos de 8 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galinilin/cellgemma-e4b-MLX-8bit | 7,73 mil millones | no disponible | Transcriptómica de célula única, MLX 8-bit | Apache-2.0 | Hugging Face (62 descargas) |
| google/cellgemma-e4b | 7,73 mil millones | no disponible | Transcriptómica de célula única, bf16 | Apache-2.0 | Hugging Face (modelo base oficial) |
| Modelos generalistas de ~7-8 mil millones (por ejemplo, Gemma 4 de texto) | ~7-8 mil millones | no disponible | Propósito general | según variante | Hugging Face |

La comparación con modelos generalistas no es directa porque CellGemma está especializado en un dominio biológico con tokenizador propio; no se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no debe emplearse para diagnóstico clínico, atención al paciente ni decisiones médicas; las predicciones requieren validación en laboratorio.
- La cuantización 8-bit introduce pequeñas desviaciones frente a bf16 (KL media de 0,0025 por token, 92,8 % de coincidencia top-1); para resultados que requieran máxima fidelidad conviene usar los pesos originales.
- La variante 4 bits no se publica porque altera las salidas de forma notable (KL de 0,17, 68,7 % de coincidencia top-1).
- No hay información sobre sesgos del modelo base ni sobre su comportamiento fuera de los dominios biológicos para los que fue entrenado.
- Riesgo de alucinación inherente a los modelos generativos: las listas de genes predichas pueden incluir asociaciones no reales y deben tratarse como hipótesis.
- Idiomas soportados no documentados; el uso previsto es con prompts en el formato específico de CellGemma.
- Dependencia de la librería MLX y de hardware Apple Silicon; la velocidad real en Mac no está medida.
- Aunque la licencia es Apache-2.0 (con enlace a los términos de Google para Gemma), conviene revisar las condiciones de uso comercial del modelo base antes de integrarlo en productos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/cellgemma-e4b-MLX-8bit
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Licencia: https://ai.google.dev/gemma/apache_2
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
