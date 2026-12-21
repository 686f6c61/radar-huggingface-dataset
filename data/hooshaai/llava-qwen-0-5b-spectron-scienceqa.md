# Hooshaai/llava-qwen-0.5b-spectron-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-spectron-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante tecnicas de "attention surgery" y destilacion de conocimiento implementadas en la libreria NeuralOps. El modelo sustituye las capas de atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por el operador `SpectronAttention`, una atencion de bajo rango mas dispersa y consciente de activaciones, manteniendo congelados el torre de vision SigLIP, el proyector MLP de dos capas y seis capas de atencion cuadratica ancla.

El objetivo del proyecto no es competir en capacidad bruta, sino demostrar que es posible comprimir drasticamente el artefacto de pesos (de 1,66 GB en FP16 a 58,79 MB, una reduccion del 96,5%) manteniendo un rendimiento razonable en razonamiento visual sobre ScienceQA. El modelo se ha afinado especificamente sobre el subconjunto con imagenes de ScienceQA y reporta un 45% de precision y una perplejidad de 3,17 en validacion.

Es relevante ahora como ejemplo reproducible de cirugia de atencion aplicada a un VLM pequeno (0,5B) entrenable en una unica RTX 3090 en menos de tres minutos, lo que lo convierte en una referencia practica para investigacion sobre eficiencia de atencion y destilacion en modelos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atencion SpectronAttention (bajo rango + dispersa) y 6 capas ancla cuadraticas en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible (modelo base de 0,5B; el artefacto guardado contiene solo los pesos modificados de atencion y layernorms) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 58,79 MB, 426 tensores) mas `surgical_manifest.json` con topologia de cirugia |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM que combina un torre de vision SigLIP congelado (27 capas), un proyector MLP de dos capas que mapea embeddings visuales al espacio del decodificador, y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base se aplica una cirugia selectiva: se reemplaza la atencion estandar por `SpectronAttention` en 18 de las 24 capas (esquema `hybrid_3_1`), dejando seis capas cuadraticas como anclas para preservar la capacidad de modelado global. El operador Spectron es una atencion de bajo rango combinada con componentes dispersos y guiada por activaciones, pensada para reducir coste computacional y huella de pesos.

El entrenamiento se realizo en dos etapas (56 pasos en la etapa 1 y 93 en la etapa 2, 149 pasos totales) con destilacion de conocimiento desde el modelo base como profesor, sobre el dataset `derek-thomas/ScienceQA` (subconjunto con imagenes). La telemetria reporta 120,9 segundos de entrenamiento total en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 16.870 MB de VRAM. El profesor obtiene 63,75% de precision y PPL 2,45; antes de la destilacion el modelo quirurgico en zero-shot marca 43,12% y PPL 4,03, y tras la destilacion alcanza 45,00% y PPL 3,17 (delta de +1,88 puntos de precision y -0,86 de PPL).

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual de opcion multiple sobre figuras y diagramas cientificos, formato tipico de ScienceQA.
- Conversacion multimodal basica en formato chat (incluye `chat_template.json`).
- Procesamiento de imagenes con preprocesador propio (`preprocessor_config.json`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Evaluacion de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de SpectronAttention frente a atencion cuadratica en un VLM de 0,5B, gracias al manifiesto quirurgico y a las metricas de destilacion incluidas.
- Prototipado educativo en STEM: responder preguntas de opcion multiple sobre diagramas cientificos en un entorno de bajo coste, con un artefacto de 58,79 MB facil de versionar y distribuir.
- Investigacion sobre destilacion de conocimiento en modelos multimodales: el par profesor/alumno con deltas medidos antes y despues de la destilacion permite estudiar curvas de recuperacion con pocos pasos (149).
- Experimentos de despliegue en GPU de consumo: al ser un modelo de 0,5B con pesos quirurgicos pequenos, cabe en tarjetas como la RTX 3090 usada en entrenamiento y en GPUs de gama media para inferencia de pruebas.
- Generacion de datasets sinteticos de QA visual: puede utilizarse para producir respuestas preliminares sobre imagenes STEM que luego se filtran o revisan.
- Educacion y demos interactivas: integrable en notebooks o demos ligeras que requieran un VLM pequeno con licencia MIT para uso comercial sin restricciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto con imagenes, split de validacion:

| Metrica | Profesor (base) | Pre-destilacion (zero-shot) | Post-destilacion (final) | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 43,12 | 45,00 | +1,88 |
| Perplejidad | 2,45 | 4,03 | 3,17 | -0,86 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El artefacto de pesos ocupa 58,79 MB en FP16 (paquete total 73,99 MB), pero para inferencia completa se necesita cargar tambien el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16), ya que el checkpoint solo contiene los pesos modificados de atencion y layernorms.
- VRAM estimada para inferencia: aproximadamente 2-4 GB en FP16 para el modelo completo mas el torre de vision; no se documentan cifras oficiales de inferencia.
- Entrenamiento documentado en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 16.870 MB de VRAM.
- Cabe en GPUs de consumo como RTX 3090, RTX 4090 o tarjetas con 8 GB o mas para inferencia en FP16; no se documentan pruebas en GPUs de gama baja.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay variantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-spectron-scienceqa` | 0,5B (base) | No disponible | 45,00% precision, PPL 3,17 | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75% precision, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros VLM comparables.

## Limitaciones y advertencias

- El checkpoint no es autonomo: contiene solo los pesos quirurgicos de atencion y layernorms, por lo que requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- La precision reportada (45,00%) es notablemente inferior a la del profesor (63,75%), una perdida de casi 19 puntos que refleja el coste de la compresion.
- Los resultados de benchmarks estan marcados como no verificados en el model-index.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto soportada ni el comportamiento en secuencias largas.
- El modelo esta afinado sobre ScienceQA, por lo que su generalizacion fuera de ese dominio es incierta y el riesgo de alucinacion en preguntas abiertas no se ha evaluado.
- La libreria NeuralOps es poco comun y la API de carga es especifica del ecosistema del autor; la integracion con frameworks estandar (transformers, vLLM) no esta documentada.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- No hay informacion sobre sesgos, filtros de seguridad ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-spectron-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SpectronAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/spectron.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
