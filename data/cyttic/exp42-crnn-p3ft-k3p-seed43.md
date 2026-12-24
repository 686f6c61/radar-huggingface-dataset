# cyttic/exp42-crnn-p3ft-k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3ft-k3p-seed43` es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, desarrollado por el usuario `cyttic` en el marco del proyecto experimental "Pinkas pilot (exp42)". El modelo no es un modelo de lenguaje generativo, sino un lector especializado en lineas de texto manuscrito del corpus historico Pinkas (documentos manuscritos hebreos), y se obtiene mediante fine-tuning del checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` con semilla 43 sobre 83 lineas reales de 3 paginas de adaptacion.

El modelo cuenta con 5.329.926 parametros y se distribuye en formato `safetensors` con licencia CC-BY-NC-SA-4.0. Su relevancia es acotada pero especifica: sirve como punto de evaluacion reproducible (semilla fija, paginas de desarrollo determinadas, metricas CER/WER publicadas) dentro de una linea de experimentacion sobre OCR de manuscritos historicos con datos escasos. Los resultados publicados en la model card para las 3 paginas de desarrollo (108 lineas, con contraste estirado y decodificacion greedy) son CER 0,2643 y WER 0,7381.

El repositorio tiene un tamano declarado de 0,0 GB y cero descargas y likes en el momento de la consulta, lo que sugiere un artefacto de investigacion de circulacion interna o experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus objetivo es manuscrito historico en hebreo, segun la descripcion del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0) |
| Formato de pesos | safetensors |
| Tarea | Reconocimiento de texto en imagenes (OCR de lineas manuscritas) |
| Pipeline declarado en el Hub | no disponible |
| Semilla de entrenamiento | 43 |
| Checkpoint base | `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` |
| Datos de fine-tuning | 83 lineas reales de Pinkas de 3 paginas de adaptacion |
| Fecha de creacion | 2026-12-02 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, un esquema clasico en OCR de lineas que combina capas convolucionales para extraer caracteristicas visuales de la imagen de entrada, capas recurrentes para modelar la secuencia temporal de caracteres y una cabeza de salida CTC que permite alinear secuencias sin segmentacion previa. Con 5,3 millones de parametros, es un modelo compacto disenado para entrenarse y evaluarse rapidamente en el regimen de pocos datos.

El entrenamiento descrito en la model card indica un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` con semilla 43 sobre 83 lineas reales del corpus Pinkas, procedentes de 3 paginas de adaptacion. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) con imagenes contrastadas ("contrast-stretched") y decodificacion greedy. La model card no detalla la composicion completa del dataset, el numero de pasos, la funcion de perdida ni si hubo tecnicas de aumento de datos o regularizacion concretas.

El dato de entrenamiento principal proviene del *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un recurso centrado en manuscritos historicos hebreos. El sufijo "llmgen" del checkpoint base sugiere el uso de texto generado por un modelo de lenguaje como fuente de datos sinteticos en la fase previa, aunque la model card no desarrolla ese procedimiento.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas de documentos historicos del corpus Pinkas.
- Decodificacion CTC de secuencias sin segmentacion previa de caracteres.
- Evaluacion cuantificable en terminos de CER y WER sobre paginas de desarrollo determinadas.
- Reproducibilidad experimental mediante semilla fija (43) y checkpoints encadenados.
- Capacidad multilingue: no disponible; el modelo esta orientado al corpus Pinkas y no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking mode): no disponible.
- Vision general (descripcion de imagenes, VQA): no disponible; la vision se limita al reconocimiento de texto en lineas.

## Casos de uso

- Digitalizacion de archivos historicos con volcado de texto: el modelo se aplica linea a linea sobre imagenes de manuscritos Pinkas para obtener transcripciones automaticas que un revisor humano corrige despues; con CER 0,2643 el coste de revision es asumible solo si se trata de contenidos no criticos o como pre-anotacion.
- Pre-anotacion para proyectos de transcription crowdsourcing: las salidas del modelo se sirven como propuesta inicial en interfaces de correccion, reduciendo el tiempo de tecleo para voluntarios o investigadores que revisan manuscritos.
- Banco de pruebas de OCR historico en investigacion: por su semilla fija y sus paginas de desarrollo determinadas, el modelo permite comparar variantes de preprocesado (por ejemplo, estirado de contraste) manteniendo constante el checkpoint.
- Evaluacion de transferencia con pocos datos: al haberse ajustado sobre solo 83 lineas, sirve como referencia de hasta donde llega un fine-tuning minimo en un dominio de escritura historica, util para disenar experimentos de adaptacion de dominio.
- Deteccion de lineas mal transcritas como filtro de calidad: combinando CER por linea con umbrales, el modelo puede marcar automaticamente las lineas que requieren revision humana prioritaria en un proceso de digitalizacion masivo.
- Generacion de pares imagen-texto para entrenamiento semi-supervisado: las transcripciones del modelo sobre nuevas paginas, tras validacion parcial, pueden reutilizarse como pseudoetiquetas en una siguiente iteracion de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (3 paginas de desarrollo, 108 lineas, imagenes con contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2643 |
| WER (Word Error Rate) | 0,7381 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Checkpoint comparativo base | `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` (sin metricas publicadas en esta ficha) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de OCR como IAM o RIMES).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,3 millones de parametros el peso en `float32` ocupa aproximadamente 21 MB, por lo que el modelo cabe en cualquier GPU consumer y en CPU sin dificultad.
- GPU recomendadas: cualquier GPU moderna es sobrada; no se documenta requisito especifico.
- Cabe en GPU consumer: si, con amplio margen; incluso ejecucion en CPU es viable para inferencia por lotes.
- Opciones de despliegue: al ser un CRNN con pesos `safetensors`, se integra en frameworks de vision/OCR (por ejemplo, cargandolo en PyTorch o en un framework que soporte safetensors). vLLM, llama.cpp, Ollama y TGI no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos comparables de la misma categoria (OCR de manuscritos historicos con CRNN+CTC) que permitan una comparacion numerica fiable.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial sin autorizacion expresa del titular y con obligacion de compartir bajo la misma licencia las obras derivadas.
- El WER de 0,7381 indica que aproximadamente tres de cada cuatro palabras son incorrectas en las paginas de desarrollo, por lo que las transcripciones requieren revision humana sistematica.
- El modelo esta ajustado sobre 83 lineas de 3 paginas, un conjunto muy pequeno; el riesgo de sobreajuste a esas paginas y de degradacion en otras caligrafias o condiciones de imagen es alto.
- Riesgo de alucinacion en el sentido de inserciones o sustituciones de caracteres: la decodificacion CTC sobre manuscritos historicos puede producir secuencias plausibles pero incorrectas, especialmente en zonas de bajo contraste.
- No se documenta el vocabulario ni el conjunto de caracteres soportado; como el corpus Pinkas es en hebreo, es previsible que no generalice a escritura latina u otros alfabetos.
- No hay datos sobre sesgos, comportamiento con ruido, rotacion o diferentes resoluciones de imagen.
- El repositorio no declara pipeline ni ejemplos de inferencia en la model card, lo que anade coste de integracion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe evidencia de uso comunitario ni verificacion independiente de las metricas.
- El tamano del repositorio se declara como 0,0 GB, dato que puede indicar un empaquetado incompleto o un redondeo en el Hub; conviene verificar la integridad de los ficheros antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; buscar en Zenodo con el titulo "The Pinkas Dataset".
