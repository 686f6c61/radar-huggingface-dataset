# JP-AI-2026/Sweepcoder_300M

## Resumen

SweepCoder-300M es un modelo de lenguaje especializado en generación de código desarrollado por JP-AI-2026. Se trata de un modelo pequeño (SLM, *small language model*) de aproximadamente 305 millones de parámetros, entrenado desde cero y enfocado exclusivamente en cinco lenguajes: Python, JavaScript, HTML, C y C++. La propuesta es deliberada: en lugar de repartir capacidad entre decenas de tareas y lenguajes, el entrenamiento se concentra en código limpio y verificable, lo que permite ejecutarlo localmente con requisitos de hardware mínimos.

Arquitectura de tipo decoder estilo Llama con 24 capas, dimensión de modelo de 896, SwiGLU y RMSNorm, con atención de consultas agrupadas (GQA) de 14 cabezas de consulta y 2 de clave-valor. El vocabulario es de 49.152 tokens e incluye tokens especiales para *fill-in-the-middle* (FIM), lo que habilita su uso directo como autocompletado en editores.

Su relevancia actual radica en el nicho de los modelos de código ultraligeros: con 4.096 tokens de contexto y licencia Apache 2.0, está pensado para autocompletado en IDE sobre CPU o GPUs de baja VRAM, un escenario donde los modelos de código de gran tamaño resultan inviables por coste y latencia. La model card contiene una discrepancia en el volumen de entrenamiento (12B frente a 45B tokens), que se señala en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (24 capas, d_model=896, intermediate_size=2432, SwiGLU, RMSNorm) |
| Parametros totales | 320.951.296 (~305M), embeddings atados (tied embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (RoPE con theta=100000) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bf16) |
| Idiomas soportados | Ingles y codigo (Python, JavaScript, HTML, C, C++) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Especificaciones adicionales: atención GQA con 14 cabezas de consulta, 2 cabezas de clave-valor y head_dim=64; vocabulario de 49.152 tokens con `<fim_prefix>`, `<fim_suffix>` y `<fim_middle>`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 24 capas con atención de consultas agrupadas, una elección que reduce el coste de memoria de la caché KV frente a la atención multi-cabeza completa y resulta adecuada para inferencia en CPU o GPUs modestas. Emplea SwiGLU en las capas feed-forward, RMSNorm y embeddings atados entre entrada y salida, lo que recorta el número de parámetros efectivos. El contexto máximo es de 4.096 tokens con RoPE configurado con theta=100000.

El preentrenamiento se realizó desde cero sobre cuatro bloques de datos: código filtrado de código abierto en los cinco lenguajes objetivo, ejemplos sintéticos verificados sintácticamente (cada muestra pasó por parsers y compiladores como `ast`, `node` y `gcc`/`g++` antes de entrar en el entrenamiento), datos de matemáticas y lógica algorítmica, y documentación técnica. El entrenamiento siguió un schedule Warmup-Stable-Decay (WSD) con el optimizador Muon para matrices de pesos 2D y AdamW para embeddings y normalizaciones, con una fase final de annealing ponderada hacia los ejemplos de código más limpios. Aproximadamente el 30% de los ficheros de código se formatearon con FIM durante el preentrenamiento. La model card declara 12B tokens en la introducción y 45B en la sección de entrenamiento; no se especifica cuál es el valor correcto.

## Capacidades

- Generación y continuación de código en Python, JavaScript, HTML, C y C++.
- Autocompletado inline mediante *fill-in-the-middle* (FIM) con los tokens `<fim_prefix>`, `<fim_suffix>` y `<fim_middle>`.
- Escritura de funciones autocontenidas, algoritmos estándar y estructuras de datos.
- Generación de boilerplate en C/C++, scripting en Python y lógica DOM básica en HTML/JS.
- Razonamiento algorítmico y matemático básico orientado a índices, bucles y flujo de control.
- Manejo natural de comentarios y docstrings gracias al corpus de documentación técnica.
- Conversación limitada: el tag `conversational` aparece en los metadatos, pero la model card advierte explícitamente que no debe esperarse buen rendimiento en chat general.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Autocompletado en IDE sobre CPU: integrado como servidor local de FIM, el modelo completa fragmentos de 20 a 120 líneas en el editor mientras el desarrollador escribe, con latencia baja al no requerir GPU.
- Generación de boilerplate en C/C++: creación de cabeceras, estructuras, constructores y esqueletos de clases a partir de una firma o un comentario, aprovechando el corpus verificado con `gcc`/`g++`.
- Scripts de automatización en Python: generación de funciones de manipulación de ficheros, parsing y utilidades de línea de comandos para tareas puntuales de operaciones o ciencia de datos.
- Relleno de huecos en código existente: uso de FIM para insertar la implementación de una función entre su firma y su cierre, un patrón habitual en refactorizaciones guiadas por el editor.
- Prototipado de lógica DOM en JavaScript/HTML: generación de manejadores de eventos y manipulación básica del DOM para maquetas y demos rápidas.
- Asistente de aprendizaje de algoritmos: al estar entrenado con datos de matemáticas y lógica paso a paso, sirve para generar implementaciones comentadas de algoritmos clásicos (ordenación, búsqueda, recursión) en los cinco lenguajes soportados.
- Filtrado y generación de tests unitarios sencillos: producción de casos de prueba básicos para funciones pequeñas, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16 el modelo ocupa aproximadamente 0,64 GB de pesos; en FP32, unos 1,3 GB. La caché KV para 4.096 tokens con 2 cabezas KV de dimensión 64 es pequeña (del orden de decenas de MB), por lo que la inferencia completa cabe holgadamente en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. En GPU de centro de datos (A100, H100) el modelo está limitado por latencia, no por memoria.
- Viabilidad en consumer GPU: sí, en cualquier GPU con 2 GB o más de VRAM; también en CPU, que es el escenario principal según la model card.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). Para CPU, llama.cpp u Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles. Por tamaño, se espera latencia de pocos milisegundos por token en GPU consumer y decenas de milisegundos por token en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SweepCoder-300M | ~305M | 4.096 | Codigo (5 lenguajes) + FIM | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | ~500M | 32.768 | Codigo multilingue + FIM | Apache 2.0 | Hugging Face |
| StarCoder2-3B | ~3B | 16.384 | Codigo multilingue + FIM | BigCode OpenRAIL-M | Hugging Face |
| CodeGemma-2B | ~2B | 8.192 | Codigo + FIM | Gemma Terms | Hugging Face |

No se dispone de datos de benchmarks de SweepCoder-300M que permitan una comparación cuantitativa con estas alternativas. Frente a ellas, SweepCoder-300M es el más pequeño y el de menor contexto, lo que lo sitúa en el extremo de eficiencia y no de capacidad.

## Limitaciones y advertencias

- Tamaño reducido: funciona bien en fragmentos de 20 a 120 líneas; en tareas multi-fichero o de contexto largo pierde coherencia.
- Cobertura restringida: solo Python, JavaScript, HTML, C y C++; no se espera buen rendimiento en otros lenguajes.
- No es un modelo de chat general: la model card advierte que no debe usarse para conversación o conocimiento general.
- Discrepancia en los datos de entrenamiento: la introducción de la model card indica 12B tokens y la sección de entrenamiento 45B; conviene tratar la cifra con cautela.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs inexistentes o sintaxis plausible pero incorrecta; el autor recomienda probar siempre el código generado.
- Contexto limitado a 4.096 tokens, insuficiente para ficheros grandes o razonamiento multi-paso extenso.
- Idiomas naturales: solo inglés; no hay soporte documentado de castellano.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo se distribuye sin garantías.
- Repo de 42,4 GB frente a un modelo de ~0,6 GB en bf16: el tamaño del repositorio sugiere la presencia de checkpoints u otros artefactos adicionales; conviene revisar los ficheros antes de descargar.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/JP-AI-2026/Sweepcoder_300M
- Perfil del autor: https://huggingface.co/JP-AI-2026
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de text-generation-inference: https://github.com/huggingface/text-generation-inference
- Paper de referencia de la arquitectura Llama: https://arxiv.org/abs/2302.13971
- Paper de referencia de GQA: https://arxiv.org/abs/2305.13245
- Paper de referencia de Muon: no disponible
