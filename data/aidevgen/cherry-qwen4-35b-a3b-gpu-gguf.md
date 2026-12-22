# aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF

## Resumen
Cherry-Qwen4-35B-A3B-GPU-GGUF es una cuantización GGUF en dos shards derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen. Su particularidad es que, a diferencia de otras variantes del mismo autor orientadas a CPU (Mango y Durian), deja las tensiones densas siempre leídas en su cuantización original y rebaja un nivel k-quant todos los tensores de expertos enrutados de todas las capas MoE respecto al archivo UD-Q4_K_M original de Unsloth. El objetivo es maximizar la velocidad de inferencia en GPU reduciendo el tamaño del archivo.

La ficha declara que el modelo está "PROVEN / RECOMMENDED" para el perfil GPU max-speed, con una puerta de calidad laxa (pérdida admitida de 1-2 puntos de precisión) y no la puerta estricta de calidad exacta. Incluye un drafter head MTP opcional (1,69 GB) para decodificación especulativa y comandos listos para llama-server con backend CUDA.

El modelo está etiquetado como conversacional, en inglés, con licencia propia aidevgen-community-license-1.0 y 3.362 descargas en el momento de la consulta. El tamaño del repositorio es de 32,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; detalles finos de capas no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | A3B, es decir, 3B activos (según nomenclatura del modelo base) |
| Longitud de contexto | 8192 tokens en la configuración de referencia del autor (valor de `-c 8192`); máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF k-quant; expertos enrutados rebajados un nivel respecto a UD-Q4_K_M; drafter head MTP en Q5_K |
| Idiomas soportados | Inglés (en) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (2 shards) + drafter head GGUF opcional (mtphead-Qwen4-35B-A3B-Q5_K.gguf, 1,69 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantización lossy de Qwen4-35B-A3B, un transformer con arquitectura MoE de 35B parámetros totales y 3B activos por token. No se ha publicado información sobre el entrenamiento del modelo base en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación técnica de esta variante es la estrategia de cuantización selectiva: en lugar de recuantizar las tensiones densas siempre leídas (como hacen Mango y Durian), Cherry mantiene esas tensiones en su cuantización original y aplica un nivel k-quant adicional de reducción únicamente a los tensores de expertos enrutados en todas las capas MoE. El autor indica que un predecesor más estrecho ("lowbit", limitado a capas 28-39) lograba KL 0,0178 y same-top 94,94%, mientras que Cherry, al extender la rebaja a todas las capas de expertos, obtiene KL medio 0,0923 y same-top 89,45%, con ratio de perplejidad 0,9957. La variante admite decodificación especulativa mediante un drafter head MTP (multi-token prediction) con tipos `draft-mtp` y `ngram-mod`.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con un test de 300 preguntas).
- Inferencia acelerada mediante decodificación especulativa con drafter head MTP y n-gramas.
- Compatible con endpoints HTTP a través de llama-server (`--jinja`, `-np 1`).
- Soporte de caché de expertos configurable (`-cmoe`, `--moe-cache-mib`, `--moe-cache-cpu-share`) para ajustar el uso de VRAM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso
- Asistente conversacional local en GPU: el modelo puede servir chat multi-turno en inglés mediante llama-server con contexto de 8192 tokens, aprovechando la arquitectura MoE de 3B activos para mantener latencia baja.
- Prototipado y evaluación de cuantizaciones: útil para comparar el impacto de rebajar expertos enrutados frente a tensiones densas, con métricas publicadas de KL y same-top.
- Despliegue en estaciones de trabajo con una sola GPU consumer o profesional: el tamaño de 32,8 GB en dos shards y la caché de expertos configurable permiten ajustar el reparto VRAM/RAM.
- Servicio de generación de texto con API compatible con OpenAI: llama-server expone endpoints HTTP locales con `--jinja` y CORS restringido a localhost.
- Investigación sobre decodificación especulativa: el drafter head MTP y los parámetros `--spec-draft-n-max`, `--spec-draft-p-min` y `--spec-draft-n-ubatch` permiten medir ganancias de throughput.
- Benchmarking de calidad de cuantizaciones lossy: el test de 300 preguntas (97,0% frente al 96,0% del archivo original) sirve como referencia reproducible para validar variantes.

## Benchmarks y rendimiento

| Metrica | Cherry | Original (referencia) | Predecesor "lowbit" (capas 28-39) |
|---|---|---|---|
| KLD medio vs. original | 0,0923 | 0 | 0,0178 |
| Same-top-token | 89,45% | 100% | 94,94% |
| Ratio de perplejidad | 0,9957 | 1,0 | no disponible |
| Test de 300 preguntas | 97,0% | 96,0% | no disponible |
| Puerta estricta (KL <= 0,024, same-top >= 93%) | No supera | — | Supera |
| Puerta laxa (~0,10, 1-2 puntos de precisión) | Supera | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo ocupa 32,8 GB en dos shards GGUF, más 1,69 GB del drafter head MTP. El autor configura `--moe-cache-mib 7488` y `--moe-cache-cpu-share 0`, lo que sugiere un presupuesto de caché de expertos de aproximadamente 7,3 GiB en GPU.
- GPU recomendadas: no se especifican modelos concretos; el comando de referencia usa `-dev CUDA0` y `-ngl 99`, con la tensión `per_layer_token_embd.weight` en CPU (`-ot "per_layer_token_embd.weight=CPU"`).
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño del repo (32,8 GB) excede la VRAM de la mayoría de GPU consumer, por lo que el despliegue depende de la caché de expertos y del reparto con CPU.
- Opciones de despliegue: aidevgen engine v1.2.1 o superior (recomendado por el autor, necesario para `--mtp-override`), llama.cpp o ik_llama.cpp (eliminando `--mtp-override`), llama-server con backend CUDA o Vulkan (AMD/Intel).
- Latencia y throughput: el autor menciona una ganancia confirmada de +9,1% con el drafter head MTP en el perfil GPU; no se publican valores absolutos de tokens por segundo.
- Nota de compatibilidad: el drafter head se renombró de `mtp-Qwen4-35B-A3B-Q5_K.gguf` a `mtphead-Qwen4-35B-A3B-Q5_K.gguf` para evitar colisiones con la autodetección de sidecars de llama.cpp; el crash asociado se corrigió en aidevgen engine v1.2.2+.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estrategia de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry-Qwen4-35B-A3B-GPU-GGUF | 35B totales / 3B activos | 8192 (config. de referencia) | Expertos enrutados rebajados en todas las capas MoE; densas intactas | aidevgen-community-license-1.0 | Hugging Face |
| Mango-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Recuantiza tensiones densas siempre leídas (perfil CPU) | no disponible | Hugging Face |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | Recuantiza tensiones densas siempre leídas (perfil CPU) | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Pesos originales | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |

## Limitaciones y advertencias
- Cuantización lossy: el KLD medio de 0,0923 y el same-top de 89,45% no superan la puerta estricta de calidad (KL <= 0,024, same-top >= 93%); solo cumplen el presupuesto laxo de 1-2 puntos de precisión aprobado por el autor.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; el modelo está etiquetado como conversacional y en inglés.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está documentado.
- Licencia: aidevgen-community-license-1.0 (etiquetada como "other"); las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- Dependencia de motor: la decodificación especulativa con `--mtp-override` solo funciona en aidevgen engine v1.2.1+; en llama.cpp o ik_llama.cpp hay que eliminar ese flag.
- Problema conocido: en aidevgen engine v1.2.1 el sidecar antiguo `mtp-Qwen4-35B-A3B-Q5_K.gguf` podía provocar un crash al arrancar; se recomienda v1.2.2+ o borrar el archivo cacheado.
- Contexto limitado en la configuración publicada: `-c 8192`; no se documenta el máximo nativo del modelo base.
- Diferencia de rendimiento dependiente del modelo: `AIDEV_SPEC_PMIN_NEXT` perjudica a Cherry aunque ayude a Durian; no debe copiarse la configuración de Durian sin medir.

## Enlaces
- Hugging Face: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Durian: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
