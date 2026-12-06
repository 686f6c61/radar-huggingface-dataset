# BlivionIaG/Vektor-1-132M-Instruct

## Resumen
Vektor-1-132M-Instruct es un modelo de lenguaje de 132,5 millones de parámetros entrenado desde cero por BlivionIaG, un desarrollador independiente que ha construido su propio stack de entrenamiento en C11/HIP (chipsterl) para ejecutar sobre una única GPU AMD Radeon RX Vega 56 de 8 GiB. Se trata de la versión con ajuste supervisado (SFT) del modelo base Vektor-1-132M, orientada a conversación y a invocación de herramientas (tool calling), con licencia Apache-2.0.

El modelo emplea una arquitectura transformer propia con atención de ventana deslizante (SWA) de 1024 tokens en 9 de sus 12 capas, atención global cada cuarta capa, normalización RMSNorm pre-norm, activación SwiGLU y un conjunto de innovaciones estructurales (convolución depthwise Canon-4, QK-Norm, Value Residual, Attention Gate, X0-Mix y skips tipo U-Net). Incorpora RoPE con extensión YaRN que eleva el contexto efectivo desde 1024 hasta 32.768 posiciones.

Su relevancia es doble: por un lado, demuestra que es posible entrenar un modelo conversacional con soporte de tool calling en hardware de consumo muy limitado (8 GiB de VRAM) y con un presupuesto de cómputo de apenas 114 horas de GPU; por otro, publica todos los detalles de entrenamiento, datos y configuración, lo que lo convierte en un caso de estudio útil para quienes investigan arquitecturas eficientes y recetas de entrenamiento de bajo coste.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal propio (12 capas × 12 cabezas × 768 ocultas, head_dim 64), pre-norm RMSNorm, SwiGLU (2048), SWA-1024 en 9 capas y atención global en las capas 3, 7 y 11, softcap 15.0 |
| Parametros totales | 132.471.389 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens nativos; hasta 32.768 posiciones con extensión YaRN (rope_scale 32.0) |
| Tipos de cuantizacion | Pesos publicados en F16/F32; existe una release cuantizada a 8 bpw para RDNA2 (gfx1030) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 265,9 MB) |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only de 12 capas con 12 cabezas de atención y dimensión oculta de 768. La atención combina ventana deslizante de 1024 tokens en la mayoría de capas con atención global cada cuarta capa, lo que reduce el coste computacional manteniendo acceso a información de largo alcance. Sobre esta base se añaden componentes poco habituales en modelos de este tamaño: convolución depthwise Canon-4 sobre las proyecciones qkvom, QK-Norm, Value Residual con SkipV1, Attention Gate, X0-Mix y conexiones residuales tipo U-Net. La codificación posicional usa RoPE (theta 10000, sin wpe) con extensión YaRN que multiplica por 32 la ventana original de 1024 tokens. El tokenizador es un BPE a nivel de byte con vocabulario de 65.536 entradas y tokens reservados para chat y herramientas (65280–65289).

El entrenamiento se realizó íntegramente en una AMD Radeon RX Vega 56 de 8 GiB mediante el framework chipsterl, con el optimizador NorMuon-Polar más un tramo auxiliar de AdamW y GEMMs empaquetados en FP16 con acumulación FP32. El preentrenamiento consumió 2.419.998.720 tokens en 49.235 pasos (101,71 horas, 6.609 tok/s), seguido de una extensión YaRN de 4k a 16k con 11 millones de tokens adicionales. El SFT se ejecutó durante 2 épocas sobre 290.439.168 tokens (5.909 pasos, 12,07 horas), alcanzando una pérdida de validación enmascarada de 1,1014 (perplejidad 3,01). El total acumulado es de 2.721.447.936 tokens y 114,39 horas de GPU. Los datos de preentrenamiento provienen de fineweb-edu, opc-fineweb-code-corpus, the-stack-smol-xl/xs, smollm-corpus y finemath; el SFT combina Magicoder-Evol-Instruct-110K, hermes-function-calling-v1, glaive-function-calling-v2 y MetaMathQA.

## Capacidades
- Generación de texto conversacional multi-turno en inglés.
- Razonamiento básico y respuesta a preguntas de sentido común y conocimiento general.
- Generación de código y resolución de problemas matemáticos, gracias a la inclusión de corpus de código y MetaMathQA en el entrenamiento.
- Soporte de tool calling / function calling mediante tokens de chat y herramientas dedicados (65280–65289) y datos específicos de SFT.
- Formato de chat estructurado con roles de sistema, usuario, asistente y herramienta.
- Capacidad de contexto extendido hasta 32.768 posiciones mediante YaRN, útil para documentos largos o historiales de conversación extensos.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).
- Multilingüismo limitado: solo inglés declarado.

## Casos de uso
- Asistente conversacional ligero en local: el modelo cabe en cualquier GPU de consumo moderna y puede ejecutarse en CPU, lo que permite desplegar un chatbot de inglés en portátiles o dispositivos de borde sin conexión.
- Agente con tool calling en pipelines de automatización: los tokens de herramienta y el SFT con hermes-function-calling permiten integrarlo en flujos donde el modelo decide qué función invocar (consultas a API, operaciones de fichero, cálculos), aunque con la limitación de un razonamiento multi-paso sencillo.
- Prototipado rápido de aplicaciones de chat: su reducido tamaño (265,9 MB en safetensors) facilita iterar en local, comparar prompts y validar formatos de conversación antes de migrar a modelos mayores.
- Generación de código asistida en entornos con recursos limitados: puede completar fragmentos, explicar código o generar tests simples, aprovechando el corpus de código del preentrenamiento y Magicoder en el SFT.
- Educación e investigación sobre arquitecturas eficientes: sirve como banco de pruebas reproducible para estudiar SWA, YaRN, QK-Norm o NorMuon en un presupuesto de cómputo mínimo.
- Clasificación y extracción de información en inglés: con contexto de hasta 32k tokens puede procesar documentos largos para tareas de resumen extractivo o respuesta a preguntas sobre el texto.
- Filtrado y preprocesado de datos a gran escala: su bajo coste de inferencia permite usarlo como primer filtro en pipelines de curación de datasets antes de pasar a modelos mayores.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| ARC-Easy (test) | Accuracy | 43,06 |
| ARC-Easy (test) | Normalized Accuracy | 41,25 |
| ARC-Challenge (test) | Accuracy | 21,42 |
| ARC-Challenge (test) | Normalized Accuracy | 24,23 |
| HellaSwag (validation) | Accuracy | 30,53 |
| HellaSwag (validation) | Normalized Accuracy | 33,27 |
| PIQA (validation) | Accuracy | 60,12 |
| PIQA (validation) | Normalized Accuracy | 60,61 |
| WinoGrande (xl validation) | Accuracy | 50,67 |
| BoolQ (validation) | Accuracy | 53,49 |
| SciQ (test) | Accuracy | 68,80 |
| SciQ (test) | Normalized Accuracy | 67,50 |
| LAMBADA OpenAI (test) | Accuracy | 30,91 |
| LAMBADA OpenAI (test) | Perplexity | 137,92 |

Los valores son coherentes con un modelo de 132M parámetros entrenado con 2,4B tokens: supera la línea base aleatoria en la mayoría de tareas (PIQA y SciQ destacan), pero queda lejos de modelos de tamaño similar con más datos de entrenamiento en tareas de razonamiento (ARC-Challenge, HellaSwag).

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en F16 ocupan unos 265,9 MB; en FP32, aproximadamente 530 MB. Con overhead de activaciones y caché KV para 32k tokens, el consumo se mantiene por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en AMD Radeon RX Vega 56 (gfx900), RDNA2 (gfx1030, con la release cuantizada a 8 bpw), NVIDIA GTX 1050 Ti o superior, y en CPU mediante llama.cpp.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RX 6600, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: el autor proporciona su propio runtime chipsterl; al ser safetensors estándar, puede convertirse a GGUF para llama.cpp u Ollama, o servirse con vLLM/TGI si se adapta la arquitectura (no está soportada de serie por estas herramientas).
- Latencia y throughput: durante el entrenamiento se alcanzaron 6.609 tok/s en preentrenamiento y 6.682 tok/s en SFT sobre una Vega 56; la inferencia en esa GPU debería situarse en el orden de cientos a miles de tokens por segundo en generación por lotes, aunque no se han publicado cifras oficiales de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vektor-1-132M-Instruct | 132M | 32k (YaRN) | Apache-2.0 | Arquitectura propia, entrenado desde cero en 8 GiB, tool calling |
| SmolLM-135M-Instruct | 135M | 2k (ampliable) | Apache-2.0 | Transformer estándar, más datos de entrenamiento, sin tool calling nativo |
| Qwen2.5-0.5B-Instruct | 494M | 32k | Apache-2.0 | Mayor tamaño y rendimiento, multilingüe, tool calling |
| TinyLlama-1.1B-Chat | 1,1B | 2k | Apache-2.0 | Mayor capacidad pero mucho más coste de inferencia |

Frente a SmolLM-135M, Vektor-1-132M-Instruct ofrece contexto extendido y soporte explícito de tool calling, pero con muchas menos horas de entrenamiento y solo inglés. Frente a Qwen2.5-0.5B, la diferencia de tamaño y datos se traduce en un rendimiento claramente inferior en benchmarks, aunque el coste de despliegue es mucho menor.

## Limitaciones y advertencias
- Sesgos conocidos: al entrenarse principalmente con fineweb-edu y corpus de código, puede reproducir sesgos presentes en esos datasets; no se ha documentado ningún proceso de alineación más allá del SFT.
- Riesgo de alucinación: elevado en tareas de conocimiento factual, dado el reducido volumen de entrenamiento (2,4B tokens) y su tamaño; los benchmarks de ARC-Challenge y HellaSwag así lo sugieren.
- Limitaciones de contexto e idioma: solo inglés declarado; el contexto nativo es de 1024 tokens y la extensión a 32k mediante YaRN puede degradar la calidad en posiciones muy lejanas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar las licencias de los datasets de entrenamiento (ODC-BY, MIT, etc.) si se redistribuye el modelo.
- Caveats para producción: el modelo no está soportado de serie por vLLM, TGI o llama.cpp (requiere conversión o runtime propio); su rendimiento en tool calling es limitado a invocaciones simples y puede fallar en cadenas de razonamiento multi-paso.
- Sin verificación independiente: los benchmarks son declarados por el autor y no han sido replicados por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/BlivionIaG/Vektor-1-132M-Instruct
- Modelo base: https://huggingface.co/BlivionIaG/Vektor-1-132M
- Release cuantizada 8 bpw: https://huggingface.co/BlivionIaG/Vektor-1-132M-Instruct-HI2-v5-8bpw
- Repositorio chipsterl: https://github.com/BlivionIaG/chipsterl
- Perfil del autor: https://github.com/BlivionIaG
