# meepen/Gilt-30B-v2-NVFP4

## Resumen

Gilt-30B-v2-NVFP4 es la version cuantizada en NVFP4 del modelo multimodal meepen/Gilt-30B-v2, un modelo de 30.000 millones de parametros orientado a roleplay, escritura creativa y conversacion, con soporte de entrada imagen-texto. El autor, meepen, lo publica bajo licencia Apache 2.0 y con la arquitectura denominada muse_glimmer (Muse-Glimmer), que incluye un modo de razonamiento nativo y un tower de vision.

La relevancia de esta variante concreta reside en su formato de cuantizacion: pesos y activaciones en FP4 (esquema W4A4 con group size 16 y micro-escalas FP8 E4M3) mediante compressed-tensors y llm-compressor, pensado para aprovechar los tensor cores FP4 nativos de NVIDIA Blackwell (sm_100+, RTX 5090, RTX PRO 6000, B200, DGX Spark) en vLLM. Esto reduce el peso del repositorio a 23,4 GB, muy por debajo de lo que ocuparian los pesos en BF16 de un modelo de 30B.

El modelo esta etiquetado como "abliterated" y "uncensored", lo que implica que sus filtros de rechazo han sido atenuados deliberadamente; el pipeline declarado es image-text-to-text y los idiomas soportados son ingles, frances, italiano, japones, coreano y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (muse_glimmer / Muse-Glimmer) con tower de vision y adaptador de vision |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, group size 16, micro-escalas FP8 E4M3, compressed-tensors); capas de vision, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | Ingles, frances, italiano, japones, coreano y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La model card de esta variante no describe la arquitectura interna del modelo base ni su proceso de entrenamiento; remite a la model card de meepen/Gilt-30B-v2 para metodologia y benchmarks completos. Lo que si se documenta es el proceso de cuantizacion: todas las capas Linear del modelo de lenguaje (q/k/v/o, gate_proj, mlp.gate/up/down_proj) se cuantizaron con pesos FP4 por RTN y escalas de activacion globales calibradas con 64 muestras conversacionales de 512 tokens procedentes de HuggingFaceH4/ultrachat_200k, usando llm-compressor y el formato compressed-tensors.

Se mantuvieron en BF16 el tower de vision (vision_tower.*, vision_adapter.*, vision_projection), los embeddings (embed_tokens), las normas y la cabeza de salida (lm_head). La cuantizacion y la verificacion de tensores y escalas se realizaron sobre hardware AMD ROCm; el autor advierte de que la ejecucion real de los kernels FP4 en Blackwell (sm_100+) no ha sido probada por el uploader. El modelo base incorpora un modo de razonamiento nativo ("thinking") propio de Muse-Glimmer, con parser de razonamiento y de tool calling especificos (muse_glimmer).

## Capacidades

- Generacion de texto conversacional y de prosa creativa, con enfasis declarado en roleplay y escritura creativa.
- Modo de razonamiento nativo (thinking) de Muse-Glimmer; el autor recomienda mantenerlo activado.
- Entrada multimodal imagen-texto: el tower de vision y el adaptador se conservan en BF16, por lo que el modelo procesa imagenes ademas de texto.
- Soporte de tool calling / function calling mediante el parser muse_glimmer y la opcion --enable-auto-tool-choice de vLLM.
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Comportamiento "abliterated" y "uncensored": filtros de rechazo atenuados de forma deliberada.
- Compatible con endpoints y con el ecosistema compressed-tensors / vLLM.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado para conversaciones de personaje y prosa larga; con temperature 0.8, top_p 0.95 y min_p 0.05 (y repetition_penalty de 1.05 a 1.08 en sesiones muy largas) ofrece respuestas consistentes en sesiones extensas.
- Escritura creativa asistida: generacion y continuacion de relatos, dialogos y descripciones con registro literario, aprovechando el modo thinking para planificar tramas antes de redactar.
- Asistente multimodal de escritorio: al conservar el tower de vision en BF16, puede describir imagenes, extraer texto de capturas o comentar fotografias dentro de un flujo conversacional.
- Chat multilingue: atencion a usuarios en ingles, frances, italiano, japones, coreano y ruso sin cambiar de modelo, util en comunidades o productos internacionales.
- Agentes con herramientas: el soporte de tool calling via parser muse_glimmer permite integrarlo en flujos de agente que consultan APIs o ejecutan funciones, con vLLM como servidor compatible con OpenAI.
- Despliegue en hardware Blackwell: pensado para servirse con vLLM en RTX 5090, RTX PRO 6000, B200 o DGX Spark aprovechando los tensor cores FP4, con KV cache en FP8 (--kv-cache-dtype fp8) para reducir memoria.
- Exploracion de investigacion sobre cuantizacion FP4: util como referencia para estudiar el impacto de W4A4 con group size 16 en un modelo de 30B con componente de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite a la del modelo base (meepen/Gilt-30B-v2) para benchmarks y metodologia, pero esos datos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,4 GB en pesos NVFP4; a ello hay que sumar la KV cache (recomendada en FP8 con --kv-cache-dtype fp8) y los buffers de activacion. No se proporciona una cifra oficial de VRAM total.
- GPU recomendadas: NVIDIA Blackwell con tensor cores FP4 nativos (sm_100+): RTX 5090, RTX PRO 6000, B200 y DGX Spark. El autor indica que no ha probado la ejecucion en Blackwell.
- Cabe en GPU de consumo: si, en principio en RTX 5090 (Blackwell), que es el unico modelo de consumo con soporte FP4 nativo; en GPUs anteriores a Blackwell no se garantiza la ejecucion de los kernels NVFP4.
- Opciones de despliegue: vLLM es la via documentada (vllm serve con --reasoning-parser muse_glimmer, --enable-auto-tool-choice y --tool-call-parser muse_glimmer); tambien es compatible con transformers. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| meepen/Gilt-30B-v2-NVFP4 | 30B | No disponible | NVFP4 (W4A4) | Apache 2.0 | Variante cuantizada para Blackwell; multimodal; abliterated |
| meepen/Gilt-30B-v2 | 30B | No disponible | BF16 (base) | Apache 2.0 | Modelo base sin cuantizar; referencia para benchmarks |
| Otras alternativas de 30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

El unico comparable documentado es el propio modelo base meepen/Gilt-30B-v2, del que esta variante es una cuantizacion directa. No hay datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo conversacional y creativo, puede generar contenido factual incorrecto.
- Sesgos conocidos: no disponibles en la model card; el entrenamiento con datos conversacionales (ultrachat_200k en la calibracion) y el caracter "uncensored" implican sesgos no auditados.
- Restricciones de uso: licencia Apache 2.0, que permite uso comercial con atribucion; sin embargo, el etiquetado "abliterated" y "uncensored" implica que el modelo puede producir contenido que no pasaria filtros de seguridad estandar, lo que exige moderacion adicional en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los idiomas soportados son seis (en, fr, it, ja, ko, ru) y no se garantiza calidad fuera de ellos.
- Caveat de hardware: la cuantizacion se verifico en ROCm, pero la ejecucion de kernels FP4 en Blackwell (sm_100+) no ha sido probada por el autor; pueden aparecer problemas de carga en esas GPUs.
- Caveat de cuantizacion: al ser W4A4, puede haber perdida de calidad frente al modelo base en BF16; no se publican metricas de degradacion.
- Recuento de parametros no verificado: el tamano de 30B proviene del nombre del modelo, no de un recuento confirmado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Gilt-30B-v2-NVFP4
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
