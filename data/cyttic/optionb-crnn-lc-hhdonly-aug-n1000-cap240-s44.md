# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-cap240-s44` es un modelo de reconocimiento de texto manuscrito (HTR, handwriting text recognition) a nivel de línea, desarrollado por el usuario `cyttic` y publicado en Hugging Face con licencia MIT. Emplea una arquitectura CRNN (red convolucional recurrente) entrenada con pérdida CTC, formada por 5 bloques convolucionales y una BiLSTM de 3 capas, al estilo de PyLaia, y cuenta con unos 5,33 millones de parámetros.

El modelo se ha entrenado desde cero sobre el split Option-B del conjunto `cyttic/hhd-optionb-split` (HHD), en concreto la ejecución `lc_hhdonly_n1000_cap240_s44` con semilla 44. Se trata de un experimento de curva de aprendizaje: solo 1000 líneas de entrenamiento de 74 escritores (subconjuntos anidados de escritores, `SUBSET_SEED 42`), con aumentación de datos activada y un mejor punto de control en la época 54, sin fase 2.

Su relevancia es metodológica más que de producción: documenta el rendimiento alcanzable con recursos de entrenamiento muy limitados en HTR de línea. En el conjunto de test (955 líneas, decodificación greedy sobre entrada con contraste estirado) obtiene un CER de 0,1066 y un WER de 0,4353. No es un modelo de propósito general ni un LLM: es un reconocedor especializado de líneas manuscritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con pérdida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de CRNN para HTR de línea: una pila de 5 bloques convolucionales extrae características de la imagen de la línea manuscrita, que se procesan secuencialmente con una BiLSTM de 3 capas y se decodifican mediante CTC. Es la estructura habitual de PyLaia, orientada a alinear la secuencia visual con la secuencia de caracteres sin segmentación previa.

El entrenamiento se realizó desde cero sobre el split Option-B de `cyttic/hhd-optionb-split`, restringido a 1000 líneas de entrenamiento procedentes de 74 escritores seleccionados mediante subconjuntos anidados (`SUBSET_SEED 42`). Se aplicó aumentación de datos durante el entrenamiento (módulo `exp42_pinkas/pinkas_augment.py`). El mejor punto de control se alcanzó en la época 54, evaluado sobre el 20 % fijo de escritores de desarrollo, y no se ejecutó fase 2 de refinamiento. No consta información sobre número de tokens ni sobre técnicas de RLHF/DPO, no aplicables en este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imagen a cadena de caracteres).
- Decodificación CTC con estrategia greedy.
- Funcionamiento esperado con entrada de imagen normalizada (contraste estirado en la evaluación: «contrast-stretched input»).
- Entrenado con aumentación de datos para mejorar la robustez ante variaciones de escritura.
- Modelo de un solo idioma/tarea de HTR de línea; no dispone de generación de texto libre, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documentan capacidades multilingües ni de agentes.

## Casos de uso

- Digitalización de archivos manuscritos: transcripción línea a línea de documentos históricos o de escribanía escaneados, alimentando un pipeline de OCR/HTR que recomponga el texto completo a partir de las líneas detectadas por un modelo de layout.
- Experimentos de aprendizaje con pocos datos: sirve como referencia de curva de aprendizaje para evaluar hasta dónde llega una CRNN CTC con 1000 líneas y 74 escritores, útil en investigación sobre transferencia de escritor.
- Validación de aumentación de datos: al documentar entrenamiento con aumentación activada y sin ella en la misma serie de experimentos (`exp42_pinkas`), es un punto de comparación reproducible para técnicas de aumento de líneas manuscritas.
- Prototipado de sistemas de transcripción de formularios y notas manuscritas en entornos con restricciones de cómputo: con ~5,3 M de parámetros, el coste de inferencia es reducido.
- Generación de datos etiquetados para entrenar modelos mayores: las transcripciones generadas (con la tasa de error documentada) pueden usarse como pseudoetiquetas tras filtrar por confianza.
- Educación e investigación sobre CTC: el modelo y sus artefactos (`results.json`, `test_predictions.tsv`, logs de entrenamiento) permiten reproducir y estudiar el comportamiento de CTC en HTR con pocos datos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de 955 líneas, decodificación greedy con entrada de contraste estirado:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1066 |
| WER (Word Error Rate) | 0,4353 |
| Epoca de mejor punto de control | 54 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en precisión completa (5,33 M de parámetros en safetensors, ~21 MB en FP32); el pico de memoria depende sobre todo de la activación de la imagen de entrada, no de los parámetros.
- GPU recomendadas: cualquier GPU moderna de consumo es suficiente; el modelo cabe en CPU y en GPUs integradas. Para lotes grandes en producción se puede usar desde una RTX 3060/4090 hasta A100/H100, aunque el modelo no las aprovechará plenamente.
- Cabe en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: no hay información sobre integración con vLLM, llama.cpp, Ollama o TGI (no son aplicables a una CRNN). El despliegue natural es vía PyTorch y la librería/estilo PyLaia, cargando `model.safetensors`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa de la misma categoría (HTR de línea con CRNN CTC), se citan alternativas conocidas, pero sin valores de rendimiento verificados para esta ficha:

| Modelo | Arquitectura | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s44 | CRNN + BiLSTM 3 capas, CTC | 5,33 M | MIT | Hugging Face |
| Modelos PyLaia genéricos | CRNN + BiLSTM, CTC | no disponible | según modelo | Hugging Face / repos PyLaia |
| TrOCR (Microsoft) | Transformer encoder-decoder | cientos de M | MIT | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en HTR de línea con un conjunto de entrenamiento muy pequeño (1000 líneas, 74 escritores): la generalización a escritores, dominios y calidades de escaneo distintos de los del split HHD es limitada.
- CER de 0,1066 y WER de 0,4353 sobre el test: el WER alto indica numerosos errores a nivel de palabra; no es adecuado para transcripción sin revisión humana.
- No es un modelo de lenguaje: no genera texto libre, no razona, no admite instrucciones ni tool calling.
- El perfil de entrada esperado es imagen de línea con contraste estirado; no se documentan preprocesados alternativos.
- Posibles sesgos: los derivados de los 74 escritores de entrenamiento (estilo, lengua, calidad de escritura). No se documenta la composición del dataset.
- Riesgo de alucinación en el sentido de transcripciones incorrectas silenciosas; conviene adjuntar puntuaciones de confianza CTC.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de copyright. El licenciamiento del dataset fuente (`cyttic/hhd-optionb-split`) no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- No consta información sobre cuantización ni sobre formatos de despliegue ligeros (GGUF/ONNX no disponibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s44
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
