# cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed43

## Resumen

exp42-crnn-p3ft-aug-pinkasadapt-seed43 es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito, desarrollado por el usuario cyttic como parte de una serie de experimentos de adaptacion de dominio sobre documentos historicos. El modelo parte de un checkpoint previo (`cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`) y se afina con 564 lineas reales del corpus Pinkas, un conjunto de manuscritos hebreos historicos publicado en Zenodo en 2019.

Con 5.329.926 parametros, se trata de un modelo muy compacto orientado a lectura de lineas (line-level OCR/HTR) mediante decodificacion CTC. La relevancia es acotada: es un artefacto de investigacion con semilla fija (seed 43) para reproducir experimentos de adaptacion con aumento de datos, no un modelo de proposito general. No dispone de pipeline declarado ni de descargas registradas en Hugging Face.

El modelo reporta en su model card un CER de 0.1011 y un WER de 0.3480 sobre 3 paginas de desarrollo (108 lineas) del corpus Pinkas, evaluadas con decodificacion greedy y contraste estirado. Su utilidad principal es servir de referencia reproducible en experimentos de HTR sobre hebreo historico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capa recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN clasico para reconocimiento de texto en imagen: un extractor convolucional que produce una secuencia de caracteristicas, seguido de una capa recurrente que modela la secuencia temporal y una cabecera lineal con funcion de perdida CTC para alinear sin segmentacion explicita. No es un transformer ni un modelo generativo, por lo que no dispone de ventana de contexto en el sentido habitual.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` y se afina con 564 lineas reales de 18 paginas de adaptacion del corpus Pinkas, con semilla 43. Se aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (HTR) sobre documentos historicos.
- Decodificacion CTC con estrategia greedy reportada en la model card.
- Adaptacion de dominio a un estilo de escritura concreto (manuscritos Pinkas) partiendo de un modelo preentrenado.
- Aumento de datos integrado en el pipeline de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No dispone de capacidades multimodales mas alla de la entrada de imagen de linea de texto.
- No se documentan capacidades multilingues; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de documentos del estilo Pinkas, adecuado por su afinado especifico sobre 564 lineas reales de ese corpus.
- Investigacion en HTR: sirve como punto de partida reproducible (seed 43) para comparar estrategias de aumento de datos y adaptacion de dominio en reconocimiento de escritura historica.
- Linea base en pipelines de transcripcion asistida: con un CER de 0.1011 en desarrollo, puede generar transcripciones iniciales que un revisor humano corrija, reduciendo el esfuerzo manual.
- Experimentos de ajuste fino con pocos datos: sus 5,3 M de parametros permiten reentrenar o afinar en una sola GPU de consumo con conjuntos pequenos de lineas anotadas.
- Indexacion y busqueda de archivos historicos: las transcripciones generadas pueden alimentar indices de texto para busqueda sobre colecciones digitalizadas.
- Evaluacion de tecnicas de preprocesado: el modelo permite medir el impacto de normalizacion de contraste y otras transformaciones sobre el CER/WER en un corpus controlado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Metodo |
|---|---|---|---|
| CER | 0.1011 | 3 paginas de desarrollo Pinkas (108 lineas) | Greedy, contraste estirado |
| WER | 0.3480 | 3 paginas de desarrollo Pinkas (108 lineas) | Greedy, contraste estirado |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB dados los 5,3 M de parametros en precision completa; en la practica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090 o T4 cubren el requisito con holgura.
- Cabe en GPU de consumo sin problema, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN con CTC, requiere un runtime propio (PyTorch) y un pipeline de preprocesado de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (HTR sobre manuscritos historicos) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 564 lineas de 18 paginas del corpus Pinkas; la generalizacion a otros manuscritos, estilos o idiomas no esta documentada y probablemente sea limitada.
- El WER de 0.3480 en desarrollo indica una tasa de error por palabra elevada; no es adecuado para transcripcion automatica sin revision humana.
- La evaluacion se realiza sobre solo 108 lineas de 3 paginas, una muestra pequena que limita la fiabilidad estadistica de las metricas.
- Posible sobreajuste al estilo y al preprocesado del corpus Pinkas; el requisito de contraste estirado en la evaluacion sugiere sensibilidad a las condiciones de imagen.
- Riesgo de sesgo derivado del corpus de entrenamiento (manuscritos historicos de una tradicion concreta); no se documentan evaluaciones de sesgo.
- Licencia MIT para el modelo, pero el corpus Pinkas subyacente es CC-BY-4.0; conviene verificar las condiciones de atribucion si se redistribuyen datos derivados.
- No hay pipeline declarado en Hugging Face ni descargas registradas; el soporte y mantenimiento del modelo no estan garantizados.
- No debe tratarse como modelo de lenguaje: no genera texto libre, no responde a prompts y no soporta herramientas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Corpus Pinkas (Zenodo, 2019): no disponible el enlace directo en la informacion proporcionada
