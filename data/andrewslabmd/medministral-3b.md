# andrewslabmd/MedMinistral-3B

## Resumen

MedMinistral 3B es un adaptador LoRA de bajo rango (rank 16) sobre el modelo Ministral 3 3B Instruct BF16 de Mistral AI, desarrollado por MedHue Labs LLC para el track de post-entrenamiento de Mistral en la competicion White Circle Halo. El modelo responde preguntas sobre imagenes biomedicas: identifica celulas en frotis sanguineos, nombra instrumentos en marcos quirurgicos y localiza hallazgos en radiografias de torax, entre otras tareas de imagen medica.

El adaptador se entreno con la herramienta Halo sobre 100.000 imagenes procedentes de 274 conjuntos de datos, emparejadas con descripciones y preguntas de contexto independientes, generando 200.000 conversaciones en una sola epoca. Segun la model card, en el conjunto Eval-1500 las respuestas correctas pasaron de 112 a 356 sobre 750 preguntas de imagen, y en preguntas sobre una region enmarcada (boxed region) de 11 a 55 correctas sobre 83.

Es relevante porque demuestra que un adaptador LoRA de ~24,7 millones de parametros puede especializar un modelo de vision-lenguaje generalista de 3B para tareas de patologia, dermatoscopia y radiologia con una fraccion minima de los recursos de un fine-tuning completo. El modelo no tiene validacion clinica y esta destinado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Ministral 3 3B Instruct BF16; pipeline image-text-to-text |
| Parametros totales | 24.707.072 parametros BF16 en el adaptador (checkpoint 6.250); pesos base de Ministral 3 3B no incluidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en BF16; demo opcional con modelo ONNX cuantizado (~3,7 GB de descarga) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), ONNX (demo) |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 |
| Configuracion LoRA | Rank 16, alpha 32, dropout 0,05; proyectores de atencion y feed-forward en el modo de lenguaje |
| Tamano del repo | 0,1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rank 16 (alpha 32, dropout 0,05) aplicado sobre las proyecciones de atencion y feed-forward del modo de lenguaje de Ministral 3 3B Instruct BF16. El adaptador contiene 24.707.072 parametros en BF16 en el checkpoint 6.250. Los pesos base se descargan por separado mediante el script de ejemplo, que fija una revision concreta del modelo base.

El entrenamiento se realizo con Halo sobre 100.000 imagenes procedentes de 274 conjuntos de datos. Cada imagen se emparejo con una descripcion y una pregunta de contexto independiente, y se generaron vistas marcadas (con cajas magenta u otras anotaciones) antes del entrenamiento. Se entrenaron 200.000 conversaciones en una sola epoca. La evaluacion original se ejecuto con una GPU H100. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes biomedicas (pipeline image-text-to-text).
- Identificacion de celulas y hallazgos en imagenes de histologia (H&E), dermatoscopia y radiologia.
- Localizacion de hallazgos dentro de una region delimitada por una caja magenta, devolviendo etiquetas o coordenadas `[x, y, width, height]` en pixeles desde la esquina superior izquierda.
- Salida estructurada en JSON (etiquetas unicas o arrays de etiquetas) cuando se solicita en el prompt.
- Soporte de preguntas de contexto y tareas multiples sobre una misma imagen (cada imagen de Eval-1500 tiene una tarea y una pregunta de contexto).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Apoyo a la anotacion de histologia: el modelo puede etiquetar hallazgos en tiles de ganglio linfatico o carcinoma de mama (como en CAMELYON16 o NuCLS) y devolver la etiqueta en JSON, lo que acelera la revision preliminar por parte de patologos.
- Analisis de dermatoscopia: dado un conjunto de imagenes ISIC, el modelo identifica caracteristicas dermatoscopicas (globulos, red pigmentaria) y permite clasificaciones preliminares en pipelines de investigacion.
- Localizacion de hallazgos en radiografias de torax: el modelo puede devolver cajas delimitadoras `[x, y, width, height]` para un hallazgo nombrado, util en herramientas de marcado asistido.
- Prototipado de asistentes de imagen medica en investigacion: al ser un adaptador LoRA ligero sobre un modelo de 3B, se puede desplegar en entornos con recursos limitados para experimentar con preguntas de contexto sobre imagenes.
- Generacion de descripciones de imagenes para conjuntos de datos biomedicos: el modelo puede producir descripciones y preguntas emparejadas que sirvan como punto de partida para ampliar datasets de entrenamiento.
- Evaluacion comparativa de modelos de vision-lenguaje en dominio medico: el adaptador y los registros de evaluacion (results.json) permiten reproducir y comparar resultados en Eval-1500 frente al modelo base.
- Demo interactiva en navegador: la version ONNX cuantizada (~3,7 GB) permite ejecutar el modelo en WebGPU sin enviar imagenes a un servidor, adecuada para demostraciones y pruebas de concepto con datos sensibles.

## Benchmarks y rendimiento

Resultados en Eval-1500 (750 imagenes, 1.500 preguntas, media de tres pasadas emparejadas sobre un checkpoint entrenado; evaluacion realizada por Gemma 4 31B IT comparando texto y campos de contexto con las referencias, y mejor IoU >= 0,50 para localizacion):

| Modelo | Precision de tarea | Contexto | Puntuacion sobre 100 |
|---|---:|---:|---:|
| MedMinistral 3B | 47,47% | 86,41% | 66,94 |
| Ministral 3 3B Instruct | 14,93% | 28,64% | 21,79 |

Segun la model card, las respuestas correctas en preguntas de imagen pasaron de 112 a 356 sobre 750, y en preguntas sobre region enmarcada de 11 a 55 sobre 83. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no establecida por el autor ("No minimum GPU memory has been established"). El adaptador ocupa 0,1 GB; los pesos base de Ministral 3 3B en BF16 se descargan aparte.
- GPU recomendadas: la evaluacion original se ejecuto en una H100 con BF16 y CUDA 13.0. Se requiere una GPU NVIDIA con soporte BF16.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la demo en navegador usa un modelo ONNX cuantizado de ~3,7 GB via WebGPU.
- Opciones de despliegue: transformers 5.24.1 + peft 0.22.0 + accelerate 1.11.0 (script run_example.py); demo ONNX con WebGPU en Hugging Face Spaces. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno: Linux, Python 3.12, PyTorch 2.11.0 con CUDA 13.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Eval-1500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMinistral 3B | Adaptador LoRA de 24,7M sobre base de 3B | No disponible | 66,94 / 100 | Apache 2.0 | Hugging Face (adaptador) |
| Ministral 3 3B Instruct | 3B | No disponible | 21,79 / 100 | Apache 2.0 | Hugging Face (base) |
| Gemma 4 31B IT | 31B | No disponible | Usado como evaluador en Eval-1500 | No disponible | No disponible |

No se dispone de datos de otros modelos de vision-lenguaje medico comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sin validacion clinica: el modelo esta destinado a investigacion y no debe usarse en decisiones clinicas.
- Riesgo de alucinacion: como modelo generativo de vision-lenguaje, puede producir etiquetas o coordenadas incorrectas; el autor recomienda leer el objeto JSON final por separado de cualquier explicacion previa.
- Idioma: solo ingles.
- La salida puede variar segun el runtime; los resultados de la demo ONNX cuantizada pueden diferir de los resultados BF16.
- El adaptador requiere descargar los pesos base de Ministral 3 3B por separado y fijar la revision concreta del modelo base.
- La evaluacion se realizo con un unico checkpoint entrenado y un evaluador automatico (Gemma 4 31B IT); no se documentan evaluaciones humanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de validacion clinica desaconseja su uso en produccion sanitaria.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrewslabmd/MedMinistral-3B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Estudio: https://medministral.lovable.app
- Paper (PDF): https://github.com/andrewslabmd/halo/releases/download/medministral-preprint-v1/MedMinistral-3B.pdf
- Cita BibTeX: https://github.com/andrewslabmd/halo/releases/download/medministral-preprint-v1/MedMinistral-3B.bib
- Reproduccion del entrenamiento: https://github.com/andrewslabmd/halo/blob/work/competition/mmbu/TRAINING.md
- Metodos y resultados de evaluacion: https://github.com/andrewslabmd/halo/tree/work/competition/evidence
- Demo en navegador: https://huggingface.co/spaces/andrewslabmd/MedMinistral
- Dataset ISIC 2018: https://challenge.isic-archive.com/data/
- Dataset CAMELYON16: https://registry.opendata.aws/camelyon/
- Dataset NuCLS: https://sites.google.com/view/nucls/home
