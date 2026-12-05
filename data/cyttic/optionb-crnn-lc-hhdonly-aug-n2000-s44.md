# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s44

## Resumen

optionb-crnn-lc-hhdonly-aug-n2000-s44 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por cyttic, orientado a la lectura de líneas de texto mediante una arquitectura CRNN con CTC. Se trata de un modelo de investigación de escala reducida (5.329.926 parámetros) entrenado desde cero sobre el conjunto de datos HHD en su partición Option-B, gestionada por el propio autor a través del repositorio `cyttic/hhd-optionb-split`.

El modelo forma parte de un experimento de curva de aprendizaje: se ha entrenado únicamente con 2000 líneas de entrenamiento procedentes de 177 escritores (subconjuntos anidados de escritores con semilla 42), lo que lo convierte en un punto de referencia para estudiar el rendimiento con datos escasos. La mejor época fue la 79 sobre un conjunto de desarrollo fijo del 20 % de escritores, sin segunda fase de entrenamiento.

Su relevancia es acotada y de carácter académico: no es un modelo de propósito general ni un LLM, sino un lector de líneas especializado en una tarea concreta (transcripción de manuscritos) con métricas publicadas (CER 0,0808 y WER 0,3454 sobre 955 líneas de test). Resulta útil como línea base reproducible en investigaciones de HTR con pocos datos y con aumento de datos activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entrada | imagen de línea de texto manuscrito |
| Salida | secuencia de caracteres (decodificación CTC greedy) |
| Semilla de entrenamiento | 44 |
| Epoca optima | 79 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica al estilo PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida con pérdida CTC para alinear la secuencia de caracteres sin segmentación explícita. El modelo se ha entrenado desde cero, sin inicialización a partir de pesos preentrenados.

El entrenamiento se realizó sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`) con la configuración `lc_hhdonly_n2000_s44`: 2000 líneas de entrenamiento de 177 escritores, seleccionadas mediante subconjuntos anidados de escritores (SUBSET_SEED 42). Se activó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. El conjunto de desarrollo es un 20 % fijo de escritores y no hubo fase 2. La evaluación se hizo sobre 955 líneas de test con decodificación greedy y entrada con estiramiento de contraste, obteniendo CER 0,0808 y WER 0,3454.

## Capacidades

- Transcripción de líneas de texto manuscrito a texto digital (reconocimiento de caracteres).
- Decodificación CTC greedy sobre la salida del modelo.
- Funcionamiento con entrada de imagen normalizada mediante estiramiento de contraste.
- Entrenamiento con aumento de datos activado, lo que aporta cierta robustez a variaciones de trazo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en HTR con datos escasos: sirve como línea base reproducible para comparar el efecto de aumentar el número de líneas de entrenamiento (curva de aprendizaje) en el mismo split de escritores.
- Transcripción de manuscritos históricos: el modelo puede procesar líneas segmentadas de documentos digitalizados y producir transcripciones preliminares que un humano revisa después, dado su CER de 0,0808.
- Evaluación de técnicas de aumento de datos: al estar entrenado con `pinkas_augment.py`, permite medir el impacto del aumento en la tasa de error frente a variantes sin aumento.
- Prototipado de pipelines de digitalización: integración en un flujo de segmentación de líneas + reconocimiento CRNN + decodificación CTC para digitalizar colecciones pequeñas.
- Docencia y experimentación: su tamaño reducido (5,3 M de parámetros) permite entrenar y evaluar variantes en hardware modesto.
- Estudio de robustez por escritor: la partición por escritores permite analizar el rendimiento sobre escritores no vistos durante el entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0808 | Test, 955 líneas, greedy, entrada con estiramiento de contraste |
| WER | 0,3454 | Test, 955 líneas, greedy, entrada con estiramiento de contraste |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo moderno e incluso en CPU para inferencia por línea.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors y arquitectura PyLaia, requiere el código de inferencia del autor o un framework compatible con CRNN+CTC; no es compatible con vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n2000-s44 | 5,3 M | HTR de líneas (CRNN+CTC) | MIT | Hugging Face |
| Otros modelos CRNN PyLaia del mismo autor | no disponible | HTR de líneas | no disponible | no disponible |
| Modelos HTR transformer (p. ej. TrOCR) | no disponible | HTR de líneas | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de especificaciones de los modelos alternativos en la información proporcionada; la comparativa queda limitada a la categoría y la licencia.

## Limitaciones y advertencias

- Entrenado con solo 2000 líneas de 177 escritores: la generalización a escritores y dominios fuera de la partición HHD Option-B es incierta.
- El WER de 0,3454 indica una tasa de error por palabra elevada; el CER de 0,0808 implica aproximadamente un 8 % de caracteres erróneos, insuficiente para transcripción sin revisión humana.
- No hay información sobre sesgos; al ser un modelo de reconocimiento de escritura, los sesgos estarían ligados a la distribución de escritores y estilos del corpus HHD.
- Riesgo de alucinación entendido como inserciones o sustituciones de caracteres en la decodificación CTC, especialmente en líneas con ruido o trazos ambiguos.
- Sin capacidades multilingües documentadas; el vocabulario y los idiomas cubiertos no se especifican.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; su uso está restringido a reconocimiento de líneas de imagen.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s44
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Repositorio del autor: https://huggingface.co/cyttic
