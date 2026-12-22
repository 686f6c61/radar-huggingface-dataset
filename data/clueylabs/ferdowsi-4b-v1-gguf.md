# ClueyLabs/ferdowsi-4b-v1-GGUF

## Resumen

Ferdowsi 4B v1 GGUF es la version cuantizada en formato GGUF del modelo Ferdowsi 4B v1 de ClueyLabs, un modelo bilingue persa-ingles derivado de la familia Qwen3.5 y optimizado para conversacion natural en persa irani. Forma parte de la trilogia persa-nativa de ClueyLabs (junto a las variantes de 9B y 2B) y se presenta como la opcion equilibrada de la familia, disenada para ejecutarse en Ollama, LM Studio y llama.cpp sin necesidad de infraestructura de servidor.

El modelo aborda un problema concreto de los modelos multilingues abiertos: aunque Qwen3.5 rinde bien en codigo, razonamiento y tool calling, en persa coloquial irani produce traducciones artificiales, pierde expresiones idiomaticas como el ta'arof o abreviaturas de toman/rial, genera respuestas excesivamente largas que se truncan y falla en conversaciones multi-turno. Ferdowsi v1 corrige estos problemas mediante datos persas curados (16,8 millones de tokens para las variantes de 2B y 4B) sin sacrificar capacidades de codigo, vision o tool calling.

Con 4.326.350.848 parametros, licencia Apache 2.0 y soporte de imagen-texto, el modelo es relevante porque ofrece una alternativa abierta y ligera para aplicaciones en persa con requisitos de privacidad o despliegue local, incluyendo modo de razonamiento opcional (etiquetas think) y capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (no se detalla si es densa o MoE) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado, sin perdida) y otras cuantizaciones nativas de llama-quantize |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de vision mmproj en BF16) |

## Arquitectura y entrenamiento

Ferdowsi 4B v1 se construye sobre la arquitectura de Qwen3.5, un transformer con capacidades multimodales (pipeline image-text-to-text) y modo de razonamiento opcional. El modelo base canonical esta en BF16 y esta version GGUF se genera con la herramienta nativa `llama-quantize`, incluyendo un proyector de vision separado (`ferdowsi-4b-v1-mmproj-bf16.gguf`) para mantener las capacidades de imagen.

El entrenamiento se basa en 16,8 millones de tokens persas curados, procedentes de corpus abiertos persas y profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de evaluacion. La composicion del dataset incluye conocimiento y prosa persa limpia (7,6M tokens), preguntas y respuestas factuales multiangulo (9,7M), dialogos multi-turno iranies naturales en 8 dominios cotidianos (3,1M), incertidumbre honesta y abstencion (1,0M) y trazas de razonamiento bilingues con codigo Python, problemas STEM y esquemas de tool calling (12,1M). El autor declara garantias de "cero olvido": no se degrada el rendimiento en codigo (HumanEval-164: 128/164 en Q8 frente a 129/164 del stock), vision (29/30 de precision) ni tool calling, y se reduce a la mitad la tasa de bucles en modo thinking (79,2% frente a 66,7%).

## Capacidades

- Generacion de texto y conversacion multi-turno en persa irani e ingles, con normalizacion estricta de ZWNJ.
- Razonamiento con modo thinking opcional (etiquetas think) y modo rapido NOTHINK.
- Generacion de codigo en Python, con evaluacion HumanEval-164 de 128/164 en Q8.
- Matematicas y resolucion de problemas STEM.
- Tool calling y function calling con esquemas estructurados.
- Capacidades multimodales de imagen a texto mediante el proyector mmproj.
- Defensa frente a inyeccion de prompts (48/60 frente a 42/60 del stock, con 0 acciones fabricadas).
- Comprension factual en persa (PQuAD-test F1 85,2%, EM 63,0%; Global-MMLU-fa 53,9%).
- Traduccion persa-ingles (WMT24++ chrF++ 46,9, sin contaminacion cruzada).
- Manejo de incertidumbre y abstencion ante premisas falsas o prompts ambiguos.
- Comprension de contexto en persa (MasalBench 76,8%, contexto 90,3%).

## Casos de uso

- Atencion al cliente en persa: el modelo gestiona conversaciones multi-turno con memoria de contexto y expresiones coloquiales iranies (ta'arof, abreviaturas de toman/rial), reduciendo el truncamiento a 1,0% en respuestas de 640 tokens, lo que evita cortes a mitad de frase en chats de soporte.
- Asistentes locales con privacidad: al ejecutarse en GGUF con Ollama o llama.cpp, puede desplegarse en equipos de usuario sin enviar datos a la nube, adecuado para aplicaciones sanitarias, legales o financieras en persa.
- Generacion de codigo en pipelines de CI/CD: con HumanEval-164 de 128/164 y soporte de tool calling, puede integrarse en revisiones automatizadas, generacion de tests o asistencia de programacion en entornos con requisitos de idioma persa.
- Analisis de imagenes con texto en persa: el proyector mmproj permite extraer texto de capturas, documentos o carteles en persa y responder preguntas sobre ellos, util para digitalizacion de archivos o accesibilidad.
- Traduccion y localizacion persa-ingles: con chrF++ de 46,9 en WMT24++ y ausencia de contaminacion cruzada, es adecuado para traducir documentacion tecnica o contenidos web entre ambos idiomas.
- Agentes con tool calling en produccion: la defensa frente a inyeccion de prompts (48/60) y las cero acciones fabricadas lo hacen viable para agentes que ejecutan funciones externas en entornos expuestos a entradas no confiables.
- Educacion y tutoria en persa: el modo thinking opcional y el entrenamiento en STEM permiten explicar problemas matematicos o cientificos paso a paso, con capacidad de admitir incertidumbre ante preguntas ambiguas.
- Procesamiento de documentos historicos o literarios persas: el entrenamiento en historia, geografia y literatura iranies, junto con la normalizacion ZWNJ, facilita tareas de resumen y extraccion de informacion en corpus persas.

## Benchmarks y rendimiento

| Benchmark | Ferdowsi 4B v1 | Notas |
|---|---|---|
| MasalBench (ACL '26, 1.700) | 76,8% (contexto 90,3%) | Comprension en persa |
| PQuAD-test (F1 / EM) | 85,2% / 63,0% | QA factual en persa |
| WMT24++ (chrF++) | 46,9 | Traduccion, 0,0 bleed |
| Global-MMLU-fa (CS, 792) | 53,9% | Conocimiento global en persa |
| Persian Conv (5-dim) | 33,0% (2,0x stock) | 66,3% preferencia ciega |
| Truncs @640 | 1,0% | Respuestas truncadas |
| Loops | 14,7% | Bucles en modo thinking |
| Thinking (120) | 79,2% | Frente a 66,7% del stock |
| HumanEval-164 | 128 (Q8: 129) | Codigo Python |
| Vision-30 | 29/30 | Precision multimodal |
| Tool-Inject-60 | 48/60 | Defensa frente a inyeccion |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q8_0 (tamano del repo 5,3 GB incluyendo proyector de vision); en cuantizaciones Q4_K_M o similares, alrededor de 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para ejecucion comoda en Q8; A100 o H100 no son necesarias pero permiten mayor throughput en servidor.
- Cabe en GPU consumer: si, en cualquier GPU con 6 GB o mas de VRAM para Q8_0, y en GPUs de 4 GB con cuantizaciones Q4.
- Opciones de despliegue: Ollama (incluye Modelfile listo), LM Studio, llama.cpp, y servidores compatibles con endpoints; la version canonical BF16 admite vLLM y SGLang.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 4B v1 | 4,3B | no disponible | MasalBench 76,8%, PQuAD F1 85,2%, Conv 33,0% | Apache 2.0 | GGUF, BF16, MLX 8-bit |
| Ferdowsi 9B v1 | 9B | no disponible | MasalBench 82,1%, PQuAD F1 85,5%, Conv 43,6% | Apache 2.0 | BF16, GGUF, MLX |
| Ferdowsi 2B v1 | 2B | no disponible | MasalBench 62,5%, PQuAD F1 69,5%, Conv 16,5% | Apache 2.0 | BF16, GGUF, MLX |
| Qwen3.5 (stock) | 4B (referencia) | no disponible | Conv 16,8% (base del 2,0x), HumanEval 129 (Q8) | Apache 2.0 | BF16, GGUF |

La comparativa con modelos externos de la misma categoria (por ejemplo, otros modelos persas de 4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version "research preview" de primer lanzamiento publico de ClueyLabs; puede contener inestabilidades no documentadas en produccion.
- El entrenamiento se limita a persa irani e ingles; el rendimiento en otros idiomas o variantes del persa (dari, tayiko) no esta evaluado.
- Aunque se reduce el truncamiento a 1,0%, persisten respuestas largas que pueden superar los 640 tokens en algunos casos.
- El modo thinking mantiene un 14,7% de bucles, lo que puede requerir limites de tokens o deteccion de repeticion en produccion.
- La tasa de acierto en Vision-30 es 29/30, por lo que existe un caso de fallo conocido en tareas multimodales.
- La defensa frente a inyeccion de prompts es 48/60, no perfecta; en entornos hostiles conviene anadir capas de validacion adicionales.
- Riesgo de alucinacion en conocimiento factual fuera del dominio persa entrenado; el modelo incluye datos de abstencion pero no garantiza cobertura total.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero al derivar de Qwen3.5 conviene revisar las condiciones de la licencia del modelo base.
- No se especifica la longitud de contexto maxima en la informacion disponible, lo que impide planificar cargas de contexto largo sin pruebas previas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Version MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Familia Ferdowsi 9B: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Familia Ferdowsi 2B: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Pagina de organizacion: https://huggingface.co/ClueyLabs
- Web de Cluey Labs: https://clueylabs.com/
