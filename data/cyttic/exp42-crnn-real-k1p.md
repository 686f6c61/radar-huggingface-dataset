# cyttic/exp42-crnn-real-k1p

## Resumen

exp42-crnn-real-k1p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito desarrollado por el usuario cyttic, identificado como parte del "Pinkas pilot" (experimento 42, run `crnn_real_k1_s42`). Se trata de un lector basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado desde cero sobre un conjunto muy reducido de 12 líneas reales del dataset Pinkas, un corpus de manuscritos hebreos históricos publicado en Zenodo en 2019.

El modelo es un artefacto de investigación de escala muy pequeña (5.329.926 parámetros, aproximadamente 5,3 millones) y no está pensado como un producto listo para producción, sino como una prueba piloto para evaluar el comportamiento de un lector CRNN en condiciones de datos extremadamente limitados. Los resultados reportados en las páginas de desarrollo (CER 0,7416 y WER 1,0817) reflejan un rendimiento bajo, coherente con el tamaño mínimo del conjunto de entrenamiento.

Su relevancia es fundamentalmente metodológica: documenta un experimento de ajuste fino desde cero sobre 12 líneas reales y proporciona métricas de validación, predicciones de desarrollo y el registro de entrenamiento. Es útil para investigadores que estudien el régimen de pocos datos en OCR de manuscritos históricos, no para aplicaciones de reconocimiento de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas, presumiblemente hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, un diseno clasico para reconocimiento de texto en imagen que combina capas convolucionales para extraer rasgos visuales, capas recurrentes para modelar la secuencia de caracteres y una capa de decodificacion CTC para alinear la salida con la transcripcion sin segmentacion previa. El modelo se ha entrenado "from scratch" (sin inicializacion desde pesos preentrenados) con semilla 42, sobre 12 lineas reales de una unica pagina de adaptacion del dataset Pinkas.

El conjunto de validacion consta de 3 paginas y 108 lineas, con preprocesado de estiramiento de contraste y decodificacion greedy. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, pero no se detalla su contenido mas alla de las metricas reportadas.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas, mediante transcripcion secuencial con CTC.
- Decodificacion greedy de secuencias de caracteres.
- Entrenamiento y evaluacion sobre lineas del dataset Pinkas (manuscritos hebreos historicos).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue; el alcance linguistico se limita a los datos de entrenamiento.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del OCR de lineas.

## Casos de uso

- Investigacion en OCR de pocos datos: sirve como linea base reproducible (semilla 42, pesos y predicciones publicadas) para comparar estrategias de aumento de datos o inicializacion en reconocimiento de manuscritos historicos.
- Analisis de manuscritos hebreos historicos: permite experimentar con transcripcion de lineas del dataset Pinkas en entornos de investigacion, aceptando la tasa de error elevada como punto de partida.
- Docencia y reproduccion de experimentos: el repositorio incluye registro de entrenamiento y predicciones de desarrollo, lo que facilita reproducir el pipeline CRNN-CTC con fines didacticos.
- Pruebas de integracion de pipelines OCR: util para validar el cableado de un sistema (carga de safetensors, inferencia por lineas, decodificacion CTC) antes de sustituir el modelo por uno de mayor calidad.
- Estudio de metricas CER/WER en regimen de datos escasos: los valores reportados permiten analizar como degrada el rendimiento con 12 lineas de entrenamiento frente a corpus mayores.
- Base para ajuste fino posterior: al ser un checkpoint CRNN pequeno con licencia MIT, puede servir como punto de partida experimental para reentrenar con mas lineas del mismo dataset.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de desarrollo del propio autor (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,7416 |
| WER (Word Error Rate) | 1,0817 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 millones de parametros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU para inferencia por lineas.
- Opciones de despliegue: carga directa de safetensors con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a CRNN de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de OCR manuscrito ni con otros checkpoints del mismo autor, y no se dispone de datos verificables de alternativas comparables en el mismo regimen experimental.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,7416 y WER de 1,0817 implican que la mayoria de caracteres y practicamente todas las palabras se transcriben con errores; no es apto para uso productivo.
- Entrenamiento con solo 12 lineas reales: el modelo esta severamente infraentrenado y no generalizara a otras paginas, estilos de escritura ni dominios.
- Sesgos conocidos: no documentados, pero al derivar de un unico corpus (Pinkas) hereda las caracteristicas paleograficas y ortograficas de ese dataset.
- Riesgo de alucinacion: en OCR, el equivalente es la produccion de caracteres plausibles pero incorrectos; con estas tasas de error es elevado.
- Limitaciones de contexto e idioma: no se documenta alcance multilingue; se desconoce el comportamiento fuera de las lineas del dataset Pinkas.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias de calidad ni soporte; conviene citar el dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0) si se reutilizan los datos.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y no se documenta pipeline ni proceso de validacion externo; tratarlo como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k1p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia bibliografica citada en la model card.
