# cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) basado en una red convolucional recurrente (CRNN) con cabecera CTC, desarrollado por el usuario `cyttic` dentro de su serie experimental "exp42" (piloto Pinkas). El modelo esta especializado en la lectura de lineas manuscritas del dataset Pinkas (registros manuscritos historicos en hebreo), y se ha obtenido mediante fine-tuning sobre el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k` con semilla 42 y aumento de datos activado.

Con 5.329.926 parametros, es un modelo pequeno orientado a transcripcion linea a linea, no a generacion de texto general. Su relevancia radica en que forma parte de una linea de trabajo reproducible (checkpoints, predicciones de dev, log de entrenamiento y datos academicos citados) sobre reconocimiento de escritura historica, un nicho donde los modelos comerciales suelen rendir mal por falta de cobertura de alfabetos y estilos documentales.

La model card reporta un CER de 0,1260 y un WER de 0,4278 sobre un conjunto de validacion de 108 lineas en 3 paginas, evaluadas con decodificacion greedy y contraste estirado. No hay pipeline declarado en el Hub, no se listan idiomas soportados y el repositorio no presenta descargas ni interacciones publicas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera de decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo secuencial linea a linea, sin ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles en metadatos; la model card indica datos del Pinkas Dataset (manuscritos historicos en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un lector CRNN con CTC. No se detallan el numero de capas, el tipo de capa recurrente (LSTM/GRU), la resolucion de entrada ni el alfabeto objetivo. El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k` (fine-tuning), con semilla 42 y aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. La variante de aumento corresponde a "A1 rotation fold 0".

Los datos de fine-tuning consisten en 108 lineas reales de Pinkas procedentes de 3 paginas de adaptacion, mas 160 lineas de otras paginas cuyas etiquetas fueron predichas por el modelo de 3 paginas, sin usar transcripciones de referencia ("no transcripts used"). Se retuvieron como paginas held-out las siguientes: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se menciona RLHF, DPO ni otra etapa de alineacion, lo cual es coherente con una tarea de transcripcion supervisada.

## Capacidades

- Reconocimiento automatico de escritura manuscrita (OCR/HWR) a nivel de linea, con salida de secuencia mediante CTC.
- Transcripcion de lineas de los documentos del Pinkas Dataset (manuscritos historicos en hebreo).
- Adaptacion a un dominio concreto mediante fine-tuning con pocas lineas etiquetadas (108 lineas reales en esta ejecucion).
- Aumento de datos de entrenamiento basado en rotacion y transformaciones del script `pinkas_augment.py`.
- Evaluacion reproducible con predicciones por linea exportadas a TSV (`dev_predictions.tsv`) y metricas en `results.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre: no es un modelo de lenguaje.
- No se declaran capacidades multimodales, de audio ni modo "thinking".

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas del Pinkas Dataset con un CER de 0,1260; es adecuado para proyectos de preservacion documental donde se acepta una tasa de error moderada y se revisa manualmente.
- Pipeline de etiquetado asistido: puede preanotar lineas para que un revisor humano corrija, reduciendo el coste frente a transcripcion manual completa.
- Generacion de pseudoetiquetas para mayor entrenamiento: la propia model card documenta el uso de predicciones de un modelo previo como etiquetas de 160 lineas; este modelo sirve a su vez como generador de datos para la siguiente iteracion.
- Investigacion reproducible en HWR: al publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sirve como baseline auditable para comparar tecnicas de aumento y fine-tuning.
- Evaluacion de tecnicas de aumento de datos: la variante "A1 rotation fold 0" permite medir el efecto de la rotacion sobre el CER/WER frente a checkpoints hermanos de la misma serie.
- Prototipaje en entornos con recursos muy limitados: con 5,33 M de parametros, la inferencia cabe en CPU o en GPU de gama baja, lo que facilita experimentos locales sin infraestructura de GPU de datacenter.
- Integracion en visores de documentos: para proyectos donde cada linea se procesa por separado y no se requiere gestion de contexto largo ni generacion.

## Benchmarks y rendimiento

Resultados reportados en la model card (conjunto de validacion de 3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1260 |
| WER | 0,4278 |

No se han proporcionado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita en la informacion proporcionada; con 5,33 M de parametros (aprox. 21 MB en fp32 y 11 MB en fp16), el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3050/3060/4090; tambien es viable en CPU.
- Cabe en consumer GPU: si, con amplisimo margen (menos de 1 GB de VRAM en la mayoria de configuraciones).
- Opciones de despliegue: inferencia directa con PyTorch (formato safetensors); no se documentan exportaciones a ONNX, TorchScript, GGUF, vLLM, TGI, llama.cpp ni Ollama, y estos motores de LLM no aplican a un CRNN-CTС.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se proporcionan comparativas con otros modelos en la informacion disponible. Como referencia estructural, un CRNN-CTС de 5,33 M de parametros es un orden de magnitud menor que los modelos de reconocimiento de escritura habituales basados en transformadores (por ejemplo, lineas de trabajo HTR con decenas o centenares de millones de parametros), pero no se dispone de datos verificados para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | CER/WER dev | Licencia |
|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p | 5.329.926 | no aplica | CER 0,1260 / WER 0,4278 | MIT |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos; el modelo esta entrenado sobre un corpus documental concreto (Pinkas), por lo que su comportamiento fuera de ese estilo grafico y de ese alfabeto es incierto.
- Riesgo de alucinacion: en un CRNN-CTС la salida es una transcripcion directa sin generacion libre, pero el decodificador puede producir inserciones, omisiones y sustituciones; el WER de 0,4278 implica que casi la mitad de las palabras de dev difieren de la referencia, por lo que no debe usarse sin revision humana.
- Limitaciones de idioma: los metadatos del Hub no declaran idiomas; la model card vincula los datos al Pinkas Dataset, de modo que la cobertura fuera de hebreo historico manuscrito no esta garantizada.
- Restricciones de licencia: pesos bajo MIT, con uso comercial permitido siempre que se respete la atribucion; los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) se publican bajo CC-BY-4.0, lo que anade obligaciones de atribucion sobre el corpus.
- Caveats para produccion: repositorio sin descargas ni likes publicos, sin pipeline declarado y con fecha de creacion muy reciente (2026-12-28); no hay historial de uso en produccion. El checkpoint depende de un antecesor (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k`) que puede ser necesario para reproducir el pipeline completo.
- El tamano de repo reportado es 0.0 GB, lo que sugiere que los ficheros auxiliares citados (resultados, predicciones, log) no estan reflejados en el tamano agregado del Hub; conviene descargar individualmente para verificar disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p
- Checkpoint base citado en la model card: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
