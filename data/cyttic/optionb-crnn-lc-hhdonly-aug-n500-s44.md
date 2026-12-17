# cyttic/optionb-crnn-lc-hhdonly-aug-n500-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-s44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada desde cero con el framework PyLaia para leer líneas de texto manuscrito. El modelo no es un modelo de lenguaje: su tarea es transcribir imágenes de líneas manuscritas a texto.

El modelo se entrenó sobre el split "HHD Option-B" (`cyttic/hhd-optionb-split`) con un régimen de curva de aprendizaje muy reducido: 500 líneas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores con semilla 42). La mejor época fue la 51, evaluada sobre un 20 % de escritores reservados para desarrollo, sin fase 2 de ajuste. En test (955 líneas, decodificación greedy con entrada con contraste estirado) obtiene CER 0,1398 y WER 0,5385.

Es relevante como experimento de caracterización de curvas de aprendizaje en HTR: permite estudiar cuánto rinde una CRNN PyLaia con muy pocos datos etiquetados y qué error residual queda, además de servir como referencia para comparar estrategias de aumento de datos (aquí activado, `pinkas_augment.py`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con capa CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a secuencia; la longitud de salida depende de la altura/ancho de la línea) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrenado sobre líneas manuscritas del corpus HHD) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa lineal con pérdida CTC para alinear la salida con la transcripción. El entrenamiento se realizó desde cero (sin inicialización desde un modelo preentrenado), con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`).

El régimen de datos es deliberadamente pequeño: 500 líneas de entrenamiento de 29 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. La validación se hizo sobre un 20 % fijo de escritores de desarrollo y la mejor época fue la 51, sin fase 2. No se reporta información sobre número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica a esta tarea). La innovación destacable es metodológica: caracterizar el rendimiento de una CRNN con pocos datos y aumento de datos, con métricas de test en decodificación greedy sobre entrada con contraste estirado.

## Capacidades

- Transcripción de líneas de texto manuscrito a texto plano (HTR) mediante decodificación CTC.
- Reconocimiento de caracteres y palabras sobre imágenes de líneas, con métricas CER y WER reportadas.
- Funciona con entrada de imagen preprocesada con contraste estirado (según la model card).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el modelo se entrenó sobre el corpus HHD y no se documentan idiomas.
- No dispone de modo de razonamiento, visión general ni audio; su única modalidad de entrada es imagen de línea manuscrita.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo transcribe líneas de manuscritos del dominio HHD; es adecuado para prototipos de digitalización con presupuesto de anotación muy bajo (500 líneas), aunque el WER de 0,5385 limita su uso en producción sin revisión humana.
- Estudio de curvas de aprendizaje en HTR: sirve como punto de referencia para medir cuánto mejora una CRNN PyLaia al añadir datos o aumento de datos, comparando con otros runs de la misma serie.
- Evaluación de estrategias de aumento de datos: al estar entrenado con `pinkas_augment.py` activado, permite comparar contra runs sin aumento y cuantificar el efecto en CER/WER.
- Generación de transcripciones candidatas para anotación asistida: las predicciones (`test_predictions.tsv`) pueden usarse como preanotación que un humano corrige, reduciendo el coste de etiquetado.
- Benchmarking de pipelines de preprocesado: la model card especifica entrada con contraste estirado y decodificación greedy, lo que permite reproducir y comparar variantes de preprocesado sobre el mismo split.
- Investigación en reconocimiento de escritores con pocos datos: el diseño con subconjuntos anidados de escritores (29 escritores, 500 líneas) es útil para estudiar generalización entre escritores no vistos.
- Docencia y experimentación en CTC/PyLaia: el repositorio incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento, lo que facilita reproducir el experimento en entornos académicos.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1398 | Test: 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,5385 | Test: 955 líneas, decodificación greedy, entrada con contraste estirado |
| Mejor época | 51 | Validación sobre 20 % fijo de escritores de desarrollo, sin fase 2 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos HTR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, pero no se reporta una cifra concreta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (no se especifica modelo).
- Cabe en GPU consumer: sí, por el tamaño de parámetros (5,3 M), aunque no se documenta VRAM exacta.
- Opciones de despliegue: no disponible; el formato de pesos es safetensors y la arquitectura es PyLaia, por lo que el despliegue natural sería mediante el propio framework PyLaia, pero no se documenta en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma serie ni resultados de otros runs de HTR con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual; no es apta para productos comerciales sin permiso del autor.
- WER elevado (0,5385) en test: el modelo comete errores frecuentes a nivel de palabra, por lo que no es adecuado para transcripción automática sin revisión humana.
- Entrenado con solo 500 líneas de 29 escritores: la generalización a escritores, dominios o estilos no vistos está limitada y no se documenta fuera del split HHD Option-B.
- Sin información sobre idiomas soportados: no se puede asumir cobertura multilingüe.
- Dependencia del preprocesado: las métricas se obtuvieron con entrada de contraste estirado y decodificación greedy; otros preprocesados pueden degradar el rendimiento.
- No es un modelo de lenguaje: no soporta generación de texto libre, tool calling, agentes ni razonamiento; cualquier uso fuera de HTR es inapropiado.
- Sin datos de sesgos, alucinación en el sentido de LLM (no aplica) ni latencia/throughput; no se documentan caveats adicionales de producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-s44
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
