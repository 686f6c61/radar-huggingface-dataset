# cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s43

## Resumen

`cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) a nivel de línea, desarrollado por el grupo CYTTIC. No es un modelo de lenguaje generativo pese a la etiqueta `llmgen` en el nombre: se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, de estilo PyLaia, diseñada para transcribir imágenes de líneas de texto manuscrito a cadenas de caracteres.

El modelo combina cinco bloques convolucionales para la extracción de rasgos visuales con una BiLSTM de tres capas para modelar la secuencia temporal, y se entrena sobre el *split* HHD Option-B (`cyttic/hhd-optionb-split`). Con 5.329.926 parámetros totales, es un modelo compacto pensado para despliegue eficiente en tareas de digitalización documental, no para generación de texto libre.

Su relevancia es acotada y específica: sirve como pieza de referencia reproducible (semilla 43, configuración `crnn_wgs_hhdft_s43`) dentro de una línea de experimentos de HTR sobre escritura manuscrita histórica o administrativa, con métricas publicadas de CER 0,0771 y WER 0,3248 sobre un conjunto de test de 955 líneas. No debe confundirse con un LLM: no genera lenguaje, no razona y no soporta instrucciones en lenguaje natural.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen de línea, no secuencia de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de línea: cinco bloques convolucionales que reducen la imagen de entrada a un mapa de rasgos, seguidos de una BiLSTM de tres capas que modela la secuencia horizontal, y una capa de salida con decodificación CTC (greedy en evaluación). El diseño sigue el patrón de PyLaia, habitual en HTR sobre documentación histórica.

El entrenamiento se realizó en dos fases sobre el *split* HHD Option-B. La fase 1 usó el 80 % de los escritores de entrenamiento, seleccionando la mejor época (22) sobre el 20 % restante de escritores. La fase 2 continuó durante 22 épocas sobre la totalidad de las 4821 líneas de entrenamiento. El modelo parte de un preentrenamiento en `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`. La entrada de test se procesó con *contrast stretching*. No se documentan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF/DPO (no aplica a esta tarea).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imagen a cadena de caracteres).
- Decodificación CTC greedy sobre la salida de la BiLSTM.
- Manejo de variabilidad de escritores mediante entrenamiento multi-escritor (fase 1 con subconjunto de escritores, fase 2 con todos).
- Robustez ante variaciones de contraste gracias al preprocesado con *contrast stretching* en evaluación.
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo *thinking*, visión general, audio ni capacidades multilingües documentadas.
- No es un modelo generativo de texto: no responde a instrucciones en lenguaje natural.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo transcribe líneas de documentos históricos o administrativos escaneados, adecuado por su entrenamiento sobre escritura manuscrita real y su CER de 0,0771 en test.
- Extracción de texto en pipelines de OCR documental: se integra como etapa de reconocimiento de línea tras un detector de líneas, aprovechando su salida CTC para producir transcripciones alineadas.
- Procesamiento de formularios manuscritos: útil para digitalizar campos de texto escrito a mano en entornos con escritores variados, gracias al entrenamiento multi-escritor en dos fases.
- Reproducción de experimentos de HTR: sirve como punto de referencia reproducible (semilla 43, configuración documentada) para comparar variantes de arquitectura CRNN en investigación.
- Despliegue en entornos con recursos limitados: con 5,3 M de parámetros y pesos en safetensors, cabe en CPU y en GPU de gama baja para inferencia por lotes.
- Investigación sobre generalización entre escritores: el esquema de *split* por escritores permite evaluar la capacidad de generalización a escritores no vistos, un caso de estudio habitual en HTR.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con *contrast stretching*):

| Métrica | Valor |
|---|---|
| CER | 0,0771 |
| WER | 0,3248 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 5,3 M de parámetros en precisión completa; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 o inferiores) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: al ser un modelo PyLaia-style con pesos safetensors, requiere el *framework* de inferencia correspondiente (PyLaia o equivalente); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de HTR sobre el mismo *split* ni métricas de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el rendimiento puede degradarse con escritores o estilos poco representados en el conjunto de entrenamiento.
- Riesgo de error de transcripción: el WER de 0,3248 indica que aproximadamente un tercio de las palabras presentan errores, por lo que la salida requiere revisión humana en aplicaciones críticas.
- Limitaciones de contexto e idioma: no se documentan los idiomas cubiertos; el modelo transcribe lo que ha visto en entrenamiento y puede fallar con alfabetos o símbolos no representados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene revisar las condiciones del *split* y del modelo preentrenado de origen.
- Caveats para producción: el modelo está entrenado para líneas ya recortadas; requiere un detector de líneas previo y un preprocesado de contraste coherente con el usado en evaluación.
- El nombre incluye `llmgen`, pero el modelo no es un LLM; no debe emplearse para generación de texto ni para tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s43
- *Split* de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
