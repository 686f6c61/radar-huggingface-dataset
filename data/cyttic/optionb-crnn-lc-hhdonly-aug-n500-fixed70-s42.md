# cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-fixed70-s42` es un modelo de reconocimiento de escritura manuscrita (line recognition) desarrollado por el autor de Hugging Face `cyttic`. Se trata de una red CRNN con decodificación CTC, construida al estilo PyLaia: 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con un total de 5.329.926 parámetros. El modelo se entrena desde cero sobre el split HHD Option-B publicado por el mismo autor (`cyttic/hhd-optionb-split`).

La relevancia del modelo es metodológica: forma parte de un estudio de curva de aprendizaje (learning curve) con 500 líneas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores con semilla 42) y un calendario fijo de 70 épocas. Sobre el conjunto de test de 955 líneas, con decodificación greedy y entrada con contraste estirado, obtiene un CER de 0,1438 y un WER de 0,5569.

El nombre del repositorio indica que el entrenamiento usó aumentación de datos activada (`exp42_pinkas/pinkas_augment.py`), que no se emplearon escritores de desarrollo y que se conserva el modelo final. El repositorio incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y los logs de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con decodificacion CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica: 5 bloques convolucionales para extraer características de la imagen de la línea manuscrita, seguidos de una BiLSTM de 3 capas y una cabeza de salida compatible con CTC. El modelo se entrena desde cero (sin inicialización desde un checkpoint previo) sobre el split HHD Option-B, con 500 líneas de entrenamiento pertenecientes a 29 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). El calendario de entrenamiento es fijo a 70 épocas y se guarda el modelo final; los escritores de desarrollo no se utilizan.

Durante el entrenamiento se activa aumentación de datos implementada en el archivo `exp42_pinkas/pinkas_augment.py` del autor. La decodificación en evaluación es greedy y se aplica un preprocesado de entrada con contraste estirado (contrast stretching). El autor no detalla en la model card el número de tokens, la composición completa del dataset ni si hubo etapas de refinamiento posteriores (RLHF/DPO no aplican a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line reading) mediante transcripción imagen-a-texto, con salida compatible con CTC.
- Decodificación greedy sobre la secuencia de logits de la CRNN; no consta decodificación con modelo de lenguaje externo.
- Entrenamiento con aumentación de datos de imagen, lo que introduce variabilidad visual durante el ajuste.
- Modelo monocapa de tarea: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni conversación multi-turno.
- No se documentan capacidades multilingües ni de visión general (solo lectura de líneas manuscritas).
- No documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripción de manuscritos históricos o archivos: el modelo toma recortes de línea y produce transcripciones; es adecuado por su entrenamiento en un dominio HHD de escritura manuscrita, aunque con métricas modestas (CER 0,1438) que exigen revisión humana.
- Reconocimiento de formularios y documentos escaneados: se usa como componente OCR de línea en un pipeline que segmenta y pasa cada línea al CRNN; su tamaño reducido (5,3 M de parámetros) facilita despliegues en CPU.
- Prototipos de bajo coste en entornos con pocos datos: el estudio de curva de aprendizaje con 500 líneas sirve de referencia para estimar qué precisión se obtiene con anotaciones limitadas y 70 épocas.
- Investigación en reconocimiento de escritura manuscrita: permite reproducir el split HHD Option-B y comparar configuraciones (aumentación, semilla, número de líneas) frente a `results.json` y `test_predictions.tsv`.
- Evaluación de técnicas de aumentación: el modelo representa la configuración con aumentación activada, útil como línea base frente a variantes sin augmentación del mismo autor.
- Anotación asistida: al generar transcripciones con predicciones por línea, puede reducir el esfuerzo de anotación manual, siempre que se revise el WER elevado (0,5569) antes de aceptar el texto.

## Benchmarks y rendimiento

El autor reporta en la model card las siguientes métricas sobre el conjunto de test HHD Option-B (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1438 |
| WER (Word Error Rate) | 0,5569 |
| Lineas de test | 955 |
| Lineas de entrenamiento | 500 (29 escritores) |
| Epocas | 70 (calendario fijo) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no hay comparativas numéricas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (5,3 M de parámetros, formato safetensors) cabe en GPU de consumo y en CPU, aunque no se publican cifras exactas.
- GPUs recomendadas: no disponible; por tamaño, cualquier GPU consumer (p. ej. RTX 3060 o superiores) sería suficiente, pero no consta recomendación del autor.
- Cabe en GPU consumer: no confirmado explícitamente, pero el número de parámetros (5.329.926) hace previsible su ejecución en memoria reducida.
- Opciones de despliegue: no disponible; el repositorio aporta `model.safetensors`, `results.json`, `test_predictions.tsv` y logs, sin documentar scripts de inferencia (vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a una CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas con otros modelos de reconocimiento de escritura manuscrita ni con otros checkpoints del autor.

## Limitaciones y advertencias

- Métricas de rendimiento modestas: CER 0,1438 y WER 0,5569 sobre test, lo que implica una tasa alta de error a nivel de palabra; no es apto para transcripción sin revisión humana.
- Entrenado con solo 500 líneas de 29 escritores: generalización limitada a otros escritores, dominios y estilos manuscritos.
- Solo reconoce líneas manuscritas del dominio HHD Option-B; no es un modelo de lenguaje y no admite prompts ni conversación.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe; se desconoce el alfabeto concreto más allá de lo que indique el dataset HHD.
- Riesgo de alucinación inaplicable en su sentido habitual, pero sí hay riesgo de transcripciones incorrectas sistemáticas en estilos no vistos.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de licencia; no obstante, no se detallan restricciones sobre datos de entrenamiento subyacentes.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0), lo que reduce la evidencia de uso en producción; no hay demo ni pipeline configurado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s42
- Split HHD Option-B referenciado en la model card: `cyttic/hhd-optionb-split`
- Script de aumentación citado: `exp42_pinkas/pinkas_augment.py` (incluido en los archivos del repositorio)
- Artefactos del repositorio: `model.safetensors`, `results.json`, `test_predictions.tsv`, logs de entrenamiento
