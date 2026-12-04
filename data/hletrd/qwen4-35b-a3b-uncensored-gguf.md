# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una familia de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con 35B parametros activos sobre un total de 55.518.065.792 parametros reales (segun safetensors), y capacidad multimodal image-text-to-text. Esta version concreta aplica una "abliteration" (ablacion de direcciones de rechazo) sobre las capas 14 a 39, orientada a eliminar las respuestas de rechazo del modelo alineado.

La relevancia de esta publicacion es doble: por un lado, ofrece cuantizaciones calibradas con imatrix (IQ2_XXS, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M y Q8_0) con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16; por otro, documenta un procedimiento de abliteracion con mediciones sobre HarmBench y Alpaca. El modelo conserva la licencia Apache 2.0 del original.

El modelo esta pensado para ejecutarse en llama.cpp (y por extension en servidores compatibles con la API de OpenAI) y mantiene el codificador de vision a traves de un sidecar mmproj en BF16. La tabla de hardware del autor indica que las variantes mas pequenas caben en GPUs de 24 GB con contexto de 16K, gracias a que la tabla n-gram de 20B por capa permanece en disco con `--lazy-mode auto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con tabla n-gram PLE por capa y modulos hc/ssm_ba/indexer |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | 35B (denominacion A3B del modelo base; no se detalla el reparto exacto por token) |
| Longitud de contexto | Hasta 128K segun hardware (16K en 24 GB, 32K en 32-48 GB, 64K en 48-64 GB, 128K en 80+ GB) |
| Tipos de cuantizacion | IQ2_XXS, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q8_0 (split en 2 partes); mmproj BF16; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales (pipeline image-text-to-text). La model card de esta cuantizacion menciona componentes especificos del modelo base: una tabla n-gram PLE de 20B por capa, tensores `hc`, `ssm_ba`, `ple` e `indexer` que se mantienen en BF16 en todas las cuantizaciones, y un codificador de vision separado en el archivo `mmproj`. La presencia de tensores `ssm_ba` sugiere componentes de tipo state-space en la arquitectura, aunque la model card no detalla el diseno completo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada.

La innovacion principal de esta publicacion es la abliteracion: una ortogonalizacion direccional mediante SVD de rango 3 aplicada de forma acotada a las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla n-gram PLE de 20B y el codificador de vision. El autor reporta una reduccion de la tasa de rechazo en HarmBench del 97,5% al 7,5%, y en prompts seguros (Alpaca) del 0,5% al 0,0%, con un 8,3% de rechazo en modo thinking. Las cuantizaciones se calibran con imatrix y se evaluan con `llama-perplexity --kl-divergence` sobre 80 chunks de WikiText-2 y 40 chunks held-out con contexto de 512.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el sidecar `mmproj` en BF16.
- Modo thinking con etiquetas think, segun la columna "Thinking refusal" de la model card.
- Respuestas sin rechazo en dominios sensibles, tras la abliteracion (7,5% de rechazo residual en HarmBench).
- Ejecucion en llama.cpp con `llama-server`, compatible con endpoints de la API de OpenAI (`endpoints_compatible`).
- Cuantizaciones con precision de tensores diferenciada: capas densas y de salida en Q8_0, expertos en Q4_K/Q5_K/Q6_K segun variante.
- Soporte de contexto largo escalonado por hardware (16K a 128K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card; no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: usando IQ2_XXS o Q4_K_S con `--lazy-mode auto` y contexto de 16K, se puede servir el modelo en llama.cpp para prototipado y pruebas de concepto sin infraestructura en la nube.
- Investigacion sobre alineacion y abliteracion: el modelo permite estudiar el comportamiento de rechazo y la utilidad de tecnicas de ortogonalizacion direccional, comparando las tasas de rechazo reportadas (7,5% en HarmBench) con el modelo original (97,5%).
- Analisis de documentos con imagenes: al conservar el codificador de vision via mmproj, se puede usar para extraer y resumir informacion de capturas, diagramas o formularios combinando texto e imagen en un mismo prompt.
- Generacion de contenido creativo sin filtros: para casos donde el modelo alineado rechaza sistematicamente peticiones (ficcion, guiones, escenarios controvertidos), la version abliterada reduce las negativas manteniendo el 0,0% de rechazo en prompts seguros.
- Servicio compatible con la API de OpenAI en entornos controlados: `llama-server` expone endpoints compatibles, lo que permite integrar el modelo en aplicaciones existentes que ya consumen esa interfaz, con la variante Q4_K_M y 32K de contexto en 32 GB de VRAM.
- Evaluacion de cuantizaciones: las tablas de KL y acuerdo top-1 permiten seleccionar la variante con el mejor compromiso tamano/calidad para un pipeline concreto; por ejemplo, Q4_K_M ofrece 91,01% de acuerdo top-1 en WikiText-2 con 38,28 GB frente al 94,03% de Q8_0 con 59,42 GB.
- Procesamiento por lotes en Mac con memoria unificada: con 64 GB se puede ejecutar Q6_K y contexto de 64K, util para tareas de resumen y analisis de corpus medianos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye metricas de fidelidad de cuantizacion y de abliteracion:

| Metrica | IQ2_XXS | Q3_K_M | IQ4_XS | Q4_K_S | Q4_K_M | Q8_0 |
|---|---:|---:|---:|---:|---:|---:|
| Tamano | 25,88 GB | 31,44 GB | 33,62 GB | 34,30 GB | 38,28 GB | 59,42 GB |
| KL WikiText-2 | 0,342457 | 0,105075 | 0,056315 | 0,052948 | 0,048435 | 0,024700 |
| Top-1 WikiText-2 | 77,25% | 87,30% | 90,63% | 90,72% | 91,01% | 94,03% |
| KL held-out | 0,420076 | 0,123366 | 0,071219 | 0,066828 | 0,057547 | 0,024843 |
| Top-1 held-out | 78,09% | 88,37% | 90,95% | 91,25% | 91,97% | 94,61% |

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo thinking |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

## Requisitos de hardware

- VRAM/RAM estimada: 24-32 GB para IQ2_XXS, IQ3_S o Q4_K_S con contexto de 16K; 32-48 GB para Q4_K_M con 32K; 48-64 GB para Q6_K con 64K; 80-128 GB para Q8_0 con 128K.
- Con `--lazy-mode auto` de llama.cpp, la tabla n-gram de 20B por capa permanece en disco y la memoria residente es aproximadamente 11-13 GB inferior al tamano total del archivo.
- GPUs recomendadas: 24 GB (RTX 3090/4090, A10G) para las variantes pequenas; 48 GB (A6000, L40S) para Q6_K; 80 GB (A100, H100) para Q8_0.
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB con IQ2_XXS o Q4_K_S y contexto de 16K; tambien en Mac con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server`), con compatibilidad de endpoints estilo OpenAI. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se comparan unicamente los datos disponibles del propio artefacto frente al modelo base.

| Modelo | Parametros | Contexto | Formato | Licencia | Rechazo HarmBench |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (Q4_K_M) | 55,5B totales / 35B activos | hasta 128K segun hardware | GGUF | Apache 2.0 | 7,5% |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales / 35B activos | no disponible | safetensors | Apache 2.0 | 97,5% |

Alternativas de la misma categoria (MoE multimodal con cuantizaciones GGUF): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina gran parte de los rechazos de seguridad (del 97,5% al 7,5% en HarmBench), lo que implica que el modelo puede generar contenido danino, ilegal o sensible sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tareas de conocimiento en la informacion disponible; se desconoce el impacto de la abliteracion y de la cuantizacion en la factualidad.
- Las cuantizaciones de baja precision degradan la calidad: IQ2_XXS presenta un KL de 0,342457 y un acuerdo top-1 del 77,25% en WikiText-2, lo que puede afectar tareas sensibles a la precision.
- La tabla n-gram de 20B por capa depende de `--lazy-mode auto` para mantenerse en disco; sin esa opcion, los requisitos de memoria aumentan significativamente.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue equivalente al del modelo base.
- Tool calling y soporte de agentes no estan documentados en la model card; su funcionamiento no esta verificado.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo abliterado.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha; es un artefacto reciente (publicado el 2026-12-04) sin validacion independiente de terceros.
- El pipeline declarado es image-text-to-text, pero la calidad del procesamiento de imagen tras la cuantizacion no se evalua en las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: `849378c8db0d4537b7c6731738147378729d8920`
- Repositorio de llama.cpp: no incluido en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
