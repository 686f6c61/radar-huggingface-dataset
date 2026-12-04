# millrace-ai/qwenpu-qwen35-4b-iq2-m-stock-prism

## Resumen

Este repositorio contiene un checkpoint de investigación publicado por millrace-ai que combina, en un único archivo GGUF, los pesos cuantizados del modelo de lenguaje Qwen3.5-4B (en cuantización UD-IQ2_M) con el circuito de un procesador QwenPU (RV32 más extensión vectorial). No se trata de un modelo de lenguaje nuevo, sino de un experimento de empaquetado que permite ejecutar código real sobre un procesador simulado dentro del propio archivo del modelo, apoyándose en las APIs MTP de una build concreta de llama.cpp (Prism b12128) sobre Windows.

El interés técnico reside en que el checkpoint original completo de QwenPU requería una GPU de 40 GB, mientras que esta versión reducida ejecuta el circuito y el modelo anfitrión en una GTX 1080 de 8 GB. El autor documenta verificaciones bit a bit de logits, estado KV y estado recurrente frente al GGUF base de Unsloth, así como la coincidencia de retiradas arquitectónicas y escrituras ordenadas del invitado (37.080 retiradas y 55.375 escrituras en la prueba de tres tokens).

Conviene subrayar que el recuento de parámetros que muestra Hugging Face (11.840.714.242) corresponde a la suma de todos los tensores del GGUF, incluido el relleno de ceros y el circuito compilado, no al tamaño real del modelo de lenguaje, que ronda los 4.205.751.296 elementos tensoriales. La licencia declarada es Apache 2.0 y el pipeline es text-generation, aunque su uso práctico está ligado a la reproducción del experimento más que a la inferencia convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35` (modelo anfitrión) con bloque MTP adicional que aloja el circuito QwenPU (RV32 + vectorial) |
| Parametros totales | 11.840.714.242 elementos tensoriales en el GGUF combinado (444 tensores); el anfitrión de lenguaje declara 4.205.751.296 elementos |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens declarados en la cabecera del GGUF |
| Tipos de cuantizacion | UD-IQ2_M para los pesos de lenguaje; tipos propios del circuito, incluida la incrustación PQ2_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-UD-IQ2_M-QwenPU-Stock-Prism.gguf`, 5.121.315.968 bytes) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: parte del GGUF `Qwen3.5-4B-UD-IQ2_M` de Unsloth (arquitectura `qwen35`, anchura oculta 2.560, 36.352 filas de FFN por bloque, 32 bloques de lenguaje) y le añade un bloque MTP que contiene el circuito QwenPU. El exportador preserva byte a byte los 426 extents de tensores originales, rellena con ceros las FFN de lenguaje de 9.216 a 36.352 filas para igualar la anchura compartida de FFN y añade 18 tensores de circuito con los mismos tipos validados en el checkpoint Bonsai 4B. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque el proceso es de empaquetado y no de preentrenamiento.

La innovación técnica es la cohabitación de pesos de lenguaje y un procesador ejecutable dentro del mismo archivo, con el bloque MTP del modelo ejecutando el circuito y un launcher que carga el invitado y retransmite las acciones seleccionadas y las peticiones de caché a través de las APIs MTP existentes en Prism b12128. El autor valida la fidelidad numérica con controles de solo relleno (coincidencia bit a bit de logits, KV y estado recurrente hasta 64 tokens), fixtures escalares y vectoriales (316 retiradas y 307 escrituras ordenadas), y la ejecución del prefijo stories260K (2.578 retiradas y 2.760 escrituras). La ventana de historia acotada alcanzó 55.720 celdas vivas en un contexto invitado F16 de 65.536 celdas.

## Capacidades

- Generación de texto conversacional heredada del anfitrión Qwen3.5-4B en cuantización UD-IQ2_M.
- Ejecución de código de invitado sobre el procesador QwenPU embebido (RV32 con extensión vectorial), incluyendo operaciones VMAT verificadas (726 en la traza completa).
- Interfaz con las APIs MTP de Prism b12128 para retroalimentación y caché.
- Captura y reproducción de trazas de ejecución con evidencia física de caché firmada.
- Verificación cruzada con referencia CPU independiente.
- Soporte de contextos largos declarados (262.144 tokens en cabecera).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modo thinking: no documentados para este checkpoint.

## Casos de uso

- Reproducción de investigación en emulación de procesadores: permite replicar el experimento QwenPU con evidencia pinneada y hashes verificables, usando una GPU de 8 GB en lugar de 40 GB.
- Validación de fidelidad de cuantización: los controles de solo relleno permiten comprobar que la cuantización UD-IQ2_M preserva logits, KV y estado recurrente frente al original, útil para auditar pipelines de cuantización.
- Docencia y divulgación sobre arquitecturas híbridas: sirve para mostrar cómo un bloque MTP puede alojar lógica de ejecución junto a pesos de lenguaje en un único contenedor.
- Pruebas de portabilidad de runtimes: el checkpoint exige soporte de tipos de tensor mixtos y de las APIs MTP de Prism b12128, por lo que es un banco de pruebas para validar forks de llama.cpp.
- Investigación en co-diseño hardware-software: el circuito RV32 vectorial embebido permite estudiar interacciones entre decodificación del modelo y ejecución de instrucciones.
- Generación de texto de bajo coste en hardware antiguo: el anfitrión cuantizado a IQ2_M ocupa unos 5 GB y puede ejecutarse en GPUs consumer con 8 GB, aunque con la penalización de calidad propia de una cuantización de 2 bits.
- Auditoría de integridad de artefactos: el SHA-256 y las evidencias de traza facilitan la verificación de cadena de custodia en publicaciones científicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento documentados son de ejecución del experimento:

| Métrica | Resultado |
|---|---|
| Decodificaciones en ventana de historia acotada | 82.090 en 518,78 s (158,2 decodes/s) |
| Media del bucle tras el seed (prueba de tres tokens) | 170,7 model decodes/s |
| VRAM dedicada al proceso (pico) | 5,73 GiB |
| Memoria GPU compartida del proceso | 84 MiB |
| VRAM total del dispositivo (pico) | 6,72–7,29 GiB |
| RAM del proceso (working set) | 5,72 GiB |
| Retiradas arquitectónicas verificadas (tres tokens) | 37.080 |
| Escrituras ordenadas del invitado | 55.375 |
| Tiempo de captura completa | 8 h 13 min 40 s |

## Requisitos de hardware

- VRAM estimada para inferencia del anfitrión: en torno a 5 GiB para los pesos IQ2_M más overhead de contexto; el experimento completo midió 5,73 GiB de VRAM dedicada al proceso y hasta 7,29 GiB a nivel de dispositivo.
- GPU validadas: GTX 1080 (8 GB) con Windows y CUDA 12.4. El checkpoint original de QwenPU requería 40 GB; la demo solo del procesador cabía en 24 GB.
- Cabe en GPU consumer de 8 GB; no se documentan pruebas en otras tarjetas.
- Despliegue: exclusivamente con la build stock Windows Prism b12128 de llama.cpp (commit `d7b28968306207fd176e7ff10796ccb6be607865`) y sus DLLs CUDA 12.4 en el directorio raíz del runtime. No se garantiza compatibilidad con vLLM, Ollama, TGI ni con otras builds de llama.cpp.
- Latencia y throughput: 158,2–170,7 decodes/s en GTX 1080 según la fase medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| millrace-ai/qwenpu-qwen35-4b-iq2-m-stock-prism | 4,2 B (anfitrión) + circuito en GGUF de 11,8 B elementos | 262.144 | Qwen3.5-4B IQ2_M con procesador QwenPU embebido | apache-2.0 | Hugging Face, requiere Prism b12128 |
| millrace-ai/qwenpu-bonsai-4b-stock-prism | no disponible en la información | no disponible | Checkpoint Bonsai 4B con el mismo circuito (donante) | no disponible | Hugging Face |
| unsloth/Qwen3.5-4B-GGUF | 4 B | no disponible | Modelo base cuantizado sin circuito | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros de Hugging Face incluye relleno de ceros y el circuito compilado; no debe interpretarse como tamaño efectivo del modelo de lenguaje.
- La validación en tiempo de ejecución está atada a Prism b12128 en Windows; portar el checkpoint exige soporte de tipos de tensor mixtos, de la incrustación PQ2_0 y de las APIs de retroalimentación y caché MTP.
- La cuantización UD-IQ2_M (aproximadamente 2 bits) degrada la calidad de generación frente a pesos de mayor precisión; no se han publicado evaluaciones de calidad.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del anfitrión en este empaquetado.
- El uso previsto es de investigación y reproducción; no se documenta soporte para tool calling, agentes ni despliegue en producción.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5 y del runtime Prism antes de un uso comercial.
- El proceso de captura completa tarda más de 8 horas, lo que limita su uso interactivo en ese modo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/millrace-ai/qwenpu-qwen35-4b-iq2-m-stock-prism)
- [Preprint v1 y artefactos de reproducción](https://research.millrace.ai/bonsai-qwenpu/)
- [Repositorio QwenPU original](https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md)
- [Evidencias de traza y recursos (qwenpu-bonsai)](https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json)
- [Checkpoint donante qwenpu-bonsai-4b-stock-prism](https://huggingface.co/millrace-ai/qwenpu-bonsai-4b-stock-prism)
- [GGUF base UD-IQ2_M de Unsloth](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/e87f176479d0855a907a41277aca2f8ee7a09523/Qwen3.5-4B-UD-IQ2_M.gguf)
- [Aplicación Prism b12128 (Windows CUDA 12.4)](https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip)
- [Runtime CUDA de Prism b12128](https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/cudart-llama-bin-win-cuda-12.4-x64.zip)
