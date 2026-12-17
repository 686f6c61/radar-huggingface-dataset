# cyttic/optionb-crnn-lc-hhdonly-aug-n100-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-s42` es un modelo de reconocimiento óptico de caracteres manuscrita (HWR, por sus siglas en inglés) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face. El modelo sigue el estilo de las arquitecturas PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, y está entrenado desde cero sobre la partición Option-B del conjunto de datos `cyttic/hhd-optionb-split`.

El modelo forma parte de un estudio de curva de aprendizaje (*learning curve*): se entrenó con solo 100 líneas de texto manuscrito procedentes de 11 escritores, con subconjuntos anidados de escritores y semilla 42. La mejor época fue la 34 sobre un conjunto de desarrollo fijo del 20 % de escritores, sin fase 2. En el conjunto de test (955 líneas, decodificación greedy con entrada con contraste estirado) obtiene un CER de 0,2267 y un WER de 0,7609.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto experimental de investigación para evaluar el rendimiento de lectores de líneas CRNN en escenarios de datos muy limitados. No está pensado para uso en producción ni para tareas de lenguaje natural.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto secuencial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, inspirada en PyLaia. Consta de cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida CTC que permite alinear las predicciones con la secuencia de caracteres sin segmentación previa. El modelo tiene 5.329.926 parámetros totales.

El entrenamiento se realizó desde cero sobre la partición Option-B del conjunto `cyttic/hhd-optionb-split`, en la ejecución `lc_hhdonly_n100_s42` con semilla 42. Se usaron 100 líneas de entrenamiento procedentes de 11 escritores, con subconjuntos anidados de escritores (SUBSET_SEED 42). La mejor época fue la 34 sobre un conjunto de desarrollo fijo del 20 % de escritores, sin fase 2. Se aplicó aumento de datos durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`). No se dispone de información sobre el número total de tokens, composición del dataset ni uso de RLHF/DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line reader) mediante transcripción a secuencia de caracteres.
- Decodificación CTC greedy sobre imágenes de líneas con contraste estirado.
- Entrenamiento con aumento de datos activado (pinkas augmentation).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No dispone de modo de razonamiento (thinking), visión general ni audio; su única modalidad es imagen de línea manuscrita a texto.

## Casos de uso

- Investigación sobre curvas de aprendizaje en HWR: el modelo sirve como punto de referencia para medir cómo evoluciona el CER/WER de una CRNN CTC al variar el número de líneas de entrenamiento y de escritores, gracias a los subconjuntos anidados y la semilla fija.
- Evaluación de aumento de datos en reconocimiento manuscrito: al haberse entrenado con la augmentación `pinkas_augment.py`, permite comparar su efecto frente a ejecuciones sin aumento en el mismo split Option-B.
- Reproducibilidad de experimentos: la semilla 42, los logs de entrenamiento y `results.json` incluidos en el repo facilitan replicar la ejecución `lc_hhdonly_n100_s42`.
- Análisis de error en transcripción de líneas: el archivo `test_predictions.tsv` con 955 predicciones permite estudiar patrones de confusión de caracteres y palabras en un escenario de bajos datos.
- Prototipado académico de lectores de líneas: útil para validar pipelines de preprocesado (contraste estirado) y decodificación CTC antes de escalar a modelos mayores.
- Estudio de generalización entre escritores: al entrenar con 11 escritores y evaluar sobre escritores de desarrollo fijos, sirve para analizar la dependencia del estilo de escritura en el rendimiento del modelo.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Test (955 líneas, greedy, contraste estirado) | CER | 0,2267 |
| Test (955 líneas, greedy, contraste estirado) | WER | 0,7609 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, pero no se proporcionan cifras de VRAM.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, aunque no se especifica.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (5,33 M), aunque no se indican modelos concretos.
- Opciones de despliegue: no disponibles; el repo incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia cualitativa, el modelo pertenece a la familia de lectores de líneas CRNN CTC estilo PyLaia, pero no se dispone de datos de otros modelos de esa familia para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado con solo 100 líneas de 11 escritores: el rendimiento está fuertemente limitado por los datos (CER 0,2267, WER 0,7609), lo que refleja un escenario de bajos datos y no un modelo listo para producción.
- Riesgo de alucinación en transcripción: como todo modelo CTC, puede producir caracteres o palabras incorrectas, especialmente con estilos de escritura no vistos.
- Limitaciones de idioma: no se especifican los idiomas soportados; no disponible.
- Restricciones de licencia: cc-by-nc-sa-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Caveat para producción: es un artefacto experimental de investigación con 0 descargas y 0 likes; no hay pipeline declarado ni documentación de despliegue.
- El modelo no es un LLM: no soporta contexto largo, tool calling, agentes ni razonamiento; cualquier uso fuera del reconocimiento de líneas manuscritas no está respaldado por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-s42
- Conjunto de datos referenciado: `cyttic/hhd-optionb-split` (https://huggingface.co/datasets/cyttic/hhd-optionb-split)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
