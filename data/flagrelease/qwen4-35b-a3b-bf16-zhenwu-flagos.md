# FlagRelease/Qwen4-35B-A3B-BF16-zhenwu-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo de codigo abierto desarrollado por Alibaba Qwen. Acepta entradas de texto, imagen y video, activa aproximadamente 3.000 millones de parametros por pasada de inferencia y soporta de forma nativa una ventana de contexto de 1 millon de tokens. Su arquitectura hibrida combina atencion lineal y atencion dispersa (sparse attention), disenada para flujos de trabajo de agentes de horizonte largo y tareas especializadas. Se distribuye bajo licencia Apache 2.0 con pesos abiertos.

La ficha que nos ocupa corresponde al paquete **FlagRelease/Qwen4-35B-A3B-BF16-zhenwu-FlagOS**, una adaptacion cross-chip publicada por la comunidad Zhongzhi FlagOS. Esta build BF16 forma parte de un conjunto de 11 variantes de despliegue para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar), con cuantizaciones que van de 16 bits a 4 bits (W4A16 para Iluvatar MR100, W8A8 para AMD, W4A8 para CPU ARM de Mac). El objetivo es extender la cobertura de despliegue desde centros de datos hasta endpoints personales.

El paquete incluye una imagen de contenedor FlagOS-Zhenwu lista para usar, scripts de inferencia con parametros preconfigurados y una validacion de consistencia frente a vLLM 0.32 nativo sobre los mismos pesos. Es relevante porque demuestra la portabilidad del modelo a hardware no NVIDIA (en este caso, PPU T-Head) manteniendo resultados de benchmark practicamente identicos a la referencia nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal + atencion dispersa (sparse attention) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | ~3B por inferencia (denominacion comercial 35B-A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativo); 32.768 en la configuracion de despliegue de esta build |
| Tipos de cuantizacion | BF16 (esta build); el ecosistema FlagOS incluye W4A16, W8A8 y W4A8 en otras variantes |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (31 shards, 106 GB, BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con atencion hibrida: combina capas de atencion lineal con capas de atencion dispersa, lo que reduce el coste computacional en secuencias muy largas y habilita la ventana de 1M tokens. Solo se activan unos 3.000 millones de parametros por token generado, lo que abarata la inferencia frente a un modelo denso del mismo tamano total. Es nativamente multimodal, con codificadores para imagen y video integrados en el pipeline de entrada.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada. La model card de esta build se centra en el proceso de adaptacion cross-chip (FlagOS) y en la validacion de consistencia, no en el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de modo de razonamiento extendido (etiquetas think segun la convencion de la familia Qwen).
- Razonamiento matematico y resolucion de problemas cuantitativos (Math_500 ~91).
- Razonamiento cientifico de nivel experto (GPQA Diamond ~82.8).
- Comprension de imagen y video (entrada multimodal nativa); MmStar ~78.5 y MMBench-en ~91.8 en la referencia nativa.
- Ingenieria de software y tareas de codigo de horizonte largo (DeepSWE v1.1: 61.8).
- Automatizacion de tareas y flujos de agente (AutomationBench-AA: 57.9).
- Soporte de contexto ultra-largo (hasta 1M tokens), adecuado para analisis de documentos extensos y bases de conocimiento.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos de la model card.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque en agentes lo sugiere.

## Casos de uso

- Analisis de documentos largos: con hasta 1M tokens de contexto nativo, el modelo puede procesar contratos, expedientes o informes completos sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Bases de conocimiento empresariales: la combinacion de contexto largo y capacidades multimodales permite indexar y consultar documentacion con imagenes y tablas escaneadas dentro de un mismo pipeline.
- Agentes de automatizacion de tareas: su puntuacion en AutomationBench-AA (57.9) lo hace adecuado para orquestar flujos multi-paso con herramientas externas en entornos de back-office.
- Asistencia en ingenieria de software: con 61.8 en DeepSWE v1.1, puede integrarse en revisiones de codigo, generacion de parches y tareas de refactorizacion sobre repositorios extensos que caben en contexto.
- Analisis de video y supervision industrial: la entrada de video nativa permite describir escenas, extraer eventos y generar informes automaticos sobre grabaciones.
- Despliegue en hardware no NVIDIA: esta build FlagOS permite ejecutar el modelo en PPU T-Head u otras aceleradoras domesticas, util para organizaciones con infraestructura no CUDA o requisitos de soberania tecnologica.
- Despliegue en el borde o endpoints personales: las variantes W4A8 para CPU ARM de Mac y W4A16 amplian el alcance a equipos de sobremesa y portatiles.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados el 2026-12-01 con evalscope 1.11.1, servicio en modo grafo, 32 concurrentes, temperatura 1.0, top_k 20, top_p 0.95, max_tokens 32000, 0 errores):

| Metrica | Qwen4-35B-A3B-Nvidia-Origin (vLLM 0.32) | Qwen4-35B-A3B-Zhenwu-FlagOS (esta build) |
|---|---|---|
| Math_500 | 90.98 | 91.8 |
| GPQA_Diamond | 82.65 | 82.8 |
| MMBench_en | 91.8 | En evaluacion |
| MmStar | 78.53 | En evaluacion |

Segun la model card, el modelo supera a Qwen3.8-Flash-Next en DeepSWE v1.1 (61.8) y AutomationBench-AA (57.9), y vence a Qwen3.8-27B e Inkling2 Mini en la mayoria de benchmarks evaluados. No se han publicado en la informacion disponible resultados detallados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: el conjunto de pesos ocupa 106 GB (105,84 GiB) en 31 shards; se necesita al menos ese espacio mas margen para KV cache y activaciones. La configuracion de referencia usa 2 aceleradores de 96 GB (T-Head PPU-ZW810E) con tensor-parallel-size 2.
- GPU recomendadas: 2x PPU T-Head ZW810E (96 GB) para esta build; en NVIDIA, el equivalente seria 2x H100 80 GB o 2x A100 80 GB en BF16, o bien GPUs con mayor memoria por tarjeta.
- GPU de consumo: BF16 no cabe en una sola GPU consumer. Las variantes cuantizadas del ecosistema FlagOS (W4A16, W8A8, W4A8) reducen el requisito y habilitan Mac ARM y aceleradoras de menor memoria.
- Opciones de despliegue: vLLM 0.32 con vllm-plugin-FL y FlagGems (stack FlagOS), imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:v0.32.0-thead-ci-qwen4-35b-a3b-zhenwu-20261204`; vLLM nativo como referencia; llama.cpp/Ollama no confirmados para esta build.
- Latencia y throughput: no disponibles de forma explicita; la evaluacion se realizo con 32 concurrentes y max-num-batched-tokens 8192, sin reportar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / ~3B activos | 1M tokens | DeepSWE 61.8; AutomationBench 57.9; Math_500 ~91 | Apache 2.0 | Pesos abiertos (HF, ModelScope) |
| Qwen3.8-Flash-Next | No disponible | No disponible | Superado por Qwen4-35B-A3B en DeepSWE y AutomationBench | No disponible | No disponible |
| Qwen3.8-27B | 27B (denso, segun denominacion) | No disponible | Inferior en la mayoria de benchmarks evaluados | No disponible | No disponible |
| Inkling2 Mini | No disponible | No disponible | Inferior en la mayoria de benchmarks evaluados | No disponible | No disponible |

Los datos comparativos provienen unicamente de las afirmaciones de la model card; no se dispone de cifras independientes para los modelos alternativos.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto de despliegue: aunque el modelo soporta 1M tokens nativo, la configuracion de referencia de esta build limita `--max-model-len` a 32768; usar la ventana completa exige ajustar parametros y disponer de memoria suficiente para el KV cache.
- Riesgo de alucinacion: inherente a los modelos generativos, especialmente en tareas de codigo y automatizacion donde los errores pueden propagarse en flujos multi-paso.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad en la informacion disponible.
- Madurez del paquete: la build FlagOS depende de componentes en desarrollo (`vllm-plugin-FL 0.5.0-dev`, `FlagGems 5.5.0.dev0`), lo que implica riesgo de inestabilidad en produccion.
- Resultados parciales: MMBench_en y MmStar figuran como "Evaluating" en esta build; la validacion multimodal esta incompleta.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes del stack FlagOS por separado.
- Adopcion: 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es aun incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-zhenwu-FlagOS
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:v0.32.0-thead-ci-qwen4-35b-a3b-zhenwu-20261204` (digest sha256:ce29eb50eb7ed94b4c030e1cceb6354dd28dfc1e33176fdd286965808742cbc2)
- ModelScope: entradas FlagRelease (URL especifica no disponible en la informacion proporcionada)
- Paper, blog o repositorio del modelo base Qwen4-35B-A3B: no disponibles en la informacion proporcionada.
