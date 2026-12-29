# cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed44

## Resumen

`cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed44` es un modelo de Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito (HWR/OCR de linea), desarrollado por el usuario `cyttic`. Forma parte de una serie de experimentos ("Pinkas pilot", exp42/exp45) centrados en la lectura de lineas manuscritas del dataset Pinkas, un corpus de manuscritos historicos en hebreo/arameo publicado en Zenodo en 2019.

El modelo es un finetune del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3` con semilla 44, entrenado sobre 83 lineas reales de Pinkas procedentes de 3 paginas de adaptacion, con aumento de datos activado (rotacion A1 fold 2). Su relevancia es acotada: se trata de un experimento de investigacion de un autor individual, sin descargas ni likes en el Hub, orientado a validar una configuracion concreta de entrenamiento sobre un dataset especifico de transcripcion manuscrita, no un modelo de proposito general.

El checkpoint incluye pesos en `safetensors` (88.496.664 parametros, ~0,4 GB) y artefactos de evaluacion (`results.json`, `dev_predictions.tsv`, log de entrenamiento). La licencia es MIT, aunque los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que conviene tener en cuenta si se redistribuye o se usa comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de lineas de texto |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset Pinkas contiene manuscritos historicos en hebreo/arameo, pero la model card no lo declara explicitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder ViT + decoder CTC: la imagen de una linea manuscrita se procesa con un Vision Transformer y la secuencia de caracteres se decodifica de forma greedy mediante CTC. No es un modelo autorregresivo de lenguaje, sino un reconocedor de lineas de texto a partir de imagen.

El entrenamiento parte del checkpoint preentrenado `cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3` y se afina sobre 83 lineas reales de Pinkas distribuidas en 3 paginas de adaptacion, con la semilla 44. Se activo aumento de datos en tiempo de entrenamiento segun `exp42_pinkas/pinkas_augment.py`, incluyendo rotacion A1 fold 2. Las paginas retenidas para evaluacion son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se detallan en la model card el numero de tokens, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en un modelo CTC de vision).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion imagen a secuencia de caracteres).
- Decodificacion CTC greedy sobre imagenes de linea, con contraste ajustado en las paginas de desarrollo.
- Aumento de datos de entrenamiento con rotaciones (rotacion A1 fold 2) para robustez frente a inclinacion.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general: su unica tarea es la transcripcion de lineas manuscritas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al dominio del dataset Pinkas.
- No dispone de modo thinking, audio ni capacidades multimodales mas alla de la entrada de imagen.

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas de paginas escaneadas, util para proyectos de humanidades digitales que necesiten pasar de imagen a texto indexable en hebreo/arameo historico.
- Prototipado de pipelines OCR para archivos con caligrafia similar a la del dataset Pinkas: sirve como punto de partida para evaluar la viabilidad de un lector ViT+CTC antes de escalar a un corpus mayor.
- Investigacion en reconocimiento de escritura manuscrita (HWR): el checkpoint y sus artefactos (`results.json`, `dev_predictions.tsv`) permiten reproducir y comparar configuraciones de aumento de datos y semillas en experimentos controlados.
- Generacion de transcripciones preliminares para revision humana: con CER 0.1730 en dev, las salidas pueden usarse como borrador que un paleografo corrige, reduciendo el tiempo de tecleo manual.
- Evaluacion de tecnicas de adaptacion con pocos datos: al estar afinado sobre solo 83 lineas reales, sirve como caso de estudio de fine-tuning de bajo recurso en OCR manuscrito.
- Integracion en herramientas de anotacion: el modelo puede alimentar un asistente de etiquetado que proponga transcripciones linea a linea y el anotador acepte o corrija, acelerando la creacion de ground truth para nuevos manuscritos.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card corresponden al conjunto de desarrollo (3 paginas, 108 lineas, contraste ajustado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1730 |
| WER (Word Error Rate) | 0.5528 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | Greedy |
| Preprocesado | Contraste ajustado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo OCR de lineas manuscritas. Tampoco se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ViT de ~88,5 M de parametros (~0,35 GB en fp32, ~0,18 GB en fp16), la inferencia cabe holgadamente en cualquier GPU consumer; el consumo real dependera de la resolucion de las imagenes de linea y del tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para un modelo de este tamano las GPU consumer son la opcion natural.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: al ser un checkpoint `safetensors` con arquitectura ViT+CTC, el despliegue tipico seria via PyTorch o `transformers`/`timm` con un script de inferencia propio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo OCR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion en la informacion proporcionada. El modelo pertenece a la categoria de reconocedores de texto manuscrito basados en ViT+CTC, donde existen alternativas como TrOCR (Microsoft), Kraken o Calamari, pero la model card no incluye comparaciones con ninguno de ellos y no se han encontrado metricas comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed44 | 88,5 M | no aplica | CER 0.1730 / WER 0.5528 en dev Pinkas | MIT | Hugging Face (0 descargas) |
| Alternativas (TrOCR, Kraken, Calamari) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente sobre el dataset Pinkas (manuscritos historicos en hebreo/arameo); su rendimiento fuera de ese dominio y estilo caligrafico sera previsiblemente pobre.
- Riesgo de alucinacion: en OCR, el riesgo se manifiesta como sustituciones, inserciones y omisiones de caracteres; el WER de 0.5528 en dev indica que mas de la mitad de las palabras contienen al menos un error, por lo que las salidas requieren revision humana.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje y no tiene ventana de contexto; el soporte linguistico no esta declarado y se limita al dominio de entrenamiento.
- Restricciones de licencia: el modelo se publica bajo MIT, pero el dataset de entrenamiento (Pinkas Dataset, Zenodo 2019) esta bajo CC-BY-4.0, lo que exige atribucion si se redistribuyen datos derivados.
- Caveat para produccion: se trata de un experimento de investigacion con 0 descargas y 0 likes, afinado sobre solo 83 lineas reales; no hay evidencia de robustez en produccion ni de generalizacion a otras fuentes.
- El checkpoint depende de un preentrenado concreto (`cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3`) y de un pipeline de preprocesado especifico (contraste ajustado, rotacion A1 fold 2); reproducir los resultados requiere replicar esas condiciones.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita su despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed44
- Checkpoint preentrenado referenciado: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
