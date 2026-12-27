# cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s43

## Resumen

Modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con capa CTC de salida, orientada a la lectura de líneas de texto manuscrito y construida al estilo de PyLaia (5 bloques convolucionales y una BiLSTM de 3 capas). El repositorio no contiene un modelo de lenguaje generativo: es un lector de líneas entrenado sobre el corpus HHD (Historical Handwritten Documents).

El modelo forma parte de una serie de experimentos de curva de aprendizaje (`lc_wgsaug43_n500_s43`, semilla 43) sobre la partición Option-B de HHD (`cyttic/hhd-optionb-split`). En concreto, parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y se ajusta con solo 500 líneas de entrenamiento provenientes de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`). La mejor época fue la 48, evaluada sobre un 20% fijo de escritores de desarrollo, sin fase 2.

Su relevancia reside en que documenta el rendimiento alcanzado con muy pocos datos de entrenamiento en una tarea HTR histórica: sobre el conjunto de test (955 líneas, decodificación greedy con entrada con contraste estirado) obtiene un CER de 0,1028 y un WER de 0,4262. El repositorio incluye artefactos reproducibles (pesos, resultados JSON, predicciones de test y registros de entrenamiento) y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, estructurada como en PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una red recurrente bidireccional de tres capas BiLSTM y una capa de clasificación a nivel de carácter que se entrena con la pérdida CTC. No hay componente Transformer ni mecanismo de atención; el modelo no tiene capacidad generativa ni de conversación.

El entrenamiento se realizó sobre la partición Option-B de HHD (`cyttic/hhd-optionb-split`) con el ajuste `lc_wgsaug43_n500_s43`, semilla 43. Se partió del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y se ajustó con 500 líneas de entrenamiento procedentes de 29 escritores, mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). La mejor época fue la 48 sobre un conjunto de desarrollo con un 20% fijo de escritores, sin segunda fase de entrenamiento. La aumentación de datos estaba activada durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se indica el número de tokens ni la composición completa del dataset más allá de estas cifras, ni si se aplicó RLHF/DPO (no procede en este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) mediante decodificación CTC greedy.
- Transcripción de líneas de documentos históricos del dominio HHD.
- Robustez a la aumentación de datos empleada en el entrenamiento (script `pinkas_augment.py`).
- Salida a nivel de carácter con métricas evaluables por CER/WER.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general (más allá de la lectura de la línea), tool calling, soporte de agentes, capacidades multilingües declaradas ni modo de pensamiento.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos HHD y puede integrarse en un pipeline de digitalización masiva, donde su CER de 0,1028 lo hace útil como primer paso de transcripción que luego se revisa manualmente.
- Investigación en HTR con pocos datos: sirve como punto de referencia (baseline) reproducible para estudiar curvas de aprendizaje con solo 500 líneas, gracias a la inclusión de `results.json`, `test_predictions.tsv` y los registros de entrenamiento.
- Evaluación comparativa de estrategias de aumentación: al estar marcado el ajuste como `augpre43` con datos de entrenamiento con aumentación activada, permite comparar frente a otros experimentos de la misma serie.
- Reentrenamiento y ajuste fino en corpus propios: los pesos en safetensors y la licencia MIT permiten adaptar el modelo a otros conjuntos de líneas manuscritas de características similares.
- Análisis forense o paleográfico asistido: la transcripción por líneas con métricas detalladas (CER/WER, predicciones de test) facilita auditar errores y detectar patrones de confusión entre caracteres.
- Extracción de contenido para indexado de archivos: las transcripciones generadas pueden servir para construir índices de búsqueda de documentos históricos, siempre con revisión posterior dado el WER de 0,4262.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (conjunto de test: 955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,1028 |
| WER | 0,4262 |
| Mejor epoca (dev) | 48 |
| Lineas de entrenamiento | 500 (29 escritores) |
| Lineas de test | 955 |

No se han publicado otros resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 M de parámetros el modelo es pequeño y previsiblemente cabe en memoria de CPU y GPU consumer, pero no hay cifra oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible (por tamaño, es esperable que funciones en cualquier GPU consumer, sin dato confirmado).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un CRNN CTC con pesos en safetensors, requeriría cargarse con un framework compatible (PyLaia/PyTorch) no especificado en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables dentro de la información disponible. Como referencia contextual, el propio repositorio cita la serie de experimentos `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` como modelo preentrenado del cual deriva este ajuste; no se dispone de tablas comparativas frente a terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s43 | 5.329.926 | no disponible | MIT | Hugging Face (0 descargas) |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43 (preentrenado citado) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo específico de HTR a nivel de línea; no funciona como chatbot ni como modelo de lenguaje general.
- El WER de 0,4262 indica que más del 40% de las palabras se transcriben de forma incorrecta; en producción exige revisión humana o una fase de corrección.
- Entrenado con solo 500 líneas de 29 escritores: probable sobreajuste al dominio HHD y baja generalización a otros corpus o estilos caligráficos.
- La model card no declara idiomas soportados; la cobertura lingüística es, como mínimo, la del corpus HHD, sin facilitar el detalle.
- No se informan sesgos conocidos, pero al derivar de un corpus histórico puede heredar sesgos de representación de escritores, épocas y caligrafías.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios emitidos por la decodificación CTC; no aplica la noción de alucinación generativa.
- Licencia MIT: uso comercial permitido con atribución y copia de la licencia; sin embargo, no se especifican restricciones adicionales sobre el dataset de entrenamiento subyacente (HHD), que conviene verificar antes de un uso comercial.
- Pipeline no informado en las metadatos del Hub; el procedimiento de inferencia (preprocesado de imagen, contraste, decodificación) no está documentado fuera de la model card.
- Repositorio con 0 descargas y 0 likes: sin evidencia de adopción ni mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s43
- Modelo preentrenado citado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
- Partición de datos citada: https://huggingface.co/cyttic/hhd-optionb-split
