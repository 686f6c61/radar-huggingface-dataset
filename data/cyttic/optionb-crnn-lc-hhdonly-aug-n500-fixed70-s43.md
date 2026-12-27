# cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-fixed70-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) a nivel de línea, desarrollado por el usuario `cyttic` y publicado en Hugging Face con licencia MIT. Emplea una arquitectura CRNN con decodificación CTC de estilo PyLaia: cinco bloques convolucionales seguidos de un BiLSTM de tres capas, y está orientado a transcribir imágenes de líneas de texto manuscrito a cadenas de caracteres.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un lector de líneas entrenado desde cero sobre un subconjunto del *split* Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), en concreto la ejecución de curva de aprendizaje `lc_hhdonly_n500_fixed70_s43` con semilla 43, que utiliza 500 líneas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42) y un calendario fijo de 70 épocas.

Su interés radica en documentar el comportamiento de un CRNN CTC en régimen de pocos datos (500 líneas): sobre el conjunto de test (955 líneas, decodificación greedy con entrada con contraste estirado) obtiene un CER de 0,1482 y un WER de 0,5666. Es, por tanto, una referencia útil para estudiar curvas de aprendizaje y el efecto del aumento de datos en HTR más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC estilo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, además de `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN clásico con cabecera CTC: un extractor visual de cinco bloques convolucionales que reduce la imagen de la línea a una secuencia de características, seguido de un BiLSTM de tres capas que modela el contexto temporal y una capa de salida CTC que permite alinear secuencia de imagen y transcripción sin segmentación a nivel de carácter. Es el diseño característico de las herramientas de la familia PyLaia para transcripción de manuscritos.

El entrenamiento se realizó desde cero (*from scratch*) sobre el *split* HHD Option-B, usando 500 líneas de 29 escritores seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`), con un calendario fijo de 70 épocas y sin emplear los escritores de desarrollo. Se activó aumento de datos en tiempo de entrenamiento (referenciado como `exp42_pinkas/pinkas_augment.py`). En evaluación se aplicó estirado de contraste (*contrast-stretched input*) y decodificación greedy. No se documenta en la información disponible el número de tokens ni el uso de RLHF/DPO (no aplicable a un modelo CTC supervisado).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea a partir de imagen, con salida de transcripción mediante CTC.
- Decodificación greedy sobre la secuencia de salidas CTC.
- Manejo de entradas con contraste estirado para mejorar la legibilidad de trazos.
- Robustez parcial al estilo de escritura gracias al aumento de datos durante el entrenamiento.
- No dispone de generación de lenguaje natural, razonamiento simbólico, matemáticas, visión general ni tool calling.
- No dispone de soporte de agentes, modo de razonamiento ni capacidades multimodales más allá de leer una línea de texto manuscrito.
- Capacidades multilingües: no disponible (no se especifica el alfabeto ni los idiomas cubiertos en la model card).

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo puede transcribir líneas segmentadas previamente de documentos escaneados, útil en proyectos de preservación documental donde se dispone de un pipeline de segmentación de líneas y se requiere una transcripción automática con métricas de error publicadas (CER 0,1482).
- Procesamiento de formularios y registros manuscritos: integrado tras un detector de líneas, puede extraer campos escritos a mano en formularios administrativos, aunque con un WER de 0,5666 que exige revisión humana.
- Investigación en visión por computador para HTR: sirve como referencia reproducible (semilla 43, calendario fijo de 70 épocas) para estudiar curvas de aprendizaje con 500 líneas y comparar estrategias de aumento de datos.
- Evaluación comparativa de pipelines OCR: al publicar predicciones (`test_predictions.tsv`) y métricas (`results.json`), permite auditar errores de transcripción y comparar con otras arquitecturas CRNN o transformers en el mismo split.
- Prototipado educativo de arquitecturas CRNN/CTC: por su tamaño moderado (unos 5,3 millones de parámetros) y su licencia MIT, es adecuado para demostraciones sobre funcionamiento de CTC y redes recurrentes bidireccionales.
- Preprocesado en proyectos de humanidades digitales: transcripción asistida de cuadernos y cartas manuscritas para su posterior indexación, siempre con validación humana por el nivel de error actual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1482 |
| WER (Word Error Rate) | 0,5666 |

No se han publicado en la información disponible resultados de benchmarks comparativos con MMLU, HumanEval, GSM8K ni otros estándares, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,3 millones de parámetros y un CRNN de este tipo el modelo es muy ligero y cabe holgadamente en cualquier GPU de gama media, incluso en CPU.
- GPU recomendadas: no hay referencias específicas en la información disponible; por tamaño, culquier GPU consumer reciente (por ejemplo, RTX 20xx o superior) y también CPU son suficientes.
- Cabe en GPU consumer: sí, con criterio general por tamaño (no hay mediciones publicadas).
- Opciones de despliegue: no se documentan enlaces a vLLM, llama.cpp, Ollama ni TGI; el artefacto principal es `model.safetensors`, por lo que sería necesario el código de inferencia compatible con el formato PyLaia/CRNN para ejecutarlo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-fixed70-s43 | 5.329.926 | no disponible | CER 0,1482 / WER 0,5666 en test de 955 líneas | MIT | Hugging Face (`cyttic`) |
| Modelos CRNN de la familia PyLaia (referencia general) | no disponible | no disponible | no disponible | no disponible | repositorio PyLaia |
| Modelos HTR basados en transformers (p. ej. TrOCR, Kraken) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos concretos de modelos comparables en el mismo split HHD Option-B, por lo que la comparativa se limita a la categoria general.

## Limitaciones y advertencias

- WER de 0,5666 en test: la tasa de error a nivel de palabra es muy alta, por lo que la salida requiere revisión humana en cualquier uso real.
- Entrenado solo con 500 líneas de 29 escritores: la generalización a otros escritores, dominios o alfabetos no está garantizada.
- No se especifican idiomas ni alfabeto cubiertos; no disponible en la model card.
- Riesgo de alucinación: en un modelo CTC la salida está acotada al vocabulario de caracteres aprendido, pero no se documenta el inventario de caracteres, lo que impide valorar su cobertura en transliteraciones o símbolos especiales.
- Sesgos conocidos: no documentados; el sesgo de escritor procede del subconjunto de 29 escritores empleado.
- Restricciones de licencia: MIT permite uso comercial con atribución y conservación del aviso de copyright; no se indican restricciones adicionales en la información disponible.
- Caveats de producción: no hay pipeline declarado en el Hub, no se documentan procesos de conversión, ni scripts de inferencia, ni formato ONNX/quantización; el despliegue requiere el entorno de PyLaia u homólogo.
- Rendimiento dependiente del preprocesado: las métricas publicadas se obtuvieron con entrada con contraste estirado y decodificación greedy; otros preprocesados pueden degradar el CER/WER.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-fixed70-s43
- Split de datos referenciado en la model card: https://huggingface.co/cyttic/hhd-optionb-split
- Ficheros incluidos en el repositorio: `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento (accesibles desde la página del modelo).
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos adicionales.
