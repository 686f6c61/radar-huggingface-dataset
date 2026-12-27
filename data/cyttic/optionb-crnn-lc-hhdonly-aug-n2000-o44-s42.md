# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-o44-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada desde cero con el estilo de PyLaia, para leer líneas de texto manuscrito y transcribirlas a caracteres.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*): se ha entrenado con solo 2000 líneas de entrenamiento procedentes de 173 escritores de la partición `cyttic/hhd-optionb-split`, con subconjuntos anidados de escritores (SUBSET_SEED 44) y sin fase 2 de ajuste. La mejor época fue la 61, evaluada sobre el 20 % fijo de escritores de desarrollo.

Su relevancia es práctica y metodológica: permite analizar cuánto rendimiento se obtiene con datos muy limitados (CER 0,0821 y WER 0,3518 sobre 955 líneas de test con decodificación voraz) y sirve como referencia reproducible (semilla 42, aumentado activado, scripts y predicciones incluidas) para experimentos de HTR en dominios históricos o de escritura manuscrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea; la longitud de secuencia la marca la altura/ancho de la línea) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documenta cuantización) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de reconocimiento de líneas: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida CTC para alinear la predicción de caracteres sin segmentación previa. El diseño sigue la convención de PyLaia, muy extendida en HTR histórico.

El entrenamiento se realizó desde cero sobre el particionado `cyttic/hhd-optionb-split`, limitado a 2000 líneas de 173 escritores, con subconjuntos anidados de escritores (SUBSET_SEED 44) y semilla 42. Se aplicó aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La mejor época fue la 61, medida sobre el 20 % fijo de escritores de desarrollo, y no se ejecutó fase 2. En test (955 líneas, decodificación voraz, entrada con contraste estirado) se obtuvo CER 0,0821 y WER 0,3518. El repositorio incluye `results.json`, `test_predictions.tsv` y los registros de entrenamiento.

## Capacidades

- Transcripción de líneas de escritura manuscrita a texto (reconocimiento de caracteres mediante CTC).
- Modelado secuencial con BiLSTM de tres capas, adecuado para dependencias de largo alcance dentro de una línea.
- Decodificación voraz documentada (greedy); no se especifica decodificación con modelo de lenguaje o beam search.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Digitalización de manuscritos históricos: transcripción automática de líneas de documentos de archivo con el modelo aplicado sobre recortes de línea, útil cuando se dispone de pocos datos etiquetados (2000 líneas) y se quiere evaluar el rendimiento base del dominio.
- Curvas de aprendizaje y selección de datos: usar el modelo como punto de referencia para medir cómo cambia el CER al variar el número de líneas y escritores, gracias a que el particionado y las semillas están fijados.
- Evaluación de pipelines de preprocesado: el modelo se entrenó con entrada de contraste estirado, por lo que sirve para comparar técnicas de normalización de imagen (contraste, binarización) sobre la misma partición de test.
- Reproducibilidad de experimentos HTR: al incluir registros, `results.json` y predicciones de test (`test_predictions.tsv`), es adecuado como referencia de comparación frente a nuevos modelos o configuraciones.
- Sistemas de lectura de formularios manuscritos en dominios muy acotados: con 5,3 M de parámetros, el modelo cabe en CPU o GPU modesta y puede integrarse en un servicio de transcripción línea a línea.
- Investigación en reconocimiento de escritura de escritores limitados: los 173 escritores y los subconjuntos anidados permiten estudiar generalización a escritores no vistos y el efecto del aumento de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.0821 | Test, 955 líneas, decodificación voraz, entrada con contraste estirado |
| WER | 0.3518 | Test, 955 líneas, decodificación voraz, entrada con contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No hay números de modelos comparables en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros los pesos en fp32 ocupan aproximadamente 21 MB (unos 11 MB en fp16), a los que se suma el coste de activaciones de las convoluciones y BiLSTM, que depende de la longitud de la línea y del batch.
- GPU recomendadas: no disponible en la información; por tamaño, cualquier GPU consumer reciente (p. ej. RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia de líneas individuales.
- ¿Cabe en GPU consumer?: sí, por tamaño de parámetros; no se documenta la memoria exacta de activaciones.
- Opciones de despliegue: no disponible; el formato es safetensors y la arquitectura es estilo PyLaia, por lo que no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni de sus parámetros, contexto, rendimiento o licencia). No disponible.

## Limitaciones y advertencias

- Rendimiento modesto: CER 0,0821 y WER 0,3518 indican que aproximadamente una de cada tres palabras es incorrecta en el conjunto de test; es un modelo de experimento con pocos datos (2000 líneas, 173 escritores), no un sistema de producción de alta precisión.
- Sesgos y cobertura de escritores: entrenado con 173 escritores concretos; la generalización a otros escritores, estilos o alfabetos no está garantizada ni documentada.
- Idiomas: no disponible; no se especifica el idioma ni el alfabeto de las transcripciones.
- Riesgo de alucinación: en modelos CTC de HTR, la salida puede contener caracteres espurios o repeticiones en zonas ilegibles; no se documenta ninguna salvaguarda.
- Preprocesado obligado: el modelo se evaluó con entrada de contraste estirado; usar otra normalización puede degradar el rendimiento.
- Restricciones de licencia: MIT permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats de producción: no se documentan pipeline de inferencia, tokenizer, vocabulario ni script de despliegue; el modelo no se ha publicado como pipeline en el Hub (campo pipeline: no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s42
- Partición de datos referenciada: `cyttic/hhd-optionb-split`
- Paper o blog: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
