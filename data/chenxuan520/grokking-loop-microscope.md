# chenxuan520/Grokking-Loop-Microscope

## Resumen

Grokking-Loop-Microscope es un repositorio de datos experimentales y código de reproducción para dos experimentos de interpretabilidad mecanística: el fenómeno de grokking en un transformer de una capa entrenado con suma modular (a + b) mod 113, y la extrapolación de profundidad en un transformer con bucles (looped transformer) entrenado en seguimiento de punteros en grafos aleatorios de 16 nodos. Lo desarrolla el usuario chenxuan520 y se publica bajo licencia MIT.

No es un modelo de lenguaje generativo listo para producción, sino un paquete de trazas de entrenamiento en formato JSON y scripts en PyTorch CUDA que respaldan dos capítulos de un libro interactivo de aprendizaje profundo. Su relevancia radica en que documenta de forma cuantitativa la transición de memorización a generalización (grokking) con evidencia de circuitos de Fourier, y demuestra que un transformer de una capa con bucles (157k parámetros) supera en extrapolación fuera de distribución a un transformer estándar de cuatro capas (538k parámetros) en tareas de razonamiento multi-paso.

El contenido está etiquetado en chino e inglés y no incluye pesos entrenados ni pipeline de inferencia; su valor está en las trazas y el código de reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (experimento 1) y looped transformer de 1 capa (experimento 2) |
| Parámetros totales | 226.688 (experimento 1); 157k (Loop-1L Deep), 141k (Std-1L), 538k (Std-4L) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tareas de longitud fija: suma modular y grafos de 16 nodos) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | zh, en (etiquetas del repositorio; no es un modelo multilingüe generativo) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene trazas JSON y scripts PyTorch, no pesos) |

## Arquitectura y entrenamiento

El experimento 1 replica la arquitectura de Neel Nanda (2023) para suma modular: un transformer de una capa con 226.688 parámetros, entrenado con AdamW y weight decay de 1.2 sobre una división de 42% entrenamiento y 58% test de pares (a + b) mod 113. La traza documenta una transición de grokking: en el paso 2.000 el modelo memoriza (0,7% de precisión en test, norma L2 de 61,1); en el paso 4.000 emergen frecuencias de Fourier (18,6% de energía); y entre los pasos 6.500 y 8.000 la precisión salta al 100,0% con norma L2 de 33,9, concentrando el 96,97% de la energía en las seis frecuencias principales [54, 23, 17, 33, 46, 5]. Se incluyen ablaciones causales: conservar solo esas seis frecuencias mantiene el 100,0% de precisión (loss 0,0028), mientras que eliminarlas la reduce al 0,62% (loss 5,554). Como controles, un experimento de "anti-grokking" (reducción de datos al 6% con weight decay de 3,5) hace caer la precisión al 71,1%, y un control con weight decay 0 se queda en el 0,7%.

El experimento 2 entrena modelos en seguimiento de punteros multi-paso sobre grafos aleatorios de 16 nodos, evaluando extrapolación a profundidades fuera de distribución. Compara un transformer estándar de una capa (Std-1L, 141k parámetros), uno de cuatro capas (Std-4L, 538k parámetros) y un looped transformer de una capa con profundidad efectiva ampliada (Loop-1L Deep, 157k parámetros). Los resultados muestran que Loop-1L Deep mantiene el 100,0% de precisión en H=1, 4, 8 y en las profundidades fuera de distribución H=9 y H=12, mientras que Std-4L cae al 19,9% y 20,4% en H=9 y H=12 pese a tener 3,4 veces más parámetros. Las trazas incluyen datos de decaimiento con bucles extra.

## Capacidades

- Reproducción end-to-end de experimentos de grokking en PyTorch CUDA (script `train_gpu_microscope.py`).
- Trazas de entrenamiento completas con evolución del espectro de Fourier y análisis de frecuencias principales.
- Ablaciones causales de circuitos de Fourier (retención y eliminación selectiva de frecuencias).
- Experimentos de control de grokking: anti-grokking y weight decay cero.
- Evaluación de extrapolación fuera de distribución en tareas de razonamiento multi-paso con looped transformers.
- Datos comparativos entre arquitecturas estándar y con bucles a distintas profundidades.
- No es un modelo generativo: no ofrece generación de texto, código, matemáticas generales, visión, tool calling ni capacidades de agente.

## Casos de uso

- Docencia e investigación en interpretabilidad mecanística: usar las trazas para ilustrar cómo un transformer pasa de memorizar a generalizar, con métricas de precisión, norma L2 y energía de Fourier por paso de entrenamiento.
- Estudio de circuitos de Fourier en suma modular: analizar la evolución del espectro y reproducir las ablaciones causales para verificar que las seis frecuencias principales explican casi toda la capacidad del modelo.
- Investigación en looped transformers: comparar la extrapolación fuera de distribución de arquitecturas estándar frente a modelos con bucles en tareas de razonamiento multi-paso, usando los datos de H=1 a H=12.
- Reproducción de experimentos con recursos limitados: el script está diseñado para ejecutarse en una GPU Tesla T4 de Colab, lo que facilita validar resultados sin infraestructura de alto coste.
- Desarrollo de materiales interactivos: las trazas JSON alimentan capítulos de un libro electrónico online, por lo que sirven como base para visualizaciones y ejercicios guiados.
- Diseño de experimentos de control: reutilizar los protocolos de anti-grokking y weight decay cero como plantilla para estudiar cuándo una red generaliza frente a cuándo memoriza.
- Benchmark de metodologías de interpretabilidad: las métricas de energía de Fourier y las ablaciones selectivas pueden servir de referencia para comparar técnicas de análisis de circuitos en modelos pequeños.

## Benchmarks y rendimiento

Resultados del experimento 1 (suma modular mod 113):

| Métrica | Valor |
|---|---|
| Precisión en test, paso 2.000 (memorización) | 0,7% (L2 = 61,1) |
| Energía de Fourier en paso 4.000 | 18,6% |
| Precisión en test, pasos 6.500-8.000 | 100,0% (L2 = 33,9) |
| Energía en las seis frecuencias principales | 96,97% |
| Ablación: solo seis frecuencias | 100,0% (loss 0,0028) |
| Ablación: sin seis frecuencias | 0,62% (loss 5,554) |
| Anti-grokking (6% datos, wd = 3,5) | 71,1% |
| Control wd = 0 | 0,7% |

Resultados del experimento 2 (seguimiento de punteros, grafos de 16 nodos):

| Modelo | Parámetros | H=1 | H=4 | H=8 | H=9 (OOD) | H=12 (OOD) |
|---|---:|---:|---:|---:|---:|---:|
| Std-1L | 141k | 99,9% | 21,1% | 26,8% | 26,2% | 20,5% |
| Std-4L | 538k | 99,9% | 99,8% | 98,3% | 19,9% | 20,4% |
| Loop-1L Deep | 157k | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |

## Requisitos de hardware

- Inferencia: no aplica como modelo generativo; el repositorio contiene trazas y scripts de entrenamiento, no pesos para inferencia.
- Entrenamiento y reproducción: los experimentos están diseñados para ejecutarse en una GPU Tesla T4 de Colab (16 GB de VRAM), según la model card.
- VRAM estimada: no disponible de forma explícita; los modelos tienen entre 141k y 538k parámetros, por lo que el requisito real vendrá del lote y de la longitud de las secuencias, no del tamaño del modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA; la referencia del autor es Tesla T4.
- Cabe en GPU de consumo: sí, con alta probabilidad en cualquier GPU CUDA de consumo reciente, dado el reducido tamaño de los modelos.
- Opciones de despliegue: ejecución directa del script `train_gpu_microscope.py` en PyTorch con CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Grokking-Loop-Microscope | Neel Nanda (2023) suma modular | Loop-1L Deep (experimento 2) |
|---|---|---|---|
| Tipo | Repositorio de trazas y código | Arquitectura de referencia replicada | Modelo comparado en el propio repo |
| Parámetros | 226.688 (exp. 1) | 226.688 | 157k |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | 100,0% en suma modular; 100,0% OOD en H=9 y H=12 | 100,0% en suma modular (referencia) | 100,0% en H=1 a H=12 |
| Licencia | MIT | No disponible | MIT (dentro del repositorio) |
| Disponibilidad | Trazas JSON y scripts PyTorch | Publicación de referencia | Incluido en el repositorio |

Frente a Std-4L (538k parámetros, 19,9% en H=9 y 20,4% en H=12), Loop-1L Deep logra el 100,0% en extrapolación fuera de distribución con 3,4 veces menos parámetros.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable: no incluye pesos entrenados ni pipeline de inferencia; solo trazas y código de reproducción.
- Los resultados se limitan a tareas sintéticas muy acotadas (suma modular mod 113 y grafos de 16 nodos); no hay evidencia de generalización a dominios reales.
- Las trazas provienen de un único autor y de ejecuciones en Tesla T4; no se documenta replicación independiente.
- La model card está redactada principalmente en chino; la documentación en inglés es mínima.
- No se publican detalles sobre hiperparámetros completos, semillas ni número de repeticiones, lo que dificulta evaluar la variabilidad de los resultados.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantía ni soporte asociado.
- Riesgo de alucinación: no aplica como modelo generativo, pero las conclusiones sobre circuitos de Fourier deben contrastarse con la literatura antes de extrapolarlas a modelos mayores.
- Los datos de benchmarks corresponden a los experimentos descritos; no hay comparación con modelos de lenguaje de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/chenxuan520/Grokking-Loop-Microscope
- Capítulo 30 del libro interactivo (顿悟显微镜): https://deeplearning.011203.xyz/chapter-30.html#gpu-grokking-microscope
- Capítulo 20 del libro interactivo (Loop 实测台): https://deeplearning.011203.xyz/chapter-20.html#gpu-loop-theater
- Referencia citada en la model card: Neel Nanda (2023), arquitectura de suma modular (sin enlace directo en la información disponible)
