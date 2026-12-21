# Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa

## Resumen

`llava-qwen-0.5b-padre-attention-scienceqa` es un checkpoint multimodal de tipo vision-language desarrollado por Hooshaai dentro del proyecto NeuralOps. Se construye a partir de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugia de atencion que sustituye el mecanismo softmax por PADReAttention (Polynomial Attention with Dropout Regularization) en 18 de las 24 capas del decodificador Qwen2, manteniendo seis capas cuadraticas como anclas. El modelo esta especializado en razonamiento visual STEM sobre ScienceQA.

La relevancia practica del checkpoint es doble: por un lado demuestra una tecnica de compresion y destilacion que reduce el artefacto en disco a 259,12 MB frente a los 1,66 GB del modelo base (-84,8%), y por otro reporta una mejora de accuracy de 63,75% a 65,62% en el subconjunto con imagenes de ScienceQA (validacion) respecto al profesor. Es un modelo pequeno (0,5B de parametros en el decodificador) y de licencia MIT, pensado para experimentacion en investigacion y despliegue en GPU de consumo.

El checkpoint se distribuye como delta quirurgico de solo atencion en safetensors FP16 y requiere la libreria `neuralops` para cargarse, no siendo directamente compatible con `transformers` sin reconstruir el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B en el decodificador. El artefacto serializado ocupa 259,12 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16 safetensors, formato `attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (delta quirurgico `attention_weights.safetensors`, 498 tensores, FP16) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La cirugia NeuralOps reemplaza la atencion softmax por PADReAttention en 18 de las 24 capas bajo un patron `hybrid_3_1`, dejando como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23. PADReAttention sustituye softmax por un kernel polinomico centrado y numericamente estable de la forma (1 + S/order)^order, etiquetado en la familia `sparse`.

El entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) mediante la arquitectura NeuralOps Offline Representation Caching, con 0 MB de VRAM del profesor en GPU. Se ejecutaron 250 pasos de optimizacion en dos etapas (106 en la etapa 1 y 144 en la etapa 2), con una duracion total de 120,2 s y un pico de VRAM de 18520 MB. Los componentes modificados y guardados son las `self_attn` de 18 capas del decodificador mas los layernorms entrenados; quedan congelados y excluidos del artefacto la torre de vision SigLIP, el proyector multimodal, las seis capas ancla, los MLP del decodificador y los embeddings.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de ciencia y STEM con imagen adjunta (ScienceQA).
- Respuesta a preguntas de opcion multiple en contexto visual.
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, vision extendida): solo vision; no se documentan otras.

## Casos de uso

- Evaluacion de tecnicas de atencion dispersa en VLM: el checkpoint sirve como referencia reproducible para comparar PADReAttention frente a softmax en un modelo LLaVA-Qwen-0.5B, con metricas de accuracy y perplejidad ya reportadas sobre ScienceQA.
- Investigacion en destilacion con cache offline de representaciones: el flujo NeuralOps permite reproducir el entrenamiento en una unica GPU de 24 GB sin cargar el profesor en VRAM, util para laboratorios con recursos limitados.
- Clasificacion y respuesta de preguntas STEM academicas con imagen: el modelo responde preguntas de ScienceQA con imagenes, adecuado para prototipos de tutoria cientifica en ingles.
- Despliegue en entornos con restricciones de almacenamiento: el delta de 259 MB frente a 1,66 GB del base facilita distribuir el checkpoint en contenedores o edge con poco espacio, siempre que se combine con el modelo base.
- Baseline para experimentos de cirugia de atencion: el manifiesto `surgical_manifest.json` documenta exactamente que capas se modificaron, lo que permite extender el estudio a otros operadores del zoo NeuralOps.
- Prototipado de asistentes visuales conversacionales en ingles: la plantilla de chat y el pipeline image-text-to-text permiten integrar el modelo en demos de dialogo multimodal con imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagenes, split de validacion:

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 43,12 | 65,62 | +22,50 |
| Perplejidad | 2,45 | 2,96 | 2,16 | -0,80 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto de atencion ocupa 259 MB en FP16; el modelo completo requiere cargar ademas el base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16), por lo que la huella total ronda los 2 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en FP16; el entrenamiento reportado se ejecuto en una RTX 3090 (24 GB) con pico de 18520 MB.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4070 o superiores; el modelo base de 0,5B es muy ligero.
- Opciones de despliegue: la carga oficial es mediante `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El unico dato de telemetria es el entrenamiento (250 pasos en 120,2 s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa` | 0,5B (decodificador) | No disponible | 65,62% accuracy, PPL 2,16 | MIT | Hugging Face, requiere `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B (decodificador) | No disponible | 63,75% accuracy, PPL 2,45 | No disponible en la informacion | Hugging Face, compatible con `transformers` |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint es un delta quirurgico: no contiene la torre de vision SigLIP, el proyector ni los embeddings, por lo que no puede cargarse de forma autonoma sin el modelo base y la libreria `neuralops`.
- Entrenado y evaluado unicamente en ingles; no hay soporte documentado para castellano ni otros idiomas.
- Especializado en ScienceQA (STEM con imagenes); el rendimiento fuera de ese dominio no esta medido y es probable que degrade.
- Los resultados de accuracy y perplejidad estan marcados como no verificados (`verified: false`) en el model-index; proceden del autor.
- El modelo tiene solo 0,5B de parametros en el decodificador, lo que limita su capacidad de razonamiento complejo y aumenta el riesgo de alucinacion en preguntas abiertas.
- La licencia MIT se aplica al artefacto publicado, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse antes de uso comercial.
- La dependencia de la libreria `neuralops` y del formato `attention_only_fp16` limita la portabilidad a ecosistemas estandar como vLLM o llama.cpp.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-padre-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion PADReAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/padre_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
