# cyttic/exp42-crnn-p3ft-k6p

## Resumen

exp42-crnn-p3ft-k6p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario cyttic. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, entrenado con semilla 42 sobre 136 líneas reales del corpus Pinkas correspondientes a 6 páginas de adaptación.

El modelo resuelve el problema de transcripción de texto manuscrito histórico en hebreo (manuscritos Pinkas), un dominio de especial interés para proyectos de digitalización de archivos y humanidades digitales. Con 5,33 millones de parámetros, es un modelo muy compacto, pensado para ejecutarse en hardware modesto y servir como lector de líneas dentro de un pipeline de transcripción documental.

Su relevancia radica en que demuestra la viabilidad de adaptar un lector CRNN preentrenado a un dominio específico con muy pocos datos (136 líneas) y en que publica métricas de evaluación reproducibles (CER 0,2203 y WER 0,6388 en el conjunto de desarrollo). Sin embargo, se trata de un experimento de investigación con descargas y likes nulos, sin pipeline declarado y con limitaciones claras de generalización y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por linea, no de lenguaje) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | No disponibles (entrenado sobre manuscritos Pinkas en hebreo segun la model card) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC, la arquitectura clásica para reconocimiento de texto en imágenes: una columna convolucional extrae características de la imagen de la línea, una capa recurrente modela la secuencia y la cabeza CTC produce la transcripción sin necesidad de alineamiento carácter a carácter. La model card indica que es un ajuste fino desde `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, con semilla 42, sobre 136 líneas reales de Pinkas repartidas en 6 páginas de adaptación.

No se detallan en la información disponible el número de tokens ni la composición completa del dataset de preentrenamiento, ni si hubo etapas de refuerzo o preferencia (RLHF/DPO), algo poco habitual en modelos OCR. El corpus de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). La evaluación en desarrollo se realizó sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de línea (transcripción OCR/HWR) mediante decodificación CTC.
- Especialización en manuscritos históricos del dominio Pinkas (hebreo manuscrito).
- Decodificación greedy con métricas de evaluación publicadas (CER y WER).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas; los idiomas soportados figuran como no disponibles.
- No dispone de modo thinking, visión general ni audio; su única entrada es la imagen de la línea de texto.
- El repositorio incluye artefactos auxiliares: `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas de manuscritos Pinkas ya segmentadas, integrándose en un pipeline de OCR tras la detección de líneas para producir texto indexable.
- Proyectos de humanidades digitales: investigadores pueden reproducir el ajuste fino y evaluar la transcripción sobre sus propias páginas, usando `dev_predictions.tsv` como referencia de comportamiento.
- Línea base de investigación en OCR: con 5,33 M de parámetros y métricas publicadas (CER 0,2203, WER 0,6388), sirve como punto de comparación para experimentos de adaptación de dominio con pocos datos.
- Segmentación y control de calidad: al ser un modelo de línea, puede emplearse para validar la calidad de la segmentación previa detectando líneas mal recortadas por su alta tasa de error.
- Generación de datos sintéticos y aumentación: el modelo puede actuar como etiquetador automático de imágenes de líneas para construir conjuntos de entrenamiento ampliados.
- Despliegue en hardware limitado: su tamaño reducido permite ejecutar la inferencia en CPU o en GPU de gama baja dentro de sistemas de digitalización con presupuesto computacional restringido.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,2203 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |
| WER | 0,6388 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB en precisión completa, dado que el modelo tiene 5,33 millones de parámetros (aproximadamente 21 MB en fp32 y unos 11 MB en fp16).
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo CRNN con pesos safetensors, requeriría un entorno de inferencia compatible con PyTorch o similar. No hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k6p | 5,33 M | No aplica (OCR de linea) | CER 0,2203 / WER 0,6388 en dev | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k | No disponible | No aplica | No disponible | No disponible | Hugging Face (modelo base citado) |
| Otros lectores CRNN de OCR historico | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia; no es apta para productos comerciales sin autorización.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en líneas con mala segmentación o contraste deficiente.
- Generalización limitada: el ajuste fino se realizó sobre solo 136 líneas de 6 páginas; el rendimiento en otros manuscritos o estilos caligráficos puede degradarse notablemente.
- Métricas moderadas: un CER de 0,2203 y un WER de 0,6388 indican que la transcripción requiere revisión humana en producción.
- Sesgos de dominio: entrenado exclusivamente sobre el corpus Pinkas, no hay evidencia de funcionamiento en otros idiomas o dominios documentales.
- Idiomas no declarados en los metadatos del Hub; la información sobre el idioma proviene únicamente de la model card, que menciona manuscritos Pinkas.
- Repositorio con 0 descargas y 0 likes, creado en diciembre de 2026: no hay validación comunitaria ni garantía de mantenimiento.
- El pipeline no está declarado en el Hub, lo que complica el uso directo con las herramientas estándar de transformers.
- El tamaño del repositorio figura como 0.0 GB, lo que puede indicar que los artefactos no están completamente subidos o que el redondeo oculta su tamaño real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k6p
- Modelo base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; enlace directo no disponible)
