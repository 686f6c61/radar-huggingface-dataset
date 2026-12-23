# Hooshaai/llava-qwen-0.5b-hamming-attention-scienceqa

## Resumen

`llava-qwen-0.5b-hamming-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por Hooshaai dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino un resultado de "cirugia de atencion" (attention surgery): se sustituye el mecanismo de atencion cuadratica estandar por un operador disperso denominado `hamming_attention` en 18 de las 24 capas del decodificador Qwen2, manteniendo seis capas ancla cuadraticas y congelando el codificador de vision SigLIP y el proyector MLP.

El objetivo del checkpoint es demostrar que es posible comprimir el stack de atencion de un VLM pequeno y recuperar calidad mediante destilacion de conocimiento (Hamming Attention Distillation), reduciendo el artefacto de pesos a 147,62 MB frente a los 1,66 GB del modelo base en FP16 (un 91,3 % menos). El modelo esta evaluado sobre el subconjunto con imagen de ScienceQA (validacion), con una precision declarada del 41,88 % y una perplejidad de 3,16.

Su relevancia es principalmente metodologica: sirve como referencia reproducible de un pipeline de cirugia y destilacion de atencion sobre un VLM de 0,5B, ejecutable en una unica GPU de consumo (RTX 3090 de 24 GB) y con pesos distribuidos como delta modular en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion `hamming_attention` dispersa en 18/24 capas, 6 capas cuadraticas ancla [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`); el delta serializado ocupa 147,62 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirurgico modular) + manifiesto JSON |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por un vision tower SigLIP congelado de 27 capas, un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim de 64. La intervencion sustituye la atencion estandar por el operador `hamming_attention`, de familia dispersa, en 18 de las 24 capas segun un patron `hybrid_3_1`; las capas [3, 7, 11, 15, 19, 23] se conservan como anclas cuadraticas. Solo se modifican y guardan las subcapas `self_attn` de esas 18 capas y los layernorm del decodificador; el vision tower, el proyector, los MLP y los embeddings quedan congelados y excluidos del artefacto.

El ajuste se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, en dos etapas (80 pasos en la primera y 133 en la segunda, 213 en total), durante 120,4 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 19.877 MB y sin ocupar VRAM del profesor en GPU. La model card reporta que la perplejidad pasa de 170,75 en el estado pre-destilacion a 3,16 tras el ajuste, mientras que la precision en ScienceQA se mantiene en 41,88 % (delta de +0,00 puntos), frente al 63,75 % del profesor original.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual de opcion multiple sobre figuras y diagramas cientificos, segun el formato de ScienceQA.
- Conversacion multimodal basica con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagenes mediante el preprocesador SigLIP del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision: si (unica modalidad adicional al texto); audio: no.

## Casos de uso

- Evaluacion de tecnicas de atencion dispersa: el checkpoint permite reproducir el pipeline de cirugia y destilacion sobre un VLM de 0,5B y comparar directamente la precision (41,88 %) y la perplejidad (3,16) frente al modelo base, con un delta de pesos de solo 147,62 MB.
- Investigacion sobre compresion de modelos multimodales: sirve como referencia para medir cuanto se puede reducir el artefacto de pesos (de 1,66 GB a 147,62 MB, -91,3 %) manteniendo la precision en una tarea concreta.
- Prototipado de asistentes educativos de ciencias: el modelo responde preguntas de opcion multiple con imagen sobre contenido STEM en ingles, adecuado para demos de tutoria escolar en un entorno controlado.
- Experimentos academicos en entornos con VRAM limitada: al derivar de un modelo de 0,5B y ejecutarse en una RTX 3090, permite iterar sobre variantes de atencion sin acceso a clusters de GPU.
- Pruebas de integracion del runtime NeuralOps: el ejemplo de la model card usa `neuralops.hub.load_surgeried_model`, por lo que el checkpoint sirve para validar la carga de modelos con cirugia aplicada y el manifiesto `surgical_manifest.json`.
- Analisis de regimen de destilacion: los datos de telemetria (213 pasos, 120,4 s, pico de 19.877 MB) permiten reproducir y auditar el coste de entrenamiento de la destilacion offline con cache de representaciones.
- Base para fine-tuning posterior: al conservar congelados el vision tower y el proyector, puede reutilizarse como punto de partida para tareas de VQA en ingles con presupuesto de computo reducido.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Profesor base | Pre-destilacion (zero-shot) | Post-destilacion (final) | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto STEM con imagen, validacion) | 63,75 | 41,88 | 41,88 | +0,00 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validacion) | 2,45 | 170,75 | 3,16 | -167,59 |

Tarea evaluada: `visual-question-answering` (ScienceQA Multimodal Visual Reasoning), dataset `derek-thomas/ScienceQA`, split `validation`. No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5B parametros (1,66 GB en FP16) y el delta quirurgico pesa 147,62 MB, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada por el autor para la destilacion, con un pico de 19.877 MB durante el entrenamiento; para inferencia se requiere mucha menos memoria.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o menos, aunque no se han publicado mediciones especificas de VRAM en inferencia.
- Opciones de despliegue: el checkpoint esta empaquetado para la libreria `neuralops` (`neuralops.hub.load_surgeried_model`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de delta modular probablemente requiere fusionar los pesos con el modelo base antes de usar otros runtimes.
- Latencia y throughput estimados: no disponibles. El unico dato de tiempo publicado es el de entrenamiento (120,4 s para 213 pasos en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-hamming-attention-scienceqa` (este) | 0,5B (delta de 147,62 MB) | No disponible | 41,88 % accuracy, PPL 3,16 | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (segun el autor) | No disponible en la informacion proporcionada | Hugging Face, transformers |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparaciones adicionales con modelos de la misma categoria.

## Limitaciones y advertencias

- Precision muy inferior a la del profesor: 41,88 % frente a 63,75 % en ScienceQA, una caida de unos 21,9 puntos porcentuales que el ajuste por destilacion no recupera (delta de +0,00 puntos).
- El modelo esta especializado en preguntas STEM con imagen en ingles; su comportamiento fuera de ese dominio no esta documentado.
- Solo soporta ingles, lo que limita su uso en entornos en castellano sin fine-tuning adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en un VLM de 0,5B con precision de 41,88 % en su tarea objetivo, la generacion de respuestas incorrectas es esperable.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base `llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse antes de redistribuir o desplegar.
- El artefacto publicado es un delta quirurgico modular, no un checkpoint completo: requiere el modelo base y la libreria `neuralops` para cargarse; no se documenta su uso con transformers, vLLM o llama.cpp.
- Los pesos modificados cubren solo 18/24 capas de atencion y los layernorm del decodificador; el resto de componentes debe tomarse del modelo base, lo que anade una dependencia de versiones.
- Las metricas publicadas estan marcadas como no verificadas (`verified: false`) en el model-index.
- El repositorio tiene un tamano total de 0,2 GB y muy poca traccion (43 descargas, 0 likes en el momento de la consulta), por lo que la validacion por la comunidad es practicamente inexistente.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-hamming-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `hamming_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
