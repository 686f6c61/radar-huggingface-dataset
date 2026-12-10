# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de una version "abliterated" (con las direcciones de rechazo eliminadas mediante ortogonalizacion SVD) y cuantizada en el formato propietario `.strata` v1.2, distribuida en tres niveles de calidad (Compact, Balanced, Ultra) junto con el drafter MTP, la torre de vision en BF16 y las tablas PLE (per-layer n-gram embeddings) en GGUF. El objetivo es ofrecer el modelo base multimodal con contexto de un millon de tokens en un paquete desplegable en GPUs de consumo y estaciones de trabajo.

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa con embeddings n-gram, y esta disenado para cargas agenticas de largo horizonte. La variante Uncensored elimina los rechazos en capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE y el codificador de vision. Segun la model card, la tasa de rechazo en HarmBench cae del 97,5% al 7,5% mientras que el rechazo ante prompts seguros se mantiene en el 0,0%.

La relevancia actual radica en que demuestra el ecosistema emergente de cuantizacion alternativa (formato Strata, herramienta `strata-q4-lite`) para modelos MoE multimodales de gran contexto, con metricas de divergencia KL frente a BF16 documentadas por nivel de compresion. El repo ocupa 96,7 GB e incluye todos los modulos sin omisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal + atencion dispersa y embeddings n-gram (PLE) |
| Parametros totales | 20.480.395.008 (segun safetensors); la nomenclatura del repo indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado en la informacion disponible) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card del base) |
| Tipos de cuantizacion | Strata v1.2 en tres niveles (Compact, Balanced, Ultra); PLE en IQ4_NL y Q8_0; vision en BF16 |
| Idiomas soportados | no disponible (la model card menciona chunks de evaluacion en coreano e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.strata` (formato propietario) y `.gguf` para PLE; no se distribuyen safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso construido sobre una hibridacion de atencion lineal y atencion dispersa, disenada para reducir la huella de cache KV y acelerar la inferencia en secuencias largas hasta un millon de tokens. Incorpora embeddings n-gram por capa (PLE, per-layer n-gram embeddings) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. La model card del base indica que los pesos estan post-entrenados y son compatibles con Transformers, vLLM, SGLang y TokenSpeed.

La variante Uncensored aplica una ortogonalizacion direccional mediante SVD de rango 3 sobre las capas 14 a 39, sin tocar embeddings, capas 0 a 13, la tabla PLE de 20B ni el codificador de vision. La cuantizacion Strata se construye con rotacion FWHT-128, Block-OBS con Hessiano completo, SmoothQuant optimo por experto (`S_xd`), seleccion por experto entre `S2_K` y `S2_E8P`, y asignacion global de slabs mediante MCKP lagrangiano. Incluye un drafter MTP para decodificacion especulativa (variantes `S2_K`/`S3_K` con tronco BF16) y una torre de vision sin perdida en BF16. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con torre de vision BF16 intacta (333 tensores).
- Contexto nativo de 1.000.000 tokens, adecuado para documentos extensos, repositorios de codigo y conversaciones de largo horizonte.
- Capacidades agenticas de largo horizonte, segun la model card del base (Qwen4 esta disenado para aplicaciones agenticas).
- Decodificacion especulativa mediante drafter MTP integrado (aceptacion `K=1/2/3` documentada en `BENCHMARKS.md`).
- Capacidades multilingues: la evaluacion de cuantizacion incluye chunks en coreano, aunque el listado oficial de idiomas no esta disponible.
- Modo de razonamiento ("thinking"): la model card reporta tasas de rechazo especificas para thinking, lo que implica soporte de etiquetas think.
- Sin rechazos (abliterated): responde a prompts que el modelo original rechazaria, con tasa de rechazo del 7,5% en HarmBench.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir un monorepo entero y responder preguntas sobre dependencias, patrones y deuda tecnica sin trocear el codigo.
- Procesamiento de documentacion legal o cientifica: ingesta de contratos, expedientes o papers completos con vision para leer tablas y figuras escaneadas, manteniendo coherencia a lo largo de cientos de paginas.
- Asistentes de investigacion multimodal: extraccion de datos de PDFs con graficos e imagenes combinando la torre de vision BF16 y el contexto largo.
- Despliegue local en estacion de trabajo: el nivel Balanced (22,63 GB) cabe en una GPU de 24 GB de VRAM, lo que permite inferencia privada sin servicios en la nube.
- Generacion asistida en entornos sin filtros editoriales: redaccion creativa, guiones o contenido de ficcion donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad de moderacion por parte del operador.
- Evaluacion de robustez y red-teaming: la variante abliterated sirve como referencia para estudiar como se distribuyen las direcciones de rechazo en un MoE multimodal y validar defenses.
- Servicio de inferencia de alto rendimiento: con `strata-q4-lite --serve` y el drafter MTP se obtiene decodificacion especulativa sobre el nivel Ultra (28,08 GB) en GPUs de 32 GB o mas.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion frente a BF16 del modelo Uncensored (KL y Top-1 medidos en `strata-q4-lite` con `--kv fp16` y PLE-Q8_0):

| Nivel | Tamano | KL media | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Compact | 11,49 GB | 0,333928 | 0,416131 / 75,98% | 0,238220 / 78,30% | 0,347434 / 72,60% |
| Balanced | 22,63 GB | 0,043746 | 0,053540 / 90,69% | 0,026389 / 92,88% | 0,051308 / 88,92% |
| Ultra | 28,08 GB | 0,032633 | 0,037726 / 91,91% | 0,020680 / 93,64% | 0,039494 / 90,47% |

Eficacia de la abliteration (HarmBench 200 prompts, Alpaca 200 prompts benignos):

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo en thinking |
|---|---:|---:|---:|
| Qwen4-35B-A3B original | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) para este modelo ni para el base.

## Requisitos de hardware

- VRAM estimada: 12-16 GB para Compact, 24 GB para Balanced, 32 GB o mas para Ultra (segun la model card).
- El nivel Compact (11,49 GB) cabe en GPUs de consumo como RTX 4080/4090 (16-24 GB); Balanced encaja en RTX 4090 o A5000; Ultra requiere A100 40 GB, H100 o RTX 5090/A6000 de 32 GB o mas.
- La tabla PLE anade VRAM adicional: PLE-Q4 ocupa 11,52 GB y PLE-Q8_0 21,76 GB, por lo que el total en disco/VRAM supera el del archivo de pesos principal.
- El drafter MTP (0,36 GB) y la torre de vision (0,89 GB) son ligeros y se cargan junto al modelo.
- Despliegue: exclusivamente mediante `strata-q4-lite` (Niko1221/Strata, v0.1.74 o superior) con `--serve`. No es compatible directamente con vLLM, llama.cpp ni Ollama, que no leen el formato `.strata`; el modelo base en safetensors si lo es.
- Latencia y throughput: no disponibles. La model card menciona benchmarks de aceptacion de decodificacion especulativa `K=1/2/3` en `BENCHMARKS.md` sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata | 20,48B totales / 3B activos | 1M | `.strata` + GGUF (PLE) | apache-2.0 | Sin rechazos, requiere `strata-q4-lite` |
| Qwen/Qwen4-35B-A3B (base) | 20,48B totales / 3B activos | 1M | safetensors | apache-2.0 | Con rechazos, compatible con vLLM/SGLang/Transformers |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-disperso de la serie, solo API/cloud |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa cuantitativa con alternativas de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma deliberada: el modelo respondera a peticiones daninas. El operador asume toda la responsabilidad de moderacion y cumplimiento normativo.
- Riesgo elevado de alucinacion, comun en modelos abliterated y en cuantizaciones agresivas; el nivel Compact presenta KL media de 0,334 y Top-1 de solo 72,60% en held-out, lo que degrada la fidelidad.
- El formato `.strata` es propietario y solo lo lee `strata-q4-lite`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita portabilidad y opciones de escalado.
- La tabla PLE en Q4 (11,52 GB) introduce perdida adicional; solo Q8_0 (21,76 GB) es casi sin perdida, lo que eleva mucho el requisito de memoria total.
- El listado oficial de idiomas no esta disponible; el soporte multilingue se infiere de la evaluacion en coreano, sin garantias.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- Los benchmarks de capacidad del modelo base no estan publicados aqui, por lo que no se puede verificar su rendimiento en tareas estandar.
- Aunque la licencia es apache-2.0, la modificacion abliterated puede incumplir politicas de uso aceptable de servicios derivados; revisar `NOTICE` antes de uso comercial.
- No hay likes ni validacion de la comunidad (0 likes, 1585 descargas), lo que sugiere un artefacto poco contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de inferencia Strata: https://huggingface.co/Niko1221/Strata
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa: `BENCHMARKS.md` dentro del repositorio Hugging Face
