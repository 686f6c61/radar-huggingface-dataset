# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s43

## Resumen

Este repositorio contiene un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) del autor `cyttic`, entrenado como parte de sus experimentos de curvas de aprendizaje sobre el conjunto HHD con partición Option-B (`cyttic/hhd-optionb-split`). El modelo sigue una arquitectura CRNN con decodificación CTC, formada por 5 bloques convolucionales y una BiLSTM de tres capas al estilo de PyLaia, y cuenta con 5.329.926 parámetros.

Se trata de un punto experimental muy concreto de una curva de aprendizaje: se entrenó con solo 100 líneas de texto procedentes de 5 escritores (subconjuntos anidados de escritores, semilla 43) partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con aumento de datos activo y sin fase 2 de ajuste. La mejor época fue la 34 sobre un conjunto de validación fijo del 20 % de escritores, y alcanza sobre el test (955 líneas, decodificación greedy con entrada de contraste estirado) un CER de 0,1551 y un WER de 0,5825.

Su relevancia es metodológica, no de producto: documenta el rendimiento de un lector de líneas HTR en régimen de pocos datos (few-shot a nivel de escritor), permitiendo evaluar cómo degrada el reconocimiento al reducir drásticamente el número de escritores de entrenamiento y sirviendo de referencia para reproducir experimentos de la misma serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 (dato de metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo orientado a transcripción de líneas manuscritas del corpus HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una CRNN de reconocimiento de líneas: extrae representaciones visuales con 5 bloques convolucionales y modela la secuencia con una BiLSTM de 3 capas, emitiendo logits por CTC que se decodifican de forma greedy en inferencia. Es la arquitectura habitual en los frameworks de HTR tipo PyLaia, y aquí se aplica sobre imágenes de líneas manuscritas del corpus HHD en su partición Option-B.

El entrenamiento parte del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y utiliza exclusivamente 100 líneas de entrenamiento de 5 escritores (subconjuntos anidados de escritores con `SUBSET_SEED=43` y semilla global 43). El aumento de datos está activo (`exp42_pinkas/pinkas_augment.py`). La mejor época fue la 34 evaluada sobre el 20 % fijo de escritores usados como validación, y no se aplicó fase 2 de entrenamiento. En test, sobre 955 líneas y con decodificación greedy sobre entrada con contraste estirado, se obtienen CER 0,1551 y WER 0,5825. No consta uso de RLHF, DPO ni entrenamiento por refuerzo: es un modelo supervisado con pérdida CTC.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita a partir de imagen, mediante transcripción secuencia a secuencia con CTC.
- Decodificación greedy en inferencia sobre imágenes con contraste estirado, según la configuración reportada en la model card.
- Entrenamiento robustecido con aumento de datos (pipeline `pinkas_augment.py`), lo que permite cierto margen ante variaciones de trazo y presentación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo no documenta cobertura de idiomas.
- Capacidades especiales: ninguna declarada; no es un modelo de lenguaje generativo ni multimodal general.

## Casos de uso

- Transcripción de documentos históricos con pocos datos anotados: el modelo sirve para estimar el rendimiento alcanzable cuando solo se dispone de unas decenas de líneas transcritas de unos pocos escribanos, un escenario habitual en archivos.
- Evaluación de curvas de aprendizaje en proyectos de HTR: permite reproducir el punto de 100 líneas y comparar CER/WER con otros puntos de la serie experimental para decidir cuánta anotación adicional merece la pena invertir.
- Prototipado de lectores de líneas específicos de un corpus: al estar entrenado sobre la partición HHD Option-B, es adecuado como base para experimentos de transcripción dentro de ese dominio documental antes de escalar a un modelo completo.
- Validación de pipelines de aumento de datos: como el entrenamiento usa `pinkas_augment.py`, el modelo puede emplearse para medir el efecto del aumento sobre el CER en un régimen de datos reducidos.
- Estudio de robustez a escritores no vistos: la partición por escritores (5 en entrenamiento, 20 % reservado en validación) permite analizar el impacto de la variabilidad interescritor en la transcripción.
- Generación de transcripciones de referencia para segmentación de líneas: las predicciones greedy de `test_predictions.tsv` pueden usarse para comprobar la calidad de la segmentación previa y depurar ese paso del pipeline.

## Benchmarks y rendimiento

Datos reportados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1551 |
| WER (Word Error Rate) | 0,5825 |
| Mejor época (dev, 20 % escritores) | 34 |
| Líneas de entrenamiento | 100 (5 escritores) |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 millones de parámetros, el modelo ocupa aproximadamente 21 MB en fp32 y unos 11 MB en fp16; la VRAM real vendrá dominada por el tamaño de lote de imágenes de líneas y por la activación de la BiLSTM, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en CPU para pruebas puntuales.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier tarjeta de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en hardware integrado.
- Opciones de despliegue: carga directa de `model.safetensors` con PyTorch; no consta exportación a GGUF, ONNX ni integración con vLLM, llama.cpp u Ollama (estas herramientas no están orientadas a CRNN CTC).
- Latencia y throughput: no disponibles en la información proporcionada; en este tamaño de red se espera que la latencia dependa más del preprocesado de imagen que del cómputo del modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s43`) | CRNN CTC (5 conv + 3 BiLSTM) | 5,33 M | HTR de líneas, HHD Option-B | MIT | Hugging Face |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | CRNN CTC | no disponible | HTR de líneas, modelo base del que deriva este | MIT | Hugging Face |
| `cyttic/hhd-optionb-split` | Conjunto de datos, no modelo | no aplica | Partición HHD Option-B | no disponible | Hugging Face |
| Otros lectores HTR del ecosistema PyLaia (p. ej. modelos de transkribus/pyLaia) | CRNN CTC | no disponible | HTR de líneas multi-corpus | no disponible | Repositorios del proyecto |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 líneas y 5 escritores: la generalización a escritores y dominios ajenos a esos 5 es muy limitada, como sugiere un WER de 0,5825 en test.
- CER de 0,1551 y WER de 0,5825 indican que aproximadamente una de cada siete caracteres y más de la mitad de las palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Riesgo de sobreajuste a las condiciones de la partición HHD Option-B y al preprocesado concreto empleado (entrada con contraste estirado); otros preprocesados pueden degradar el rendimiento.
- Carece de fase 2 de entrenamiento; la mejor época fue la 34 sobre un conjunto de validación fijo del 20 % de escritores, por lo que el margen de mejora con más datos o fine-tuning no está explorado en esta ficha.
- No documenta idiomas ni alfabetos soportados; no se debe asumir cobertura más allá de los datos del corpus HHD.
- Licencia MIT: permite uso comercial y modificación con atribución, pero la ausencia de garantías y la falta de documentación sobre datos de entrenamiento deben tenerse en cuenta antes de desplegarlo.
- No es un modelo de lenguaje: no admite instrucciones en texto, ni tool calling, ni razonamiento; su única entrada es imagen y su salida es secuencia de caracteres.
- El repositorio figura con 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-27), por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s43
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
