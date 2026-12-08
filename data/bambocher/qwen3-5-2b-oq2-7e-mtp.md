# bambocher/Qwen3.5-2B-oQ2.7e-mtp

## Resumen

Qwen3.5-2B-oQ2.7e-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. Se trata de una conversión a formato MLX (el framework de Apple para ejecución de modelos en silicio de la serie M) mediante la herramienta oQ de oMLX v0.7.3, que aplica cuantización de precisión mixta por capas y grupos de pesos. El checkpoint resultante ocupa 1,414 GiB de almacenamiento para 2.274 millones de parámetros lógicos, con una media efectiva de 5,342 bits por peso.

El modelo subyacente es multimodal: incluye un componente de lenguaje de 1.882B parámetros, un codificador visual de 0.331B y una cabeza MTP (multi-token prediction) de 0.061B parámetros. Esta última es una innovación orientada a la decodificación especulativa, que permite predecir varios tokens por paso y acelerar la inferencia. La cuantización preserva el codificador visual y la cabeza MTP en BF16, mientras que el grueso del modelo de lenguaje se comprime a 3, 4, 5, 6 y 8 bits según la sensibilidad de cada tensor.

La relevancia de esta ficha radica en que ejemplifica una tendencia práctica: llevar modelos multimodales de tamaño medio a hardware de consumo mediante cuantización agresiva pero selectiva. Con solo 1,4 GiB de pesos, el modelo puede ejecutarse en equipos Apple Silicon con memoria unificada modesta, lo que lo hace atractivo para prototipado local, experimentación con visión-lenguaje y despliegue en entornos sin GPU dedicada. No obstante, la información pública es escasa: no hay datos de benchmarks, licencia declarada ni idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador visual + cabeza MTP); detalles internos no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (grupo 128 y 64), 4-bit, 5-bit, 6-bit, 8-bit (grupo 64) y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 3,1 GB |
| Almacenamiento de pesos | 1,519 GB / 1,414 GiB |
| Bits efectivos por peso | 5,342 |
| Componentes | Lenguaje 1.882B (0,754 GiB), Vision 0.331B (0,617 GiB), MTP head 0.061B (0,043 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del Qwen3.5-2B original ni los datos de entrenamiento. Lo que sí se puede inferir de la información proporcionada es la composición del checkpoint cuantizado: un modelo de lenguaje de 1.882B parámetros lógicos, un módulo de visión de 0.331B y una cabeza MTP de 0.061B. La presencia de un codificador visual confirma que el modelo base es multimodal (visión-lenguaje), y la cabeza MTP indica soporte para predicción multi-token, técnica empleada en decodificación especulativa para reducir la latencia por token generado.

La cuantización aplicada por oQ es de precisión mixta y asigna bits según la distribución de pesos: el 56,3% de los pesos lógicos se almacena a 3 bits con grupo 128 (3,25 bits efectivos), el 22,4% a 3 bits con grupo 64 (3,50 bits efectivos) y el 15,0% se mantiene en BF16 (16 bits). El resto se reparte entre 4, 5, 6 y 8 bits. Esta estrategia preserva en alta precisión los tensores más sensibles (probablemente capas de visión, embeddings y la cabeza MTP) mientras comprime agresivamente las capas del transformer de lenguaje. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B (no verificadas en la información disponible).
- Procesamiento de imágenes: el checkpoint incluye un codificador visual de 0.331B parámetros, por lo que se espera soporte de entrada multimodal imagen-texto.
- Predicción multi-token (MTP): la cabeza dedicada permite decodificación especulativa, acelerando la generación.
- Ejecución en Apple Silicon mediante MLX, con integración en el ecosistema mlx-lm.
- Capacidades de tool calling, agentes, multilingüismo y modo thinking: no disponibles en la información proporcionada.
- Capacidades de código y matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado local de asistentes multimodales: el modelo cabe en 1,4 GiB de pesos, por lo que puede cargarse en un Mac con 8 GB de memoria unificada para experimentar con conversaciones imagen-texto sin depender de la nube.
- Análisis de capturas de pantalla y documentos escaneados: el codificador visual permite extraer información de imágenes en flujos de trabajo de oficina, con la ventaja de que todo el procesamiento ocurre en local.
- Generación asistida en editores de código sobre Apple Silicon: aunque no se confirman capacidades de código, el tamaño reducido permite integrarlo como autocompletado local en entornos de desarrollo para Mac.
- Educación e investigación en cuantización: sirve como caso de estudio de cuantización mixta con oQ, útil para analizar el impacto de distintas precisiones por capa en la calidad de salida.
- Despliegue en dispositivos con memoria limitada: aplicaciones de escritorio macOS que necesiten un modelo de lenguaje pequeño y multimodal sin GPU dedicada.
- Aceleración de inferencia mediante MTP: la cabeza de predicción multi-token puede aprovecharse en pipelines que requieran baja latencia por token, como dictado o subtitulado en tiempo real.
- Experimentación con decodificación especulativa: investigadores pueden comparar el rendimiento de la cabeza MTP cuantizada frente a versiones en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,5-2 GB para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; no aplica a GPU NVIDIA por el formato MLX.
- Opciones de despliegue: MLX (mlx-lm), oMLX; no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a GGUF u otro formato.
- Latencia y throughput estimados: no disponibles; dependerán del chip Apple concreto y de si se activa la decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ2.7e-mtp | 2,274B | no disponible | MLX safetensors | no disponible | Cuantización mixta 5,342 bits efectivos, multimodal con MTP |
| Qwen3.5-2B (original) | ~2B | no disponible | safetensors | no disponible | Modelo base sin cuantizar; mayor precisión, mayor tamaño |
| Alternativas de ~2B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas. Se recomienda consultar la model card del Qwen3.5-2B original para obtener datos de referencia.

## Limitaciones y advertencias

- La cuantización a 3 bits en más de la mitad de los pesos puede degradar la calidad de generación frente al modelo original; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- La licencia no está declarada en la model card, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base Qwen3.5-2B antes de cualquier despliegue en producción.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- Riesgo de alucinación inherente a modelos de ~2B parámetros, potencialmente agravado por la compresión de pesos.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPU NVIDIA sin conversión.
- La cabeza MTP y el codificador visual se mantienen en BF16, pero no hay garantía documentada de que la cuantización del resto de capas preserve la coherencia multimodal.
- Modelo con 35 descargas y 0 likes: comunidad mínima, sin validación externa ni informes de uso.
- No hay información sobre sesgos conocidos, longitud de contexto efectiva ni restricciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ2.7e-mtp
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
