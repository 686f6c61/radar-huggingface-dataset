# lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman, orientado a la resolución de preguntas de razonamiento multi-salto (multi-hop). El modelo parte de la arquitectura Qwen2, un transformer decoder-only de 1.543.714.304 parámetros, y se entrena sobre 2.000 preguntas del conjunto MuSiQue (de 2 y 3 saltos) cuyas soluciones del profesor fueron reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reexpresa cada solución en el estilo de las respuestas propias del estudiante.

La relevancia de este modelo es metodológica: no busca competir en capacidad general, sino demostrar cómo una reescritura guiada por ejemplos de las respuestas del profesor puede mejorar la destilación de conocimiento hacia un modelo pequeño de 1,5B parámetros. Está pensado para investigadores que estudian destilación, ajuste fino supervisado y razonamiento multi-hop en entornos con recursos limitados.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. Su ventana de contexto hereda la de la base Qwen2.5-1.5B-Instruct, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1.543.714.304 parámetros totales, inicializado desde Qwen2.5-1.5B-Instruct. Sobre esa base se aplica un ajuste fino supervisado (SFT) con 2.000 preguntas de MuSiQue de 2 y 3 saltos. Las soluciones del profesor, generadas por gpt-oss-120b, se reescriben con Exemplar-Guided Rewriting (EGR): cada solución se reformula imitando el estilo de las respuestas que el propio estudiante produce para la misma tarea, lo que reduce la discrepancia de distribución entre el profesor y el alumno durante la destilación.

El entrenamiento se realizó con semilla 3407 y consta de tres épocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente. El dataset de entrenamiento está publicado como `lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `egr`. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y respuestas conversacionales, heredadas de Qwen2.5-1.5B-Instruct.
- Razonamiento multi-hop: resolución de preguntas que requieren encadenar dos o tres saltos de inferencia sobre información dispersa.
- Razonamiento matemático básico, evaluado en MATH.
- Generación de código a nivel introductorio, evaluado en MBPP.
- Seguimiento de instrucciones, evaluado en IFEval.
- Razonamiento de sentido común y científico, evaluado en ARC-Challenge.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve como caso de estudio reproducible de EGR, comparando sus pesos por época (`epoch-1`, `epoch-2`) frente a un ajuste fino convencional sobre las mismas 2.000 preguntas.
- Evaluación de razonamiento multi-hop en entornos de bajo coste: permite ejecutar experimentos de MuSiQue con 2 y 3 saltos en una sola GPU consumer, sin depender de modelos de decenas de miles de millones de parámetros.
- Prototipado de sistemas de pregunta-respuesta sobre documentos: con 1,5B parámetros puede desplegarse para validar pipelines de recuperación y encadenamiento de evidencias antes de escalar a modelos mayores.
- Generación de datos sintéticos de razonamiento: sus respuestas en estilo propio pueden usarse como ejemplos para técnicas de reescritura guiada en otros ajustes finos.
- Docencia y experimentación académica: su tamaño reducido y licencia Apache 2.0 facilitan su uso en cursos y talleres sobre ajuste fino y evaluación de LLM.
- Pruebas de regresión de pipelines de evaluación: al tener puntuaciones publicadas en MuSiQue, MATH, IFEval, ARC-Challenge y MBPP, sirve como referencia para validar arneses de evaluación.
- Despliegue en entornos con restricciones de hardware: su tamaño permite inferencia en CPU o GPU de gama media para tareas de generación de texto en inglés.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card:

| Benchmark | Puntuacion |
|---|---|
| MuSiQue (F1) | 43,5 |
| MuSiQue (exact match) | 34,6 |
| MATH (accuracy) | 32,9 |
| IFEval (accuracy) | 31,5 |
| ARC-Challenge (accuracy) | 64,7 |
| MBPP (pass rate) | 31,6 |

No se proporcionan resultados de modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,54B parámetros, en precisión completa (fp32) requeriría en torno a 6 GB de pesos, en fp16/bf16 unos 3 GB, y en cuantizaciones de 8 o 4 bits aproximadamente 1,5-2 GB y 1-1,5 GB respectivamente (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamaño y permiten lotes grandes.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`); otras herramientas como vLLM, llama.cpp u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS | 1,54B | no disponible | Apache 2.0 | Ajuste fino especializado en MuSiQue multi-hop |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible | Apache 2.0 | Modelo generalista de referencia; sin puntuaciones comparables publicadas aquí |
| Alternativas de 1-2B para razonamiento multi-hop | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

No se han publicado en la información disponible resultados de benchmarks de modelos alternativos que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino se limita a 2.000 preguntas de MuSiQue; fuera de ese dominio el rendimiento puede degradarse respecto al modelo base.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Riesgo de alucinación: como todo modelo generativo de 1,5B parámetros, puede producir respuestas plausibles pero incorrectas, especialmente en razonamiento multi-hop con evidencia insuficiente.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al heredar el modelo base, arrastra los sesgos de sus datos de preentrenamiento.
- Puntuaciones moderadas: MATH (32,9), IFEval (31,5) y MBPP (31,6) indican capacidades limitadas en matemáticas, seguimiento estricto de instrucciones y código, por lo que no es adecuado para producción en esas tareas sin validación adicional.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; conviene verificar las obligaciones de atribución del modelo base Qwen2.5-1.5B-Instruct.
- Reproducibilidad: las puntuaciones son la media de tres ejecuciones, pero no se detallan los hiperparámetros de evaluación ni las versiones de las herramientas usadas.
- Madurez: el repositorio tiene pocas descargas (247) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
