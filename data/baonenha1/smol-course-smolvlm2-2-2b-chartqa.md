# Baonenha1/smol-course-smolvlm2-2.2b-chartqa

## Resumen

`Baonanha1/smol-course-smolvlm2-2.2b-chartqa` es un adaptador QLoRA publicado sobre el modelo base HuggingFaceTB/SmolVLM2-2.2B-Instruct, un modelo vision-language de tipo image-text-to-text de 2.200 millones de parámetros desarrollado por Hugging Face. El adaptador se ha entrenado específicamente para responder preguntas sobre gráficos (chart visual question answering) usando el dataset ChartQA de HuggingFaceM4, y se enmarca dentro del ejercicio de visión del curso smol-course de Hugging Face.

El propósito del modelo es demostrar el flujo de fine-tuning eficiente (QLoRA con cuantización NF4 de 4 bits y LoRA de rango 8) sobre un VLM pequeño, mostrando una mejora medible en precisión relajada sobre el split de validación del curso: del 25,5 % al 35,4 % tras una sola época de entrenamiento. No se trata de un modelo de producción, sino de un artefacto educativo reproducible con código y métricas publicadas.

La relevancia actual reside en su carácter didáctico y en la reproducibilidad completa: el autor publica los scripts de entrenamiento, el historial de métricas, las predicciones base y adaptadas, y un builder de notebooks de Kaggle que permite replicar el experimento en GPUs T4 gratuitas en menos de 10 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (SmolVLM2-2.2B-Instruct) con adaptador LoRA sobre proyecciones query y value del decodificador de texto |
| Parametros totales | 2.200 millones (modelo base); 1.572.864 parámetros entrenables del adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 de 4 bits anidada para el modelo base durante el entrenamiento; FP16 para cómputo; el adaptador se distribuye en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base SmolVLM2-2.2B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolVLM2-2.2B-Instruct, un VLM que combina una torre de visión con un decodificador de texto. El fine-tuning usa QLoRA: el modelo base se carga con cuantización NF4 de 4 bits anidada y cómputo en FP16, mientras que LoRA actualiza únicamente las proyecciones query y value del decodificador de texto con rango 8, alpha 16 y dropout 0.05. La torre de visión permanece congelada y recibe una única imagen global del gráfico, la misma que se usa en evaluación.

El entrenamiento se realizó con TRL SFTTrainer optimizando solo la porción de respuesta de cada conversación, con semilla 42, batch size de 4, cuatro pasos de acumulación de gradiente y learning rate lineal con decaimiento inicial de 0,0001. Se ejecutaron 177 pasos de optimizador en 9,9 minutos sobre una Tesla T4 (dentro de un notebook privado de Kaggle con doble T4), con una asignación pico de memoria de 4712 MiB. El dataset es el 10 % inicial del split de entrenamiento de ChartQA: 2.830 preguntas sobre 1.381 imágenes de gráficos distintas, todas de autoría humana. La validación usa 192 preguntas sobre 95 imágenes; tras eliminar una imagen duplicada por hash de bytes, quedan 190 preguntas para la fila de gráficos no vistos.

## Capacidades

- Respuesta a preguntas visuales sobre gráficos (chart QA): extracción de valores, comparaciones entre categorías y series, y lectura de etiquetas numéricas y de año.
- Generación de texto corto y directo: el flujo de evaluación usa decodificación greedy con un límite de 24 tokens de generación.
- Procesamiento de una única imagen por consulta, en resolución de 384 × 384 píxeles en el pipeline de evaluación.
- Conversación multimodal de un turno con prompt de sistema fijo (formato conversacional heredado del modelo base).
- Capacidades heredadas del modelo base SmolVLM2-2.2B-Instruct (no verificadas específicamente para este adaptador): descripción de imágenes, OCR básico y razonamiento visual general.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Evaluación educativa de fine-tuning QLoRA: el adaptador sirve como referencia reproducible para aprender a entrenar un VLM con PEFT y TRL, ya que incluye scripts, métricas y predicciones por pregunta.
- Extracción de valores de gráficos de informes: dado un gráfico de barras o líneas renderizado a 384 × 384, el modelo responde preguntas puntuales como el valor mínimo de una serie o la categoría con mayor valor, útil para prototipos de automatización de lectura de dashboards.
- Comparación de categorías en gráficos: preguntas del tipo "¿qué categoría tiene el valor más grande?" se resuelven en una sola pasada, adecuado para asistentes de análisis rápido sobre capturas de pantalla.
- Validación de pipelines de VQA: sirve como baseline adaptado frente al modelo base para medir el impacto de un adaptador LoRA en tareas de chart QA con exact match y relaxed accuracy.
- Docencia y talleres técnicos: el builder de notebooks de Kaggle permite desplegar el experimento completo en GPUs T4 gratuitas, lo que facilita su uso en cursos y tutoriales.
- Investigación de robustez en lectura de gráficos: los ejemplos publicados (aciertos y fallos del adaptador frente al base) permiten estudiar errores sistemáticos, como la confusión entre valores numéricos próximos o entre años con tolerancia del 5 %.
- Prototipado de asistentes de accesibilidad: generación de respuestas breves sobre el contenido de un gráfico para usuarios con dificultades de lectura visual, siempre con supervisión humana.

## Benchmarks y rendimiento

| Conjunto de validación | Métrica | Base | Adaptador recargado |
|---|---|---|---|
| Course slice (192 preguntas) | Exact match | 29/192 (15,1 %) | 54/192 (28,1 %) |
| Course slice (192 preguntas) | Relaxed accuracy | 49/192 (25,5 %) | 68/192 (35,4 %) |
| Gráficos no vistos (190 preguntas) | Relaxed accuracy | 49/190 (25,8 %) | 68/190 (35,8 %) |

Ambas evaluaciones usan el mismo prompt de sistema, una imagen de gráfico de 384 × 384, decodificación greedy y un límite de 24 tokens. El exact match ignora espacios iniciales y finales y mayúsculas; el relaxed match acepta respuestas numéricas dentro del 5 % de la magnitud de referencia y convierte porcentajes a fracciones. Esta tolerancia también se aplica a etiquetas de año, de modo que 2008 se aceptaría frente a un año objetivo de 2018 bajo relaxed scoring.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento y la evaluación combinados alcanzaron un pico de 4712 MiB en una T4; la inferencia del adaptador con el modelo base en 4 bits debería caber en GPUs consumer de 8 GB o más, aunque no se publica una cifra específica de inferencia.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), A10G (usada en el ejercicio de jobs gestionados en modo dry-run), y GPUs consumer con al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, el entrenamiento se ejecutó en una T4 de 16 GB dentro de un notebook de Kaggle; para inferencia se recomienda una RTX 3060/4060 o superior con cuantización.
- Opciones de despliegue: PEFT con Transformers (ejemplo Python publicado), TRL para reentrenamiento, y potencialmente llama.cpp u Ollama si se generan pesos GGUF del modelo base, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponible; el entrenamiento de 177 pasos de optimizador tardó 9,9 minutos en T4, pero no se publican métricas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Chart QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2-2.2B-Instruct (base) | 2,2 B | no disponible | 25,5 % relaxed (course slice) | apache-2.0 | Hugging Face |
| Este adaptador (smolvlm2-2.2b-chartqa) | 2,2 B + 1,57 M LoRA | no disponible | 35,4 % relaxed (course slice) | apache-2.0 | Hugging Face |
| Alternativas de VLM de tamaño similar para chart QA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparativa se limita al modelo base frente al adaptador.

## Limitaciones y advertencias

- El adaptador se ha entrenado solo con el 10 % inicial del split de entrenamiento de ChartQA (2.830 preguntas), por lo que su cobertura es limitada y no representa el rendimiento de un fine-tuning completo.
- La precisión relajada del 35,4 % sigue siendo baja para uso en producción; el modelo falla en la mayoría de preguntas del conjunto de validación.
- La tolerancia del relaxed match del 5 % aplicada a años puede inflar la métrica: por ejemplo, 2008 se acepta frente a 2018, lo que puede ocultar errores reales de lectura.
- Limitación de resolución: el texto pequeño en gráficos densos es difícil de leer a 384 × 384 píxeles, como reconoce el autor.
- Idioma: solo inglés.
- Riesgo de alucinación: al ser un VLM pequeño y con un adaptador de bajo rango, puede generar valores numéricos plausibles pero incorrectos, especialmente en gráficos con muchas series.
- Licencia apache-2.0: permite uso comercial, pero el modelo base SmolVLM2-2.2B-Instruct debe verificarse por separado; el adaptador hereda las limitaciones del modelo base.
- El artefacto es un ejercicio de curso, no un modelo validado para producción; no se han publicado evaluaciones de sesgo ni de robustez fuera del conjunto de validación del curso.
- El repositorio tiene 0,0 GB y 20 descargas, lo que indica un uso muy limitado y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Baonanha1/smol-course-smolvlm2-2.2b-chartqa
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Ejercicio del curso smol-course (unidad 3): https://huggingface.co/learn/smol-course/en/unit3/4
- Dataset LLaVA Instruct Mix: https://huggingface.co/datasets/trl-lib/llava-instruct-mix
- Métricas de evaluación: run/metrics.json (en el repositorio)
- Predicciones base: run/baseline.json (en el repositorio)
- Predicciones del adaptador: run/adapted.json (en el repositorio)
- Índices de split: run/split_indices.json (en el repositorio)
- Historial de entrenamiento: run/training.json (en el repositorio)
- Código de entrenamiento y evaluación: train.py (en el repositorio)
- Builder del notebook de Kaggle: kaggle_notebook.py (en el repositorio)
- Script CLI: run_cli.py (en el repositorio)
- Métricas del entrenamiento CLI: cli-results.json (en el repositorio)
- Vista previa de configuración de jobs: jobs-preview.txt (en el repositorio)
