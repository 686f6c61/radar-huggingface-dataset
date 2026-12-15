# alphaedge-ai/gemma-3-1b-it-jav-32768

## Resumen

`gemma-3-1b-it-jav-32768` es una version recortada (trimmed) del modelo instructivo `google/gemma-3-1b-it` de Google, publicada por el usuario alphaedge-ai. El recorte se ha realizado mediante reduccion del vocabulario, pasando de 262.144 tokens a 32.768 tokens, lo que reduce el numero total de parametros un 26,43% (de 999.885.952 a 735.644.800) y disminuye la huella de memoria del modelo. El objetivo es especializarlo en javanes (`jv`) eliminando los tokens poco frecuentes en ese idioma.

La tecnica de trimming se aplica tras el entrenamiento original: se minan los textos de un corpus en javanes (`lbourdois/fineweb-2-trimming`, 172.668 textos) para identificar que tokens del vocabulario son realmente necesarios, y se eliminan el resto. El modelo resultante conserva la arquitectura y los pesos de Gemma 3 1B, pero con una matriz de embeddings y una capa de salida mas pequenas, lo que acelera la inferencia y reduce los requisitos de VRAM.

Es relevante porque demuestra una via practica de especializacion linguistica de sub-1B sin reentrenamiento completo, util para despliegues en idiomas de bajos recursos donde el vocabulario multilingue original de Gemma 3 (262K tokens) resulta sobredimensionado. El repo ocupa 1,5 GB y se distribuye en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 735.644.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 1B soporta 32K, pero no se confirma para este recorte) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | javanes (`jv`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del Gemma 3 1B instructivo de Google: un transformer decoder-only con atencion por ventana deslizante y atencion global intercalada, normalizacion RMSNorm y activaciones GeGLU. No se ha reentrenado: el autor aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en seleccionar un subconjunto del vocabulario original (32.768 de 262.144 tokens) y recortar las filas correspondientes de la matriz de embeddings y de la capa de proyeccion de salida.

El proceso de minado utilizo 172.668 textos del dataset `lbourdois/fineweb-2-trimming` en javanes para determinar que tokens son relevantes en ese idioma. Al eliminar los tokens no usados, el modelo pierde capacidad en otros idiomas pero gana eficiencia: menos parametros, menor uso de memoria y potencialmente menor latencia de decodificacion al reducir el coste de la capa de salida (softmax sobre 32K en lugar de 262K). El modelo base fue entrenado por Google con datos multilingues y ajustado con instrucciones (RLHF/DPO segun la documentacion de Gemma 3), pero la informacion proporcionada no detalla el proceso de alineamiento del recorte.

## Capacidades

- Generacion de texto conversacional en javanes con formato de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del Gemma 3 1B instructivo, aunque limitados al vocabulario reducido.
- Generacion de codigo y matematicas basicas: capacidad heredada del modelo base, pero degradada porque los tokens de codigo y simbolos matematicos pueden haber sido eliminados del vocabulario.
- Soporte de tool calling / function calling: no confirmado para este recorte; el modelo base Gemma 3 lo soporta, pero la reduccion de vocabulario puede afectar a los tokens especiales.
- Capacidades multilingues: restringidas practicamente al javanes; el autor advierte explicitamente que el rendimiento en otros idiomas puede degradarse.
- Modo thinking: no disponible (Gemma 3 1B no incluye modo de razonamiento explicito).
- Vision y audio: no disponibles (es un modelo solo de texto, `gemma3_text`).

## Casos de uso

- Asistentes conversacionales en javanes: el modelo puede gestionar dialogos multi-turno en javanes con una huella de memoria reducida, adecuado para despliegues en dispositivos con recursos limitados donde el Gemma 3 1B original resultaria demasiado pesado.
- Traduccion y resumen de textos en javanes: al estar especializado en el vocabulario javanes, puede resumir articulos o traducir contenidos locales con menor coste computacional que el modelo base.
- Clasificacion y etiquetado de contenido en javanes: fine-tuning ligero para tareas de moderacion, analisis de sentimiento o categorizacion de noticias en javanes.
- Generacion de respuestas en chatbots de atencion al cliente para mercados de Indonesia (Java): el modelo cabe en GPUs de consumo y puede servir respuestas en javanes en tiempo real.
- Prototipado rapido de aplicaciones NLP en javanes: al ocupar 1,5 GB en el repo y ~735M parametros, es facil de cargar en entornos de desarrollo y notebooks.
- Educacion y generacion de contenido divulgativo en javanes: redaccion de explicaciones, preguntas y respuestas o material didactico en javanes con un modelo pequeno y desplegable en local.
- Investigacion sobre trimming y especializacion linguistica: sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en modelos sub-1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 1,5 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, ~0,8 GB; en 4 bits, ~0,4-0,5 GB (estimaciones a partir de 735,6M parametros; no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente en FP16; para produccion con mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo, segun el ejemplo de la model card), `text-generation-inference` (tag `text-generation-inference` en el repo), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-jav-32768` | 735,6M | no disponible | javanes | Gemma Terms of Use | Hugging Face (40 descargas) |
| `google/gemma-3-1b-it` (base) | 999,9M | 32K (segun Gemma 3) | multilingue | Gemma Terms of Use | Hugging Face |
| Gemma 3 1B trimmed a otros idiomas (misma tecnica) | ~735M | no disponible | idioma objetivo | Gemma Terms of Use | Hugging Face (familia de recortes de lbourdois) |

El recorte reduce un 26,43% los parametros respecto al Gemma 3 1B original a cambio de perder cobertura multilingue. Frente a otros modelos sub-1B como Qwen2.5-0.5B o SmolLM2-360M, la comparativa directa no esta disponible en la informacion proporcionada; el modelo se posiciona como una alternativa especializada en javanes mas que como un modelo generalista.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del javanes puede degradarse significativamente, ya que los tokens no frecuentes en javanes fueron eliminados del vocabulario.
- Riesgo de alucinacion inherente a modelos de 1B parametros; no se han publicado evaluaciones de fidelidad.
- La reduccion de vocabulario puede afectar a tokens de codigo, simbolos matematicos y tokens especiales de tool calling, limitando esas capacidades.
- Licencia Gemma Terms of Use: uso comercial permitido bajo las condiciones de Google; el modelo no esta afiliado ni respaldado por Google.
- El autor advierte que el modelo "deberia" comportarse de forma similar al original, pero no aporta benchmarks que lo confirmen.
- No se han publicado cuantizaciones GGUF ni versiones optimizadas para llama.cpp/Ollama; el despliegue requiere `transformers` o TGI.
- El numero de descargas (40) y likes (0) indica un modelo poco validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.
- La longitud de contexto efectiva del recorte no esta documentada; no asumir 32K sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-jav-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
