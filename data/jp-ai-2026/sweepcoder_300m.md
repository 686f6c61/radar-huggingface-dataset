# JP-AI-2026/Sweepcoder_300M

## Resumen

SweepCoder-300M es un modelo de lenguaje especializado en generación de código desarrollado por JP-AI-2026. Se trata de un modelo pequeño (SLM) de aproximadamente 304 millones de parámetros, entrenado desde cero sobre 45.000 millones de tokens y enfocado exclusivamente en cinco lenguajes: Python, JavaScript, HTML, C y C++. La propuesta es deliberadamente contraria a la de los modelos pequeños generalistas: en lugar de repartir capacidad entre chat, trivia y decenas de lenguajes, dedica todo el entrenamiento a un núcleo reducido de lenguajes para maximizar la calidad del código generado.

La arquitectura es un decoder estilo Llama con 24 capas, dimensión de modelo de 896, atención con Grouped-Query Attention (14 cabezas de consulta y 2 de clave/valor), SwiGLU y RMSNorm, con embeddings atados. Soporta una ventana de contexto de 4.096 tokens y un vocabulario de 49.152 tokens que incluye tokens especiales de Fill-in-the-Middle, lo que lo habilita para autocompletado en línea dentro del editor.

Su relevancia actual reside en el nicho de los modelos de código ultraligeros que pueden ejecutarse en CPU o en GPUs de baja VRAM con latencia muy baja, algo crítico para autocompletado en IDE. La licencia Apache 2.0 facilita su integración comercial. El modelo está pensado para fragmentos cortos y medianos, no para tareas de agente ni razonamiento de múltiples pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (24 capas, d_model=896, intermediate_size=2432, SwiGLU, RMSNorm) |
| Parametros totales | ~304M (bf16, embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (RoPE theta=100000) |
| Tipos de cuantizacion | No disponible (el autor no detalla cuantizaciones publicadas; al ser bf16 y transformers, es convertible a GGUF/8-bit/4-bit) |
| Idiomas soportados | Ingles y codigo (Python, JavaScript, HTML, C, C++) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

SweepCoder-300M es un transformer decoder denso de estilo Llama. Emplea Grouped-Query Attention con 14 cabezas de consulta y 2 de clave/valor (head_dim=64), lo que reduce el coste de memoria de la KV cache frente a atención multi-cabeza completa. Usa SwiGLU en la MLP, RMSNorm y embeddings atados entre entrada y salida, lo que explica que 304M de parámetros incluyan ya el vocabulario de 49.152 tokens. La ventana de contexto es de 4.096 tokens con RoPE configurado con theta=100000.

El preentrenamiento se realizó desde cero sobre 45.000 millones de tokens organizados en cuatro bloques: código limpio filtrado de los cinco lenguajes, ejemplos sintéticos verificados sintácticamente (cada muestra pasó por parsers y compiladores como `ast`, `node`, `gcc`/`g++` antes de entrar en el dataset), datos de matemáticas y lógica paso a paso, y documentación técnica. El schedule de entrenamiento fue Warmup-Stable-Decay (WSD) con el optimizador Muon para matrices de pesos 2D y AdamW para embeddings y normalizaciones, con una fase final de annealing ponderada hacia los ejemplos de código más limpios. Aproximadamente el 30% de los ficheros de código se formatearon con Fill-in-the-Middle durante el preentrenamiento, lo que habilita el autocompletado inline sin ajuste adicional.

## Capacidades

- Generación y continuación de código en Python, JavaScript, HTML, C y C++.
- Fill-in-the-Middle (FIM) nativo mediante los tokens `<fim_prefix>`, `<fim_suffix>` y `<fim_middle>`, orientado a autocompletado en editor.
- Escritura de funciones sueltas, algoritmos estándar y estructuras de datos.
- Generación de boilerplate en C/C++, scripting en Python y lógica DOM básica en HTML/JS.
- Razonamiento algorítmico básico (índices, bucles, control de flujo) gracias al bloque de matemáticas y lógica del dataset.
- Manejo natural de comentarios y docstrings por el corpus de documentación técnica.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado: inglés y código; no se esperan buenos resultados en otros idiomas naturales.

## Casos de uso

- Autocompletado en IDE: integrado como motor FIM en un editor (por ejemplo, mediante un plugin que envíe prefijo y sufijo al modelo), ofrece sugerencias inline con latencia muy baja al caber en CPU o GPU de baja VRAM.
- Generación de funciones sueltas en Python: útil para crear utilidades de scripting, manipulación de listas o parsing sencillo, donde el modelo rinde bien en fragmentos de 20 a 120 líneas.
- Boilerplate de C/C++: generación de cabeceras, estructuras, bucles y plantillas repetitivas en proyectos embebidos o de sistemas donde se quiere acelerar el andamiaje.
- Lógica DOM en frontend: escritura de manejadores de eventos y manipulación básica del DOM en JavaScript y HTML para prototipos rápidos.
- Asistente de aprendizaje de algoritmos: al haber sido entrenado con problemas y pares de corrección de bugs, puede servir como apoyo en entornos educativos para ejemplos de estructuras de datos y algoritmos clásicos.
- Generación de tests unitarios sencillos: a partir de una firma de función, el modelo puede proponer casos de prueba básicos que el desarrollador revisa y completa.
- Relleno de huecos en refactorizaciones: uso de FIM para completar el cuerpo de una función a partir de su firma y del cierre, agilizando ediciones puntuales en código existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,6-0,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica cabe holgadamente en 2 GB.
- En cuantización de 8 bits: en torno a 0,3-0,4 GB; en 4 bits, por debajo de 0,25 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) sobra; también funciona en GPUs de portátil e incluso en CPU para autocompletado de baja concurrencia.
- Cabe en GPU consumer sin problema; es uno de sus principales atractivos.
- Opciones de despliegue: transformers (referencia del autor), y por tamaño es convertible a llama.cpp, Ollama y vLLM; el autor solo documenta el uso con transformers.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (304M) se espera latencia de decenas de milisegundos por token en GPU consumer y velocidad usable en CPU para FIM, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SweepCoder-300M | ~304M | 4.096 | Codigo (Python, JS, HTML, C, C++) + FIM | Apache 2.0 | Hugging Face |
| Modelos SLM de codigo de ~300M-500M de la familia Qwen/SantaCoder | ~300M-500M | Variable segun version | Codigo multi-lenguaje | Variable (a menudo Apache 2.0 o similar) | Hugging Face |
| CodeGen-350M | ~350M | 2.048 | Codigo multi-lenguaje | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con estas alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- A 304M de parámetros, rinde bien en fragmentos de 20 a 120 líneas; en tareas multi-fichero o de contexto largo pierde la referencia.
- Entrenado estrictamente en Python, JavaScript, HTML, C y C++; no se esperan buenos resultados en otros lenguajes ni en conversación general.
- Riesgo de alucinación de APIs, firmas y librerías: el código generado debe probarse siempre antes de usarlo en producción.
- Ventana de contexto de solo 4.096 tokens, limitada para ficheros grandes o tareas de repositorio completo.
- Sin soporte nativo de tool calling ni de agentes; no apto para pipelines agénticos.
- Idiomas naturales limitados al inglés; el castellano no está cubierto.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías del autor sobre el origen del código de entrenamiento más allá de la filtración descrita.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes independientes de calidad.
- No hay versiones cuantizadas oficiales publicadas; cualquier despliegue en GGUF/4-bit requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JP-AI-2026/Sweepcoder_300M
- Perfil del autor: https://huggingface.co/JP-AI-2026
