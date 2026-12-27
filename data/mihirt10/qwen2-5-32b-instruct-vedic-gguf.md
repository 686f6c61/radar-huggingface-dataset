# Mihirt10/Qwen2.5-32B-Instruct-Vedic-GGUF

## Resumen

Mihirt10/Qwen2.5-32B-Instruct-Vedic-GGUF es una cuantización preempaquetada en formato GGUF del modelo Qwen/Qwen2.5-32B-Instruct (32.763.876.352 parámetros de pesos completos), publicada por el usuario Mihirt10. El paquete está diseñado para ejecutarse íntegramente en GPU de 16 GB a 24 GB y en ordenadores Mac, mediante una supuesta bifurcación del motor llama.cpp denominada vedic-llama.cpp v1.0.0, que añade esquemas de cuantización propios y una caché KV comprimida y rotada.

El objetivo declarado es hacer viable la inferencia local de un modelo de 32B en hardware de consumo, donde una cuantización estándar Q4_K_M (18,49 GiB) provoca un fallo de memoria en un Mac M4 Pro con 18,6 GiB de GPU, y una Q2_K (11,47 GiB) ofrece un rendimiento y una calidad de perplejidad muy degradados. Los archivos vedic-laptop-8gb (11,01 GiB) y vedic-laptop-16gb (12,16 GiB) prometen ejecutar contextos de 16.384 tokens sin swap.

Su relevancia es acotada: se trata de un experimento de cuantización y de un motor no estándar, no de un modelo nuevo. El modelo base Qwen2.5-32B-Instruct es un transformer denso de 32,8B parámetros con 128K tokens de contexto nativo y licencia Apache 2.0. La ficha debe leerse con cautela: el repositorio tiene 235 descargas y 1 like, y las afirmaciones de rendimiento proceden únicamente de la model card del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-32B-Instruct); cuantización GGUF con esquemas propios vedic |
| Parametros totales | 32.763.876.352 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo de la model card; el modelo base soporta hasta 128K (no verificado en esta cuantización) |
| Tipos de cuantizacion | GGUF con esquemas propios: vedic-laptop-8gb (11,01 GiB) y vedic-laptop-16gb (12,16 GiB); usa imatrix; enfatizan el uso de kv_nq4_h para la caché KV |
| Idiomas soportados | no disponibles en los metadatos del Hub (el modelo base Qwen2.5-Instruct es multilingüe, con más de 29 idiomas declarados por Qwen) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer denso de tipo decoder-only, con atención por ventanas y mecanismos de normalización modernos (RMSNorm, SwiGLU, RoPE), en configuración Grouped-Query Attention. Sin embargo, el repositorio no documenta de forma específica la arquitectura en términos de número de capas, dimensión de ocultos, cabeceras de atención ni dimensión de cabezas; estos datos habría que obtenerlos del repositorio de Qwen.

El entrenamiento del modelo base incluye preentrenamiento sobre un corpus masivo (Qwen reporta 18 billones de tokens para la serie 2.5) con técnicas de instrucción supervisada y optimización por preferencia (RLHF/DPO según documentación de Qwen). El autor del repositorio no realizó entrenamiento adicional: su contribución reside exclusivamente en la cuantización. Las innovaciones destacadas en la model card son: (a) protección de capas tempranas y tardías; (b) cuantización específica y adicional de la matriz output.weight; (c) uso de una caché KV rotada y comprimida mediante las opciones -ctk kv_nq4_h -ctv kv_nq4_h, que el autor describe como "3.76x compressed"; y (d) un formato de bloque binario rotacional propietario implementado en vedic-llama.cpp. No se proporcionan scripts de cuantización, hiperparámetros exactos ni la receta reproducible de imatrix.

## Capacidades

- Generación de texto y conversación de múltiples turnos en el dominio general, heredada del modelo base.
- Razonamiento, matemáticas y generación de código (Qwen2.5 base sobresale en código, por ejemplo en benchmarks como HumanEval y MBPP).
- Soporte multilingüe (según declaración de Qwen para el modelo base, aunque no se verifica en esta cuantización concreta).
- Tool calling / function calling nativo del modelo base (formato JSON y soporte de herramientas de Qwen2.5).
- Capacidades de agente y razonamiento multi-paso en el modelo base, aunque la cuantización agresiva puede degradar el seguimiento de instrucciones.
- Modo de contexto largo: la configuración de ejemplo explota 16.384 tokens con caché KV comprimida.
- No se declaran capacidades de visión, audio ni thinking mode explícito; el modelo base no es multimodal.
- Compatible con endpoints OpenAI (tag "endpoints_compatible") desde el repositorio.

## Casos de uso

- Asistente de código en un portátil: la cuantización vedic-laptop-16gb permite ejecutar un 32B en un Mac con 16-24 GB de memoria unificada, de modo que un desarrollador puede autocompletar y revisar código en local sin conexión ni dependencia de APIs.
- Chat y razonamiento offline en equipo de gama media: el tamaño de 11,01 GiB permite cargar el modelo en una RTX 3090/4080/4070 Ti Super de 16 GB o en Mac M2/M3 con 16 GB, ofreciendo una alternativa soberana a servicios en la nube para uso con datos sensibles.
- Procesamiento de documentos extensos: con 16.384 tokens de contexto y caché KV comprimida, el modelo puede resumir informes, contratos o informes académicos de decenas de páginas con baja huella de memoria, aprovechando el rendimiento sostenido en generación larga.
- Generación y corrección de código en CI/CD: integrable en un servicio HTTP con llama-server y endpoints OpenAI, permitiendo tareas de revisión automática, generación de tests o explicación de diffs en entornos aislados sin salida a Internet.
- Atención al cliente privada: despliegue en on-premise con tool calling para consultar bases de datos internas, trazabilidad de tickets y automatización de walkthroughs, donde la ventana de 16K tokens cubre conversaciones multi-turno prolongadas.
- Generación de código en contexto largo: la model card afirma que la configuración de ejemplo pasa una prueba de generación de código en contexto de 16.384 tokens con ~9,77 GiB de RSS y 0 swap, lo cual lo hace apto para tareas de refactor de archivos grandes en una workstation con poca VRAM.
- Experimentación académica en cuantización: útil para investigadores que quieran evaluar el efecto de esquemas de cuantización agresivos en la perplejidad (la model card reporta WikiText-2 PPL de 5,93 para laptop-16gb frente a 6,65 de Q2_K estándar) y comparar frente a quantizaciones estándar de llama.cpp.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card del repositorio, en un Mac M4 Pro con 18,6 GiB de GPU y frente a dos líneas base de llama.cpp estándar:

| Modelo / fichero | Tamaño | WikiText-2 PPL | Metal GPU tg128 | 16K Code Gen |
|---|---:|---:|---:|---|
| Qwen2.5-32B Q4_K_M estándar | 18,49 GiB | OOM | OOM | OOM (fallo en 10,1 s) |
| Qwen2.5-32B Q2_K estándar | 11,47 GiB | 6,65 | 9,37 tok/s | línea base |
| Vedic laptop-8gb | 11,01 GiB | 7,30 | 13,38 tok/s (+42,8%) | PASS (9,77 GiB RSS, 0 swap) |
| Vedic laptop-16gb | 12,16 GiB | 5,93 | 12,14 tok/s (+29,6%) | PASS (8,24 GiB RSS, 0 swap) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MT-Bench o similares) en la información disponible. Las métricas anteriores proceden de la "credibility-matrix-v1.0.md" del autor, sin verificación independiente y con tamaños ligeramente distintos a los ficheros subidos actualmente (la model card indica que los GGUF publicados como v1.0.0 añaden ~0,3 GiB por protección de capas y output.weight).

## Requisitos de hardware

- VRAM estimada para inferencia: 11,01 GiB (fichero vedic-laptop-8gb) y 12,16 GiB (vedic-laptop-16gb) para los pesos; hay que añadir alrededor de 1-2 GiB para caché KV a 16K tokens, en función del contexto y de la compresión aplicada. La model card reporta 9,77 GiB de RSS en una prueba de 16K con laptop-8gb y 8,24 GiB con laptop-16gb, presumiblemente con offload parcial a memoria del sistema.
- GPU recomendadas: NVIDIA RTX 4080/4090/5060 de 16 GB, RTX 3090 de 24 GB, A100/H100 para mayor holgura; AMD RX 7900 XT/XTX con ROCm; Apple M2/M3/M4 Pro y Max con 16-32 GB de memoria unificada (donde el autor realizó las pruebas con Metal sobre 18,6 GiB de GPU).
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 4080, 4090, 5070 Ti, 7900 XT), siempre que se use la cuantización vedic-laptop-8gb para contextos largos y se asuma la pérdida de perplejidad respectiva. En 12 GB no se recomienda.
- Opciones de despliegue: únicamente vedic-llama.cpp v1.0.0 (bifurcación de llama.cpp con los formatos vedic); los GGUF podrían no ser compatibles con llama.cpp, Ollama, vLLM o TGI estándar, al menos con los esquemas vedic. La model card indica compatibilidad como servidor HTTP compatible con la API OpenAI mediante llama-server.
- Latencia y throughput: 13,38 tok/s (laptop-8gb) y 12,14 tok/s (laptop-16gb) en Mac M4 Pro vía Metal, según el autor. No hay medidas de latencia de primera token ni de rendimiento en NVIDIA CUDA o ROCm publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 reportada | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen2.5-32B-Instruct (FP16) | 32,8B | 128K | no disponible | Apache 2.0 | Qwen |
| Qwen2.5-32B-Instruct-Vedic-GGUF | 32,8B (GGUF 11-12 GiB) | 16K (config. ejemplo) | 5,93 / 7,30 | Apache 2.0 | Hub (235 descargas) |
| Qwen2.5-32B-Instruct Q2_K (llama.cpp) | 32,8B (11,47 GiB) | depende | 6,65 | Apache 2.0 | llama.cpp community |
| Qwen2.5-32B-Instruct Q4_K_M (llama.cpp) | 32,8B (18,49 GiB) | depende | no disponible (OOM en 18,6 GiB) | Apache 2.0 | llama.cpp community |
| Llama-3.1-8B-Instruct | 8B | 128K | no disponible | Llama Community | Meta |

La comparativa con modelos de categoría equivalente (p. ej., Mistral 32B v0.3 o Qwen2.5-32B-Instruct en cuantización estándar) no está disponible en la información proporcionada, salvo los datos de línea base Q2_K/Q4_K_M de la propia model card.

## Limitaciones y advertencias

- El formato "vedic" no es estándar: el uso requiere compilar y ejecutar la bifurcación vedic-llama.cpp del autor (repositorio GitHub mihirtailoraipm-ux/vedic-llama.cpp v1.0.0), no verificada de forma independiente. La compatibilidad con llama.cpp upstream, Ollama, vLLM, TGI u otras herramientas de despliegue estándar no está garantizada y probablemente no funcione.
- Las métricas de PPL y throughput proceden únicamente de la model card del autor, con tamaños de fichero ligeramente inconsistentes con los subidos actualmente, y sin replicación externa. El escaso interés comunitario (1 like, 235 descargas) no sugiere un soporte activo.
- La cuantización agresiva (11-12 GiB para 32,8B parámetros, es decir, ~2,7-3,0 bits por peso) introduce degradación de calidad medible en la perplejidad: laptop-8gb empeora respecto a la línea base Q2_K (7,30 frente a 6,65), y laptop-16gb mejora ligeramente (5,93) pero a costa de mayor tamaño. El impacto en tareas como tool calling, multi-step reasoning o seguimiento de instrucciones no está caracterizado.
- No se documenta la lengua ni el multilingüismo a nivel de cuantización; los metadatos del Hub indican "no disponibles" para idiomas, por lo que el rendimiento en idiomas distintos del inglés o del chino del modelo base no ha sido verificado en este formato.
- Riesgo de alucinación heredado del modelo base; sin mitigaciones adicionales documentadas.
- La licencia Apache 2.0 permite uso comercial, pero no se acredita la titularidad de los complementos del motor vedic-llama.cpp, que pueden tener condiciones adicionales. Es necesaria revisión jurídica antes de producción.
- Advertencia sobre afirmaciones de marketing: la model card menciona conceptos como "Multiplier-Free AI Chip Math" en el enlace al Notion Benchmark Hub, reivindicaciones de reducción de memoria y rendimiento que no vienen respaldadas por prerregistros ni por pruebas reproducibles públicas.
- El proyecto tiene un tamaño de repositorio de 24,9 GB, lo cual implica descargas pesadas y un almacenamiento significativo.
- En producción, la dependencia de un único implementador sin tests de integración ni mantenimiento documentado supone un riesgo operativo alto; para casos serios se recomienda usar cuantizaciones estándar (GGUF Q4_K_M/Q5_K_M, AWQ o GPTQ) del modelo base con vLLM, llama.cpp u Ollama.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mihirt10/Qwen2.5-32B-Instruct-Vedic-GGUF
- Repositorio del motor personally hecho vedic-llama.cpp v1.0.0: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Notion Benchmark Hub del autor: https://gold-magician-df3.notion.site/vedic-llama-cpp-v1-0-0-Faster-Small-Memory-Local-LLMs-and-Multiplier-Free-AI-Chip-Math-442bd9a4a0d681bb897cc3202ff1ebea
- Modelo base Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- No se han encontrado más enlaces (paper, blog o demo) en la información proporcionada.
