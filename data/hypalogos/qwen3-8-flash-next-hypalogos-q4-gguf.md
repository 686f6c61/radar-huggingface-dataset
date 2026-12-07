# hypalogos/Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF

## Resumen

Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF es una cuantización de 4 bits del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario hypalogos y optimizada específicamente para su propio motor de inferencia (Hypalogos Inference Engine). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 48 capas, 512 expertos enrutados por capa (10 activos por token) más un experto compartido, e incorpora capas de atención, gated-delta-net (GDN) e hiperconexiones. Con 176.943.899.520 parámetros totales, el objetivo de esta ficha es ofrecer una versión de 4 bits que reduzca el peso en memoria y el ancho de banda de lectura por token sin degradar significativamente la calidad frente al modelo en BF16.

La motivación declarada por el autor es el trabajo con agentes de código y contextos largos: los expertos enrutados suponen aproximadamente el 90% de los pesos pero solo se leen 10 de 512 por capa y token, mientras que las partes densas (atención, GDN, experto compartido, hiperconexiones) se leen en cada token y acumulan error a lo largo de las 48 capas. Por eso la receta aplica cuantización agresiva a las proyecciones descendentes de los expertos (IQ4_NL) y mantiene las partes densas en Q8_0. El resultado declara 72,6 GB de pesos en GPU frente a los 81,9 GB de la receta UD-Q4_K_XL de Unsloth, con una divergencia KL frente a BF16 ligeramente superior (0,107 frente a 0,099 a 2K de contexto).

Es relevante ahora porque permite ejecutar un modelo MoE de casi 177.000 millones de parámetros en máquinas de tres o cuatro GPU de 32 GB, manteniendo todos los expertos residentes en memoria, algo que la cuantización de referencia no consigue con la misma holgura. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, 512 expertos enrutados por capa (10 activos), experto compartido, hiperconexiones, capas GDN y atención |
| Parametros totales | 176.943.899.520 |
| Parametros activos | 10 de 512 expertos enrutados por capa más experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | No disponible (la model card evalúa hasta 16K tokens, pero no declara la ventana máxima) |
| Tipos de cuantizacion | Q4_K, IQ4_NL, Q6_K, Q8_0, F32, BF16 (mezcla por familia de tensores) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF en tres partes (00001-of-00003 a 00003-of-00003) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas. Cada capa contiene 512 expertos enrutados de los que se activan 10 por token, además de un experto compartido que se ejecuta siempre. La arquitectura incorpora hiperconexiones (mezclas `hc_*_down` y `hc_*_up`), capas gated-delta-net con compuertas de decaimiento y beta (`ssm_alpha`, `ssm_beta`), proyecciones de atención y un mecanismo de atención dispersa con proyecciones de indexación. También incluye proyecciones n-grama (`ple_key`, `ple_value`) y una tabla de embeddings n-grama por capa (`per_layer_token_embd`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La model card de esta cuantización se centra exclusivamente en el proceso de cuantización: parte de los pesos BF16 de Unsloth, usa la matriz de importancia de Unsloth y la misma compilación de `llama-quantize`. La innovación técnica destacable es la asignación diferenciada de precisión: los expertos enrutados usan Q4_K en gate y up e IQ4_NL en down, mientras que atención, GDN, experto compartido, hiperconexiones y proyecciones n-grama se mantienen en Q8_0, el cabezal de salida en Q6_K y las compuertas GDN, routers, inyecciones de hiperconexión, convoluciones y normas en F32. Las proyecciones del indexador de atención dispersa se conservan en BF16. El autor midió que la precisión extra por capa de Unsloth no aportaba mejora medible (la divergencia KL no cambiaba hasta el tercer decimal) y que la precisión densa sí era determinante: aplicar el mix Q4_K_M estándar de llama.cpp a las partes densas duplicaba la divergencia KL, y Q6_K recuperaba cerca del 90% de esa brecha mientras Q8_0 la cerraba por completo.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline declarado `text-generation`.
- Razonamiento multi-paso y agentes: la receta está construida y medida sobre transcripciones de agentes de código con llamadas a herramientas, diffs y documentos de diseño.
- Generación y edición de código, incluyendo tareas de agente sobre repositorios.
- Contexto largo: se evalúa hasta 16K tokens y el diseño busca sostener sesiones de agente prolongadas.
- Mezcla de expertos con enrutamiento disperso, lo que permite capacidad total alta con activación reducida por token.
- Soporte de decodificación especulativa mediante un drafter externo (MTP), no incluido en este repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no se detalla explícitamente en la model card, aunque el perfil de uso (agentes) lo sugiere.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo está calibrado sobre transcripciones de agente con llamadas a herramientas y diffs reales, por lo que es adecuado para tareas de resolución de incidencias, refactorización y generación de parches en un repositorio, manteniendo 16K tokens de contexto activo.
- Asistentes de programación en IDE: con 72,6 GB de pesos en GPU y un ancho de banda de lectura de 6,00 GB por token generado, encaja en estaciones de trabajo con tres o cuatro GPU de 32 GB para autocompletado y explicación de código con contexto de archivo completo.
- Análisis de repositorios y documentación técnica: la ventana de 16K evaluada permite procesar documentos de diseño y ficheros fuente completos en una sola pasada, con cuantización densa en Q8_0 que preserva la fidelidad en las capas que más error acumulan.
- Despliegue en infraestructura de gama media: al reducir 9,2 GB frente a UD-Q4_K_XL, permite servir el modelo con todos los expertos residentes en tres GPU de 32 GB, lo que abarata el coste por instancia frente a configuraciones de cuatro GPU.
- Pipelines de CI/CD con revisión automática: integrable mediante el motor Hypalogos o runtimes compatibles con GGUF para tareas de revisión de código, generación de tests y resumen de cambios en pull requests.
- Investigación sobre cuantización: el repositorio incluye la receta (`recipe/Hypalogos-Q4.txt`, `recipe/BUILD.md`) y la procedencia (`PROVENANCE.md`), lo que lo convierte en un caso reproducible para estudiar el impacto de la precisión por familia de tensores en modelos MoE.
- Sesiones conversacionales largas: el diseño prioriza contextos extensos con degradación controlada (divergencia KL de 0,384 a 16K frente a 0,107 a 2K), adecuado para atención al cliente o asistentes con historial prolongado.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de calidad de cuantización medidas con `llama-perplexity --kl-divergence` frente a los logits del modelo BF16. La evaluación usa dos textos construidos a partir de un repositorio de software: uno corto (transcripciones de agente, código fuente y documentos de diseño, puntuados en posiciones 1.024-2.047 de fragmentos de 2.048 tokens) y uno largo (transcripciones completas de 16K tokens, puntuadas en posiciones 8.192-16.383), con 65.536 tokens puntuados en cada caso.

| Receta | GB en GPU | GB por token | KLD 2K (sanos) | Top-1 2K | KLD 16K (sanos) | Top-1 16K |
|---|---|---|---|---|---|---|
| UD-Q4_K_XL (Unsloth) | 81,85 | 6,34 | 0,099 (0,086) | 88,8% | 0,373 (0,350) | 80,6% |
| UD con downs IQ4_NL | 75,09 | 6,21 | 0,100 | no disponible | no disponible | no disponible |
| Hypalogos Q4 (este) | 72,6 | 6,00 | 0,107 (0,095) | 88,2% | 0,384 (0,355) | 79,9% |

El autor declara que esta cuantización queda dentro del 8% (contexto corto) y del 3% (contexto largo) de la divergencia KL de UD-Q4_K_XL frente a BF16, siendo 9,2 GB más pequeña en GPU y un 5% más ligera de leer por token. La tabla de recetas intermedias aparece truncada en la información disponible, por lo que no se pueden reproducir todos los candidatos evaluados.

## Requisitos de hardware

- VRAM estimada: 72,6 GB de pesos en GPU, más aproximadamente 29 GB (embedding de tokens y tabla n-grama) que el runtime puede mantener en RAM del sistema.
- GPU recomendadas: tres o cuatro GPU de 32 GB permiten ejecutar el modelo con todos los expertos residentes; el autor menciona explícitamente una máquina de cuatro GPU con tarjetas de 32 GB como escenario donde los 9 GB ahorrados se destinan a sesiones.
- GPU de consumo: no cabe en una única GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) ni en dos, dado el tamaño de los pesos.
- Opciones de despliegue: el autor lo construye y mide para el Hypalogos Inference Engine; al ser GGUF, es compatible con runtimes que soporten los tipos Q4_K, IQ4_NL, Q6_K, Q8_0, F32 y BF16, como llama.cpp y derivados. No se confirma compatibilidad con vLLM o TGI.
- Decodificación especulativa: requiere un drafter externo, el MTP `mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf` de Unsloth (2,8 GB), que debe guardarse en la misma carpeta que el modelo.
- Latencia y throughput: no se publican cifras absolutas; solo se indica que la lectura por token generado es de 6,00 GB frente a 6,34 GB de la alternativa, un 5% menos.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | KLD 2K / 16K | GB en GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hypalogos Q4 (este) | 176,9 B (MoE) | No disponible (evaluado a 16K) | 0,107 / 0,384 | 72,6 | qwen-community-1.0 | GGUF en Hugging Face |
| UD-Q4_K_XL de Unsloth (mismo base) | 176,9 B (MoE) | No disponible | 0,099 / 0,373 | 81,85 | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen3.8-Flash-Next en BF16 | 176,9 B (MoE) | No disponible | referencia | no disponible | qwen-community-1.0 | Pesos originales en Hugging Face |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que no se dispone de datos de benchmarks de tareas que permitan contrastarlo con modelos de otras familias. No se dispone de información sobre alternativas de tamaño o categoría comparable con la que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia qwen-community-1.0 puede exigir una licencia adicional de Qwen para uso comercial; el autor lo advierte explícitamente en la model card.
- La cuantización introduce degradación medible: la divergencia KL frente a BF16 es de 0,107 a 2K y 0,384 a 16K, y la concordancia Top-1 cae del 88,2% al 79,9% al pasar de contexto corto a largo.
- El modelo está calibrado y medido sobre un perfil concreto (agentes de código y contextos largos); su comportamiento en otros dominios no está evaluado.
- La evaluación excluye los fragmentos donde la tokenización de llama.cpp puntúa los marcadores de chat como texto plano ("fragmentos sanos"), lo que puede ocultar degradación en conversaciones reales.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- El drafter para decodificación especulativa no está incluido y debe descargarse por separado; sin él se pierde la aceleración asociada.
- El repositorio está dividido en tres ficheros GGUF que deben descargarse en la misma carpeta; apuntar el runtime solo al primero.
- El soporte en runtimes distintos del Hypalogos Inference Engine no está verificado por el autor, especialmente para los tipos IQ4_NL y las proyecciones BF16 del indexador.
- El modelo ocupa 72,6 GB en GPU más unos 29 GB en RAM del sistema, lo que descarta su despliegue en hardware de consumo.
- No hay resultados publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento más allá de la fidelidad de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hypalogos/Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia Hypalogos: https://hypalogos.ai
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Drafter MTP para decodificación especulativa: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/766911a6b7369840a91dbcd95f9f997acaab6cd6/MTP/mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf
