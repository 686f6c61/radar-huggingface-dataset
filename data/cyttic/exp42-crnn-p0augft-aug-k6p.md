# cyttic/exp42-crnn-p0augft-aug-k6p

## Resumen

`exp42-crnn-p0augft-aug-k6p` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una red convolucional recurrente (CRNN) con decodificacion CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie experimental denominada «Pinkas pilot (exp42)» orientada al reconocimiento de lineas de texto en documentos historicos del dataset Pinkas.

El modelo es un *finetune* de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 42, entrenado sobre 136 lineas reales del dataset Pinkas, con aumento de datos activo durante el entrenamiento. Su objetivo no es la generacion de lenguaje general, sino la transcripcion automatica de lineas manuscritas a partir de imagenes.

Con 5.329.926 parametros en pesos completos, es un modelo pequeno y especializado, pensado para investigacion en HTR y no para uso general. Su relevancia actual reside en la reproducibilidad de experimentos de transcripcion historica y en la posibilidad de desplegarlo en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje por lineas; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN, combinacion de capas convolucionales para extraccion de caracteristicas visuales y capas recurrentes para modelar la secuencia, con una cabeza de salida y decodificacion CTC para alinear las predicciones con las transcripciones sin necesidad de segmentacion a nivel de caracter. El nombre de la ejecucion (`crnn_k6p_p0augft_aug_s42`) indica un *finetune* con semilla 42 y aumento de datos activado.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se realiza sobre 136 lineas reales de 6 paginas adaptadas del corpus Pinkas, con el modulo de aumento `exp42_pinkas/pinkas_augment.py`. Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se especifican en la informacion disponible el numero de tokens ni el regimen de optimizacion. La evaluacion en desarrollo se realiza sobre 3 paginas (108 lineas) con contraste estirado y decodificacion voraz (*greedy*), obteniendo un CER de 0,1623 y un WER de 0,5176.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes de documentos historicos.
- Transcripcion de documentos del corpus Pinkas (documentos hebraicos/judios historicos, segun el dataset de referencia).
- Decodificacion CTC con estrategia voraz (*greedy*), tal y como se documenta en la evaluacion.
- Aumento de datos aplicado en entrenamiento para mejorar la generalizacion ante variaciones de contraste y geometria.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (*thinking*): no disponible.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas de documentos manuscritos (especificamente del corpus Pinkas) a texto, lo que permite a archivos y bibliotecas convertir fondos documentales en texto indexable.
- Investigacion en reconocimiento de escritura historica: sirve como linea base reproducible (semilla 42, configuracion publicada) para comparar tecnicas de aumento de datos y *finetuning* en HTR.
- Integracion en pipelines de OCR/HTR de bajo coste: con ~5,3 millones de parametros, puede ejecutarse en CPU o GPUs de gama baja para procesar lotes de imagenes de lineas.
- Extraccion de texto para busqueda y anotacion: el texto generado por el modelo puede alimentar indices de busqueda o herramientas de anotacion sobre corpus historicos.
- Evaluacion comparativa de decodificadores: al estar documentado el uso de decodificacion voraz, permite medir el impacto de decodificadores alternativos (beam search, lexicos) sobre el CER/WER.
- Filtrado y control de calidad en proyectos de transcripcion masiva: el modelo puede priorizar lineas que requieren revision humana dado su CER documentado de 0,1623 en desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1623 | 3 paginas de desarrollo (108 lineas), contraste estirado, greedy |
| WER | 0,5176 | 3 paginas de desarrollo (108 lineas), contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano (~5,3 M de parametros), el modelo cabe holgadamente en cualquier GPU y previsiblemente en CPU.
- GPU recomendadas: no disponibles; no se requiere una GPU especifica para un modelo de este tamano.
- Cabe en GPU de consumo: si, dado el tamano reducido del checkpoint (repo de 0,0 GB), aunque no se documenta un modelo concreto.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el artefacto publicado es `model.safetensors` con `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El propio autor referencia su checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, que actua como punto de partida del *finetune*, pero no se ofrecen metricas del mismo para una comparacion directa.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial; ademas exige atribucion y compartir igual.
- Sesgos conocidos: no disponibles; el modelo esta entrenado sobre un corpus historico muy especifico (Pinkas), por lo que su generalizacion a otros manuscritos es incierta.
- Riesgo de alucinacion: como cualquier modelo CTC, puede producir transcripciones incorrectas; el WER documentado (0,5176) es alto.
- Limitaciones de idioma y contexto: no se especifican idiomas soportados; el dominio es HTR sobre lineas, no generacion de texto.
- Caveats para produccion: el CER se mide sobre solo 108 lineas de desarrollo con preprocesado especifico (contraste estirado), por lo que el rendimiento real en produccion puede diferir; el modelo no cuenta con pipeline declarado en el Hub.
- El repo tiene 0 descargas y 0 likes, lo que sugiere un modelo experimental sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k6p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
