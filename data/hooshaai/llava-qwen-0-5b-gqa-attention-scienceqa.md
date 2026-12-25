# Hooshaai/llava-qwen-0.5b-gqa-attention-scienceqa

## Resumen

`llava-qwen-0.5b-gqa-attention-scienceqa` es un checkpoint multimodal de tipo vision-language desarrollado por Hooshaai dentro del proyecto NeuralOps. Se construye sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un tower de vision SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas y aproximadamente 0,5 millardos de parametros. El checkpoint aplica una "cirugia de atencion" que sustituye la atencion estandar de 18 de las 24 capas del decoder por un operador Grouped-Query Attention (GQA) implementado en NeuralOps.

La relevancia practica del modelo radica en su enfoque de eficiencia: en lugar de reentrenar el modelo completo, se reemplazan selectivamente componentes de atencion y se aplica destilacion de conocimiento offline sobre el subconjunto con imagenes de ScienceQA. El artifacto final ocupa 147,61 MB en safetensors FP16, frente a los 1,66 GB del modelo base completo, lo que supone una reduccion del 91,3 % en disco. El autor reporta una precision del 65 % en la validacion de ScienceQA (subconjunto con imagenes), superando ligeramente la linea base del teacher (63,75 %).

El modelo esta pensado para tareas de razonamiento visual sobre preguntas cientificas de tipo STEM, y su licencia MIT permite uso comercial sin restricciones significativas. Su tamano reducido lo hace desplegable en GPUs de consumo, si bien su ambito de aplicacion es acotado al dominio de ScienceQA y al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: SigLIP vision tower congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con GQA en 18/24 capas |
| Parametros totales | Aproximadamente 0,5 millardos (modelo base); el artifacto de pesos quirurgicos ocupa 147,61 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura LLaVA-Interleave-Qwen-0.5B: un tower de vision SigLIP congelado de 27 capas que extrae caracteristicas de imagen, un proyector MLP de dos capas que las proyecta al espacio del lenguaje, y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y dimension de cabeza 64. Sobre esta base, el autor aplica una cirugia de atencion que reemplaza el modulo `self_attn` en 18 de las 24 capas del decoder por el operador `gqa_attention` (Grouped-Query Attention, familia "modern"), manteniendo 6 capas ancla con atencion cuadratica estandar en los indices [3, 7, 11, 15, 19, 23]. El esquema de sustitucion se denomina `hybrid_3_1`.

El entrenamiento se realiza mediante destilacion de conocimiento offline usando la arquitectura de cache de representaciones de NeuralOps, con el teacher en CPU (0 MB de VRAM de teacher en GPU). Se ejecutan 224 pasos de optimizacion (84 en etapa 1 y 140 en etapa 2) durante 120,6 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 17.886 MB. Los componentes congelados incluyen el vision tower completo, el proyector multimodal, las 6 capas ancla, los MLP del decoder y los embeddings. El dataset de evaluacion y ajuste es el subconjunto con imagenes de ScienceQA (`derek-thomas/ScienceQA`), orientado a razonamiento STEM multimodal.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) para preguntas de opcion multiple de tipo cientifico.
- Razonamiento visual sobre figuras, diagramas y graficos del dominio STEM de ScienceQA.
- Respuesta a preguntas de ciencias naturales, fisica, quimica y biologia con soporte de imagen.
- Conversacion multi-turno basica en ingles (pipeline `conversational`).
- Capacidad de seguir instrucciones con plantilla de chat (chat_template incluido).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking).
- No se documenta soporte multilingue mas alla del ingles.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Evaluacion de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible para investigadores que quieran medir el impacto de sustituir atencion cuadratica por GQA en un VLM pequeno, comparando contra el teacher (63,75 %) y el estado pre-destilacion (32,50 %).
- Prototipado de asistentes educativos STEM: el modelo puede responder preguntas de ciencias con imagen en un entorno de ensenanza, con un footprint en disco de 147,61 MB que facilita su despliegue en entornos con recursos limitados.
- Clasificacion y respuesta a preguntas de opcion multiple: integrado en un pipeline que recibe una imagen y un enunciado, devuelve la letra de la opcion correcta, adecuado para tareas de evaluacion automatizada de cuestionarios cientificos.
- Investigacion en destilacion de conocimiento multimodal: el artifacto incluye `training_metrics.json` y `surgical_manifest.json`, lo que permite reproducir el protocolo de destilacion offline con cache de representaciones y analizar la contribucion de cada capa modificada.
- Despliegue en GPU de consumo para demos interactivas: con 0,5 millardos de parametros y pesos FP16 de 147,61 MB, cabe en GPUs como RTX 3060, RTX 4060 o superiores, permitiendo demos locales de VQA sin infraestructura de datacenter.
- Benchmarking de eficiencia de operadores: el modelo permite comparar latencia y perplexidad (2,14 reportada) frente a variantes con atencion estandar, util para validar implementaciones de GQA en frameworks propios.
- Filtrado y anotacion de datasets cientificos: puede usarse como modelo auxiliar para pre-anotar respuestas en imagenes STEM antes de una revision humana, dado su dominio acotado y su bajo coste de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD / Zero-shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validation) | 63,75 | 32,50 | 65,00 | +32,50 |
| Perplexity en ScienceQA (subconjunto con imagenes, validation) | 2,45 | 5,12 | 2,14 | -2,98 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artifacto de pesos quirurgicos ocupa 147,61 MB en FP16; el modelo base completo requiere aproximadamente 1,66 GB en FP16. La inferencia completa (vision tower + decoder) se estima en torno a 2-3 GB de VRAM en FP16, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la GPU usada en el entrenamiento con un pico de 17.886 MB. Para inferencia, GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores son suficientes.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-6 GB de VRAM en FP16.
- Opciones de despliegue: el modelo usa la libreria `neuralops` con la API `load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo (224 pasos) tardo 120,6 segundos en RTX 3090, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-gqa-attention-scienceqa` | ~0,5B | No disponible | 65,00 % accuracy (validation, subconjunto con imagenes) | MIT | Hugging Face (41 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | ~0,5B | No disponible | 63,75 % accuracy (teacher baseline reportado) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen pequenas) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como SmolVLM, Qwen2-VL-2B o PaliGemma. La comparativa se limita al modelo base y a la linea base del teacher reportada por el autor.

## Limitaciones y advertencias

- Dominio muy acotado: el ajuste se realiza exclusivamente sobre el subconjunto con imagenes de ScienceQA; el rendimiento fuera de preguntas cientificas STEM puede degradarse significativamente.
- Idioma unico: solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: como todo VLM de 0,5B, puede generar respuestas plausibles pero incorrectas, especialmente en preguntas fuera de distribucion o imagenes ambiguas.
- Sesgos conocidos: no se documentan analisis de sesgos en la model card; al derivar de Qwen2 y SigLIP, hereda los sesgos de sus datos de preentrenamiento, no evaluados aqui.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse antes de uso comercial.
- Dependencia de la libreria `neuralops`: el checkpoint no es directamente compatible con `transformers` estandar; requiere la API `load_surgeried_model` del proyecto NeuralOps, lo que limita su portabilidad a otros frameworks de despliegue.
- Metricas no verificadas: los resultados de accuracy (65 %) y perplexity (2,14) estan marcados como `verified: false` en el model-index; no han sido validados de forma independiente.
- Longitud de contexto no documentada: no se especifica la ventana de contexto maxima, lo que impide planificar conversaciones largas o documentos extensos.
- Tamano reducido: con 0,5B de parametros, la capacidad de razonamiento complejo y de seguir instrucciones largas es limitada en comparacion con VLMs de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-gqa-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de GQA en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/gqa_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
