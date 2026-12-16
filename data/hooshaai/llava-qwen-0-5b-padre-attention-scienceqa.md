# Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa

## Resumen

`llava-qwen-0.5b-padre-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model (VLM) publicado por el usuario Hooshaai dentro del proyecto NeuralOps. Se deriva de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024 y 16 cabezas) y aplica una intervencion de "attention surgery" que sustituye el mecanismo de atencion softmax por PADReAttention (Polynomial Attention with Dropout Regularization) en 18 de las 24 capas del decodificador, manteniendo 6 capas ancla con atencion cuadratica clasica.

El modelo esta ajustado sobre ScienceQA (subconjunto STEM con imagenes, split de validacion) y reporta una precision del 65,62 % y una perplejidad de 2,16, frente al 63,75 % del modelo base tomado como referencia y al 43,12 % previo a la destilacion. Su relevancia practica radica en que demuestra que se puede comprimir la atencion de un VLM pequeno (0,5B) con tecnicas de kernel polinomial y destilacion offline, reduciendo el artefacto serializado a 259,12 MB frente a los 1,66 GB del modelo base en FP16.

El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, con licencia MIT y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con PADReAttention en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se serializan en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, pesos de atencion en FP16) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de vision SigLIP congelada de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de dimension 64. La cirugia de atencion reemplaza el softmax por PADReAttention, un kernel polinomial centrado y numericamente estable de la forma `(1 + S/order)^order`, en 18 de las 24 capas del decodificador segun el esquema `hybrid_3_1`; las 6 capas restantes (`[3, 7, 11, 15, 19, 23]`) conservan atencion cuadratica como anclas. Los unicos componentes modificados y guardados son las proyecciones `self_attn` de esas 18 capas y los layernorm del decodificador; la torre de vision, el proyector, los MLP y los embeddings permanecen congelados.

El ajuste se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, sobre una unica NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM de profesor en GPU. El proceso consta de 250 pasos de optimizacion (106 en la etapa 1 y 144 en la etapa 2), con una duracion total de 120,2 s y un pico de VRAM de 18.520 MB. El manifiesto quirurgico (`surgical_manifest.json`) declara `schema_version=neuralops.surgery/v2`, 498 tensores guardados y formato `attention_only_fp16`.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual y respuesta a preguntas sobre imagenes, evaluado en el subconjunto STEM con imagenes de ScienceQA.
- Conversacion multimodal de un solo turno o multiturno segun la plantilla de chat incluida (`chat_template.json`).
- Capacidad de seguir instrucciones en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), vision adicional, audio ni otras modalidades.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Tutoria educativa de ciencias: el modelo responde preguntas de tipo ScienceQA sobre diagramas y figuras STEM, un escenario directamente alineado con su conjunto de evaluacion y con su tamano reducido para despliegue en entornos con recursos limitados.
- Asistente de aula en dispositivos de borde: al ocupar 259,12 MB en pesos de atencion FP16 y derivar de un backbone de 0,5B, puede ejecutarse en GPU de consumo o incluso CPU para responder preguntas sobre imagenes de libros de texto.
- Clasificacion y etiquetado de figuras cientificas: el modelo puede generar descripciones o respuestas cortas sobre graficos y diagramas en pipelines de curación de datos educativos.
- Prototipado de investigacion en eficiencia de atencion: sirve como referencia reproducible para comparar PADReAttention frente a softmax en tareas visuales, dado que el repositorio incluye manifiesto quirurgico y metricas de entrenamiento.
- Evaluacion comparativa de destilacion: el checkpoint permite reproducir el delta de precision (+22,50 puntos frente al estado previo a la destilacion) y de perplejidad (-0,80) reportado por el autor.
- Demostraciones interactivas de VLM ligero: integrable en notebooks o demos con la API `load_surgeried_model` de NeuralOps para ensenar conceptos de vision-lenguaje sin requerir hardware de datacenter.
- Filtrado previo en pipelines de contenido educativo: como primera etapa de un sistema mayor, puede descartar o priorizar imagenes y preguntas antes de pasar a un modelo de mayor capacidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados por el editor):

| Metrica | Modelo base (teacher baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto STEM con imagenes, validacion) | 63,75 | 43,12 | 65,62 | +22,50 |
| Perplejidad en ScienceQA (subconjunto STEM con imagenes, validacion) | 2,45 | 2,96 | 2,16 | -0,80 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento y la destilacion se realizaron con un pico de 18.520 MB en una RTX 3090, pero la inferencia de un backbone de 0,5B en FP16 deberia situarse muy por debajo de esa cifra.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano del backbone (0,5B) y del artefacto (259,12 MB), cabria esperar ejecucion comoda en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; no obstante, no se ha verificado.
- Cabe en GPU de consumo: si, segun el tamano del modelo, aunque el autor no lo documenta explicitamente.
- Opciones de despliegue: la model card indica la libreria `neuralops` y la API `load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa` | 0,5B (backbone) | No disponible | 65,62 % de precision, PPL 2,16 | MIT | Hugging Face (53 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` | 0,5B | No disponible | 63,75 % de precision, PPL 2,45 (segun el autor) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base del que deriva; no se dispone de datos de otros VLM de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar ajustado solo sobre ScienceQA, el modelo puede presentar sesgos propios de ese dataset educativo.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad; en tareas fuera del dominio STEM con imagenes el riesgo es desconocido.
- Limitaciones de contexto e idioma: solo ingles y longitud de contexto no disponible, por lo que no se debe asumir ventana larga.
- Restricciones de licencia: licencia MIT, que permite uso comercial, aunque el enlace de licencia apunta al repositorio NeuralOps y conviene verificarlo antes de produccion.
- El modelo es un artefacto de investigacion (attention surgery zoo) con 53 descargas y 0 likes; no hay evidencia de validacion independiente.
- Los pesos guardados son un delta quirurgico (`attention_only_fp16`) de 259,12 MB, no un checkpoint completo: la carga requiere el modelo base y la libreria `neuralops`, lo que limita su portabilidad a otros frameworks.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`).
- En produccion conviene evaluar el comportamiento con prompts fuera de ScienceQA, ya que el ajuste es especifico de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de PADReAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/padre_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
