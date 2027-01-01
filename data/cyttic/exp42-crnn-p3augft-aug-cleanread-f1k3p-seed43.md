# cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-cleanread-f1k3p-seed43` es un modelo de reconocimiento de texto manuscrito (HWR) basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, desarrollado por el usuario `cyttic` en el contexto del proyecto experimental "Pinkas" (exp42). El modelo se obtiene por ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43` con semilla 43, y esta especializado en la lectura de lineas manuscritas del dataset Pinkas.

Con 5.329.926 parametros, es un modelo compacto orientado a la transcripcion linea a linea de manuscritos historicos en hebreo (el dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El ajuste fino se realizo sobre 83 lineas reales de Pinkas procedentes de 3 paginas de adaptacion, con aumento de datos activado (rotacion A1, fold 1) y paginas retenidas explicitamente listadas. En el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy) alcanza un CER de 0,1493 y un WER de 0,4837.

Su relevancia es acotada pero clara: demuestra el uso de un modelo pequeno y entrenable en una unica GPU para tareas de transcripcion de manuscritos historicos con licencia MIT, lo que facilita su reutilizacion y adaptacion a nuevos dominios o colecciones documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de texto, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre el dataset Pinkas, manuscrito hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN+CTC habitual para reconocimiento de texto en imagenes de linea: un extractor de caracteristicas convolucional seguido de capas recurrentes y una cabeza de clasificacion entrenada con perdida CTC, que permite alinear secuencias sin segmentacion a nivel de caracter. El checkpoint concreto es un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43`, con semilla 43.

El ajuste fino utilizo 83 lineas reales de Pinkas correspondientes a 3 paginas de adaptacion, con aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py` (rotacion A1, fold 1). Se retuvieron las paginas `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1` como conjunto de evaluacion. Los datos proceden del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a un modelo de reconocimiento de texto.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) a nivel de linea sobre imagenes del dataset Pinkas.
- Decodificacion CTC con estrategia greedy, segun la evaluacion reportada.
- Transcripcion de lineas manuscritas en hebreo (dominio del dataset Pinkas).
- Aumento de datos durante el entrenamiento (rotacion A1, fold 1) para mejorar la robustez frente a variaciones geometricas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje generativo.
- No dispone de capacidades multilingues documentadas ni de modo de razonamiento think.
- Salidas disponibles en el repositorio: predicciones de desarrollo (`dev_predictions.tsv`), resultados agregados (`results.json`) y registro de entrenamiento.

## Casos de uso

- Transcripcion de registros manuscritos historicos: el modelo transcribe lineas de imagenes del dataset Pinkas, adecuado para digitalizar documentos de archivo con un modelo de 5,3 M de parametros que puede ejecutarse en CPU o en GPU de gama baja.
- Linea base para experimentos de adaptacion de dominio: al ser un finetune de 83 lineas reales, sirve como referencia para medir la ganancia de tecnicas de aumento de datos (rotacion A1) o de ajuste fino con pocos datos.
- Evaluacion comparativa en investigacion de HWR: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que permite reproducir el CER (0,1493) y el WER (0,4837) sobre las 108 lineas de desarrollo.
- Integracion en pipelines de digitalizacion de archivos: al tener licencia MIT y pesos en safetensors, puede empaquetarse en un servicio de inferencia por linea de imagen dentro de un flujo de digitalizacion documental.
- Prototipado de OCR historico en entornos con recursos limitados: con 5,3 M de parametros cabe en cualquier GPU consumer e incluso en CPU, lo que facilita pruebas rapidas sin infraestructura dedicada.
- Generacion de datos sinteticos o aumentados para entrenamiento: el modelo puede usarse como referencia para comparar predicciones sobre lineas aumentadas (rotacion) y validar la robustez del pipeline de aumento.
- Control de calidad de transcripciones: comparando las predicciones del modelo con transcripciones humanas se pueden detectar lineas problematicas (el WER de 0,4837 indica margen amplio de mejora) para revision manual priorizada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1493 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |
| WER | 0,4837 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 M de parametros, aproximadamente 21 MB en fp32), dominada por las activaciones de las capas convolucionales y recurrentes; no se documenta una medicion concreta.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada; tambien cabe en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer y en CPU.
- Opciones de despliegue: no se documentan frameworks concretos; al estar en safetensors, puede cargarse con PyTorch o librerias compatibles. No hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un CRNN).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleanread-f1k3p-seed43 | 5.329.926 | no aplica (linea de imagen) | CER 0,1493 / WER 0,4837 en dev | MIT | Hugging Face (0 descargas) |
| exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43 | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos CRNN+CTC para HWR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada; la unica referencia directa es el checkpoint base del que deriva este ajuste fino.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 83 lineas reales de Pinkas (manuscrito hebreo); el rendimiento fuera de ese dominio no esta documentado.
- WER elevado (0,4837) en desarrollo, lo que indica que la transcripcion a nivel de palabra requiere revision humana en un flujo de produccion.
- CER de 0,1493 sobre 108 lineas de desarrollo con contraste estirado y decodificacion greedy; no hay evaluacion con otras condiciones de imagen ni con otras estrategias de decodificacion.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres propias de CTC; no se han documentado analisis de errores por tipo.
- Sesgos conocidos: no disponibles; el modelo se evalua solo sobre paginas del dataset Pinkas, con posibles sesgos de estilo de escritura y de calidad de escaneo del corpus.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (Pinkas, Zenodo 2019) son CC-BY-4.0, por lo que su reutilizacion debe respetar la atribucion del corpus.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB reportado, lo que sugiere un artefacto experimental sin validacion externa.
- No se documentan idiomas soportados, cuantizaciones ni formatos de despliegue alternativos; no hay garantia de compatibilidad con frameworks de inferencia estandar sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
