# Andikaasaputraa/viwan-1.7b-q4-k-m

## Resumen

VIWAN 1 - 1.7B es un modelo de lenguaje denso de 1.730 millones de parámetros (1,728.801.600 según los pesos safetensors) publicado por el usuario Andikaasaputraa en Hugging Face bajo licencia Apache 2.0. Se distribuye principalmente como un archivo GGUF cuantizado en Q4_K_M de 1,1 GB, pensado para ejecutarse en llama.cpp, Ollama y cualquier runtime compatible con GGUF. La model card lo presenta como un modelo conversacional orientado a respuestas directas y estructuradas, con soporte de tool calling y un modo de razonamiento por pasos.

La propuesta técnica más singular es su arquitectura híbrida de 24 capas que combina 13 capas de convolución corta con compuertas, 5 capas de atención de ventana deslizante (ventana de 256 tokens) y solo 6 capas de atención completa. Este diseño reduce drásticamente el coste de la caché KV: únicamente las 6 capas de atención completa almacenan KV por token (12 KiB/token), lo que permite declarar una ventana de contexto de 256.000 tokens con una caché de solo 3 GiB a plena longitud.

El modelo es relevante por su relación entre contexto declarado y requisitos de memoria: con cuantización Q4_K_M y contexto corto se estima un consumo de unos 3,2 GB de VRAM, lo que lo sitúa en el rango de GPU de consumo. No obstante, la información disponible es escasa en cuanto a procedencia de los datos de entrenamiento y metodología, y las cifras de benchmarks publicadas presentan incoherencias internas que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas híbridas: 13 convolución corta con compuertas + 5 atención de ventana deslizante (256) + 6 atención completa |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | No aplica (modelo denso, todos los parámetros activos por token) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (por defecto, 1,1 GB), QAD-Q4_0 (1,0 GB), Q8_0 (1,8 GB), BF16 (3,5 GB), MXFP8 (2,1 GB), NVFP4 (1,7 GB) |
| Idiomas soportados | 16 idiomas, incluido indonesio (la model card no enumera la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `ViWan-1.7B-Q4_K_M.gguf`); el repo declara pesos safetensors para el conteo de parámetros |

Otros datos técnicos declarados: vocabulario de 128.000 tokens, 24 capas, tamaño oculto 2.048, tamaño intermedio del MLP 7.680, 16 cabezas de consulta y 4 de clave/valor (GQA) con head_dim 128 en las capas de atención completa.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 24 capas con un esquema tri-híbrido poco habitual en modelos de este tamaño. Trece capas emplean convolución corta con compuertas (gated short-convolution), cinco usan atención de ventana deslizante con ventana de 256 tokens y solo seis mantienen atención completa con GQA (16 cabezas de consulta, 4 de clave/valor). El objetivo de este reparto es contener el crecimiento de la caché KV: según la model card, solo las capas de atención completa almacenan KV por token, con 12 KiB/token, más una caché constante de 2,5 MiB para la ventana deslizante. El vocabulario es de 128.000 tokens y el tamaño oculto de 2.048 con MLP de 7.680.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni la metodología de alineación. La model card menciona un modo de razonamiento (thinking) y soporte de herramientas, pero no detalla cómo se entrenaron estas capacidades ni si hubo fases de instrucción específicas. Tampoco se documenta la procedencia de los pesos base ni si el modelo deriva de otro checkpoint, lo que limita la evaluación de su linaje técnico.

## Capacidades

- Generación de texto conversacional con estilo declarado de respuesta directa y estructurada.
- Razonamiento por pasos mediante un modo de pensamiento (thinking) activable para preguntas complejas.
- Tool calling / function calling, orientado a integración con agentes y flujos multi-paso.
- Programación y resolución de problemas técnicos, con ejemplos de código en la model card.
- Análisis, escritura y conversación en indonesio e inglés como idiomas principales declarados.
- Soporte declarado de 16 idiomas, aunque sin listado completo ni evaluación por idioma.
- Comportamiento declarado de honestidad: indicar cuándo no sabe algo o cuándo una premisa es incorrecta.
- Entrada exclusivamente de texto (sin visión ni audio).

## Casos de uso

- Asistente conversacional local en dispositivos con poca VRAM: con Q4_K_M y contexto corto el modelo se estima en unos 3,2 GB de VRAM, por lo que puede ejecutarse en GPU de consumo o incluso en CPU con unos 5 GB de RAM, adecuado para prototipos y demos offline.
- Procesamiento de documentos largos: la ventana de 256K tokens con una caché KV de solo 3 GiB a plena longitud permite resumir o extraer información de contratos, informes o bases de código extensas sin truncar el contexto.
- Agentes con herramientas en local: el soporte de tool calling y el modo de pensamiento permiten construir asistentes que encadenen llamadas a APIs o funciones en entornos con requisitos de privacidad, al ejecutarse íntegramente en la máquina del usuario.
- Generación y revisión de código en pipelines de desarrollo: el modelo puede integrarse en editores o scripts de CI para sugerencias y explicaciones de fragmentos, aunque su tamaño limita la complejidad de las tareas abordables.
- Atención al cliente automatizada en indonesio e inglés: su enfoque en respuestas directas y su soporte multilingüe declarado lo hacen apto para bots de soporte de primer nivel en mercados del sudeste asiático.
- Educación y tutoría técnica: el modo de razonamiento paso a paso y la declaración explícita de desconocimiento encajan con escenarios de explicación de conceptos de programación o matemáticas.
- Despliegue en entornos con Ollama: la disponibilidad del tag `NJIR/viwan:1.0-1.7b` facilita pruebas rápidas y prototipado sin infraestructura adicional.

## Benchmarks y rendimiento

La model card publica una tabla extensa de resultados, medidos según el autor sobre los pesos completos en BF16 con vLLM, contexto completo, temperatura 0,6 y top_p 0,95. Se reproduce a continuación tal cual, sin verificación independiente:

| Benchmark | Puntuación |
|---|---|
| IFEval | 96,66 |
| IFStruct | 93,72 |
| AA-Omniscience non-hallucination (public) | 92,93 |
| Multi-IF | 89,10 |
| ToolSandbox | 80,36 |
| LiveCodeBench v6 | 73,46 |
| IFBench | 73,03 |
| BFCL V4 | 71,39 |
| Claw-Eval General (EN) average | 68,64 |
| τ³-bench (4 dominios) average | 68,01 |
| RULER 128K | 65,56 |
| GPQA Diamond | 63,37 |
| AA-LCR | 52,83 |
| Claw-Eval General (EN) pass^3 | 51,40 |
| LiveClaw | 45,60 |
| SWE-bench Verified (OpenCode) | 43,40 |
| AutomationBench (public) | 41,29 |
| WebArena-Verified | 38,42 |
| BrowseComp-Plus (OpenClaw subset) | 37,00 |
| MCP-Atlas | 32,57 |
| LiveCodeBench Pro 25Q2 | 31,74 |
| SciCode | 28,47 |
| EnterpriseOps-Gym | 28,20 |
| SWE-bench Multilingual (OpenCode) | 23,00 |
| Humanity's Last Exam (con herramientas) | 13,90 |
| Terminal-Bench 2.1 (OpenCode) | 12,92 |
| Humanity's Last Exam (sin herramientas) | 7,17 |
| AA-Omniscience accuracy (public) | 7,07 |
| AA-Omniscience (public) | 0,50 |

Advertencia importante: estas cifras no son verificables de forma independiente y presentan incoherencias internas notables. Un modelo denso de 1,73 B parámetros con GPQA Diamond de 63,37 o LiveCodeBench v6 de 73,46 superaría con holgura a modelos varias veces mayores, lo que resulta altamente implausible. La puntuación de AA-Omniscience (0,50) contradice el 92,93 de su métrica de no alucinación, y la media de 49,37 sobre 29 benchmarks no se incluye en el gráfico. Las mediciones propias del autor (GSM8K, MATH, AIME, velocidad, multilingüe) figuran como "coming soon" y no están disponibles. No se han publicado resultados verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada con contexto corto (~4K): aproximadamente 3,2 GB con Q4_K_M.
- RAM en modo solo CPU con contexto corto: aproximadamente 5 GB.
- VRAM con contexto completo de 256K: aproximadamente 6 GB (incluye 3 GiB de caché KV).
- Caché KV por token: 12 KiB/token en las 6 capas de atención completa, más 2,5 MiB constantes de ventana deslizante. A 4.096 tokens son 48 MiB; a 32.768 tokens, 384 MiB; a 131.072 tokens, 1,5 GiB; a 262.144 tokens, 3 GiB.
- GPU recomendadas: el tamaño permite ejecución en GPU de consumo (por ejemplo, RTX 3060 de 12 GB o superiores) con margen amplio; en A100/H100 el modelo queda sobredimensionado para el hardware y el cuello de botella será la latencia, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM para contexto completo en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (tag `NJIR/viwan:1.0-1.7b`, requiere versión v0.40.13 o superior en Linux/Windows) y runtimes compatibles con GGUF. El autor menciona vLLM para la evaluación en BF16.
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad; la suite de velocidad figura como pendiente.

## Comparativa con modelos similares

No se dispone de datos verificables de benchmarks comparables para este modelo, por lo que la comparación se limita a características estructurales. Los modelos de la misma categoría (densos, ~1-2 B parámetros, contexto largo, licencia permisiva) incluyen Qwen3-1.7B, Llama 3.2 1B y Gemma 3 1B.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Benchmarks verificables |
|---|---|---|---|---|---|
| VIWAN 1 - 1.7B | 1,73 B (denso) | 256K | Apache 2.0 | GGUF, Ollama | Publicados por el autor, no verificados |
| Qwen3-1.7B | 1,7 B (denso) | 32K (extensible) | Apache 2.0 | Safetensors, GGUF, Ollama | Ampliamente reportados |
| Llama 3.2 1B | 1,2 B (denso) | 128K | Llama 3.2 Community License | Safetensors, GGUF, Ollama | Ampliamente reportados |
| Gemma 3 1B | 1 B (denso) | 32K | Gemma Terms of Use | Safetensors, GGUF, Ollama | Ampliamente reportados |

La ventaja diferencial declarada de VIWAN es la combinación de 256K de contexto con una caché KV reducida gracias a su arquitectura híbrida, algo que ninguno de los modelos citados ofrece en este rango de tamaño. La desventaja es la ausencia de verificación independiente de sus capacidades y de su metodología de entrenamiento.

## Limitaciones y advertencias

- Los benchmarks publicados no son verificables de forma independiente y contienen incoherencias internas (GPQA Diamond 63,37 y LiveCodeBench v6 73,46 para un modelo de 1,73 B son implausibles; AA-Omniscience 0,50 frente a non-hallucination 92,93 es contradictorio). No deben usarse para decisiones de producción sin validación propia.
- No se documenta la composición del dataset de entrenamiento, el número de tokens ni el proceso de alineación, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinación inherente a modelos de este tamaño; la model card afirma honestidad declarativa, pero no hay evaluación independiente que lo respalde.
- El listado completo de los 16 idiomas no se proporciona; el soporte real fuera de indonesio e inglés es desconocido.
- El modelo solo acepta texto: no hay visión, audio ni otras modalidades.
- La licencia Apache 2.0 permite uso comercial, pero al no conocerse el linaje de los pesos base ni los datos de entrenamiento, la cadena de licencias no está garantizada.
- El autor es un usuario individual sin historial verificable de publicaciones; el modelo tiene 100 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- El tag de Ollama requiere una versión mínima concreta (v0.40.13) en Linux/Windows; versiones anteriores pueden no cargar el modelo.
- La fecha de creación del repo (2026-12-02) es posterior a la fecha actual en muchos contextos de consulta, lo que sugiere posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-1.7b-q4-k-m
- Tag de Ollama: `NJIR/viwan:1.0-1.7b` (referenciado en la model card; no se proporciona URL directa)
- Imagen del modelo: https://drive.google.com/uc?export=view&id=1eCujJjlJq1-3BtZIWMks9SqzHXsUZqyY
- Gráfico de benchmarks: https://drive.google.com/uc?export=view&id=1BcmQjnf7hB4Z3qdSRkcW1-NU3I91aTgB
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
