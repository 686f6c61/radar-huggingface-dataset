# cyttic/exp42-ctc-b1-pinkasreal-k3p

## Resumen

`exp42-ctc-b1-pinkasreal-k3p` es un modelo de reconocimiento de texto manuscrito (lector CTC) desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de un ajuste fino de un ViT (Vision Transformer) para transcripcion de lineas de la coleccion historica Pinkas, un corpus de registros manuscritos hebreos. El nombre interno de la ejecucion (`b1_k3_s42`) indica el piloto "Pinkas" dentro de la serie experimental `exp42`, con semilla 42 y entrenamiento desde cero sobre 83 lineas reales extraidas de 3 paginas de adaptacion.

El modelo tiene 87.279.756 parametros y ocupa unos 0,3 GB en el repositorio, lo que lo hace ligero y desplegable en hardware modesto. Su relevancia radica en ser un ejemplo de ajuste de un lector OCR/HTR sobre un corpus documental historico muy reducido, con metricas de desarrollo (CER 0,5668 y WER 1,0283) que reflejan las dificultades propias de la escritura manuscrita hebrea con pocos datos.

La licencia `cc-by-nc-sa-4.0` restringe el uso a fines no comerciales y exige compartir las obras derivadas bajo la misma licencia, un aspecto critico para cualquier integracion en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC ("vit CTC reader") |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre lineas de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; entrenado sobre datos Pinkas (manuscrito hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lector HTR consistente en un Vision Transformer que recibe imagenes de lineas manuscritas y una cabeza de Connectionist Temporal Classification (CTC) que decodifica la secuencia de caracteres sin necesidad de segmentacion previa. El ajuste se realizo desde cero ("finetune from scratch"), con semilla 42, sobre 83 lineas reales de 3 paginas de adaptacion del conjunto Pinkas.

Los datos proceden del corpus *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). El modelo card menciona un log de entrenamiento, un fichero `results.json` y predicciones de desarrollo (`dev_predictions.tsv`), pero no detalla hiperparametros, numero de tokens de vision, resolucion de entrada ni si hubo aumentos de datos. No se indica uso de RLHF ni DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR/OCR) sobre imagenes de lineas, mediante decodificacion CTC voraz.
- Transcripcion de lineas manuscritas hebreas del corpus Pinkas.
- Generacion de secuencias de caracteres a partir de imagenes, sin segmentacion manual previa.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad fuera de la vision de entrada.
- No se documenta soporte multilingue ni modo "thinking".

## Casos de uso

- Digitalizacion de registros historicos Pinkas: el modelo puede transcribir lineas de libros comunitarios manuscritos en hebreo para su catalogacion y busqueda posterior, aprovechando su salida CTC sin segmentacion manual.
- Investigacion en HTR con pocos datos: sirve como linea base reproducible (semilla 42, 83 lineas) para comparar tecnicas de aumentacion o ajuste sobre corpus historicos pequenos.
- Prototipado de pipelines OCR en archivos y bibliotecas: el tamano reducido (0,3 GB, 87M parametros) permite ejecutarlo en equipos de investigacion sin GPU de gama alta.
- Validacion de metricas CER/WER: las predicciones de desarrollo incluidas (`dev_predictions.tsv`) permiten auditar el comportamiento del decodificador CTC frente a anotaciones reales.
- Pruebas de decodificacion CTC: util para experimentar con decodificadores voraces frente a decodificadores con modelo de lenguaje en tareas de HTR.
- Docencia y formacion en vision por computador aplicada a patrimonio documental: modelo pequeno, ligero y con documentacion de ejecucion basica.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,5668 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |
| WER | 1,0283 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no son aplicables a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- Con 87,3M de parametros, la inferencia en precisión completa ronda 0,35 GB de pesos; en fp16 aproximadamente 0,17 GB, mas memoria de activaciones segun la resolucion de las imagenes de linea.
- Cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 e incluso en GPU integradas o CPU para lotes pequenos.
- Opciones de despliegue: ejecucion directa con PyTorch/Transformers y ONNX Runtime; no se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI (probablemente no aplicables a un lector de vision CTC).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k3p | 87,3M | no disponible | CER 0,5668 / WER 1,0283 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas HTR especificas de Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR/HTR genericos (p. ej. TrOCR, Kraken) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas publicadas para este modelo concreto en la informacion proporcionada; las filas de alternativas se dejan explicitamente sin datos.

## Limitaciones y advertencias

- Metricas de desarrollo altas (CER 0,5668, WER 1,0283): el modelo comete errores frecuentes y no es apto para transcripcion automatica sin revision humana.
- Entrenado solo con 83 lineas reales de 3 paginas: generalizacion muy limitada del dominio y riesgo de sobreajuste a ese escaso conjunto.
- El texto de destino es manuscrito hebreo; no se documenta soporte para otros idiomas ni escrituras.
- No se proporciona informacion sobre sesgos; al trabajar con documentos historicos hay riesgo de errores sistematicos en nombres propios y cifras.
- Riesgo de alucinacion/insercion de caracteres por el decodificador CTC voraz sin modelo de lenguaje.
- La licencia CC-BY-NC-SA-4.0 prohibe el uso comercial y obliga a compartir derivados bajo la misma licencia.
- El modelo no peldaño de produccion por su rendimiento reportado y la ausencia de validacion fuera de 3 paginas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k3p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada.
