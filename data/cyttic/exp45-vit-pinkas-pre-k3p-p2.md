# cyttic/exp45-vit-pinkas-pre-k3p-p2

## Resumen
`exp45-vit-pinkas-pre-k3p-p2` es un modelo de vision (ViT) para reconocimiento de texto manuscrito (OCR/HTR) entrenado con un cabezal CTC (Connectionist Temporal Classification). Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos (`exp42`) denominada "Pinkas pilot", concretamente la ejecucion `pre_k3p_P2`, y se ha entrenado desde cero (`pretrain from scratch`) con semilla 42 sobre un conjunto sintetico denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`.

Su relevancia reside en que aborda la transcripcion automatica de documentos manuscritos del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), un tipo de material historico cuya digitalizacion resulta costosa manualmente. El modelo cuenta con 88.496.664 parametros (unos 88,5 M) en un repositorio de 0,4 GB en formato `safetensors`, y se distribuye bajo licencia MIT, lo que facilita su reutilizacion y experimentacion.

Los resultados preliminares en el conjunto de desarrollo (3 paginas, 108 lineas, con contraste estirado y decodificacion greedy) son modestos: CER de 0,4042 y WER de 0,9095, lo que lo situa en una fase experimental temprana mas que en un estado de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabezal CTC para reconocimiento de texto |
| Parametros totales | 88.496.664 (aproximadamente 88,5 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
La arquitectura es un Vision Transformer (ViT) con un cabezal de decodificacion CTC, lo que indica un enfoque de reconocimiento de lineas de texto sin necesidad de segmentacion previa a nivel de caracter. El entrenamiento se realizo desde cero (`pretrain from scratch`) con la semilla 42, sobre un conjunto de datos sintetico denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, lo que sugiere 50.000 muestras generadas de manera sintetica.

Adicionalmente, durante el entrenamiento se aplico aumentacion de datos mediante el modulo `exp42_pinkas/pinkas_augment.py` ("train-time augmentation: on"). No se proporcionan datos sobre el numero de tokens, composicion detallada del dataset, ni si se empleo RLHF, DPO o aprendizaje supervisado convencional; la informacion disponible apunta a entrenamiento supervisado con CTC sobre pares imagen-transcripcion.

## Capacidades
- Reconocimiento de texto manuscrito (Handwritten Text Recognition, HTR) sobre lineas de documentos del corpus Pinkas.
- Decodificacion CTC con estrategia greedy para producir transcripciones directamente desde la imagen.
- Procesamiento de imagenes con contraste estirado (contrast-stretched), segun el protocolo evaluado en desarrollo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible (no es un modelo generativo de lenguaje).
- Razonamiento agente o multi-paso: no disponible.
- Capacidades especiales (modo pensamiento, vision adicional, audio): no disponibles; la unica modalidad es vision de entrada con salida de texto.

## Casos de uso
- Digitalizacion de registros historicos: el modelo puede transcribir lineas manuscritas del corpus Pinkas para construir colecciones consultables; resulta adecuado porque el entrenamiento sintetico con aumentacion esta disenado especificamente para ese tipo de trazo.
- Experimentacion academica en HTR: sirve como punto de partida para investigaciones sobre reconocimiento de escritura hebrea o semitica historica, dado que el codigo de aumentacion y los datos sinteticos son reproducibles (semilla 42).
- Generacion de datos etiquetados: las predicciones del modelo sobre paginas no etiquetadas pueden emplearse como preetiquetado para revisiones humanas, reduciendo el coste de anotacion pese al CER elevado.
- Comparativa de enfoques ViT+CTC: el modelo permite contrastar el rendimiento de un lector ViT-CTC entrenado desde cero frente a alternativas preentrenadas en documentos manuscritos.
- Prototipos de reconocimiento con contraste ajustado: el protocolo de evaluacion con contraste estirado permite reproducir el pipeline sobre imagenes degradadas.
- Investigacion sobre aumentacion de datos: comparar los resultados con y sin `pinxas_augment.py` permite medir la utilidad de la aumentacion en este dominio.

## Benchmarks y rendimiento
Los unicos resultados cuantitativos disponibles son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metricas | Valor |
|---|---|
| CER (Character Error Rate) | 0,4042 |
| WER (Word Error Rate) | 0,9095 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje general. No se dispone de datos de comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible. Con 88,5 M de parametros en `float32` el peso serian unos 354 MB; en `float16` unos 177 MB, pero estas son estimaciones derivadas del numero de parametros, no datos oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, seria ejecutable en GPUs consumer de gama media o incluso en CPU, pero no hay confirmacion oficial.
- Opciones de despliegue: no disponible (solo se publican pesos `safetensors`; no hay indicacion de soporte en vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos en la informacion proporcionada. Modelos alternativos de HTR como TrOCR, Kraken o CRNN son candidatos teoricos de comparacion, pero no se dispone de resultados de benchmarks de `exp45-vit-pinkas-pre-k3p-p2` frente a ellos. Comparativa: no disponible.

## Limitaciones y advertencias
- Rendimiento bajo: CER de 0,4042 y WER de 0,9095 sobre 108 lineas de desarrollo indican que aproximadamente 4 de cada 10 caracteres y 9 de cada 10 palabras son incorrectos; no apto para transcripcion automatica sin revision humana.
- Evaluacion limitada: la validacion se realizo sobre solo 3 paginas (108 lineas), por lo que las metricas tienen alta incertidumbre estadistica.
- Conjunto de entrenamiento sintetico: el modelo se entreno sobre datos generados (`heb-pinkasglyph-k3p-llmgen-50k`), lo que puede provocar brecha de dominio frente a documentos reales.
- Dependencia del preprocesado: los resultados reportados corresponden a imagenes con contraste estirado; el rendimiento sobre imagenes sin ese preprocesado no esta documentado.
- Idioma: la identificacion de idiomas figura como "no disponible" en los metadatos; aunque el dataset Pinkas es de escritura hebrea, no se confirma explicitamente el soporte linguistico.
- Licencia MIT para el modelo, pero los datos subyacentes (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que el uso debe respetar la atribucion correspondiente.
- Modelo experimental (prefijo `exp45`, `pre_k3p_P2`): disenado como pilot, sin garantias de estabilidad ni soporte.
- Riesgo de alucinacion: al ser un modelo CTC restrictivo, no genera texto libre, pero puede producir transcripciones plausibles incorrectas en lineas degradadas.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p2
- Dataset sintetico citado: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (no se proporciona URL directa en la informacion disponible)
- Dataset Pinkas original: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (no se proporciona URL directa en la informacion disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada
