# cyttic/exp42-crnn-p3ft-k6p-seed43

## Resumen

exp42-crnn-p3ft-k6p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic bajo el identificador de proyecto "Pinkas pilot (exp42)". Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, entrenado con 136 líneas reales del dataset Pinkas repartidas en 6 páginas del conjunto de adaptación, con semilla 43.

El modelo no es un modelo de lenguaje generativo sino un lector de líneas de texto manuscrito histórico, orientado a la transcripción de documentos sefardíes del corpus Pinkas. Su relevancia es acotada: es un experimento de investigación sobre adaptación de dominio en OCR histórico, no un modelo de propósito general. Con 5.329.926 parámetros, es un modelo muy pequeño que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.

La información pública disponible es escasa: la model card no detalla arquitectura interna, composición del dataset de preentrenamiento, ni resultados de benchmarks estándar. Los únicos datos de rendimiento publicados son CER 0.2205 y WER 0.6482 sobre el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea de texto, no de contexto tokenizado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (orientado a texto manuscrito del corpus Pinkas, presumiblemente hebreo/aljamiado; no confirmado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, segun indica el nombre del run (`crnn CTC reader`). No se detalla en la model card el numero de capas convolucionales, el tipo de capa recurrente (LSTM/GRU), la dimension oculta ni el vocabulario de salida. El modelo parte de un checkpoint previo (`exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`) y se ajusta finamente con 136 lineas reales del dataset Pinkas correspondientes a 6 paginas del conjunto de adaptacion, con semilla 43.

El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). No se documenta el numero de tokens, la composicion completa del dataset de preentrenamiento ni si hubo tecnicas de aumento de datos mas alla del estiramiento de contraste aplicado en evaluacion. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, que no se han podido inspeccionar en esta ficha.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR/HWR) mediante decodificacion CTC.
- Transcripcion de lineas del corpus historico Pinkas (documentos sefardies).
- Adaptacion de dominio mediante finetune sobre un checkpoint previo del mismo proyecto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla de la entrada de imagen de linea de texto.
- Capacidades multilingues: no documentadas; el modelo esta especializado en el dominio Pinkas.

## Casos de uso

- Transcripcion asistida de manuscritos sefardies del corpus Pinkas: el modelo recibe imagenes de linea y devuelve la secuencia de caracteres, util para digitalizar fondos historicos con revision humana posterior dado el CER de 0.2205.
- Investigacion en adaptacion de dominio para OCR historico: sirve como punto de partida para experimentos de finetune con pocas lineas (136 en este caso) y comparar el efecto de la semilla y del checkpoint previo.
- Generacion de transcripciones preliminares para indexacion y busqueda: aunque el WER es alto (0.6482), permite crear un indice aproximado que luego se corrige manualmente.
- Estudio de decodificacion CTC en documentos con contraste variable: el modelo se evalua con contraste estirado y decodificacion greedy, lo que lo hace util para analizar el impacto del preprocesado.
- Reproduccion de experimentos (seed 43): el repositorio incluye log de entrenamiento y predicciones de desarrollo, lo que facilita la replicacion en entornos de investigacion.
- Prototipado en CPU o GPU de gama baja: con 5,3 M de parametros, se puede desplegar en portatiles para pruebas de concepto de OCR historico sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.2205 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.6482 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos de OCR historico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parametros, ~21 MB de pesos); en la practica, el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU moderna, incluida RTX 3060, RTX 4090, A100 o H100; el modelo no aprovechara la capacidad de GPUs de gama alta.
- Cabe en cualquier GPU de consumo e incluso en CPU; tambien en dispositivos embebidos con suficiente memoria para el preprocesado de imagen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un CRNN-CTC); el despliegue requeriria un wrapper propio en PyTorch con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de OCR historico ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0.2205 y WER 0.6482 en el conjunto de desarrollo indican que la transcripcion requiere revision humana en practicamente todos los casos.
- Conjunto de evaluacion muy pequeno (108 lineas de 3 paginas), por lo que las metricas tienen alta varianza y no garantizan generalizacion.
- Entrenado con solo 136 lineas reales de 6 paginas: riesgo alto de sobreajuste al dominio y a las condiciones de captura de esas paginas.
- No se documentan sesgos conocidos, pero al estar especializado en un unico corpus historico, su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres propias de CTC; no genera texto libre, pero puede producir transcripciones incorrectas con alta confianza.
- Licencia MIT para el modelo, pero los datos Pinkas estan bajo CC-BY-4.0, lo que exige atribucion en usos derivados.
- No se documentan limitaciones de idioma, pero la especializacion en el corpus Pinkas restringe su uso a ese tipo de escritura.
- Para produccion: no hay pipeline, demo ni integracion documentada; seria necesario construir el preprocesado de imagen y la decodificacion CTC.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k6p-seed43
- Checkpoint previo: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la informacion disponible.
