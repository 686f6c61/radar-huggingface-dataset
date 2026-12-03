# cyttic/exp42-crnn-real-aug-pinkasadapt-seed44

## Resumen

exp42-crnn-real-aug-pinkasadapt-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por cyttic, identificado internamente como "Pinkas pilot (exp42)", ejecución `crnn_real_aug_s44`. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC para lectura de líneas de texto manuscrito, entrenada desde cero sobre 564 líneas reales del dataset Pinkas (documentos manuscritos históricos en hebreo). El modelo está especializado en transcripción de líneas completas de manuscritos, no en generación de texto libre.

Con 5.329.926 parámetros (aproximadamente 5,3 millones), es un modelo compacto orientado a una tarea concreta de visión y secuenciación. Su relevancia radica en ser un artefacto de investigación reproducible: el autor documenta la semilla (44), la estrategia de aumento de datos y las métricas de validación (CER 0,1251 y WER 0,4253 sobre 108 líneas de 3 páginas de desarrollo). No es un modelo de lenguaje generalista ni soporta conversación, tool calling ni razonamiento multi-paso.

La licencia es MIT, lo que facilita su reutilización, aunque el dataset subyacente (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0 y requiere atribución. El repositorio tiene un tamaño declarado de 0,0 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC para reconocimiento de lineas manuscritas |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen, no secuencias de texto arbitrarias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset Pinkas es manuscrito historico en hebreo, segun la fuente citada) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, el esquema clasico para reconocimiento de texto en imagenes de linea: capas convolucionales para extraer rasgos visuales, una capa recurrente para modelar la secuencia temporal de la linea y una cabecera CTC que alinea caracteres sin segmentacion explicita. El modelo se entrena "from scratch" (sin inicializacion desde pesos preentrenados), con semilla 44, sobre 564 lineas reales extraidas de 18 paginas del dataset Pinkas.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La validacion se realiza sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy, obteniendo CER 0,1251 y WER 0,4253. No se documentan en la informacion disponible el numero total de tokens, la composicion exacta del dataset, ni el uso de RLHF o DPO (tecnicas no aplicables a esta tarea).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagenes de linea a secuencia de caracteres).
- Decodificacion CTC con estrategia greedy.
- Aumento de datos en entrenamiento (contraste, transformaciones documentadas en el script de aumento).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al dataset Pinkas.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Transcripcion de manuscritos historicos: el modelo convierte lineas de imagenes de documentos Pinkas en texto, adecuado para digitalizacion de archivos historicos con la misma tipografia y dominio que el corpus de entrenamiento.
- Investigacion en HWR (handwriting recognition): sirve como linea base reproducible (semilla fija, aumento documentado) para comparar variantes de CRNN en reconocimiento de escritura manuscrita.
- Pipelines de digitalizacion de archivos: puede integrarse como etapa de lectura de linea dentro de un flujo mayor (deteccion de lineas + reconocimiento + postproceso) para procesar lotes de paginas escaneadas.
- Evaluacion de estrategias de aumento de datos: el artefacto permite medir el impacto del aumento (contraste, transformaciones) sobre CER y WER en un dominio concreto.
- Prototipado academico: por su tamano reducido (5,3 M de parametros) y licencia MIT, es apropiado para experimentos docentes o pruebas de concepto en laboratorios con recursos limitados.
- Reproducibilidad de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, facilita la verificacion de resultados y la auditoria metodologica.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de validacion declaradas por el autor sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1251 |
| WER (Word Error Rate) | 0,4253 |
| Conjunto de evaluacion | 108 lineas de 3 paginas de desarrollo |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parametros, el modelo en precision completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el cuello de botella sera el preprocesado de imagen, no el modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo CRNN especifico, requiere un runtime compatible con la arquitectura (por ejemplo, PyTorch con los pesos safetensors); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (CRNN con CTC para reconocimiento de manuscritos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 564 lineas de 18 paginas del dataset Pinkas; su generalizacion a otros manuscritos, tipografias o idiomas no esta documentada.
- Rendimiento limitado: un WER de 0,4253 sobre el conjunto de desarrollo indica una tasa de error elevada a nivel de palabra, lo que exige postproceso o revision humana en produccion.
- Riesgo de sobreajuste al corpus: con un conjunto de entrenamiento pequeno, el modelo puede degradarse ante variaciones de contraste, resolucion o estilo de escritura.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un unico corpus historico, puede reflejar las caracteristicas de ese material.
- Restricciones de licencia: los pesos son MIT, pero el dataset Pinkas es CC-BY-4.0 y requiere atribucion a Rabaev, Kurar Barakat, El-Sana (Zenodo 2019) en trabajos derivados.
- No apto para tareas de lenguaje general: no genera texto libre, no soporta tool calling ni agentes; usarlo fuera de su tarea dara resultados invalidos.
- Advertencia de produccion: no hay datos publicados sobre latencia, throughput ni robustez fuera del conjunto de desarrollo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-seed44
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL directa).
- Repositorio: no disponible.
