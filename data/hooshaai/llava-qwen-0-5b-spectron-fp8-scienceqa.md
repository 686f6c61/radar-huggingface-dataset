# Hooshaai/llava-qwen-0.5b-spectron-fp8-scienceqa

## Resumen

`llava-qwen-0.5b-spectron-fp8-scienceqa` es un checkpoint multimodal de la familia LLaVA-Qwen-0.5B publicado por Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` y sustituye la atencion cuadratica de 18 de las 24 capas del decodificador por un operador hibrido denominado `SpectronFP8Attention` (clave de registro `spectron_fp8`), manteniendo congelados el vision tower SigLIP, el proyector MLP de dos capas y seis capas ancla cuadraticas.

El modelo esta orientado a respuesta visual a preguntas (image-text-to-text) en el dominio STEM de ScienceQA y se ha ajustado mediante destilacion de conocimiento desde el modelo base original. Su interes practico es que el artefacto serializado ocupa 106,42 MB frente a los 1,66 GB del base en FP16 (un 93,7 % menos), lo que permite desplegar un VLM de ~0,5B de parametros en entornos con memoria muy limitada.

La evaluacion publicada por el autor reporta una precision del 31,25 % y una perplejidad de 3,62 en el subconjunto de validacion de ScienceQA con imagenes, frente al 63,75 % y 2,45 del modelo profesor: se trata, por tanto, de un experimento de investigacion sobre compresion de atencion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atencion hibrida `SpectronFP8Attention` (`hybrid_3_1`) |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~0,5B y se conservan embeddings, MLPs, vision tower y proyector |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos serializados en FP16 (`weights_format=attention_only_fp16`); el operador se denomina `spectron_fp8`, pero no se documenta un formato FP8 de despliegue |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors, solo deltas de atencion y layernorms entrenados) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El checkpoint parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un tower de vision SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La cirugia de atencion reemplaza el self-attention de 18 de las 24 capas por `SpectronFP8Attention`, un operador de la familia `hybrid` con patron `hybrid_3_1`; las seis capas ancla cuadraticas son las indices 3, 7, 11, 15, 19 y 23. Quedan congelados y excluidos del artefacto el vision tower, el proyector multimodal, los MLP del decodificador, los embeddings y las capas ancla.

El ajuste se realizo mediante destilacion de conocimiento en dos etapas (25 pasos en la etapa 1 y 49 en la etapa 2, 74 pasos en total) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 15.977 MB y una duracion total de 121,4 s. El dataset declarado es `derek-thomas/ScienceQA`. No se documentan detalles sobre el dataset de destilacion, la funcion de perdida ni si hubo RLHF o DPO. El manifiesto de cirugia (`schema_version=neuralops.surgery/v2`) registra 696 tensores guardados.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y respuesta visual a preguntas en formato de opcion multiple.
- Razonamiento multimodal basico sobre figuras STEM del dominio ScienceQA (ciencias naturales, matematicas y ciencias sociales con imagen).
- Conversacion de un solo turno o multi-turno mediante plantilla de chat (`chat_template.json` incluido).
- Procesamiento de imagenes con el preprocesador de vision incluido (`preprocessor_config.json`).
- Capacidad multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Evaluacion de tecnicas de compresion de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por operadores hibridos en un VLM de ~0,5B, comparando contra el profesor (63,75 % frente a 31,25 % de precision en ScienceQA).
- Investigacion academica sobre destilacion de conocimiento multimodal: permite estudiar la recuperacion de perplejidad tras la cirugia (de 22,74 en zero-shot a 3,62 tras KD) con un coste de entrenamiento de solo 121,4 s en una RTX 3090.
- Prototipado de pipelines de preguntas y respuestas sobre figuras cientificas en entornos con VRAM muy reducida: el artefacto de 106,42 MB cabe en GPUs de gama baja y en CPU, aunque la precision limitada restringe su uso a demos.
- Banco de pruebas de operadores `neuralops`: al exponer el registro `spectron_fp8` y el manifiesto de cirugia, se puede integrar en tests de regresion de la libreria NeuralOps para validar carga, serializacion y compatibilidad de tensores.
- Educacion y asistencia en ejercicios STEM con imagen en ingles: como base para experimentos de tutoria automatica sobre preguntas de ScienceQA, siempre con revision humana por la tasa de acierto del 31,25 %.
- Analisis de eficiencia de despliegue: comparar latencia y huella de memoria del artefacto comprimido (15,99x menor que el base) frente al modelo completo en escenarios de inferencia en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre ScienceQA, subconjunto STEM con imagen, split de validacion:

| Metrica | Profesor (base) | Zero-shot tras cirugia | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 33,12 | 31,25 | -1,87 |
| Perplejidad | 2,45 | 22,74 | 3,62 | -19,12 |

Telemetria de entrenamiento declarada: 74 pasos de optimizacion, 121,4 s de duracion, 15.977 MB de VRAM pico en RTX 3090. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos de atencion ocupa 106,42 MB y el paquete completo 121,63 MB, pero para ejecutar el modelo hay que cargar tambien el vision tower SigLIP, el proyector, embeddings y MLPs del base (`llava-hf/llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16).
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM para el modelo completo en FP16; el autor uso una RTX 3090 (24 GB) para el ajuste, con 15.977 MB de pico.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060 o superiores; tambien es viable en CPU por el tamano reducido del decodificador.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con manifiesto de cirugia no es un checkpoint estandar de transformers.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento (121,4 s para 74 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-spectron-fp8-scienceqa` | ~0,5B (base) | No disponible | 31,25 % precision / 3,62 PPL (validacion, subconjunto con imagen) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % precision / 2,45 PPL segun el autor | No disponible en la informacion | Hugging Face, transformers |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen o SmolVLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 31,25 % frente a 63,75 % en ScienceQA, lo que descarta su uso en produccion sin un ajuste adicional.
- El artefacto contiene solo los deltas de atencion y los layernorms entrenados (696 tensores); no es un checkpoint autonomo y requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- Formato no estandar: `attention_only_fp16` con `surgical_manifest.json` exige la libreria `neuralops`, lo que limita la portabilidad a ecosistemas como transformers, vLLM o llama.cpp.
- Solo soporta ingles; no hay evaluacion multilingue.
- El nombre incluye `fp8`, pero los pesos se serializan en FP16 y no se documenta ningun camino de cuantizacion FP8 real; no debe asumirse ganancia de rendimiento por FP8.
- Riesgo de alucinacion elevado en preguntas visuales abiertas, dado el bajo rendimiento medido y el dominio de entrenamiento restringido a ScienceQA.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- No se documentan sesgos conocidos, longitud de contexto maxima ni restricciones adicionales de la licencia MIT mas alla de la atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-spectron-fp8-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/spectron_fp8_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
