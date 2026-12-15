# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF es una cuantizacion de 4 bits del modelo multimodal Ornith-1.5-35B-A3B (ornith-ai), distribuida por el usuario kingjones777 en formato GGUF y orientada especificamente a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). Se trata de un modelo base de tipo mixture-of-experts con 35.505.251.456 parametros totales y 3.000 millones de parametros activos (la nomenclatura A3B indica MoE de 3B activos), con capacidad image-text-to-text y soporte de razonamiento con etiquetas think.

La relevancia de esta publicacion es doble. Por un lado, ofrece una cuantizacion optimizada para velocidad en GPUs integradas AMD, con tipos de tensor FP4/FP8 nativos (ROCmFP4/ROCmFPX) que no existen en llama.cpp mainline, lo que exige un fork especifico (ROCmFPX) o el motor Super顏Roc. Por otro lado, el autor documenta de forma inusual la verificacion byte a byte de los pesos de entrada y salida (token embeddings y output head en Q6_K), algo que otras cuantizaciones publicas del mismo modelo no garantizan.

El modelo esta pensado para despliegue local en equipos con memoria unificada grande (128 GB), no para servidores GPU convencionales. Incluye el proyector de vision (mmproj) y un drafter MTP embebido en los pesos base para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (configurado y verificado en Super Roc) |
| Tipos de cuantizacion | GGUF ftype 104 (Q4_0_ROCMFP4_FAST_COHERENT), ~4,34 BPW; token embeddings y output head en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 20,2 GB); proyector de vision mmproj en BF16 (902.822.016 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35,5B parametros totales y 3B activos, segun la nomenclatura A3B. La model card de la cuantizacion menciona el campo `qwen35moe.nextn_predict_layers = 1` y tensores `blk.40.nextn.*`, lo que indica que el modelo base pertenece a la familia Qwen3.5 MoE y que incorpora una capa de prediccion anticipada (MTP, multi-token prediction) dentro de los pesos base, con 753 tensores en total. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion: usa tipos de tensor FP4/FP8 nativos de AMD (Q4_0_ROCMFP4_* y Q*_0_ROCMFPX*) implementados en el fork ROCmFPX de llama.cpp, con un layout de escala unica y proteccion del head de salida (output.weight en Q6_K, no en 4 bits). El autor verifica que `tie_word_embeddings` es false, por lo que el head de salida es un tensor independiente y la proteccion de precision es efectiva. Ademas, el modelo soporta decodificacion especulativa MTP con el drafter embebido (`--spec-type draft-mtp --spec-draft-ngl 999`, sin `--model-draft`).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Capacidades multimodales image-text-to-text: el repo incluye el proyector de vision mmproj en BF16 y el autor reporta "Vision: pass" en sus pruebas.
- Razonamiento con modo thinking activable por peticion (`chat_template_kwargs.enable_thinking`); en el comando de ejemplo se desactiva con `--think off`.
- Soporte de tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en automaticos.
- Generacion de codigo: el autor mide 75,3 tok/s en prompts de codigo.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Decodificacion especulativa MTP integrada en los pesos base (aunque medida como perdida neta en este hardware).

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada con contexto de 131.072 tokens y genera a ~62-75 tok/s, adecuado para uso interactivo de un solo usuario con privacidad total de datos.
- Analisis de imagenes y documentos con texto: al ser image-text-to-text con proyector de vision incluido, permite extraer informacion de capturas, diagramas o documentos escaneados en flujos locales sin enviar datos a la nube.
- Generacion de codigo asistida en IDE local: con 75,3 tok/s en prompts de codigo y soporte de tool calling, puede integrarse en asistentes de programacion que necesiten ejecutar herramientas locales (lectura de ficheros, ejecucion de tests) sin depender de APIs externas.
- Agentes con llamadas a herramientas en pipelines de automatizacion: el soporte de function calling (7/8 en las pruebas del autor) permite construir agentes que consulten APIs locales o bases de datos desde un entorno controlado.
- Procesamiento de contexto largo (hasta 131.072 tokens): util para resumir repositorios completos, analizar contratos extensos o mantener conversaciones largas con historial completo, aprovechando el prompt cache (6962 de 6986 tokens cacheados en el segundo turno segun el autor).
- Evaluacion y desarrollo de cuantizaciones para hardware AMD: este repo sirve como referencia para investigadores que quieran medir el impacto de FP4 nativo en ROCm frente a cuantizaciones estandar, con datos de rendimiento reproducibles (mediana de 5 ejecuciones, 2 warm-ups descartados).
- Despliegue en entornos con restricciones de red o soberania de datos: al ser un GGUF Apache-2.0 ejecutable en local con Super Roc o el fork ROCmFPX, encaja en entornos donde no se permite salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia en hardware concreto:

| Metrica | Valor |
|---|---|
| Prompt processing (p1k) | 1893,3 tok/s |
| Prompt processing (p8k) | 1899,5 tok/s |
| Generacion (p1k) | 75,46 tok/s |
| Generacion (p8k) | 68,38 tok/s |
| Generacion de codigo | 75,3 tok/s (media de 2 prompts) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheado / total) | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Tiempo de carga | 2 s |

Mediciones con Super Roc 0.20.0 sobre Ryzen AI Max+ 395 (128 GB, ROCm 7.2.4), una peticion a la vez, 2026-11-23. En la tabla de variantes del repo, la decodificacion sin drafter es de 62,71 tok/s (mediana de 5 ejecuciones, 300 tokens), y con MTP activado baja a 55,59 tok/s (0,89x), es decir, la decodificacion especulativa resulto una perdida neta en todos los niveles probados (0,89-0,94x).

## Requisitos de hardware

- VRAM/memoria: el fichero GGUF ocupa 17,93 GiB (4,34 BPW); el repo completo 20,2 GB. Con contexto de 131.072 tokens el consumo total debe caber en la memoria unificada del sistema; el autor lo ejecuta en 128 GB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada y ROCm 7.2.4. No hay datos de rendimiento en GPUs NVIDIA.
- GPU consumer: no cabe en GPUs consumer convencionales de 24 GB (RTX 4090) por el tamano del modelo (17,93 GiB solo de pesos mas KV cache de 131k tokens); esta disenado para memoria unificada grande.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), fork ROCmFPX de llama.cpp, Lemonade (con `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`). No carga en llama.cpp mainline, Ollama ni LM Studio, porque los tipos de tensor Q4_0_ROCMFP4_* y Q*_0_ROCMFPX* no existen en mainline.
- Latencia y throughput: 62,71 tok/s de decodificacion (mediana de 5, sin drafter) y 1893,3 tok/s de prompt processing en Ryzen AI Max+ 395; carga en 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ROCmFP4-FAST (este) | 35,5B totales / 3B activos | 131.072 | 62,71 tok/s decode; 1893 tok/s prompt (Strix Halo) | Apache-2.0 | GGUF, requiere ROCmFPX/Super Roc |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF (ftype 106) | 35,5B totales / 3B activos | no disponible | no disponible | Apache-2.0 | GGUF ROCmFP4; segun el autor de este repo, usa Q5_K en embeddings y output.weight en 4 bits |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,5B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Pesos originales en el Hub |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF | 35,5B totales / 3B activos | no disponible | no disponible | Apache-2.0 | GGUF estandar (BF16 de origen: 71.066.994.240 bytes) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada. La diferencia clave entre las cuantizaciones ROCmFP4 publicas es la precision del head de salida y de los embeddings: este repo mantiene Q6_K en ambos, mientras que la variante de julianmb usa 4 bits en output.weight.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros no cargan en llama.cpp mainline, Ollama ni LM Studio; requieren un build con soporte ROCmFPX o el motor Super Roc. Esto limita su portabilidad fuera de AMD Strix Halo.
- Rendimiento especifico de hardware: todas las mediciones son en Ryzen AI Max+ 395 con ROCm 7.2.4; no hay datos en otras GPUs AMD ni en NVIDIA.
- Decodificacion especulativa MTP: medida como perdida neta (0,89-0,94x) en todos los niveles probados; activarla reduce el throughput. El autor advierte ademas de no usar mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF como draft model, porque cargaria un segundo modelo de 35B completo.
- Idiomas soportados: no disponibles en los metadatos del Hub; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y sus derivados deben cumplir las condiciones de atribucion de la licencia; no se documentan restricciones adicionales.
- Calidad de cuantizacion: el autor verifica la proteccion del head (Q6_K) y de los embeddings (Q6_K), pero no publica evaluaciones de calidad (perplejidad, benchmarks) frente al modelo BF16, por lo que el impacto de la cuantizacion 4-bit en precision no esta cuantificado.
- Contexto: el contexto de 131.072 tokens se ha verificado en Super Roc, pero el consumo de memoria del KV cache a esa longitud no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base en GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Cuantizacion alternativa ROCmFP4: https://huggingface.co/julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF
