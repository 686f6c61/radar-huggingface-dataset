# bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit

## Resumen

Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit es una conversión a MLX en cuantización de 4 bits (group size 64) de Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated, una versión "abliterated" (sin filtros de seguridad) del modelo multimodal Gemma 4 12B instruct de Google, originalmente entrenado con QAT (quantization-aware training). El repositorio lo publica el usuario bottleneckmaxxer y su único mérito técnico es el empaquetado para el ecosistema MLX de Apple; todo el crédito del modelo subyacente corresponde a Google y a huihui-ai.

El modelo es un checkpoint multimodal completo (image-text-to-text) que conserva las partes de visión y audio, con un tamaño de repo de 6,8 GB y un peso efectivo de 4,554 bits por parámetro. Está pensado para ejecutarse localmente en hardware Apple Silicon mediante mlx-vlm u oMLX, no para despliegues en GPU NVIDIA. Su relevancia radica en ofrecer una variante sin censura de un modelo de 12B con capacidades multimodales y licencia Apache 2.0 en el metadata, aunque el propio README remite a la licencia de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), con módulos de visión y audio; detalles internos no disponibles |
| Parametros totales | 12B (según el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín (group size 64), 4,554 bits por peso; variantes publicadas en 5-bit gs64 y 4-bit gs32 |
| Idiomas soportados | No disponible (los prompts de evaluación incluyen inglés y turco) |
| Licencia | apache-2.0 en metadata; el README remite a la licencia de Gemma 4 |
| Formato de pesos | safetensors para MLX (librería mlx) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de google/gemma-4-12B-it-qat-q4_0-unquantized, es decir, un Gemma 4 de 12B en modo instruct entrenado con quantization-aware training para tolerar la cuantización a 4 bits. Sobre esa base, huihui-ai aplicó una técnica de "abliteration" que elimina deliberadamente los mecanismos de rechazo y filtrado de seguridad del modelo. El checkpoint conserva la torre de visión y audio, por lo que es multimodal completo (pipeline image-text-to-text).

La conversión a MLX se realizó con mlx-vlm 0.8.1 mediante cuantización afín de 4 bits con group size 64, partiendo del model.safetensors en bf16 del repositorio base. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Procesamiento de imagen y texto (image-text-to-text), con la torre de visión conservada.
- Procesamiento de audio, según el README ("vision/audio parts kept").
- Razonamiento y generación de código: capacidad esperable de un Gemma 4 instruct, aunque no hay benchmarks publicados en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no documentado; los prompts de evaluación usan inglés y turco.
- Modo "sin censura": el filtrado de seguridad ha sido eliminado deliberadamente, lo que permite respuestas a peticiones que el modelo original rechazaría.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo se comporta un Gemma 4 12B cuando se le retira el filtrado de seguridad, comparando respuestas frente al modelo original en entornos controlados de laboratorio.
- Inferencia local en Mac con Apple Silicon: al estar en formato MLX 4-bit (6,8 GB), cabe en equipos con 16 GB de memoria unificada y permite ejecutar un modelo multimodal de 12B sin GPU dedicada.
- Prototipado de aplicaciones de visión y lenguaje en local: descripción de imágenes, preguntas sobre capturas o documentos escaneados mediante mlx-vlm, útil para desarrolladores que quieren probar pipelines multimodales sin depender de la nube.
- Evaluación de cuantizaciones: el repositorio publica métricas de KL y acuerdo top-1 frente a una conversión de 8 bits (KL 0,095 y 90,8% de acuerdo para esta variante), lo que lo convierte en un caso de estudio para medir el impacto de la cuantización 4-bit en modelos multimodales.
- Generación de contenido sin restricciones temáticas en entornos editoriales o creativos donde el filtrado del modelo base resulta demasiado restrictivo, con revisión humana obligatoria.
- Integración en oMLX: el README indica que funciona como carpeta de modelo local en oMLX, lo que permite usarlo en un cliente de escritorio para Mac con interfaz gráfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la comparación entre variantes de cuantización medida frente a una conversión de 8 bits del mismo modelo, sobre 6 prompts (3 en inglés, 3 en turco) y 960 tokens generados en 8 bits:

| Variante | Tamano | KL vs 8-bit | Acuerdo top-1 |
|---|---|---|---|
| 5-bit, group 64 | 7,8 GB | 0,022 | 95,5% |
| 4-bit, group 32 | 7,1 GB | 0,071 | 92,3% |
| 4-bit, group 64 (este repo) | 6,8 GB | 0,095 | 90,8% |

El propio autor advierte que la muestra es pequeña y debe interpretarse como una clasificación aproximada, no como un benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 6,8 GB; en Apple Silicon se necesita memoria unificada suficiente para los pesos más la caché KV, por lo que 16 GB es el mínimo práctico y 24-32 GB da margen para contexto largo y visión.
- GPU recomendadas: no aplica GPU NVIDIA; el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4 y superiores).
- Cabe en hardware de consumo: sí, en Mac con 16 GB o más de memoria unificada.
- Opciones de despliegue: mlx-vlm (línea de comandos y API Python) y oMLX como cliente local. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no consumen pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Gemma 4 12B abliterated MLX 4-bit) | 12B (no verificado) | No disponible | Imagen, texto, audio | Apache 2.0 en metadata / licencia Gemma 4 | Hugging Face, 65 descargas |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | No disponible | Imagen, texto, audio | Licencia Gemma 4 | Hugging Face (modelo oficial) |
| huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated | 12B | No disponible | Imagen, texto, audio | Apache 2.0 en metadata | Hugging Face (base de este repo, sin cuantizar) |
| Variantes MLX del mismo autor (5-bit gs64, 4-bit gs32) | 12B | No disponible | Imagen, texto, audio | Apache 2.0 en metadata | Hugging Face, 7,8 GB y 7,1 GB respectivamente |

Frente al modelo oficial de Google, este repo añade la eliminación de filtros de seguridad y el empaquetado MLX 4-bit, a costa de una pérdida medible de fidelidad (KL 0,095 frente a 8 bits). Frente a la versión sin cuantizar de huihui-ai, reduce el tamaño a 6,8 GB para ejecución local en Mac.

## Limitaciones y advertencias

- El filtrado de seguridad se ha eliminado deliberadamente: el modelo puede generar contenido sensible, controvertido o inapropiado. El propio README recomienda revisar las salidas y no usarlo donde eso sea inaceptable.
- Riesgo de alucinación: no hay datos específicos, pero es un riesgo inherente a modelos de 12B cuantizados a 4 bits.
- La cuantización 4-bit gs64 es la variante con mayor degradación de las tres publicadas (KL 0,095, acuerdo top-1 del 90,8% frente a 8 bits), medida además sobre una muestra muy pequeña.
- Ambigüedad de licencia: el metadata declara apache-2.0, pero el README y el campo license_link remiten a la licencia de Gemma 4; conviene verificar las condiciones reales antes de uso comercial.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni safetensors estándar para vLLM o llama.cpp en este repo.
- Longitud de contexto, idiomas soportados y capacidades de tool calling no están documentados en la información disponible.
- El recuento de parámetros y el tamaño de 12B provienen del nombre del modelo y no están verificados por el autor del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit
- Modelo base (huihui-ai, sin cuantizar): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Variante 5-bit group 64: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-5bit
- Variante 4-bit group 32: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit-gs32
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/jundot/omlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
