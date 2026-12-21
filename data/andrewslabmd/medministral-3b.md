# andrewslabmd/MedMinistral-3B

## Resumen

MedMinistral 3B es un adaptador LoRA para Ministral 3 3B Instruct BF16, desarrollado por MedHue Labs LLC (usuario andrewslabmd) en el marco de la White Circle Halo Competition, en la categoría de post-entrenamiento de Mistral. Su objetivo es evaluar si un modelo de 3.000 millones de parámetros ajustado con datos biomédicos puede superar a modelos frontera en tareas de imagen médica con preguntas en lenguaje natural (pipeline image-text-to-text).

El adaptador se entrenó a partir de anotaciones de 274 conjuntos de datos convertidas en 200.000 ejemplos sobre 100.000 imágenes. Según la model card, el ajuste elevó la precisión de Ministral base de 112 a 356 respuestas correctas sobre 750 preguntas de imagen, y en el benchmark propio Eval-1500 MedMinistral obtuvo 66,94 puntos frente a 37,87 de GPT-6 Astra y 37,37 de Claude Opus 5.5 (con una única ejecución de los modelos frontera).

Es relevante porque propone un caso de uso concreto: análisis de imagen médica con inferencia local en el hospital, sin enviar datos fuera del centro. El repositorio contiene únicamente el adaptador (0,1 GB); los pesos base deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre Ministral 3 3B Instruct BF16; el modelo base es un transformer multimodal image-text-to-text) |
| Parametros totales | no disponible (el adaptador LoRA se distribuye sobre un modelo base de 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el checkpoint evaluado; ONNX cuantizado para la demo en navegador (WebGPU, ~3,7 GB de descarga) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), ONNX (demo) |

## Arquitectura y entrenamiento

MedMinistral 3B no es un modelo completo, sino un adaptador LoRA (librería peft) acoplado a mistralai/Ministral-3-3B-Instruct-2512-BF16. El pipeline declarado es image-text-to-text, por lo que hereda del modelo base la capacidad de procesar imagen y texto conjuntamente. La arquitectura interna del modelo base no se detalla en la información disponible.

El entrenamiento se realizó convirtiendo anotaciones de 274 conjuntos de datos en 200.000 ejemplos que cubren 100.000 imágenes. No se especifican el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La evaluación principal se hizo con el checkpoint BF16 sobre una GPU H100; la demo en navegador utiliza una versión ONNX cuantizada.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en el dominio biomédico.
- Respuesta a preguntas sobre imágenes médicas con localización indicada mediante cajas (por ejemplo, identificar qué marca una caja magenta en una imagen de ganglio linfático).
- Salidas estructuradas en JSON (por ejemplo, `{"answer": ["globules", "pigment network"]}`).
- Reconocimiento de hallazgos en dermatoscopia (ISIC 2018) e histología de mama (NuCLS, CAMELYON16).
- Localización de objetivos en imagen: 13 de 53 objetivos localizados correctamente en Eval-1500.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles; solo se declara inglés.

## Casos de uso

- Apoyo a la lectura de imágenes histológicas: el modelo responde preguntas sobre hallazgos en campos de tinción H&E (por ejemplo, identificar un tipo celular resaltado), útil como segunda opinión en flujos de patología digital.
- Análisis de dermatoscopia: clasificación de características dérmicas (glóbulos, red pigmentaria) a partir de imágenes de ISIC 2018, aplicable en cribado asistido de lesiones cutáneas.
- Detección asistida de metástasis en ganglios linfáticos: sobre imágenes de CAMELYON16, el modelo identifica tejido tumoral metastásico cuando se le indica la región de interés, adecuado para priorizar revisión en anatomía patológica.
- Inferencia local con privacidad de datos: al ser un adaptador sobre un modelo de 3B, puede desplegarse en hardware local del hospital sin enviar imágenes fuera del centro, que es el escenario que motivó el proyecto.
- Evaluación en navegador con WebGPU: la demo ONNX cuantizada (~3,7 GB) permite probar el modelo en el dispositivo del usuario sin subir imágenes a un servidor, útil para demos y validación preliminar.
- Investigación reproducible en IA médica: el repositorio publica scripts de entrenamiento, dataset de entrenamiento (MedMinistral-Train), conjunto de evaluación (Eval-1500) y resultados (results.json), lo que facilita replicar o comparar experimentos.
- Generación de respuestas estructuradas para integración en pipelines: las salidas JSON permiten conectar el modelo a sistemas de registro o revisión sin post-procesado complejo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Eval-1500 (puntuación sobre 100):

| Modelo | Eval-1500 / 100 | Precisión de tarea | Puntuación de contexto | Cajas correctas |
|---|---:|---:|---:|---:|
| MedMinistral 3B | 66,94 | 47,47% | 86,41% | 55 / 83 |
| GPT-6 Astra | 37,87 | 39,33% | 36,40% | 26 / 83 |
| Claude Opus 5.5 | 37,37 | 42,13% | 32,61% | 37 / 83 |
| Ministral 3 3B Instruct | 21,79 | 14,93% | 28,64% | 11 / 83 |

Datos adicionales de la model card:

- Respuestas correctas a preguntas de imagen: 356 de 750 tras el ajuste, frente a 112 del modelo base.
- Localización de objetivos en Eval-1500: 13 de 53.
- Metodología: MedMinistral y su modelo base se evaluaron tres veces cada uno; los dos modelos frontera, una sola vez.
- Caveat declarado por los autores: al excluir preguntas repetidas con respuesta constante dentro de una misma fuente, la ventaja de precisión de tarea sobre Opus desaparece; la mayor parte de la ventaja global proviene de la puntuación de contexto de imagen.

## Requisitos de hardware

- Evaluación de referencia: una GPU H100 con el checkpoint BF16.
- No se ha establecido una memoria GPU mínima; el adaptador LoRA en sí ocupa 0,1 GB, pero requiere cargar los pesos base de Ministral 3 3B en BF16.
- Entorno de ejecución documentado: Linux, Python 3.12, GPU NVIDIA con soporte BF16 (build CUDA 13.0 de PyTorch 2.11.0).
- Demo en navegador: ONNX cuantizado con WebGPU, aproximadamente 3,7 GB de descarga, ejecutable en el dispositivo del usuario.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Eval-1500 / 100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMinistral 3B | adaptador sobre base de 3B | no disponible | 66,94 | apache-2.0 | Hugging Face (adaptador LoRA) |
| Ministral 3 3B Instruct | 3B | no disponible | 21,79 | no disponible en la información | Hugging Face (modelo base) |
| GPT-6 Astra | no disponible | no disponible | 37,87 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 37,37 | propietaria | API |

La comparación procede del propio estudio de los autores y debe interpretarse con cautela: los modelos frontera se evaluaron una sola vez y la métrica Eval-1500 es un benchmark propio orientado a contexto de imagen médica.

## Limitaciones y advertencias

- No validado para uso clínico: los autores indican explícitamente que no han medido costes operativos hospitalarios ni validado el uso clínico.
- La demo en navegador usa una versión cuantizada cuyas respuestas pueden diferir de los resultados BF16 del benchmark.
- La ventaja sobre modelos frontera en precisión de tarea desaparece al eliminar preguntas repetidas con respuesta constante; la ventaja principal es en puntuación de contexto de imagen.
- Localización de objetivos limitada: solo 13 de 53 objetivos localizados correctamente en Eval-1500.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- El repositorio contiene únicamente el adaptador LoRA; es necesario descargar los pesos base de Ministral 3 3B por separado y respetar su licencia.
- No se documentan sesgos conocidos ni tasas de alucinación; el riesgo de alucinación en dominios médicos es relevante y no está cuantificado.
- Uso previsto por los autores: investigación.
- No se especifican requisitos mínimos de VRAM ni rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/andrewslabmd/MedMinistral-3B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Estudio: https://medministral.lovable.app
- Paper (PDF): https://github.com/andrewslabmd/halo/releases/download/medministral-preprint-v1/MedMinistral-3B.pdf
- Cita (BibTeX): https://github.com/andrewslabmd/halo/releases/download/medministral-preprint-v1/MedMinistral-3B.bib
- Reproducción del entrenamiento: https://github.com/andrewslabmd/halo/blob/work/competition/mmbu/TRAINING.md
- Demo en navegador: https://huggingface.co/spaces/andrewslabmd/MedMinistral
- Dataset de entrenamiento: https://huggingface.co/datasets/andrewslabmd/MedMinistral-Train
- Dataset de evaluación: https://huggingface.co/datasets/andrewslabmd/MedMinistral-Eval
- Resultados guardados: https://huggingface.co/andrewslabmd/MedMinistral-3B/blob/main/results.json
- CAMELYON16: https://registry.opendata.aws/camelyon/
- ISIC 2018: https://challenge.isic-archive.com/data/
- NuCLS: https://sites.google.com/view/nucls/home
