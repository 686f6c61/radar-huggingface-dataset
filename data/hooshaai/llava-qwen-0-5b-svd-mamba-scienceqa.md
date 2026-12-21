# Hooshaai/llava-qwen-0.5b-svd-mamba-scienceqa

## Resumen

llava-qwen-0.5b-svd-mamba-scienceqa es un checkpoint experimental de vision-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps, un "zoo" de cirugia de atencion sobre modelos multimodales. Se construye a partir de llava-hf/llava-interleave-qwen-0.5b-hf, sustituyendo las proyecciones de autoatencion en 18 de las 24 capas del decoder Qwen2 por un modulo SVDMamba (proyecciones factorizadas por SVD, convolucion causal y SSM selectivo), manteniendo seis capas cuadraticas como anclas.

El modelo se afina sobre el subconjunto de ScienceQA con imagenes mediante destilacion de conocimiento desde el modelo base congelado, con 62 pasos de optimizacion en una RTX 3090. El artefacto resultante pesa 229,74 MB en safetensors FP16, un 86,5 % menos que el base de 1,66 GB, y alcanza un 43,75 % de accuracy en la validacion de ScienceQA (frente al 63,75 % del profesor).

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible de cirugia de atencion hibrida (Mamba + atencion cuadratica) en un VLM pequeno, con manifiesto quirurgico y metricas de entrenamiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion hibrida: 18 capas SVDMamba + 6 capas cuadraticas ancla (indices 3, 7, 11, 15, 19, 23) |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen2-0.5B y el artefacto guardado contiene 912 tensores (229,74 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (enlace a LICENSE del repositorio NeuralOps) |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, pesos delta quirurgicos); requiere cargar el modelo base y aplicar el manifiesto surgical_manifest.json |

## Arquitectura y entrenamiento

El modelo parte de llava-interleave-qwen-0.5b-hf: torre SigLIP congelada, proyector multimodal MLP de dos capas y decoder Qwen2 de 24 capas con dimension 1024 y 16 cabezas. La cirugia reemplaza las proyecciones de autoatencion en 18 de las 24 capas (esquema hybrid_3_1) por SVDMamba, un modulo que combina proyecciones factorizadas por SVD, convolucion causal y un SSM selectivo. Las capas 3, 7, 11, 15, 19 y 23 conservan atencion cuadratica completa como anclas. Permanecen congelados la torre de vision, el proyector, los MLP del decoder y los embeddings; solo se entrenan las 18 capas modificadas y los layernorm del decoder.

El ajuste se realiza por destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (derek-thomas/ScienceQA, split validation), en dos etapas con 62 pasos totales (19 en etapa 1, 43 en etapa 2), 121,1 s de entrenamiento y un pico de 17.471 MB de VRAM en una RTX 3090. No se documentan datos sobre volumen de tokens, composicion del dataset, RLHF ni DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text) con formato conversacional y plantilla de chat.
- Respuesta a preguntas visuales de tipo STEM, orientada a seleccion de opcion multiple en ScienceQA.
- Razonamiento visual de un paso; no se documenta razonamiento multi-paso ni modo de pensamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Multilingue: limitado a ingles segun la model card.
- Capacidades especiales: ninguna documentada (sin audio, sin thinking mode, sin vision de video).

## Casos de uso

- Evaluacion academica de tecnicas de cirugia de atencion: el checkpoint permite reproducir el experimento de sustitucion de atencion cuadratica por SVDMamba en un VLM de 0,5B, comparando accuracy y perplejidad frente al profesor (63,75 % frente a 43,75 %).
- Investigacion en eficiencia de modelos multimodales: el artefacto de 229,74 MB (7,41x menor que el base de 1,66 GB) sirve para estudiar el compromiso entre compresion y calidad en tareas de razonamiento visual.
- Prototipado de pipelines de destilacion de conocimiento: los metadatos de entrenamiento (62 pasos, dos etapas, telemetria de VRAM) permiten replicar el flujo con otros datasets o tamanos de modelo.
- Base para experimentos de atencion hibrida SSM-transformer: las seis capas cuadraticas ancla y las 18 capas SVDMamba ofrecen un punto de partida configurable para probar otras proporciones hybrid.
- Docencia y formacion en arquitecturas VLM: el modelo cabe en una GPU de consumo y su manifiesto quirurgico detalla que componentes se modifican y cuales se congelan.
- Clasificacion de preguntas visuales de ciencias en entornos controlados: util como baseline de baja huella de memoria para tareas de opcion multiple en ingles, siempre que se acepte el 43,75 % de accuracy.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA (Image-Bearing STEM Subset, validation):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 39,38 | 43,75 | +4,37 |
| Perplejidad | 2,45 | 1.551,51 | 4,34 | -1.547,17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 17.471 MB en una RTX 3090 (24 GB) con el modelo base mas el delta quirurgico.
- GPU recomendadas: cualquier GPU con al menos 24 GB para reproducir el entrenamiento (RTX 3090, RTX 4090, A5000, A100, H100). Para inferencia, el modelo base de 0,5B en FP16 mas el delta de 229,74 MB cabe en GPUs de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores; no hay mediciones publicadas de VRAM de inferencia.
- Opciones de despliegue: la model card solo documenta la API neuralops.hub.load_surgeried_model. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato delta quirurgico con manifiesto probablemente requiere el runtime NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-svd-mamba-scienceqa | Base 0,5B; delta 229,74 MB | No disponible | 43,75 % accuracy, PPL 4,34 | MIT | Hugging Face, runtime NeuralOps |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, unico punto de referencia documentado en la informacion proporcionada.

## Limitaciones y advertencias

- La accuracy cae 20 puntos respecto al profesor (43,75 % frente a 63,75 %), por lo que no es adecuado para uso en produccion sin validacion adicional.
- El checkpoint es un delta quirurgico: no es un modelo autonomo y necesita el modelo base llava-interleave-qwen-0.5b-hf mas el runtime NeuralOps para cargarse.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Entrenado unicamente sobre ScienceQA con imagenes; se desconoce su generalizacion a otras tareas visuales.
- Riesgo de alucinacion no medido; la perplejidad de 4,34 (frente a 2,45 del profesor) sugiere menor calibracion.
- Sesgos no evaluados; el dataset ScienceQA puede introducir sesgos de dominio educativo.
- Licencia MIT, permisiva para uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false).
- No se documentan longitudes de contexto, cuantizaciones ni opciones de despliegue estandar, lo que complica su integracion en stacks convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-mamba-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion SVDMamba: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_mamba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
