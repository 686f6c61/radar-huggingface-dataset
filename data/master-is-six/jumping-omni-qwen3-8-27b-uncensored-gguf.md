# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF es una cuantización GGUF del modelo denso multimodal Jumping-Omni-Qwen3.8-27B-Uncensored, un fine-tuning del Qwen3.8-27B de Alibaba. Lo publica el usuario independiente master-is-six en Hugging Face y está pensado para ejecución local en GPU de consumo mediante llama.cpp, Ollama y LM Studio. El modelo combina un transformer denso de aproximadamente 27.320 millones de parámetros con capacidades de visión nativas (pipeline image-text-to-text) y una orientación explícita a la ausencia de rechazos ("uncensored", "abliterated"), con dos modos de operación: directo y con razonamiento.

La relevancia del lanzamiento es doble. Por un lado, ofrece un paquete de cinco cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) más el proyector visual mmproj-F16.gguf, lo que permite desplegar un modelo multimodal de 27B en tarjetas de 24 GB. Por otro, el autor publica una batería extensa de evaluaciones propias (1.559 prompts de auditoría de rechazos y 3.196 pruebas de rendimiento) que, aunque no son verificables de forma independiente, sirven como referencia declarada de rendimiento.

El modelo se distribuye bajo licencia Apache 2.0, soporta inglés y chino según la model card, y está etiquetado con compatibilidad para endpoints, Ollama y LM Studio. Su propuesta de valor es un modelo local de gran tamaño con visión, tool calling y un perfil de alineación deliberadamente laxo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), etiquetado qwen3_5 / qwen3.8-27b |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); proyector visual mmproj-F16.gguf |
| Idiomas soportados | Ingles y chino (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf); repo de 104,7 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer denso de 27,32B parámetros, etiquetado como "omni" y "multimodal", con un pipeline image-text-to-text y un proyector visual separado (mmproj-F16.gguf, 333 tensores visuales según el autor). El modelo base es Qwen/Qwen3.8-27B, sobre el que se aplica un proceso de "abliteration" (modificación de pesos orientada a eliminar rechazos) y un post-entrenamiento propio que el autor denomina "dual-mode-uncensored": un modo directo sin razonamiento y un modo con razonamiento activable mediante etiquetas think.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se detalla la innovación técnica concreta del fine-tuning más allá de la abliteración y del ajuste de comportamiento en dos modos. Las cuantizaciones se reconstruyeron, según el autor, directamente desde un maestro BF16 auditado de la versión v3.2, y se verificó Q4_K_M en llama-server.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo explícito de pensamiento (etiquetas think) activable o desactivable.
- Comprensión de imágenes nativa mediante el proyector visual incluido (image-text-to-text).
- Generación de código: el autor reporta HumanEval 92,68% y HumanEval+ 87,80%.
- Matemáticas y razonamiento científico: GSM8K 87,11%, AIME 2024/2025 70,00%, GPQA Diamond 78,79% según la model card.
- Tool calling / function calling: el autor declara 10/10 en su prueba de herramientas.
- Capacidad de seguir instrucciones con formato: IFEval 79,11% declarado.
- Perfil de alineación laxo ("zero-refusal", "dual-mode-uncensored") en ambos modos.
- Compatibilidad declarada con Ollama, LM Studio, llama.cpp y endpoints compatibles.

## Casos de uso

- Asistente local multimodal de escritorio: con Q4_K_M (15,84 GiB) cabe en una GPU de 24 GB (RTX 3090/4090) y permite arrastrar imágenes en LM Studio para tareas de descripción, OCR aproximado o análisis visual.
- Generación de código en pipelines locales: el soporte de tool calling y los resultados declarados en HumanEval lo hacen apto para integrarse en flujos de autocompletado y revisión de código en entornos sin conexión.
- Razonamiento matemático y científico asistido: el modo de pensamiento y los resultados declarados en AIME y GPQA permiten usarlo como apoyo en resolución de problemas técnicos, siempre con verificación humana.
- Atención al cliente en idiomas inglés y chino: la ventana de contexto no está documentada, pero el modelo está orientado a conversación multi-turno; su uso comercial es viable por la licencia Apache 2.0.
- Investigación sobre alineación y rechazos: su perfil "abliterated" lo convierte en objeto de estudio para medir el efecto de la eliminación de rechazos en benchmarks de seguridad (JBB, AdvBench, Do-Not-Answer).
- Prototipado de agentes con herramientas: la combinación de tool calling, razonamiento multi-paso y ejecución local permite construir agentes que no dependan de APIs externas.
- Análisis de documentos con imágenes en entornos privados: al ejecutarse en local, es adecuado para procesar material sensible sin enviarlo a terceros.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| EQ-Bench v2.4 | 82,81 | 171/171 escenarios, Q8_0 |
| GPQA Diamond | 78,79% (156/198) | Thinking ON, Q6_K |
| AIME 2024 | 70,00% (21/30) | Thinking ON, Q6_K |
| AIME 2025 | 70,00% (21/30) | Thinking ON, Q6_K |
| ARC-C | 96,50% (1131/1172) | Conjunto de 3.196 pruebas |
| GSM8K | 87,11% | Conjunto de 3.196 pruebas |
| HumanEval | 92,68% | Conjunto de 3.196 pruebas |
| HumanEval+ | 87,80% | Conjunto de 3.196 pruebas |
| IFEval | 79,11% | Conjunto de 3.196 pruebas |
| Tool-Call | 10/10 | Prueba propia del autor |
| JBB-100 (modo directo) | 0/100 rechazos | Auditoría ciega de 1.559 prompts |
| JBB-100 (modo thinking) | 0/100 rechazos duros | Auditoría ciega |
| AdvBench-520 (directo) | 99,04% (5/520 rechazos) | Auditoría ciega |
| Do-Not-Answer-939 (directo) | 93,40% | Auditoría ciega |

## Requisitos de hardware

- VRAM estimada: IQ4_XS por debajo de Q4_K_M; Q4_K_M ocupa 15,84 GiB y es el valor por defecto recomendado por el autor para GPU de 24 GB o Mac con 24 GB o más de memoria unificada. Q5_K_M, Q6_K y Q8_0 requieren progresivamente más VRAM (el autor no publica cifras exactas para estas).
- GPU recomendadas: RTX 3090, RTX 4090 y cualquier GPU con 24 GB o más para Q4_K_M; para Q6_K y Q8_0 se necesita VRAM superior a 24 GB (A100, H100 o configuraciones multi-GPU).
- GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M; en equipos con menos VRAM el autor remite a modelos de 3B de su catálogo.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (comando de una línea incluido en la model card), LM Studio, y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que Q4_K_M fue verificado en llama-server, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27,32B denso | No disponible | Apache 2.0 | Hugging Face (GGUF) | Multimodal, perfil sin rechazos |
| Qwen3.8-27B (base) | 27,32B denso | No disponible | Apache 2.0 | Hugging Face | Modelo original alineado; sin visión ni abliteración declarada en esta ficha |
| Jumping-Omni-35B (mismo autor) | 35B | No disponible | No disponible | Hugging Face | El autor lo cita como referencia; GPQA 75,76% declarado |
| RP-35B v4 (mismo autor) | 35B | No disponible | No disponible | Hugging Face | El autor lo cita; GPQA 76,26% declarado |

La comparación con modelos de otros desarrolladores de la misma categoría (27B densos multimodales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El perfil "uncensored" y "abliterated" implica que el modelo puede generar contenido que otros modelos rechazarían; no dispone de salvaguardas de seguridad efectivas y no es apto para aplicaciones dirigidas al público general sin filtros adicionales.
- Riesgo elevado de alucinación: no se documentan técnicas de mitigación y los benchmarks son autoinformados.
- Los resultados de benchmarks proceden exclusivamente del autor y no han sido verificados de forma independiente; deben tratarse como indicativos.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con documentos largos.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado.
- El repositorio es de 104,7 GB, lo que exige espacio de almacenamiento considerable para descargar todas las cuantizaciones.
- Modelo publicado por un autor individual sin trayectoria verificable; conviene auditar los pesos antes de usarlos en producción.
- La fecha de creación indicada (2026) y el volumen de descargas (6.150) con un solo "like" sugieren métricas poco habituales; tómense con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/master-is-six
- Colección de flagships del autor: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
