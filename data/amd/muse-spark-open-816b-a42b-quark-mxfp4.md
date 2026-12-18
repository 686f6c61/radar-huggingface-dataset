# amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4

## Resumen

Muse-Spark-Open-816B-A42B-Quark-MXFP4 es un checkpoint cuantizado por AMD del modelo multimodal Muse-Spark-Open-816B-A42B, desarrollado originalmente por meta-models. Se trata de un modelo de tipo MoE (Mixture of Experts) con 816.000 millones de parametros totales y 42.000 millones de parametros activos, disenado para generacion condicional multimodal con entradas de texto, imagen, video y audio, y salida exclusivamente de texto.

La relevancia de esta version concreta radica en la cuantizacion: AMD ha aplicado su herramienta AMD-Quark (v0.12) para cuantizar los expertos enrutados del MoE a OCP MXFP4 (pesos estaticos y activaciones dinamicas), manteniendo el resto de capas en bf16. Esto reduce el tamano del checkpoint a aproximadamente 1 TB (1014 GB en el repositorio) y lo hace desplegable en GPUs AMD Instinct MI350/MI355 con motores de inferencia como SGLang y vLLM sobre ROCm.

El modelo esta pensado para despliegues de alta capacidad en infraestructura AMD, con soporte de razonamiento (reasoning parser), tool calling y decodificacion especulativa mediante un modelo draft (DFlash V2). Su licencia es la muse-model-license, de tipo "other", por lo que conviene revisar los terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseSparkForConditionalGeneration (MoE multimodal) |
| Parametros totales | 816B (435.489.473.024 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 42B |
| Longitud de contexto | no disponible (receta vLLM limita a 32.768 tokens en serving) |
| Tipos de cuantizacion | OCP MXFP4 (pesos estaticos y activaciones dinamicas en expertos MoE); resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | muse-model-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es MuseSparkForConditionalGeneration, un transformer de tipo Mixture of Experts con 816B de parametros totales y 42B activos por token. El modelo es multimodal: acepta texto, imagen, video y audio como entrada y genera texto. La cuantizacion aplicada por AMD afecta exclusivamente a los expertos enrutados del MoE (capas 1 a 60, excluyendo la capa 0 y la 61), que se convierten a OCP MXFP4 con pesos estaticos y activaciones dinamicas. El resto de componentes (atencion, proyecciones de gate, pre/post expert proj, vision, audio y lm_head) permanecen en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona soporte de decodificacion especulativa mediante DFlash V2 con un modelo draft dedicado (RadixArk/Muse-Spark-Open-DFlash2), asi como parsers especificos de razonamiento y tool calling (`--reasoning-parser muse`, `--tool-call-parser muse`).

## Capacidades

- Generacion de texto condicional multimodal: entradas de texto, imagen, video y audio.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`: high, etc.) y parser de razonamiento dedicado.
- Tool calling / function calling con parser especifico (`muse`).
- Soporte de agentes y razonamiento multi-paso (implicito por el soporte de tool calling y reasoning parser).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con modelo draft DFlash V2 para baja latencia.
- Capacidad de vision y audio integrada en el mismo checkpoint (aunque la receta vLLM usa `--language-model-only` para servir solo el camino de texto).

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo puede procesar conversaciones multi-turno con imagenes o audio adjuntos (capturas, grabaciones) y responder en texto, aprovechando su naturaleza multimodal y el soporte de tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: con tool calling y parser dedicado, puede integrarse en pipelines de CI/CD para generar parches, revisar codigo o invocar herramientas de build y test.
- Analisis de video y audio a gran escala: al aceptar video y audio como entrada, es adecuado para transcripcion, resumen y extraccion de informacion en archivos multimedia, siempre que se despliegue en infraestructura MI350/MI355.
- Agentes autonomos multi-paso: el modo de razonamiento configurable y el soporte de tool calling permiten construir agentes que planifican, invocan herramientas y verifican resultados en tareas complejas.
- Asistentes de investigacion con contexto largo: la receta vLLM admite hasta 32.768 tokens de contexto en serving, suficiente para documentos extensos y conversaciones largas.
- Servicio de inferencia de baja latencia: con la receta SGLang (TP4 + EP4, AITER attention, FlyDSL MoE y decodificacion especulativa DFlash V2) se orienta a cargas interactivas donde la latencia importa.
- Procesamiento de documentos con imagenes: extraccion de informacion de PDFs escaneados, formularios o capturas mediante la entrada de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1014 GB en safetensors; en inferencia con MXFP4 y el resto en bf16 se requiere un despliegue multi-GPU. Las recetas oficiales usan TP4 (SGLang) o TP8 (vLLM) sobre AMD Instinct MI355X.
- GPU recomendadas: AMD Instinct MI350 / MI355 (microarquitectura soportada segun la model card). No hay soporte declarado para GPUs NVIDIA ni consumer.
- GPU consumer: no cabe en GPUs consumer; el modelo requiere infraestructura de centro de datos AMD.
- Opciones de despliegue: SGLang (ROCm, imagen `lmsysorg/sglang-rocm:muse-spark-open`) y vLLM (ROCm, imagen `vllm/vllm-openai-rocm:muse-spark-open`). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La receta SGLang esta optimizada para baja latencia con decodificacion especulativa DFlash V2 (8 tokens draft); la receta vLLM usa chunked prefill, `max-num-seqs 128`, `max-num-batched-tokens 8192` y `max-model-len 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Spark-Open-816B-A42B-Quark-MXFP4 (este) | 816B totales / 42B activos | no disponible (32.768 en serving vLLM) | muse-model-license | Hugging Face, ROCm (MI350/MI355) |
| Muse-Spark-Open-816B-A42B (base, bf16) | 816B totales / 42B activos | no disponible | muse-model-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo LLM de gran escala, puede generar contenido incorrecto, especialmente en tareas de razonamiento o con entradas multimodales ambiguas.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto maximo en serving vLLM se limita a 32.768 tokens.
- Restricciones de licencia: la licencia es muse-model-license (tipo "other"); es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- Hardware restringido: solo soportado en AMD MI350/MI355 sobre Linux; no hay recetas para NVIDIA ni para GPUs consumer.
- La cuantizacion MXFP4 solo afecta a los expertos MoE (capas 1-60); el resto permanece en bf16, por lo que el ahorro de memoria es parcial.
- El despliegue requiere configuracion especifica (variables de entorno ROCm, backends AITER/FlyDSL, parsers muse) y no es plug-and-play.
- La receta vLLM usa `--language-model-only`, por lo que el camino multimodal completo puede no estar disponible en esa configuracion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- AMD-Quark: https://quark.docs.amd.com/latest/index.html
- SGLang cookbook (Muse-Spark-Open): https://lmsysorg.mintlify.app/cookbook/autoregressive/Meta/MuseSparkOpen
- vLLM recipe: https://recipes.vllm.ai/meta-models/Muse-Spark-Open-816B-A42B
- Anuncio de soporte AMD en SGLang: https://www.lmsys.org/blog/2026-10-15-meta-muse-spark-open#amd-support
- Modelo draft DFlash V2: https://huggingface.co/RadixArk/Muse-Spark-Open-DFlash2
