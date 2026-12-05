# McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r1280-c1024

## Resumen

EchoMoE-Qwen3-30B-A3B-plain-r1280-c1024 es un modelo de generación de texto desarrollado por McGill-NLP que forma parte de la investigación sobre comunicación eficiente en inferencia MoE distribuida, presentada en el artículo "Communicate the Change: Efficient Expert Parallelism via Activation Compression" (arXiv:2611.22215). El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, tamaño oculto 2.048), afina el modelo base con datos de instrucción Dolci para crear un profesor, y lo destila posteriormente con una arquitectura EchoMoE comprimida.

El objetivo de EchoMoE es reducir el tráfico de red en inferencia bajo paralelismo de expertos (expert parallelism): en lugar de enviar cada estado oculto completo entre nodos, envía una diferencia comprimida respecto a un estado de referencia. Esta variante concreta es el punto de referencia de compresión "plain" (sin referencia): transmite un código de 1280 dimensiones por estado oculto y un código de combinación de 1024 dimensiones, logrando un 44% menos de bytes entre nodos a costa de 4,1 puntos por debajo del profesor sin comprimir en la media de 18 benchmarks. Es relevante para equipos que despliegan MoE grandes en clústeres multi-nodo y necesitan reducir el coste de comunicación inter-nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen3 (qwen3_moe) con compresión EchoMoE (variante plain, sin referencia) |
| Parametros totales | 18.679.019.520 (según safetensors del repositorio) |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B activa 8 de 128 expertos por token) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (pesos); variante de evaluación con FP8 en códigos de dispatch/combine |
| Idiomas soportados | Ingles (dataset de entrenamiento en ingles; el modelo base Qwen3 soporta más idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), con codigo remoto en PyTorch para transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer mixture-of-experts de 48 capas con 128 expertos y 8 activos por token, heredado de Qwen3-30B-A3B-Base. EchoMoE retroliga (retrofit) este modelo preentrenado para comunicar menos bajo paralelismo de expertos: cada estado oculto se envía como un código comprimido de 1280 dimensiones en el dispatch (sin estado de referencia, de ahi la etiqueta "plain") y un código de combinación de 1024 dimensiones en el combine. Esto reduce un 44% los bytes transmitidos entre nodos respecto a enviar los estados ocultos completos.

El entrenamiento se realizó por destilación desde el profesor McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher (el modelo base afinado con datos de instrucción Dolci de AllenAI), sobre 4.300 millones de tokens, entrenando todos los pesos. Los datos provienen de allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. No se menciona el uso de RLHF o DPO. La precisión reportada se obtuvo con vLLM 0.21 y el plugin de EchoMoE; transformers 5.8.1 carga el modelo mediante el codigo remoto incluido en el repositorio.

## Capacidades

- Generación de texto conversacional basada en el pipeline text-generation, con plantilla de chat heredada de Qwen3.
- Conocimiento y razonamiento general (media 72,6 sobre benchmarks del dominio, frente a 77,6 del profesor).
- Resolución de problemas de matematicas (media 47,5 en su dominio).
- Generacion y comprension de codigo (media 55,7 en su dominio).
- Seguimiento de instrucciones (media 53,5 en su dominio).
- Uso en modo no-thinking de Qwen3 (la evaluación usa los parámetros de generación non-thinking: temperature 0.7, top_p 0.8, top_k 20).
- Diseñado para inferencia distribuida multi-nodo con paralelismo de expertos, su caso principal.

No se menciona en la model card soporte de vision, audio, tool calling ni agentes.

## Casos de uso

- Inferencia MoE multi-nodo con ancho de banda limitado: el caso de diseño principal; reduce un 44% los bytes inter-nodo en el all-to-all de expert parallelism, útil cuando la red es el cuello de botella en clústeres de 8 o más GPUs.
- Investigación en compresión de activaciones: sirve como punto de referencia "plain" para comparar contra variantes con referencia (EchoMoE completo) en experimentos de sistemas.
- Sirvado de chat en inglés a escala: desplegable con vLLM en un nodo de 8 GPUs para servir hasta 256 secuencias concurrentes con contexto de 32K tokens.
- Procesamiento por lotes de documentos largos en inglés: la ventana de 32.768 tokens permite resumir o analizar documentos extensos en pipelines offline.
- Generacion de codigo y razonamiento matematico de calidad media-alta: adecuado para asistentes internos donde se acepta una perdida de ~3-5 puntos frente al modelo sin comprimir a cambio de menor coste de red.
- Banco de pruebas para plugins de vLLM: el paquete EchoMoE registra la arquitectura en vLLM 0.21, util para validar integraciones de expert parallelism personalizado.
- Prototipado con transformers: el codigo remoto en PyTorch sin expert parallelism permite ejecutar el modelo en una sola GPU de 80 GB para depuración y análisis.

## Benchmarks y rendimiento

Media (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre parentesis. La lista de benchmarks concretos está en el README del repositorio de GitHub. No se publican puntuaciones individuales por benchmark en la model card.

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 72,6 (−5,0) | 72,7 (−4,9) |
| Matematicas | 50,7 | 47,5 (−3,2) | 48,3 (−2,4) |
| Codigo | 59,2 | 55,7 (−3,5) | 56,1 (−3,1) |
| Seguimiento de instrucciones | 55,6 | 53,5 (−2,1) | 52,4 (−3,2) |
| **Media** | **66,9** | **62,8 (−4,1)** | **63,0 (−3,9)** |

## Requisitos de hardware

- Pesos bf16 de 37,4 GB en el repositorio; según la model card, caben en una sola GPU de 80 GB en modo transformers sin expert parallelism.
- Para el despliegue con vLLM y expert parallelism (caso principal), se necesita un nodo de 8 GPUs (la configuración de ejemplo usa data-parallel-size 8 con enable-expert-parallel).
- GPU recomendadas: aceleradoras de 80 GB tipo A100/H100 para el despliegue distribuido; no se especifican modelos concretos en la model card.
- No cabe en GPUs de consumo típicas (24 GB tipo RTX 4090) en bf16; no se documentan cuantizaciones GGUF o de menor precisión para este checkpoint.
- Despliegue: vLLM 0.21 con el plugin EchoMoE (instalación vía scripts/install.sh vllm del repositorio), o transformers 5.8.1 con trust_remote_code=True. No se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se indica que la captura de grafos CUDA crece con el número de secuencias concurrentes, por lo que se recomienda --max-num-seqs 256 para que el arranque tarde solo unos minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-plain-r1280-c1024 | 18,68 mil millones (safetensors) | no disponible | 32.768 | Apache 2.0 | −44% bytes inter-nodo, −4,1 puntos vs profesor |
| Qwen3-30B-A3B (base/profesor) | 30 mil millones (nominales) | 3 mil millones (8/128 expertos) | 32.768 | Apache 2.0 | Rendimiento completo, sin compresión de activaciones |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | no disponible | no disponible | 32.768 | Apache 2.0 | Profesor del destilado; media 66,9 en los 18 benchmarks |

Otras variantes EchoMoE con distintos ratios de compresión están disponibles en la colección de Hugging Face del proyecto.

## Limitaciones y advertencias

- Perdida de precisión deliberada: rinde 4,1 puntos por debajo del profesor sin comprimir en la media de 18 benchmarks; la mayor caída es en conocimiento y razonamiento (−5,0 puntos). Evalua si el ahorro de red justifica la perdida en tu caso.
- Entrenado y evaluado en ingles: el rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea inferior al de modelos Qwen3 oficiales.
- Requiere codigo remoto (trust_remote_code=True) en transformers y un plugin específico en vLLM 0.21: versiones futuras de vLLM o transformers pueden romper la compatibilidad. Revisa el codigo remoto antes de usarlo en producción.
- El arranque con vLLM puede tardar varios minutos por la captura de grafos CUDA si no se limita --max-num-seqs.
- No se documentan cuantizaciones GGUF ni soporte para ecosistemas de inferencia de consumo (llama.cpp, Ollama).
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3 y de los datos Dolci; no se reportan evaluaciones de seguridad específicas en la model card.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas.

## Enlaces

- Model card: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r1280-c1024
- Articulo (arXiv): https://arxiv.org/abs/2611.22215
- Codigo (GitHub): https://github.com/McGill-NLP/EchoMoE
- Pagina del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Coleccion de modelos EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
