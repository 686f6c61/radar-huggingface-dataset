# dima1810/CCORE-Web-Coder-4B-oQ2h

## Resumen

CCORE-Web-Coder-4B-oQ2h es una cuantización experimental del modelo ccore/CCORE-Web-Coder-4B, publicada por el usuario dima1810 en Hugging Face. El checkpoint emplea la herramienta oQ (oMLX v0.8.2) para aplicar cuantización de precisión mixta sobre el modelo base, con el objetivo declarado de explorar hasta qué punto se puede comprimir el modelo sin atender a la pérdida de calidad. El propio autor advierte explícitamente en la model card que no debe utilizarse en producción.

El modelo está etiquetado con la arquitectura qwen3_5 y la librería mlx, lo que lo orienta al ecosistema de Apple Silicon (MLX). Según los datos de safetensors, el checkpoint contiene 1.316.672.512 parámetros totales, muy por debajo de los 4B que sugiere el nombre del modelo base, y el repositorio ocupa 2,3 GB. La distribución de bits revela una mezcla poco convencional: un 48,3% de los pesos en 3 bits afines con grupo 64, un 25,6% en BF16 y un 26,2% en U32, resultando en una media efectiva de 14,151 bits por peso.

La relevancia de esta ficha es limitada y fundamentalmente documental: se trata de un experimento de cuantización agresiva, no de un modelo destinado a uso real. No se dispone de información sobre licencia, idiomas, pipeline ni benchmarks, y el autor desaconseja su empleo. Se documenta aquí como referencia técnica del proceso de cuantización oQ sobre arquitecturas Qwen 3.5 con componente de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según etiqueta del repo) |
| Parametros totales | 1.316.672.512 (1,317B según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ (oMLX v0.8.2): affine 3-bit grupo 64, BF16 y U32; media efectiva 14,151 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3_5, que sugiere una variante de la familia Qwen 3.5. El desglose de almacenamiento indica la presencia de dos componentes: un modelo de lenguaje con 0,983B de pesos lógicos (1,662 GB) y un módulo de visión con 0,334B de pesos lógicos (0,667 GB). Esto confirma que el modelo base es multimodal, con capacidad de procesamiento de imágenes, aunque no se especifican detalles del encoder visual ni del mecanismo de fusión.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El proceso de cuantización sí está documentado: oQ aplica precisión mixta asignando 3 bits afines (grupo 64) al 48,281% de los pesos lógicos, BF16 al 25,557% y U32 al 26,162%. Esta distribución heterogénea, con una fracción notable en 32 bits, explica la media de 14,151 bits/peso y el tamaño final de 2,329 GB.

## Capacidades

- Generación de texto y código: el nombre del modelo base (Web-Coder) sugiere especialización en generación de código orientado a desarrollo web, aunque no se aportan detalles concretos.
- Procesamiento de visión: el desglose de pesos confirma un componente visual de 0,334B de parámetros, lo que implica capacidad de entrada de imágenes.
- Razonamiento multi-paso: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia para estudiar el comportamiento de oQ con precisión mixta extrema y comparar la degradación de calidad frente al modelo base sin cuantizar.
- Investigación sobre límites de compresión: permite analizar cómo afecta una media de 14,151 bits/peso con una fracción significativa en 3 bits a tareas de generación de código.
- Pruebas en Apple Silicon con MLX: al estar empaquetado para la librería mlx, puede ejecutarse en entornos macOS con chip Apple para validar pipelines de inferencia local.
- Docencia y divulgación: útil como ejemplo didáctico de distribución de bits por componente (lenguaje frente a visión) en modelos multimodales cuantizados.
- Benchmarking de herramientas de cuantización: comparar oQ frente a otras alternativas (GGUF, AWQ, GPTQ) en términos de tamaño final y fidelidad.
- Reproducción de experimentos: sirve para replicar el proceso de cuantización documentado y verificar las cifras de almacenamiento publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB de almacenamiento de pesos; el consumo real en memoria unificada dependerá del runtime MLX y de la longitud de contexto.
- GPU recomendadas: el formato mlx está orientado a Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño, en equipos Apple Silicon con memoria unificada suficiente; no se especifican requisitos mínimos.
- Opciones de despliegue: MLX (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CCORE-Web-Coder-4B-oQ2h | 1,317B (checkpoint) | no disponible | oQ mixta (14,151 bits/peso) | no disponible | Hugging Face (62 descargas) |
| ccore/CCORE-Web-Coder-4B (base) | no disponible | no disponible | sin cuantizar | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (coder multimodal de ~4B) para establecer una comparativa rigurosa con datos verificables.

## Limitaciones y advertencias

- El autor desaconseja explícitamente su uso: la model card indica "You should really not use this" y lo describe como un experimento sin atención a la pérdida de calidad.
- La cuantización agresiva (48,281% de pesos en 3 bits) implica una degradación de calidad no medida ni documentada.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse la licencia del modelo base ccore/CCORE-Web-Coder-4B.
- No se especifican idiomas soportados, por lo que no puede garantizarse un comportamiento adecuado en castellano.
- El número de parámetros del checkpoint (1,317B) no coincide con el "4B" del nombre del modelo base, lo que sugiere que la cuantización pudo alterar la representación o que el nombre comercial no refleja el tamaño real.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El formato mlx limita el despliegue a entornos Apple Silicon; no hay soporte documentado para CUDA.
- Solo 62 descargas y 0 likes: escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dima1810/CCORE-Web-Coder-4B-oQ2h
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
