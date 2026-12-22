# asdaADAS/gemma4-31b-Gsq-Rco-trellis-dlsa2048

## Resumen

`gemma4-31b-Gsq-Rco-trellis-dlsa2048` es un artefacto de inferencia creado por el usuario `asdaADAS` a partir del modelo base `Ateron/Gemma-4-Dark-Thoughts-V2-31B` (Gemma 4 de 31B, 60 capas y 410 proyecciones lineales). No es un modelo entrenado desde cero, sino un derivado cuantizado de forma no uniforme y mixta: combina cuantización escalar (XOR group32, Q5_K compacto) con cuantización de retículo o Trellis (GLQ 3INST) para el cabezal de salida. La asignación de precisión por bloques de 64 columnas sigue ideas de GSQ y RCO, con una decodificación exhaustiva estilo YAQA que mide el error real de reconstrucción de cada candidato.

Su rasgo más distintivo es que, tras cuantizar, utiliza el propio modelo cuantizado como profesor para destilar atención dispersa DLSA (Deep Layer Sparse Attention) en 10 capas globales, con un presupuesto de 2048 tokens, ventana reciente de 1024, 128 tokens sink, bloques de 16 y una dimensión de índice de 64. El resultado es un contenedor `.ninfer` de 13,24 GiB que incluye el tronco de texto, un asistente MTP de 4 capas para decodificación especulativa y los componentes de atención dispersa Inkling.

Es relevante porque demuestra una vía práctica de compresión agresiva con asignación no uniforme de bits (K2 a K5) y porque mide el rendimiento real en una RTX 4090: 27,7 tok/s de decodificación sin MTP y 79,6 tok/s con MTP de 3 borradores. La contrapartida principal es que el formato es propietario y exige un motor NInfer modificado; no se puede cargar con Transformers estándar, llama.cpp ni cargadores GGUF genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 de 60 capas con atención deslizante (ventana 1024) y capas globales alternas; atención dispersa DLSA destilada en 10 capas globales; asistente MTP de 4 capas |
| Parametros totales | 31B (29.286.727.680 pesos en las 410 proyecciones cuantizadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (máxima posición); ventana deslizante de 1024 tokens |
| Tipos de cuantizacion | Mixta no uniforme K2–K5: XOR group32 (K3/K4/K5), XOR tile16x64 (K2), Q5_K compacto, Trellis/GLQ 3INST de 4 bits en el cabezal de salida |
| Idiomas soportados | Chino (zh) e inglés (en); la calibración incluye además C++ y Python |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (NInfer v3); `config.json` extraído del contenedor. No es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 de 31B, un transformer de 60 capas y 410 proyecciones lineales con atención deslizante de 1024 tokens alternada con capas globales. Sobre esa base, el autor aplica una cuantización por bloques contiguos de 64 columnas (`Mixed64`), donde cada bloque recibe un nivel de bits entre K2 y K5 según su sensibilidad. La asignación se hace con una decodificación exhaustiva estilo YAQA: para cada candidato se ejecuta una ida y vuelta real de codificación y decodificación y se puntúa con el error cuadrático medio relativo de salida ponderado por la matriz H256 (segundo momento por bloques de 256 canales de entrada, acumulado en FP64). Después, una asignación de presupuesto blando estilo RCO (programación dinámica discreta o ascenso voraz de nivel) elige el nivel óptimo bajo un presupuesto de bytes que incluye escalas, paletas, índices y alineación.

La calibración se hizo con 2.000.896 tokens de cuatro dominios: novelas y rol en chino, Wikipedia en inglés, código C++ y código Python. El resultado es una distribución muy no uniforme: los bloques K5 representan solo el 6,05 % de los pesos pero concentran el 43,80 % de la energía de activación, mientras que los bloques K2 son el 7,07 % de los pesos y solo el 0,70 % de la energía. El cabezal de salida usa cuantización de retículo de 4 bits con rotación RHT bilateral y búsqueda Viterbi con tail-biting en dos pasadas.

Sobre el modelo ya cuantizado se destila atención dispersa DLSA en las capas globales 5, 11, 17, 23, 29, 35, 41, 47, 53 y 59, con corpus bilingüe de 32K a 140K tokens. El objetivo es que los índices de atención se aprendan en los propios pesos y no dependan de un enrutado externo en tiempo de ejecución. Se incluye además un asistente MTP de 4 capas para decodificación especulativa.

## Capacidades

- Generación de texto en chino e inglés con contexto largo de hasta 262.144 tokens.
- Razonamiento y generación de código, dado que la calibración cubre C++ y Python y el modelo base es Gemma 4.
- Atención dispersa nativa en 10 capas globales mediante DLSA, con presupuesto de 2048 tokens, ventana reciente de 1024 y 128 tokens sink.
- Decodificación especulativa mediante asistente MTP de 4 capas, con tasas de aceptación medidas del 76,2 % en CLI y del 51,9 % en modo servicio.
- Cuantización mixta de precisión variable por bloque (K2–K5) con cabezal de salida en retículo de 4 bits.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de contexto largo en local: con 262.144 tokens de ventana y atención dispersa DLSA en 10 capas globales, el modelo puede procesar documentos extensos o conversaciones de muchas vueltas en una sola GPU de 24 GB, manteniendo la ventana reciente de 1024 tokens y 128 tokens sink para no perder el hilo.
- Generación de código en entornos con recursos limitados: la calibración incluye C++ y Python, y el formato comprimido de 13,24 GiB permite ejecutar un modelo de 31B en una RTX 4090, útil para autocompletado, revisión de parches o generación de pruebas en estaciones de trabajo.
- Asistente bilingüe chino-inglés: el corpus de calibración y los idiomas declarados cubren ambos idiomas, lo que lo hace adecuado para atención al cliente o documentación técnica en organizaciones que operan en las dos lenguas.
- Servicio de inferencia con decodificación especulativa: el asistente MTP de 4 capas eleva la decodificación de 27,7 a 79,6 tok/s en RTX 4090 con prompts de 6K tokens, lo que permite servir peticiones interactivas con latencia aceptable en una sola GPU.
- Investigación en cuantización no uniforme: el artefacto documenta la distribución de niveles K2–K5, la matriz de calibración H256 y las métricas de error por tensor, lo que lo convierte en material de referencia para reproducir o comparar métodos de asignación de bits.
- Destilación de atención dispersa: el componente `dlsa_inkling` con sus parámetros de capas, presupuesto y tamaño de bloque sirve como ejemplo reproducible de cómo integrar atención dispersa en los pesos de un modelo cuantizado.
- Evaluación de motores de inferencia: al exigir un motor NInfer modificado, el modelo permite medir el impacto de formatos propietarios frente a GGUF o safetensors en términos de velocidad y portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son de reconstrucción de pesos y de velocidad de inferencia.

Error de reconstrucción en el tensor `blk.5.attn_k` (mismo H256 y misma métrica de MSE relativo de salida):

| Esquema | Bits por peso | Error de reconstrucción |
|---|---:|---:|
| 3INST K5 (Trellis) | ~5,0108 | 0,000140526 |
| Q6_K | No disponible | 0,000176359 |
| Q5_K | No disponible | 0,000653609 |
| Q8_0 | No disponible | 0,000025371 |

Rendimiento medido en RTX 4090 (SM89), una petición, 6.118 tokens de prompt, 24 tokens generados, muestreo voraz:

| Configuración | Prefill | Decode | Aceptación MTP |
|---|---:|---:|---:|
| Sin MTP (CLI, contexto 8K) | 2,53k tok/s | 27,7 tok/s | — |
| MTP 3 borradores (CLI, contexto 8K) | 2,52k tok/s | 79,6 tok/s | 76,2 %, 3,29 tok/ronda |
| MTP 3 borradores (servicio, capacidad 262K) | 2,46k tok/s | 68,2 tok/s | 51,9 % (14/27) |

Distribución de niveles de cuantización sobre 410 proyecciones y 29.286.727.680 pesos:

| Nivel | Peso en pesos | Peso en energía de activación | Bytes alineados |
|---|---:|---:|---:|
| K2 · XOR 16x64 | 7,07 % | 0,70 % | 521.792.256 |
| K3 · XOR group32 | 61,47 % | 25,93 % | 7.313.454.592 |
| K4 · XOR group32 | 25,41 % | 29,58 % | 3.953.579.520 |
| K5 · Q5_K o XOR group32 | 6,05 % | 43,80 % | 1.198.834.176 |

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 13,24 GiB; con KV en FP8 para 262.144 tokens el runtime ocupa 8,95 GiB adicionales, lo que sitúa el total en torno a 22 GiB en el peor caso de contexto máximo.
- GPU recomendadas: RTX 4090 (medida real del autor), A100 40/80 GB y H100 para contextos máximos o concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con contexto moderado; con 262.144 tokens el margen es estrecho.
- Opciones de despliegue: exclusivamente el motor NInfer v3 modificado que acompaña al formato `.ninfer`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers estándar.
- Latencia y throughput: prefill de 2,46–2,53k tok/s y decodificación de 27,7 tok/s sin MTP y 68,2–79,6 tok/s con MTP de 3 borradores, según el modo (servicio o CLI) y el contexto configurado.
- Contexto máximo verificado: 262.144 tokens cargados correctamente con KV en FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma4-31b-Gsq-Rco-trellis-dlsa2048` | 31B | 262.144 | 27,7 tok/s sin MTP; 79,6 tok/s con MTP en RTX 4090 | Apache 2.0 | Solo motor NInfer modificado |
| `Ateron/Gemma-4-Dark-Thoughts-V2-31B` (base) | 31B | No disponible | No disponible | No disponible | Formato estándar del modelo base |
| Gemma 4 31B sin cuantizar (referencia) | 31B | No disponible | No disponible | Apache 2.0 (según base) | Transformers, GGUF y otros formatos estándar |
| Cuantizaciones GGUF de 4 bits de modelos de 31B | 31B | No disponible | No disponible | Según modelo base | llama.cpp, Ollama, vLLM |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente a cuantizaciones GGUF convencionales es el formato propietario y la destilación de atención dispersa integrada en los pesos.

## Limitaciones y advertencias

- El formato `.ninfer` es propietario: Mixed64, XOR group32, tile16x64, Q5_K compacto, Trellis 3INST y la atención `gemma4-inkling-positional-v1` solo se decodifican con el motor NInfer modificado del autor. No se puede cargar con Transformers, llama.cpp ni cargadores GGUF genéricos.
- El autor indica explícitamente que no ejecutó los algoritmos originales de GSQ ni de RCO de ISTA-DASLab; solo se inspira en sus ideas, con una tubería propia de decodificación exhaustiva y asignación de presupuesto.
- El error de reconstrucción documentado corresponde a un único tensor (`blk.5.attn_k`) y el propio autor advierte de que no debe extrapolarse a la perplejidad del modelo completo.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K), por lo que el impacto real de la cuantización en tareas downstream es desconocido.
- Idiomas soportados limitados a chino e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada, aunque son inherentes a un modelo de 31B cuantizado y destilado.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base `Ateron/Gemma-4-Dark-Thoughts-V2-31B` no están documentadas en la información disponible y deben verificarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validación externa.
- La decodificación especulativa con MTP reduce su tasa de aceptación en modo servicio con capacidad de 262K (51,9 % frente al 76,2 % en CLI), lo que afecta al throughput efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asdaADAS/gemma4-31b-Gsq-Rco-trellis-dlsa2048
- Modelo base: https://huggingface.co/Ateron/Gemma-4-Dark-Thoughts-V2-31B
- Referencias arXiv citadas en las etiquetas: arxiv:2604.18556, arxiv:2605.00649, arxiv:2505.22988, arxiv:2406.11235, arxiv:2402.04396, arxiv:2610.00432, arxiv:2610.42147 y arxiv:2209.05433 (los títulos y autores no están disponibles en la información proporcionada)
- Documentación técnica local del proyecto (numerada 01–22 y serie `gemma4-mixed64-*`): referenciada en la model card, sin URL pública disponible
