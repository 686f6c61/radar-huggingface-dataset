# exalandru/Qwen3-VL-32B-Text-Encoder-Quantum-MLX

## Resumen

Qwen3-VL-32B-Text-Encoder-Quantum-MLX es una conversión no oficial, publicada por el usuario exalandru, del tramo lingüístico del modelo Qwen/Qwen3-VL-32B-Instruct a formato MLX cuantizado (8, 6 y 4 bits) para su uso como codificador de texto del pipeline de generación de imagen y vídeo MiniMax H3 dentro de Quantum Suite en Apple Silicon. No es un modelo de chat ni de generación de texto: carece de `lm_head`, de norma final y de torre de visión, y solo conserva las capas del decodificador 0 a 50 de las 64 originales. Su función es producir estados ocultos que alimentan un modelo de difusión, no emitir tokens.

El interés práctico es acotado pero concreto: permite ejecutar en memoria unificada de Apple Silicon (32 GB recomendados para cualquiera de las tres variantes) el codificador de texto que MiniMax H3 necesita, con pesos byte-idénticos a los del repositorio original de Qwen según el autor. Las tres variantes ocupan 27,98 GB (q8), 21,76 GB (q6) y 15,54 GB (q4), y comparten el tokenizador en `common/`.

La relevancia es de nicho: no sirve como sustituto de Qwen3-VL-32B-Instruct para tareas de lenguaje, sino como pieza de infraestructura para quien quiera montar el pipeline de MiniMax H3 en un Mac. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (subconjunto del tramo lingüístico de Qwen3-VL-32B-Instruct, capas 0-50 de 64) |
| Parametros totales | no disponible (el autor no publica el recuento; el repo completo pesa 65,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, group size 64: 8 bits (q8), 6 bits (q6), 4 bits (q4); embeddings y vectores de norma en bfloat16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con escalas y sesgos en bfloat16 junto a cada peso cuantizado |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es una conversión de pesos. Se parte de Qwen/Qwen3-VL-32B-Instruct en el commit `0cfaf48183f594c314753d30a4c4974bc75f3ccb` y se conserva únicamente la tabla de embeddings de tokens y las capas del decodificador 0 a 50. Se descartan las capas 51 a 63, la norma final, `lm_head` y toda la torre de visión (`model.visual.*`). Los shards 12 a 14 del upstream no se leen; los tensores conservados provienen de los shards 1 a 11.

Cada peso 2-D `.weight` cuya dimensión de entrada es divisible por 64 (todas las proyecciones de atención y MLP) se cuantiza con MLX affine a 8, 6 o 4 bits con group size 64, empaquetando el peso en `uint32` y añadiendo `.scales` y `.biases` en bfloat16. La tabla `embed_tokens.weight` y los vectores de norma quedan en bfloat16 sin cuantizar. El conversor reempaqueta los shards (6, 5 y 4 fragmentos para q8, q6 y q4 respectivamente) y genera un nuevo índice; los nombres de tensor son los del upstream. `config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json` y `merges.txt` son byte-idénticos al original, con SHA-256 verificables que el autor documenta. No hay datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO, porque esta ficha describe una conversión, no un entrenamiento.

## Capacidades

- Extracción de características: produce estados ocultos a partir de tokens de texto para alimentar el codificador de texto de MiniMax H3.
- No genera texto: sin `lm_head` ni norma final, la salida es representación latente, no logits.
- Sin visión: la torre visual ha sido eliminada del repositorio.
- Sin tool calling ni function calling: no es un modelo instructivo en este empaquetado.
- Sin soporte de agentes ni razonamiento multi-paso: no aplica a un codificador de características.
- Multilingüismo: no disponible; el tokenizador es el de Qwen3-VL, pero el autor no declara idiomas soportados para esta conversión.
- Integración específica: se carga a través de Quantum Image Studio (Quantum Suite), junto al transformer y el VAE de MiniMax H3, que no forman parte de este repositorio.

## Casos de uso

- Generación de imagen y vídeo en Mac con MiniMax H3: el codificador convierte el prompt de texto en estados ocultos que el transformer de difusión consume; es su único uso previsto y el recomendado por el autor.
- Despliegue local en Apple Silicon con 32 GB de memoria unificada: la variante q4 (15,54 GB) deja margen para el transformer y el VAE de H3 en equipos de gama alta.
- Experimentación con cuantización MLX: el repositorio sirve para comparar la calidad de los estados ocultos entre q8, q6 y q4 sobre el mismo pipeline, manteniendo el tokenizador compartido.
- Investigación sobre codificadores de texto en pipelines de difusión: útil para estudiar cómo afecta la profundidad truncada (51 capas de 64) a la fidelidad del prompt en generación visual.
- Automatización de pipelines de generación visual en local: al no requerir GPU NVIDIA ni servicios en la nube, encaja en flujos por lotes ejecutados en estaciones Mac.
- Verificación de procedencia de pesos: los SHA-256 documentados permiten auditar que los tensores coinciden con el upstream de Qwen antes de integrarlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 32 GB para cualquiera de las tres variantes (q8, q6, q4).
- Tamaño del codificador de texto: 27,98 GB (q8), 21,76 GB (q6), 15,54 GB (q4); el tokenizador compartido añade 0,01 GB.
- Repositorio completo: 65,3 GB, aunque solo se descarga la variante elegida más `common/`.
- GPU: exclusivamente Apple Silicon (MLX); no es un drop-in para PyTorch ni transformers.
- Opciones de despliegue: Quantum Image Studio (Quantum Suite) a través de su almacén de modelos compartido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-32B-Text-Encoder-Quantum-MLX | no disponible (capas 0-50) | no disponible | Codificador de texto para MiniMax H3 en MLX | Apache-2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen3-VL-32B-Instruct | 32B (aproximado por nombre) | no disponible | Modelo multimodal instructivo completo | Apache-2.0 | Hugging Face, PyTorch/transformers |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | Pipeline completo de imagen y vídeo | no disponible | Hugging Face |

La comparación relevante es con el modelo base: este repositorio recorta 13 capas, elimina la visión y el `lm_head`, y cuantiza a 8/6/4 bits, por lo que no es intercambiable con Qwen3-VL-32B-Instruct para tareas de lenguaje. Frente a MiniMax-H3, aporta solo el codificador de texto, no el pipeline completo.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: no puede producir respuestas, código ni razonamiento.
- No es una versión oficial de Qwen ni de Alibaba Cloud; el autor lo declara explícitamente.
- Solo funciona en Apple Silicon mediante MLX y el ecosistema Quantum Suite; no hay ruta documentada a PyTorch, transformers, vLLM u otros motores.
- La cuantización a 4 y 6 bits puede degradar la fidelidad de los estados ocultos respecto a q8; el autor no publica métricas de calidad.
- El truncado a 51 capas altera la representación respecto al modelo completo; no se documenta el impacto en la generación visual.
- Sin torre de visión ni capacidades multimodales, pese a provenir de un modelo VL.
- Sin datos de sesgos, alucinación o cobertura idiomática para esta conversión concreta.
- Licencia Apache-2.0 heredada del upstream, que permite uso comercial, pero la responsabilidad sobre la conversión recae en el autor del repositorio, no en Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen3-VL-32B-Text-Encoder-Quantum-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct/tree/0cfaf48183f594c314753d30a4c4974bc75f3ccb
- MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Conversor (Quantum Image Studio): https://github.com/exalandru/Quantum-Image-Studio
- Papers referenciados en las etiquetas: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
