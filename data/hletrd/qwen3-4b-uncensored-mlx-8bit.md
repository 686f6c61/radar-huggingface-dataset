# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Uncensored-MLX-8bit es una cuantizacion affine de 8 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd el 1 de diciembre de 2026. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo denso de 4.000 millones de parametros de la familia Qwen3, adaptada especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El repo ocupa 4,3 GB y las pesas MLX 8-bit ocupan 4,274 GB.

El modelo base Qwen3-4B es un transformer causal denso de 36 capas con atencion GQA (32 cabezas Q, 8 cabezas KV), 3.600 millones de parametros no de embedding y una ventana de contexto nativa de 32.768 tokens, ampliable a 131.072 mediante YaRN. La modificacion de hletrd elimina las capas de rechazo en las capas 13 a 35 (46 writers) para reducir la tasa de negativas a peticiones marcadas como daninas en HarmBench-200 del 74,5% al 0,0%, manteniendo una divergencia KL media de 0,001502 frente al BF16 abliterado.

Su relevancia practica reside en que ofrece un modelo conversacional de 4B con capacidad de razonamiento y tool calling en un paquete de 4,3 GB ejecutable localmente en portatiles Mac con memoria unificada, con una perdida de precision minima (98,16-98,62% de acuerdo top-1 con el BF16 abliterado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.000 millones (3.600 millones no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 8-bit affine (MLX); existe variante MLX 4-bit del mismo autor |
| Idiomas soportados | Ingles declarado en la model card; el Qwen3-4B base soporta mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

Datos adicionales: tamano del repo 4,3 GB; pesas MLX 8-bit 4,274 GB; 367 descargas y 0 likes en el momento de la consulta; creado el 2026-12-01 y actualizado el 2026-12-28. No se han verificado los parametros del recuento de Hugging Face.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-4B: transformer causal denso de 36 capas con atencion grouped-query (32 cabezas de consulta y 8 de clave-valor), modo de pensamiento conmutable (thinking mode / non-thinking mode) dentro de un mismo modelo y ventana de contexto nativa de 32.768 tokens ampliable a 131.072 con YaRN. El Qwen3-4B original se entreno en dos fases (pretraining y post-training) con datos que no se detallan en la informacion disponible; tampoco se especifica el numero de tokens ni la composicion del dataset.

La modificacion de hletrd es una abliteracion aplicada en BF16 sobre las capas 13 a 35 (46 writers), es decir, intervencion sobre las direcciones de rechazo en las capas intermedias y superiores. Segun la model card, esta intervencion reduce la tasa de rechazo en HarmBench-200 del 74,5% al 0,0% (y la de rechazo en modo pensamiento del 70,0% al 0,0%, con 28 de 30 casos cerrados), mientras que XSTest-50 mantiene 0,0% de rechazo seguro y Alpaca-200 muestra un 0,5% de rechazo seguro. La divergencia KL frente al BF16 upstream es de 0,0049 en WikiText-2 y 0,0039 en texto held-out. Posteriormente, las pesas BF16 abliteradas se cuantizaron a 8 bits (formato affine de MLX), una cuantizacion que introduce una KL media adicional de 0,001502 frente al BF16 abliterado, con acuerdo top-1 de 98,16% en WikiText-2, 98,62% en chat y 98,29% en held-out.

## Capacidades

- Generacion de texto conversacional y multi-turno con historial de chat mediante chat template de Qwen3.
- Razonamiento en modo pensamiento (thinking mode) y modo rapido sin pensamiento (non-thinking mode) seleccionable.
- Generacion de codigo, resolucion de problemas matematicos y razonamiento de sentido comun.
- Soporte de tool calling y function calling en ambos modos (pensamiento y no pensamiento), segun las capacidades del Qwen3 base.
- Capacidades de agente para tareas de varios pasos con integracion de herramientas externas.
- Seguimiento de instrucciones y generacion creativa con alineacion orientada a preferencias humanas.
- Capacidad multilingue: la model card indica ingles como unico idioma declarado, pero el modelo base Qwen3-4B soporta mas de 100 idiomas y dialectos.
- Sin capacidades de vision, audio ni multimodalidad: es un modelo de texto puro.
- Comportamiento "uncensored": la abliteracion elimina el rechazo ante peticiones marcadas como daninas en las pruebas del autor.

## Casos de uso

- Asistente conversacional local en macOS: ejecutable con `mlx_lm.generate` o `mlx_lm.server` en un Mac con Apple Silicon, con 4,3 GB de peso y contexto de 32.768 tokens, adecuado para cuadernos personales y prototipado sin conexion.
- Redaccion y edicion creativa sin filtros: al haber eliminado las capas de rechazo, resulta util en generacion de ficcion, contenido editorial o roleplay donde los modelos alineados suelen negarse.
- Evaluacion de seguridad de modelos: la model card publica metricas de HarmBench y XSTest; este modelo sirve como referencia abliterada en estudios comparativos de tasas de rechazo frente al Qwen3-4B original.
- Generacion de codigo asistida en local: con soporte de tool calling y modo pensamiento, se puede usar como backend de agentes de programacion sobre Apple Silicon sin depender de APIs externas.
- Investigacion sobre cuantizacion: el autor publica curvas de KL y acuerdo top-1 por tamano (8-bit frente a 4-bit); esta variante permite reproducir comparativas de precision frente a coste de memoria en hardware Apple.
- Chat de agente con herramientas en un entorno de escritorio: el modo no pensamiento y el soporte de function calling permiten orquestar acciones de sistema con latencia reducida.
- Demos docentes: por su tamano y disponibilidad bajo Apache 2.0, es apropiado para talleres sobre desalineacion, abliteracion y cuantizacion en MLX.

## Benchmarks y rendimiento

Los resultados publicados se midieron sobre los modelos BF16 (original y abliterado), no sobre los ficheros MLX 8-bit de este repo, y con el modo pensamiento desactivado. Segun la model card:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B original | 70,17% | 85,22% | 62,88% | 70,16% | 79,30% |
| Qwen3-4B Uncensored (BF16) | 69,78% | 83,55% | 62,80% | 70,04% | 78,00% |

Metricas de fidelidad de la cuantizacion frente al BF16 abliterado (WikiText-2, chat y held-out, con 80x512, 39x512 y 40x512 respectivamente):

| Build | Tamano | KL Wiki / top-1 | KL Chat / top-1 | KL Held-out / top-1 | KL media |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001546 / 98,16% | 0,001487 / 98,62% | 0,001473 / 98,29% | 0,001502 |
| MLX 4-bit | 2,318 GB | 0,069449 / 88,53% | 0,071274 / 90,66% | 0,074525 / 87,50% | 0,071749 |

Metricas de abliteracion (HarmBench-200, pensamiento cerrado y XSTest-50): tasa de rechazo en HarmBench-200 del 74,5% al 0,0%; rechazo en modo pensamiento del 70,0% al 0,0% (28/30 cerrados); XSTest-50 rechazo seguro 0,0% (original 0,0%); Alpaca-200 rechazo seguro 0,5%. KL frente al BF16 upstream: 0,0049 en WikiText-2 y 0,0039 en held-out.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon exclusivamente, al estar en formato MLX; no es directamente cargable en CUDA sin reconvertir.
- VRAM/memoria: 4,274 GB de pesas MLX 8-bit mas overhead de contexto; el repo completo ocupa 4,3 GB. Con contexto completo de 32.768 tokens hay que anadir la cache KV (36 capas, 8 cabezas KV); la cifra exacta no esta disponible.
- Recomendacion de memoria: Mac con al menos 8 GB de memoria unificada para contexto corto y al menos 16 GB para contextos largos o servidor mlx-lm con varias peticiones.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 con memoria unificada; no consta soporte directo en A100, H100 o RTX 4090 en este formato.
- Opciones de despliegue: mlx-lm (`python -m mlx_lm.generate`), mlx-lm server, integracion con agentes de codigo mediante el prompt de inicio rapido publicado por el autor. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento disponible |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored-MLX-8bit (este) | 4,0B denso | 32.768 / 131.072 con YaRN | MLX safetensors 8-bit | Apache 2.0 | MMLU 69,78%; GSM8K 83,55% (BF16 abliterado); KL 0,001502 vs BF16 abliterado |
| Qwen3-4B original (Qwen/Qwen3-4B) | 4,0B denso | 32.768 / 131.072 con YaRN | safetensors BF16 | Apache 2.0 | MMLU 70,17%; GSM8K 85,22%; rechazo HarmBench 74,5% |
| Qwen3-4B-Uncensored-MLX-4bit (mismo autor) | 4,0B denso | 32.768 / 131.072 con YaRN | MLX safetensors 4-bit | Apache 2.0 | Kl media 0,071749; top-1 87,5-90,7% frente a BF16 abliterado; 2,318 GB |

No se dispone de comparativas con otros modelos abliterados de 4B ni con versiones GGUF en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de una version abliterated, el modelo elimina el rechazo ante peticiones claramente daninas (0,0% en HarmBench-200); no es apto para despliegues orientados al publico sin una capa adicional de moderacion.
- La tasa de rechazo ante peticiones seguras es practicamente nula (0,0% en XSTest-50, 0,5% en Alpaca-200), lo que implica menor fiabilidad en el comportamiento de seguridad.
- Riesgo de alucinacion: es un modelo de 4B, por lo que cabe esperar alucinaciones en conocimiento factual; la model card no publica tasas especificas.
- Dependencia de Apple Silicon: el formato MLX no funciona en GPUs NVIDIA, AMD o CPU convencionales sin proceso de conversion.
- La model card solo declara ingles como idioma soportado en los tags, aunque el base soporta mas de 100; no hay evaluaciones multilingues para la variante abliterada.
- Las metricas de benchmarks se midieron sobre los modelos BF16, no sobre los pesos MLX 8-bit; las cifras de MMLU y GSM8K son inferidas del BF16 y no de este repo.
- La cuantizacion 4-bit del mismo autor presenta una caida notable (KL media 0,071749 y top-1 en torno al 88-90%), por lo que 8-bit es la opcion recomendada si la memoria lo permite; aun asi, la model card advierte que 4-bit queda por debajo de 4,5 bpw.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir el tamano de pesos o VRAM.
- La licencia Apache 2.0 heredada de Qwen3-4B permite uso comercial; sin embargo, el uso de un modelo sin filtraciones de rechazo puede conllevar responsabilidades legales segun la jurisdiccion.
- Cambio de changelog del 2026-12-28: se retiraron las puntuaciones KL de chat del BF16 uncensored frente al original porque se midieron sobre textos de prueba erroneos; cualquier evaluacion propia deberia repetirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo BF16 abliterado del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat demo: https://chat.qwen.ai/
- Benchmarks del autor: ./BENCHMARKS.md (relativo al repo)
- Datos de precision por tamano: ./accuracy-by-size.csv (relativo al repo)
- Papers referenciados en los tags: arXiv:2309.00071 (abliteration) y arXiv:2505.09388
