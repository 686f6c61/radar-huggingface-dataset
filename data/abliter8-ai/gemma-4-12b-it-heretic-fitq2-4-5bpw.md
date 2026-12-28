# abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw

## Resumen

Gemma-4-12B-it-Heretic-FITQ2-4.5bpw es un checkpoint cuantizado en formato FITQ 2.0 a 4,5 bits por peso (bpw) del modelo Gemma 4 12B en su variante Heretic, una edición de rechazo eliminado (ablación direccional) realizada por saidutta69 sobre el Gemma 4 12B de Google. El modelo original parte de una arquitectura Gemma 4 unificada con 11,96 mil millones de parámetros, ventana de contexto de 262.144 tokens y entrada multimodal de texto, imagen y audio. Esta release, publicada por abliter8-ai el 24 de diciembre de 2026, comprime los pesos a 7,97 GB (7,43 GiB) manteniendo una divergencia KL media de 0,0738 respecto a la referencia BF16.

La relevancia inmediata es práctica: el checkpoint cabe en 8,4 GiB de VRAM y se ha verificado en tarjetas consumer de 12 a 16 GB, además de ejecutarse en Apple Silicon y nodos DGX Spark GB10 mediante kernels optimizados de ExLlamaV3, con un rendimiento declarado de 35,3/44,7 tok/s en una RTX 5070 Ti. Se trata de un modelo de generación de texto e imagen (pipeline image-text-to-text) orientado a conversación y despliegue local, con licencia Apache 2.0 según los metadatos del repositorio, aunque la model card enlaza además la licencia de Gemma 4 de Google, lo que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 unificada (gemma4_unified), transformer multimodal de Google; cuantización FitQ 2.0 (trellis allocation, 328 matrices) |
| Parametros totales | 11,96 mil millones (modelo base); pesos almacenados en el repo: 3.984.587.824 parámetros en safetensors |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); 8.192 tokens en la ejecución registrada |
| Tipos de cuantizacion | FITQ 2.0 a 4,5 bpw (códigos fitq_q4k6, fitq_fq3, fitq_q3k5); ejecutable con kernels ExLlamaV3 CUDA opt2 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (repositorio); la model card enlaza la licencia de Gemma 4 de Google |
| Formato de pesos | safetensors (ExLlamaV3, 5 archivos grandes, 7,48 GiB en total, 28 archivos en el repo) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B-it de Google, un transformer multimodal con 11,96 mil millones de parámetros que acepta texto, imagen y audio como entrada y dispone de una ventana de 262.144 tokens. Sobre ese checkpoint, saidutta69 aplicó una edición de rechazo mediante ablación direccional (procedimiento Heretic), que suprime el comportamiento de rechazo del modelo. El repositorio presente es la cuantización FitQ 2.0 de ese modelo editado a 4,5 bpw, con asignación trellis sobre 328 matrices y tres tipos de código principales (fitq_q4k6, fitq_fq3 y fitq_q3k5).

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica destacada de esta release está en la metodología de cuantización: el autor reporta una perplejidad de 23,0714 frente a 22,5264 de la referencia BF16, divergencia KL media de 0,0738, mediana de 0,0244 y p90 de 0,1455, además de una paridad del 82,5 % (33/40) con el control BF16 en pruebas de tareas (LCB 7/10, MATH 9/10, MMLU 10/10, IFEval 7/10) y 0/8 disparadores de rechazo en la sonda de 8+4.

## Capacidades

- Generación de texto conversacional en modo instruct (variante -it).
- Procesamiento multimodal de entrada: texto, imagen y audio, según la model card del modelo base.
- Razonamiento y matemáticas: se reporta 9/10 en MATH en la prueba interna del autor.
- Generación de código: 7/10 en LCB (LiveCodeBench) en la prueba interna.
- Instrucciones y formato: 7/10 en IFEval.
- Conocimiento general y evaluación MMLU: 10/10 en la prueba interna del autor.
- Comportamiento de rechazo suprimido mediante la edición Heretic (0/8 disparadores en la sonda de rechazo).
- Capacidad de ejecutarse con kernels CUDA optimizados ExLlamaV3 (opt2) y con runtimes Metal/NAX en Apple Silicon.
- No se especifica en la información disponible soporte de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional local: el modelo se ejecuta en tarjetas consumer de 12 a 16 GB con una huella de 8,4 GiB, lo que permite desplegar un chatbot en una estación de trabajo sin GPU de datacenter.
- Análisis de documentos largos: con una ventana nativa de 262.144 tokens en el modelo base, se puede usar para resumir o consultar contratos, manuales y expedientes extensos sin truncado.
- Procesamiento de contenido mixto: al ser image-text-to-text, permite describir capturas de pantalla, leer documentos escaneados o clasificar imágenes dentro de flujos de automatización documental.
- Copiloto de código local: el 7/10 en LiveCodeBench sugiere un uso razonable como asistente de autocompletado y revisión dentro de IDE, aunque para validación en producción conviene medir con el propio dataset.
- Investigación sobre alineación y seguridad: al ser una versión con rechazo suprimido (Heretic), sirve para estudiar el comportamiento de modelos sin filtros y comparar contra el Gemma 4 original en entornos controlados.
- Inferencia en portátiles con GPU o Apple Silicon: la compatibilidad declarada con Metal y NAX de Apple permite ejecutar el modelo en macOS/iOS/iPadOS, útil para prototipos en dispositivos cliente.
- Evaluación de cuantización: el repositorio incluye measurements.json y SHA256SUMS, lo que facilita reproducir las métricas PPL y KLD en nuevos entornos.

## Benchmarks y rendimiento

Datos internos reportados por el autor (no son benchmarks públicos estandarizados):

| Prueba | FITQ2 4.5bpw | Control BF16 | Notas |
|---|---|---|---|
| PPL | 23,0714 | 22,5264 | Referencia BF16 |
| KLD media | 0,0738 | – | Mediana 0,0244; p90 0,1455 |
| LiveCodeBench (LCB) | 7/10 | 7/10 | — |
| MATH | 9/10 | 9/10 | — |
| MMLU | 10/10 | 10/10 | — |
| IFEval | 7/10 | 7/10 | — |
| Sonda de rechazo | 0/8 | 0/8 | Sin disparadores |
| Paridad global | 82,5 % (33/40) | 82,5 % (33/40) | — |

No se han publicado resultados de benchmarks estandarizados adicionales (MMLU completo, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,4 GiB en inferencia con la ejecución registrada; el peso descargado ocupa 7,48 GiB y hay que sumar caché de contexto y buffers del motor.
- GPU probada: NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (48 GB GDDR7), con pico medido de 8,44 GB.
- GPU compatibles verificadas: RTX 5070 Ti y 5060 Ti de 16 GB (sm_120) con el kernel opt2; DGX Spark GB10 y RTX 3090 (sm_121a/86) con kernel verificado; Apple Silicon (macOS/iOS/iPadOS) con TensorFold v1.4.10 Metal, sin prueba registrada de la release.
- Cabe en GPU consumer: sí, en cualquier tarjeta de 12-16 GB con kernel compatible.
- Opciones de despliegue: ExLlamaV3 (exllamav3_ext con kernel opt2 .so), build nativos y runtimes Metal/NAX. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Rendimiento declarado: 35,3/44,7 tok/s en la variante hermana 4.5bpw ExL3 sobre 5070 Ti; ancho de banda del kernel opt2 de 1.283 GB/s (5070 Ti), 696,9 GB/s (5060 Ti) y 495,9 GB/s (GB10); 678,1 GB/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw (este) | 11,96 B | 262.144 | FITQ2 4,5 bpw | Apache 2.0 | Versión sin rechazo, cuantizada |
| saidutta69/gemma-4-12B-it-heretic | 11,96 B | 262.144 | BF16 | Apache 2.0 (según base) | Modelo base sin cuantizar |
| Gemma 4 12B original (Google) | 11,96 B | 262.144 | BF16 / otros | Licencia Gemma 4 de Google | Versión original con rechazo |
| Variante ExL3 4.5bpw del mismo autor | 11,96 B | 262.144 | ExL3 4,5 bpw | Apache 2.0 | Mencionada como "sibling base" en la model card |

No se dispone de datos de comparación frente a otros modelos de 12-13 B con formato de pesos y configuración equivalente en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el comportamiento de rechazo, lo que implica que puede generar contenido que el modelo original filtraría; no es adecuado para despliegues donde se requieran barreras de seguridad.
- Al ser una cuantización a 4,5 bpw, hay pérdida de calidad medible (KLD 0,0738, PPL +2,4 %) frente a la referencia BF16.
- Los resultados de benchmarks proceden del autor con 40 pruebas internas y no de suites públicas, por lo que la generalización es limitada.
- No se han publicado datos de idiomas soportados ni se ha evaluado el rendimiento multilingüe.
- La licencia del repositorio es Apache 2.0, pero la model card enlaza la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial antes de producción.
- La model card advierte explícitamente de que el hardware no listado en la matriz está "no probado, no incompatibilidad": habrá que validar en cada entorno.
- No se indica soporte de tool calling ni de agentes, por lo que pipeline basados en function calling requerirían validación propia.
- La edición Heretic podría introducir sesgos o comportamientos no documentados que no aparecen en las métricas de PPL/KLD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/saidutta69/gemma-4-12B-it-heretic
- Colección FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia enlazada en la model card: https://ai.google.dev/gemma/docs/gemma_4_license
- Archivos del repositorio: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw/tree/5cce9e67f1a80fbae7f8486f8464f4eb63f1654d
- AGENTS.md del repositorio (referenciado en la model card): https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw/blob/main/AGENTS.md
