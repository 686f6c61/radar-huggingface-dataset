# Honkware/gemma-4-12B-it-MATE-4b

## Resumen

gemma-4-12B-it-MATE-4b es una cuantización de 4 bits del modelo multimodal google/gemma-4-12B-it, publicada por Honkware. No es un modelo entrenado desde cero, sino un checkpoint comprimido mediante el método propietario MATE (CPTC-TQIR con trellis de 4 bits), que reduce el peso de los pesos de 24 GB en BF16 a 7,14 GB manteniendo el codificador de visión en BF16. Su objetivo es hacer viable el despliegue de un modelo de 12B parámetros híbrido y multimodal en GPUs de consumo de 12-16 GB con contexto de 32K.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco habitual (trellis quantization con refinamiento GPTAQ/JARQ y caché KV compacta R4KV), que difiere del enfoque GGUF/AWQ más extendido. Por otro, advierte de que el ecosistema de ejecución es propio (librería `mate`, runtime C++20 `mate-serve`), no compatible de forma nativa con vLLM, llama.cpp u Ollama, lo que condiciona cualquier evaluación práctica.

La model card reporta una pérdida de calidad mínima frente a la referencia BF16 en perplejidad de wikitext-2 (13,283 frente a 13,295) y un KLD de 0,0682, con un 90,97 % de coincidencia top-1. El modelo base es de Google y conserva la licencia Gemma, con las restricciones de uso que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal (atención sliding-window + global) del modelo base Gemma 4, con pesos cuantizados en trellis CPTC-TQIR |
| Parametros totales | 12B (modelo base); el checkpoint cuantizado ocupa 7,14 GB |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32K (configuración de referencia de la model card) |
| Tipos de cuantizacion | MATE 4-bit CPTC-TQIR trellis, 4,00 bpw; variantes 3-bit (5,88 GB) y 2-bit (4,61 GB); precisión mixta selectiva (lm_head, embeddings, norms y torre de visión en BF16/FP16) |
| Idiomas soportados | en (inglés; la model card solo declara inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | MATE (librería `mate`); no se indica conversión a safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint no ha sido entrenado: es una cuantización post-entrenamiento del modelo base google/gemma-4-12B-it, que es un transformer híbrido multimodal con atención de ventana deslizante y atención global, y un codificador de visión que aquí se preserva en BF16. La cuantización aplica transformadas 2D-FWHT con bloque B=64 sobre las proyecciones lineales de texto y codifica los pesos en un trellis de profundidad 10 a 4 bits por peso. El pipeline de calibración incluye GPTAQ asimétrico secuencial con LDLQ, YAQA con Kronecker 2D, refinamiento JARQ, plegado Hadamard por cabeza V-O y suavizado AWQ de las MLP, seguido de destilación de escala por divergencia KL.

La innovación principal está en la gestión de la caché KV: se usa una caché compacta `k_eq_v` de 640 filas con aliasado de capas compartidas entre atención deslizante y global, más una caché KV rotada de 4 bits (R4KV). El decodificado se acelera con kernels CUDA (`trellis_gemv_v3`) capturados en CUDA Graphs y decodificación especulativa configurable automáticamente por la herramienta `mate run`. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre su composición de dataset, RLHF o DPO, porque la model card no los incluye.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia del modelo base.
- Razonamiento y matemáticas heredados del modelo base Gemma 4 de 12B (sin benchmarks específicos publicados en esta ficha).
- Generación de código: la model card incluye como ejemplo una petición de ring buffer lock-free en C++20.
- Capacidades multimodales: la torre de visión se conserva en BF16, por lo que se mantiene la entrada de imagen del modelo base.
- Contexto largo de hasta 32K tokens con la caché KV compacta R4KV.
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Decodificación especulativa y compresión de caché KV configuradas automáticamente por `mate run`.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 7,14 GB de pesos y 12-16 GB de VRAM a 32K de contexto, permite desplegar un modelo de 12B multimodal en una RTX 4090 o similar sin depender de la nube.
- Análisis de documentos e imágenes en local: al conservar la torre de visión en BF16, se puede usar para tareas de descripción de imágenes o extracción de información de capturas y diagramas en entornos con requisitos de privacidad.
- Generación de código en estaciones de trabajo: el ejemplo de la model card (ring buffer lock-free en C++20) sugiere uso para asistencia de programación en local; encaja en flujos donde no se quiere enviar código a APIs externas.
- Servicio interno con API compatible OpenAI: `mate run --serve` expone `/v1/chat/completions`, lo que permite sustituir un endpoint remoto por uno local sin reescribir el cliente.
- Procesamiento de conversaciones multi-turno largas: la caché KV compacta y el contexto de 32K permiten mantener historiales extensos con menor huella de memoria que una caché FP16 completa.
- Evaluación e investigación de técnicas de cuantización: las variantes 4b/3b/2b con métricas de PPL, KLD y top-1 sobre wikitext-2 permiten estudiar el compromiso entre compresión y calidad.
- Despliegue embebido o bare-metal: el runtime C++20 `mate-serve` con mmap sin Python y servidor HTTP/SSE epoll está pensado para entornos donde no se quiere un stack Python en producción.

## Benchmarks y rendimiento

La model card solo publica métricas de calidad de cuantización sobre `wikitext-2-raw-v1:test` (seq_len=2048, referencia BF16 con PPL 13,295). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b (esta) | 4,00 | 7,14 GB | 13,283 (-0,013) | 0,0682 | 90,97 % |
| 3b | 3,00 | 5,88 GB | 14,011 (+0,715) | 0,1704 | 85,79 % |
| 2b | 2,00 | 4,61 GB | 18,504 (+5,208) | 0,6316 | 72,47 % |

## Requisitos de hardware

- VRAM mínima: 12-16 GB para la variante 4b a 32K de contexto; 12 GB para la 3b; 8 GB para la 2b.
- Pesos cuantizados: 7,14 GB (4b), 5,88 GB (3b), 4,61 GB (2b), más la torre de visión en BF16.
- GPUs soportadas de forma nativa: NVIDIA Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86) con kernels CUDA propios (`trellis_gemv_v3`, `r4kv`).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en GPUs de 12-16 GB para la variante 4b; la 2b está pensada para GPUs de 8 GB.
- CPU: x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON mediante operadores Mojo 1.2 / MAX 26.7 (`libmate.so`), sin dependencia de `libmax.so` en tiempo de ejecución.
- Opciones de despliegue: `mate run` (CLI), API Python (`HybridFastDecodeRunner`), servidor HTTP `mate-serve` en C++20. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona decodificación especulativa y CUDA Graphs pero no cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-MATE-4b | 12B | 32K | MATE 4-bit (7,14 GB) | Gemma | Hugging Face, runtime `mate` |
| google/gemma-4-12B-it (BF16) | 12B | no disponible | BF16 | Gemma | Hugging Face |
| gemma-4-12B-it-MATE-3b | 12B | 32K | MATE 3-bit (5,88 GB) | Gemma | Hugging Face |
| gemma-4-12B-it-MATE-2b | 12B | 32K | MATE 2-bit (4,61 GB) | Gemma | Hugging Face |

No se dispone de datos de benchmarks de capacidad ni de modelos comparables de otros autores en la información proporcionada, por lo que la comparación se limita a variantes del mismo checkpoint.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está verificado y probablemente sea inferior al de un modelo multilingüe específico.
- Ecosistema cerrado: requiere la librería `mate` y, para máximo rendimiento, el runtime C++20 `mate-serve`; no hay pesos GGUF ni safetensors estándar, lo que dificulta la integración con herramientas habituales.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de fiabilidad factual en esta ficha.
- Sesgos: no documentados en la model card; deben asumirse los del modelo base Gemma 4.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución; conviene revisarlos antes de desplegar en producción.
- La variante 2b muestra una degradación notable (PPL +5,208, top-1 72,47 %), por lo que no es recomendable para tareas sensibles a la calidad.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido; si el caso de uso depende de ello, debe validarse empíricamente.
- Los kernels CUDA propios solo cubren GPUs NVIDIA listadas; en otras plataformas se depende de la ruta CPU, con rendimiento no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-4b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Colección de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3-bit: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-3b
- Variante 2-bit: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-2b
