# AngelSlim/Hy-MT3-1.8B-2bit-GGUF

## Resumen

Hy-MT3-1.8B-2bit-GGUF es una cuantización de muy baja precisión (aproximadamente 2,66 bits por peso) del modelo de traducción automática Hy-MT3-1.8B, desarrollado por Tencent como tercera generación de su familia Hy multilingual translation (1.8B, 7B y 30B-A3B-MoE). El modelo base está especializado en traducción multilingüe y cubre 102 idiomas, frente a los 38 de Hy-MT2. La versión publicada por AngelSlim emplea el tipo de cuantización Q2_0C, orientado a ejecución en CPU con llama.cpp y a un tamaño de repositorio de 0,6 GB.

La relevancia de esta variante radica en que permite ejecutar un modelo de traducción de 1.791.080.448 parámetros en hardware muy limitado, con una pérdida de calidad moderada frente al modelo bf16 (por ejemplo, 80,12 frente a 82,15 en FLORES-200). No obstante, requiere una versión de llama.cpp que incluya el tipo de cuantización Q2_0C (PR #19357 de ggml-org/llama.cpp), por lo que no funciona en builds estándar sin ese soporte.

La arquitectura es hunyuan_v1_dense, con 32 capas y tamaño oculto de 2048. Los pesos bf16 previos al empaquetado están disponibles en el repositorio AngelSlim/Hy-MT3-1.8B-2bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense, transformer denso de 32 capas, tamaño oculto 2048 |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_0C (aproximadamente 2,66 bpw) |
| Idiomas soportados | 102 idiomas (33 de Hy-MT2, 5 lenguas minoritarias/dialectos chinos y 64 nuevos) |
| Licencia | no disponible |
| Formato de pesos | GGUF (pesos bf16 originales en safetensors en AngelSlim/Hy-MT3-1.8B-2bit) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura hunyuan_v1_dense: un transformer denso de 32 capas con tamaño oculto de 2048 y 1.791.080.448 parámetros. Es un checkpoint especializado en traducción, derivado de la familia Hy-MT3 de Tencent, que incluye variantes de 1.8B, 7B y 30B-A3B-MoE. La evolución desde Hy-MT2 amplía la cobertura de 38 a 102 idiomas, añadiendo 5 lenguas minoritarias o dialectos chinos (tibetano, mongol tradicional, cantonés, kazajo en alfabeto árabe y uigur) y 64 idiomas nuevos.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La cuantización Q2_0C es un trabajo propio de AngelSlim, no cubierto por el informe técnico de Hy-MT3; el propio autor indica que la ablación de cuantización del paper (Tabla 8) se evalúa con TransRubric y no incluye filas de 1,25 bits ni 2 bits para el modelo de 1.8B.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, incluyendo pares con lenguas minoritarias y dialectos chinos.
- Generación de texto conversacional (etiqueta conversational y endpoints_compatible en el Hub).
- Ejecución en CPU mediante llama.cpp con el tipo de cuantización Q2_0C.
- Soporte de plantillas de chat mediante la opción --jinja de llama-cli.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües limitadas a las tareas de traducción y generación de texto descritas; no se detallan otras habilidades.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir segmentos de texto entre los 102 idiomas soportados ejecutándose en CPU con llama.cpp, lo que resulta adecuado para entornos sin GPU y con requisitos de privacidad.
- Traducción de contenido web en servidores de bajo coste: con 0,6 GB de pesos y aproximadamente 13,5 tokens/s en generación (Apple Silicon, 8 hilos), es viable para procesar lotes de textos en máquinas modestas.
- Localización de interfaces y cadenas de software: la especialización en traducción y la cobertura de lenguas minoritarias permiten cubrir mercados poco habituales sin depender de APIs externas.
- Traducción de atención al cliente en tiempo casi real: la ventana de contexto no está documentada, pero el modelo está orientado a segmentos cortos, por lo que encaja en pipelines de mensajes individuales.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de Q2_0C frente a bf16, Q8 y Q4_K_M en tareas de traducción (FLORES-200, WMT26, IFMTBench).
- Integración en herramientas de escritorio sin conexión: al ser un GGUF de 0,6 GB, puede empaquetarse en aplicaciones locales de traducción para usuarios finales.
- Investigación sobre cuantización extrema: el modelo y sus métricas por precisión son útiles para estudiar el compromiso entre bits por peso y calidad en modelos de traducción de 1.8B.

## Benchmarks y rendimiento

Resultados publicados por AngelSlim por precisión (el modelo bf16 y Q8/Q4_K_M son referencias del mismo modelo base):

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82,15 | 73,21 | 70,39 | 60,88 | 71,66 | 68,34 |
| Hy-MT3-1.8B Q8 | 82,00 | 73,26 | 70,42 | 60,60 | 71,57 | 66,74 |
| Hy-MT3-1.8B Q4_K_M | 81,10 | 70,94 | 68,83 | 58,35 | 69,81 | 66,01 |
| Hy-MT3-1.8B 2bit | 80,12 | 64,08 | 67,42 | 63,68 | 68,86 | 60,96 |
| Hy-MT3-1.8B 1.25bit | 80,06 | 63,08 | 67,11 | 62,74 | 68,25 | no disponible |

Rendimiento medido con llama-bench en un Apple Silicon Mac (8 hilos, ruta CPU, vec_dot escalar portable de Q2_0C, sin aceleración KleidiAI SME2):

| Test | t/s |
|---|---|
| pp512 | 281,70 ± 11,68 |
| tg128 | 13,48 ± 0,37 |

El autor señala que el rendimiento de generación es notablemente inferior al de la variante de 1,25 bits (STQ1_0) porque el kernel genérico de Q2_0C es un bucle escalar simple; en Arm con el kernel KleidiAI del PR #19357 debería ser sustancialmente más rápido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que la inferencia cabe en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en CPU (el ejemplo usa -ngl 0, sin descarga en GPU).
- Cabe en GPU consumer: sí, por tamaño, aunque no se han publicado pruebas con GPU.
- Opciones de despliegue: llama.cpp con soporte para Q2_0C (PR #19357 de ggml-org/llama.cpp), mediante llama-cli y llama-bench. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: pp512 de 281,70 t/s y tg128 de 13,48 t/s en Apple Silicon con 8 hilos y ruta CPU portable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-2bit-GGUF (este) | 1.791.080.448 | no disponible | 80,12 | no disponible | GGUF en Hugging Face |
| Hy-MT3-1.8B bf16 | 1.791.080.448 | no disponible | 82,15 | no disponible | safetensors en Hugging Face |
| Hy-MT3-1.8B Q4_K_M | 1.791.080.448 | no disponible | 81,10 | no disponible | GGUF en Hugging Face |
| Hy-MT3-1.8B 1.25bit | 1.791.080.448 | no disponible | 80,06 | no disponible | GGUF en Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada la calidad frente a bf16: FLORES-200 baja de 82,15 a 80,12, NewLang de 73,21 a 64,08 e IFMTBench de 68,34 a 60,96.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Requiere una build de llama.cpp con el tipo Q2_0C (PR #19357); las builds estándar no cargarán el modelo.
- El rendimiento de generación en CPU es bajo (13,48 t/s en el equipo de prueba) y el kernel portable es escalar, sin aceleración KleidiAI en Arm.
- No se documenta la longitud de contexto, lo que impide planificar tareas con entradas largas.
- No se han documentado sesgos, tasas de alucinación ni restricciones específicas de idioma más allá de la cobertura de 102 lenguas.
- El modelo está especializado en traducción; su uso como modelo conversacional general no está validado en la información disponible.
- La ablación de cuantización del informe técnico de Hy-MT3 no cubre las variantes de 2 bits y 1,25 bits del modelo de 1.8B, que son trabajo propio de AngelSlim.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit-GGUF
- Pesos bf16 previos al empaquetado: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/abs/2611.27673
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- AngelSlim (GitHub): https://github.com/Tencent/AngelSlim/tree/main
- PR de llama.cpp con Q2_0C: https://github.com/ggml-org/llama.cpp/pull/19357
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
