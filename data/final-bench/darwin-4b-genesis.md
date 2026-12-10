# FINAL-Bench/Darwin-4B-Genesis

## Resumen

Darwin-4B-Genesis es un modelo de lenguaje de 7.518.069.034 parámetros publicado por FINAL-Bench, presentado como la tercera generación de la familia Darwin y descrito por su autor como el primer modelo que cruza capas FFN entre arquitecturas distintas (Transformer de Gemma4 y Mamba/GatedDeltaNet de Qwen3.5) mediante optimización evolutiva. No se trata de un modelo entrenado desde cero, sino de un merge evolutivo sin entrenamiento adicional (training-free) cuyos pesos combinan dos modelos base: FINAL-Bench/Darwin-4B-David y Qwen/Qwen3.5-4B.

El modelo se distribuye con licencia Apache 2.0, soporta siete idiomas (coreano, inglés, chino, japonés, alemán, francés y español) y está etiquetado para generación de texto y razonamiento multilingüe. Su relevancia radica en la propuesta metodológica: un pipeline de búsqueda CMA-ES sobre un genoma de 42 dimensiones que decide, capa a capa, qué proporción de conocimiento FFN del modelo madre se trasplanta al modelo padre, preservando al 100 % las capas de atención del Transformer.

La model card declara resultados de 92 % en CLIcK (comprensión cultural coreana) y 70 % en MuSR (razonamiento multi-paso), y afirma que el modelo supera a ambos progenitores en todas las pruebas, fenómeno que el autor denomina Hybrid Vigor. Estas cifras son declaradas por el autor y no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer (Gemma4) + Mamba/GatedDeltaNet (Qwen3.5), con FFN cruzadas entre arquitecturas |
| Parametros totales | 7.518.069.034 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este modelo (la familia publica variantes GGUF Q8 en otros tamaños) |
| Idiomas soportados | ko, en, zh, ja, de, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Darwin-4B-Genesis es el resultado de un merge evolutivo sin entrenamiento (training-free). Según la model card, las capas de atención del progenitor Transformer (Gemma4) se conservan al 100 %, mientras que el conocimiento FFN del progenitor Mamba (Qwen3.5 GatedDeltaNet) se trasplanta con ratios óptimos por capa, descubiertos automáticamente mediante CMA-ES sobre un genoma de 42 dimensiones. El autor describe el proceso con las etiquetas "model-mri", "ffn-crossbreed" y "cross-architecture", y lo enmarca en el paper "Darwin Family: MRI-Trust-Weighted Evolutionary Merging for Training-Free Scaling of Language-Model Reasoning" (arXiv:2605.14386).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, dado que el modelo no se entrena desde cero sino que se compone por fusión de pesos. Tampoco se detallan innovaciones de inferencia como decodificación especulativa o atención lineal más allá de la propia arquitectura híbrida subyacente.

## Capacidades

- Generación de texto y razonamiento multi-paso (evaluado en MuSR con 70 % de accuracy declarada).
- Comprensión cultural y lingüística del coreano (CLIcK, 92 % declarado), con soporte multilingüe en en, zh, ja, de, fr y es.
- Razonamiento de tipo GPQA mencionado en las etiquetas del modelo.
- Herencia de las capacidades del progenitor Transformer en atención y del progenitor Mamba en FFN, según la metodología descrita.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible más allá de la evaluación en MuSR.
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Atención al cliente multilingüe: el modelo cubre siete idiomas, incluido el español, lo que permite desplegar un único modelo para conversaciones en mercados europeos y asiáticos sin pipelines separados por idioma.
- Procesamiento de documentación técnica en coreano e inglés: su rendimiento declarado en CLIcK sugiere utilidad en tareas de comprensión cultural y lingüística coreana, como clasificación de textos o resumen de documentos localizados.
- Razonamiento multi-paso en asistentes de análisis: los 70 puntos declarados en MuSR lo hacen candidato para tareas de deducción encadenada, como resolución de incidencias o análisis de causas raíz en soporte técnico.
- Investigación en merging de modelos: sirve como caso de estudio reproducible para quienes investigan fusión evolutiva de pesos y arquitecturas híbridas, dado que el pipeline CMA-ES y los modelos base están documentados.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 7.500 millones de parámetros en safetensors, puede ejecutarse en una única GPU de gama alta para experimentación.
- Generación de contenido multilingüe para blogs o documentación: su cobertura de de, fr, es, ja y zh permite redactar borradores en varios idiomas desde una sola instancia.
- Evaluación comparativa de arquitecturas híbridas: útil en laboratorios que comparan Transformer puro frente a híbridos Transformer-Mamba en tareas de razonamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| CLIcK | Comprensión cultural coreana | Accuracy | 92,0 |
| MuSR | Razonamiento multi-paso | Accuracy | 70,0 |

La model card afirma que el modelo supera a ambos progenitores en todas las pruebas, pero no se incluyen en la información disponible las cifras de los modelos base ni de alternativas para contrastar esa afirmación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 15 GB solo para pesos (7.518 millones de parámetros), más overhead de activaciones y caché KV; el repositorio ocupa 15,1 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8 GB; en 4 bits, en torno a 4-5 GB (estimaciones teóricas, no confirmadas por el autor para este modelo concreto).
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para fp16 sin problemas; RTX 3090 24 GB también sería suficiente en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización agresiva, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI como opciones habituales para safetensors; llama.cpp/Ollama requerirían conversión a GGUF, no publicada para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Darwin-4B-Genesis | 7.518 M | no disponible | Apache 2.0 | Merge evolutivo Transformer+Mamba, 92 % CLIcK y 70 % MuSR declarados |
| Qwen/Qwen3.5-4B | ~4.000 M | no disponible | no disponible en la información | Progenitor Mamba/GatedDeltaNet del merge |
| FINAL-Bench/Darwin-4B-David | no disponible | no disponible | no disponible en la información | Progenitor Transformer (Gemma4) y generación anterior de la familia |
| Darwin-9B-Opus | ~9.000 M | no disponible | no disponible en la información | Miembro de la misma familia, mayor tamaño |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible contrastar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Los resultados de CLIcK (92 %) y MuSR (70 %) están declarados por el autor y marcados como no verificados; deben tratarse con cautela hasta que exista replicación independiente.
- La afirmación de "primer modelo del mundo" en cruce de FFN entre arquitecturas y el fenómeno de "Hybrid Vigor" son afirmaciones del autor no contrastadas por terceros.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con documentos largos sin pruebas previas.
- El modelo no se ha entrenado desde cero; su comportamiento depende enteramente de la calidad de los pesos fusionados y del pipeline CMA-ES, lo que puede introducir artefactos difíciles de diagnosticar.
- Riesgo de alucinación no cuantificado: no hay datos publicados de tasas de alucinación ni evaluaciones de robustez.
- Sesgos conocidos: no documentados en la información disponible; al heredar pesos de Gemma4 y Qwen3.5, podría arrastrar sesgos de ambos progenitores.
- Cobertura idiomática declarada para siete idiomas, pero solo el coreano tiene benchmark publicado; el rendimiento real en español, francés o alemán no está medido.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (Gemma4 y Qwen3.5) por si imponen condiciones adicionales no reflejadas en la ficha.
- El número de parámetros (7.518 M) es notablemente superior al de los progenitores de 4B, lo que puede indicar duplicación de tensores en el merge y un mayor coste de inferencia del esperado para un "4B".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Paper (arXiv:2605.14386): https://huggingface.co/papers/2605.14386
- Modelo base Darwin-4B-David: https://huggingface.co/FINAL-Bench/Darwin-4B-David
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Generación anterior Darwin-4B-Opus: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Modelo hermano Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Demo Darwin-9B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-9B-Opus
- Modelo hermano Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Demo Darwin-31B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-31B-Opus
- Modelo Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Demo Darwin-35B-A3B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-35B-A3B-Opus
- GGUF oficial Q8 Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus-Q8-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-A3B-Opus-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- GGUF POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Demo CPU POCKET 35B: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- POCKET-35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-KR MLX para iPhone: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
