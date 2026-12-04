# cyttic/exp42-crnn-real-pinkasadapt

## Resumen

exp42-crnn-real-pinkasadapt es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita histórica, concretamente en las páginas del *Pinkas Dataset*. Lo desarrolla el usuario cyttic en el marco de un piloto experimental (denominado "Pinkas pilot", experimento 42, ejecución `crnn_real_s42`). No es un modelo de lenguaje: es una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada para transcribir líneas de texto manuscrito a caracteres.

El modelo parte de un entrenamiento desde cero (finetune from scratch) con semilla 42 sobre 564 líneas reales extraídas de 18 páginas del corpus Pinkas. Su relevancia es acotada: se trata de un artefacto de investigación de muy pequeño tamaño (5.329.926 parámetros, es decir, aproximadamente 5,3 millones) orientado a una tarea concreta de transcripción de manuscritos históricos, sin capacidades generativas ni de razonamiento.

El rendimiento declarado por el autor en las páginas de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) es de CER 0,1564 y WER 0,4969. El repositorio no incluye pipeline definido, ni idiomas declarados, ni información sobre arquitectura interna más allá de la denominación "crnn CTC reader".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por lineas, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, según la descripción del autor ("crnn CTC reader"). Este esquema combina capas convolucionales para la extracción de rasgos visuales de la imagen de línea de texto con capas recurrentes para modelar la secuencia temporal de caracteres, y una cabeza CTC que permite alinear secuencias sin segmentación explícita a nivel de carácter. El modelo se ha entrenado desde cero (no es un ajuste fino de un modelo previo), con semilla 42.

Los datos de entrenamiento son 564 líneas reales procedentes de 18 páginas del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifica el número de tokens ni la composición detallada del dataset, ni si se aplicaron técnicas de aumento de datos o regularización. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) sobre líneas de imágenes de páginas del corpus Pinkas.
- Transcripción a nivel de carácter mediante decodificación CTC con estrategia greedy.
- Procesamiento de imágenes con estiramiento de contraste aplicado en la fase de evaluación.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está especializado en la escritura del corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR de línea.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo puede transcribir líneas de páginas del *Pinkas Dataset* a texto, lo que permite indexar y buscar contenido en archivos históricos. Es adecuado por su especialización en este corpus concreto.
- Investigación en HTR (handwritten text recognition): sirve como línea base reproducible (semilla 42, datos y predicciones de desarrollo incluidas) para comparar nuevas arquitecturas o técnicas de preprocesado sobre el mismo conjunto de datos.
- Evaluación de preprocesado de imagen: al incluir resultados con estiramiento de contraste, permite medir el impacto de técnicas de mejora de imagen en el CER y el WER de un sistema CRNN-CTC.
- Prototipado de pipelines de transcripción: su tamaño reducido (5,3 M de parámetros) facilita su integración en prototipos y pruebas de concepto de digitalización documental sin requerir hardware especializado.
- Análisis cuantitativo de errores: la inclusión de `dev_predictions.tsv` permite estudiar los tipos de error (sustituciones, inserciones, deleciones) y orientar mejoras del modelo o del corpus.
- Docencia y formación: como ejemplo compacto y abierto (licencia MIT) de un sistema CRNN-CTC aplicado a OCR histórico, útil en cursos de visión por computador y procesamiento de secuencias.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0,1564 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,4969 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU para inferencia por línea.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para el lote de imágenes de línea (por ejemplo, RTX 3060 o superior) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo OCR). El despliegue requeriría cargar los pesos safetensors en el código de inferencia del autor, no incluido en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN-CTC para HTR sobre el corpus Pinkas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de investigación de alcance muy limitado: entrenado sobre 564 líneas de 18 páginas, por lo que la generalización a otras páginas, autores o corpus es incierta.
- El WER de 0,4969 en desarrollo indica que aproximadamente la mitad de las palabras presentan algún error; el CER de 0,1564 implica errores a nivel de carácter relevantes para producción.
- La evaluación se realizó con estiramiento de contraste; sin ese preprocesado el rendimiento puede degradarse.
- No se declaran idiomas soportados ni sesgos conocidos; el riesgo de alucinación en sentido generativo no aplica, pero sí el riesgo de sustituciones erróneas de caracteres.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento (*Pinkas Dataset*) está bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- No hay información sobre cuantización, latencia, throughput ni pipeline de despliegue, lo que dificulta su puesta en producción sin trabajo adicional de ingeniería.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-01), lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-pinkasadapt
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
