# cyttic/exp42-crnn-real-k12p-seed44

## Resumen

exp42-crnn-real-k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un sistema especializado en transcribir líneas de texto manuscrito, en concreto del corpus Pinkas (manuscritos hebreos históricos). El modelo se ha entrenado desde cero (finetune from scratch) con la semilla 44 sobre 326 líneas reales del mencionado corpus.

Con 5.329.926 parámetros totales y un tamaño de repositorio prácticamente nulo (0,0 GB), se trata de un modelo muy compacto, pensado para experimentación académica y reproducción de resultados más que para despliegue comercial a gran escala. La model card reporta métricas de validación sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy): un CER de 0,2257 y un WER de 0,6363.

Es relevante en el contexto de la investigación en humanidades digitales y reconocimiento de escritura histórica, donde los modelos genéricos de OCR rinden mal sobre manuscritos con caligrafía compleja. La licencia MIT y la inclusión de artefactos de evaluación (predicciones de desarrollo y log de entrenamiento) facilitan su auditoría y reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en escritura hebrea histórica, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con función de pérdida CTC, un diseño clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características espaciales de la línea de texto, una capa recurrente modela la secuencia y una cabeza CTC produce la transcripción alineada sin necesidad de segmentación explícita a nivel de carácter. La model card indica que se entrenó "from scratch" (sin pesos preentrenados) con la semilla 44, sobre 326 líneas reales de 12 páginas de adaptación del corpus Pinkas.

El conjunto de datos procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), distribuido bajo CC-BY-4.0. El repositorio incluye, además de los pesos, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el proceso. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de aumento de datos más allá del estirado de contraste mencionado en la evaluación.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR a nivel de línea), específicamente sobre escritura hebrea histórica del corpus Pinkas.
- Transcripción secuencial mediante decodificación CTC (en la evaluación se usa decodificación greedy).
- Entrenamiento y evaluación reproducibles: el repositorio incluye predicciones de desarrollo y log de entrenamiento.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no disponible; el dominio documentado es el hebreo histórico manuscrito.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá del OCR de líneas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas del corpus Pinkas y puede integrarse en pipelines de humanidades digitales para generar transcripciones borrador que luego revisen paleógrafos.
- Investigación en reconocimiento de escritura manuscrita: sirve como línea base reproducible (semilla fija, artefactos de evaluación incluidos) para comparar arquitecturas CRNN frente a modelos transformer en OCR histórico.
- Reproducción de experimentos académicos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite verificar el CER/WER reportado y estudiar el efecto del preprocesado (contraste estirado).
- Prototipado de bajo coste: con ~5,3 M de parámetros, puede ejecutarse en CPU o GPU modesta para pruebas rápidas de OCR de líneas antes de escalar a modelos mayores.
- Análisis cuantitativo de errores de OCR: las predicciones de desarrollo permiten estudiar patrones de confusión (CER 0,2257, WER 0,6363) y guiar mejoras de preprocesado o de datos.
- Fines educativos: ejemplo didáctico de arquitectura CRNN + CTC aplicada a un problema real de visión por computador con datos históricos.

## Benchmarks y rendimiento

Los únicos datos disponibles en la información proporcionada son las métricas de desarrollo reportadas en la model card:

| Conjunto | Líneas | CER | WER | Decodificación |
|---|---|---|---|---|
| Dev (3 páginas, contraste estirado) | 108 | 0,2257 | 0,6363 | Greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobradamente suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en sistemas embebidos.
- Opciones de despliegue: no se especifican en la información disponible; al usar safetensors, requeriría cargar los pesos con la librería correspondiente (PyTorch/safetensors) y ejecutar el pipeline CRNN del autor. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI (estas herramientas están orientadas a modelos de lenguaje, no a OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR manuscrito (por ejemplo, TrOCR, Kraken u otros CRNN del corpus Pinkas), por lo que no es posible establecer una comparativa rigurosa con datos verificables.

## Limitaciones y advertencias

- Es un modelo de OCR especializado, no un modelo de lenguaje: no genera texto libre ni responde a instrucciones.
- El WER de 0,6363 en desarrollo es elevado; el CER de 0,2257 implica que aproximadamente uno de cada cuatro caracteres se transcribe mal, lo que exige revisión humana en producción.
- Entrenado sobre un dominio muy estrecho (326 líneas de 12 páginas del corpus Pinkas); probablemente generaliza mal a otras caligrafías, idiomas o tipos de documento.
- Las métricas reportadas corresponden a solo 3 páginas de desarrollo (108 líneas), una muestra pequeña; la varianza de las estimaciones puede ser alta.
- La evaluación usa contraste estirado y decodificación greedy; el rendimiento en condiciones de imagen distintas no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: en OCR el riesgo se manifiesta como sustituciones o inserciones de caracteres; el CER reportado cuantifica parcialmente este efecto.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución de los datos subyacentes.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-02; no hay evidencia de uso en producción ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k12p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
