# cyttic/exp42-ctc-p3augft-aug-k3p

## Resumen

exp42-ctc-p3augft-aug-k3p es un modelo de reconocimiento de escritura manuscrita historica basado en un transformer tipo Vision Transformer (ViT) con cabecera CTC, desarrollado por el autor cyttic dentro de la serie experimental "exp42" (Pinkas pilot). El modelo resuelve la transcripcion automatica de lineas de texto manuscrito del corpus Pinkas, un conjunto de registros comunitarios judios historicos, mediante un enfoque de reconocimiento de texto en imagen (OCR/HTR) sin necesidad de segmentacion previa a nivel de caracter.

El modelo es un fine-tune del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y se ha entrenado con 83 lineas reales del corpus Pinkas repartidas en 3 paginas de adaptacion, aplicando aumentacion de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). Con 87.279.756 parametros y un peso de repositorio de 0,3 GB, es un modelo compacto orientado a investigacion en HTR historico mas que a produccion general.

Su relevancia es acotada y experimental: se publica con licencia MIT y pesos en safetensors, e incluye artefactos de evaluacion (results.json, dev_predictions.tsv, log de entrenamiento). Los resultados reportados en el conjunto de desarrollo son CER 0,2635 y WER 0,7362 sobre 108 lineas de 3 paginas, lo que indica un rendimiento modesto propio de un piloto con pocos datos de adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto en linea |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa imagenes de linea, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito historico; idioma no declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto manuscrito en imagen: un backbone ViT que codifica la imagen de la linea de texto y una cabecera de clasificacion con perdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de caracteres sin segmentacion explicita. El checkpoint parte de un modelo previo de la misma serie (`exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`), sobre el que se aplica un fine-tune de adaptacion.

El entrenamiento de adaptacion utiliza 83 lineas reales del corpus Pinkas distribuidas en 3 paginas, con semilla 42 y aumentacion de datos activada en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo CTC de vision). Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (HTR/OCR), con salida de secuencia de caracteres mediante decodificacion CTC.
- Manejo de lineas de texto sin segmentacion previa a nivel de caracter, gracias a la alineacion CTC.
- Adaptacion a un dominio especifico (manuscrito historico del corpus Pinkas) mediante fine-tune.
- Evaluacion con decodificacion greedy reportada en el conjunto de desarrollo.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades multimodales mas alla de la entrada de imagen.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas de manuscrito del corpus Pinkas para proyectos de preservacion documental, aprovechando su adaptacion especifica a ese dominio y su formato de salida CTC.
- Investigacion en HTR historico: sirve como punto de partida o linea base para experimentos de reconocimiento de escritura manuscrita, dado que incluye log de entrenamiento y predicciones de desarrollo para reproducibilidad.
- Generacion de transcripciones auxiliares para revision humana: las salidas del modelo pueden alimentar herramientas de correccion asistida, donde un revisor humano valida y corrige el texto (adecuado por su CER de 0,2635, que requiere supervision).
- Fine-tune sobre nuevos corpus: al ser un checkpoint intermedio de una serie, puede reutilizarse como inicializacion para adaptar el reconocimiento a otras colecciones manuscritas con pocas lineas anotadas.
- Experimentacion con aumentacion de datos: el script de aumentacion incluido permite estudiar el impacto de tecnicas de data augmentation en HTR con datasets pequenos.
- Docencia y prototipado en vision por computador: modelo ligero (87 M de parametros, 0,3 GB) apto para entornos de laboratorio y pruebas de concepto de pipelines OCR/HTR.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2635 |
| WER (Word Error Rate) | 0,7362 |
| Lineas de evaluacion | 108 |
| Paginas de evaluacion | 3 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,3 M de parametros en precision FP32 el peso ronda los 0,35 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; modelos como RTX 3060, RTX 4090, A100 o H100 no suponen cuello de botella por memoria.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo ViT+CTC, requeriria un servidor de inferencia propio (por ejemplo, con PyTorch y Transformers o codigo especifico del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (HTR historico con ViT+CTC) ni datos de rendimiento de terceros para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Rendimiento modesto: CER de 0,2635 y WER de 0,7362 sobre el conjunto de desarrollo indican que la transcripcion requiere revision humana y no es apta para uso autonomo en produccion.
- Entrenamiento con muy pocos datos: solo 83 lineas reales de adaptacion en 3 paginas, lo que limita la generalizacion fuera del corpus Pinkas.
- Dominio muy especifico: el modelo esta adaptado a manuscrito historico del corpus Pinkas; su rendimiento en otros tipos de escritura o idiomas no esta documentado.
- Riesgo de alucinacion: en modelos CTC la salida esta restringida al vocabulario de caracteres aprendido, pero pueden aparecer sustituciones, omisiones e inserciones erroneas, especialmente en lineas con ruido o contraste bajo.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus historico concreto, puede reflejar las caracteristicas paleograficas y ortograficas de ese corpus.
- Restricciones de licencia: el modelo se publica bajo MIT, lo que permite uso comercial; sin embargo, los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0 y conviene verificar el cumplimiento de atribucion en usos derivados.
- Caveat para produccion: no se documentan cuantizaciones, formatos de despliegue estandar ni pipeline de inferencia; la integracion requeriria trabajo adicional de ingenieria.
- Idiomas soportados no declarados: no es posible confirmar la cobertura linguistica del modelo a partir de la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-k3p
- Checkpoint base del fine-tune: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la informacion disponible; referencia citada como *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0.
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
