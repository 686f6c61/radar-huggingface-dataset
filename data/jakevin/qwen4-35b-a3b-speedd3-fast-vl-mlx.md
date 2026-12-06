# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX es una cuantizacion mixta en formato MLX del modelo vision-lenguaje Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, disenado para tareas de texto e imagen-a-texto. Esta version concreta anade al repositorio de solo texto un codificador visual BF16 sin cuantizar y ajusta la precision de cada componente para reducir el ancho de banda de memoria durante la decodificacion en hardware Apple Silicon.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones comunitarias que preserva el codificador visual completo en BF16 mientras comprime agresivamente el resto de la red, incluida una tabla n-gram de 20.000 millones de parametros (PLE) reducida a 2 bits. El resultado ocupa 27,62 GB en safetensors y esta pensado para ejecutarse en Macs con memoria unificada, no en GPUs convencionales.

El modelo se distribuye bajo licencia Apache-2.0, soporta ingles y chino, y requiere una version especifica de mlx-lm (PR #2141) para el pipeline imagen-texto, aunque mantiene compatibilidad con mlx-lm estandar para uso solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA) y Hyper-Connections |
| Parametros totales | 55.964.573.296 (55,96 B en safetensors, incluye tabla PLE) |
| Parametros activos | Aproximadamente 3 B por token (nominal A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 2, 4, 6 y 8 bits mas BF16/F32 (esquema Speed-D3) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 27,62 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion hibrida: combina capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y capas QSA (atencion con indexador), ademas de Hyper-Connections para el flujo residual. Incluye expertos enrutados y expertos compartidos, y una tabla n-gram PLE (Parameter-Lookup Embedding) de 20.000 millones de parametros que actua como memoria de n-gramas. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion de esta publicacion es la receta de cuantizacion Speed-D3 Fast: el codificador visual (333 tensores, +0,89 GB) se mantiene en BF16 sin tocar; los expertos enrutados y compartidos, las proyecciones de Gated DeltaNet y QSA se cuantizan a 4 bits con group_size=64 en modo affine; el lm_head a 6 bits; las Hyper-Connections, las proyecciones in_proj_a/b de DeltaNet y embed_tokens a 8 bits; y la tabla PLE de 20 B a 2 bits (6,40 GB frente a 11,52 GB a 4 bits). Routers, normas, conv1d e indexador QSA permanecen en BF16/F32. No se incluyen pesos MTP y no se requiere trust_remote_code.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text) mediante el codificador visual BF16.
- Conversacion multi-turno (tag conversational).
- Mezcla de expertos con activacion dispersa, lo que reduce el coste por token en decodificacion.
- Compatibilidad con mlx-lm estandar para uso solo texto (ignora el vision tower).
- Compatibilidad con mlx-lm PR #2141 para entrada conjunta de imagen y texto.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Descripcion de imagenes en local sobre Apple Silicon: el codificador visual BF16 permite generar descripciones detalladas de fotografias con el comando `mlx_lm.generate --image`, sin depender de servicios en la nube.
- Asistente multimodal en Mac para accesibilidad: lectura de documentos escaneados o capturas y explicacion en texto, aprovechando que el modelo cabe en memoria unificada de 32 GB o mas.
- Prototipado de pipelines VLM en investigacion: al mantener el vision tower sin cuantizar, sirve como referencia para comparar el impacto de la cuantizacion del resto de la red frente al modelo BF16 original.
- Generacion de texto en chino e ingles en entornos con GPU Apple: la cuantizacion mixta reduce el ancho de banda a 2.232,6 MB por token decodificado, lo que hace viable la inferencia interactiva en un M4 Pro.
- Analisis de imagenes tecnicas o diagramas: preguntas y respuestas sobre capturas de pantalla o graficos, con contexto conversacional multi-turno.
- Evaluacion de tecnicas de cuantizacion: la receta Speed-D3 con precisiones por componente (2/4/6/8 bits) sirve de base para estudiar el equilibrio entre perplexity y velocidad en modelos MoE con tablas PLE.
- Despliegue de solo texto de bajo coste: usando mlx-lm estandar se obtiene un modelo de 27,62 GB con decodificacion a 46,90 tok/s en M4 Pro, util para generacion de texto en local.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro (texto, chunks 0-19 de WikiText-2, c=512, 5.100 tokens evaluados, referencia ppl_ref=7,2608):

| Metrica | Valor |
|---|---|
| Carga VL verificada (mlx-lm#2141) | Correcta, 7,98 s, has_vision_tower=True |
| Payload safetensors | 27,620 GB (27.619.679.254 bytes, 7 shards) |
| Bytes activos por token (decodificacion texto) | 2.232,6 MB |
| Perplexity (PPL) | 7,6974 |
| KL medio frente a referencia | 0,176089 |
| Same Top-1 | 84,29 % |
| Prefill (512 tokens texto) | 658,69 tok/s |
| Decode (128 tokens texto) | 46,90 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repo pesa 27,62 GB en safetensors; se necesita memoria unificada de al menos 32 GB para cargar el modelo con margen para el contexto y el codificador visual.
- Hardware objetivo: Apple Silicon (M-series). Las medidas se tomaron en un Apple M4 Pro.
- GPU convencionales: no aplica, el formato MLX esta pensado para Metal en Apple Silicon; no se ejecuta de forma nativa en CUDA.
- Despliegue: mlx-lm (version estandar para solo texto) y mlx-lm PR #2141 para imagen-texto.
- Latencia y throughput medidos: prefill 658,69 tok/s y decode 46,90 tok/s en M4 Pro para texto; no se documenta throughput del pipeline visual.
- No se dispone de estimaciones para A100, H100 ni RTX 4090 porque el formato no es compatible con esas plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | 55,96 B (aprox. 3 B activos) | no disponible | MLX safetensors, 27,62 GB | Apache-2.0 | Vision tower BF16, cuantizacion mixta 2-8 bits |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX | 55,96 B (aprox. 3 B activos) | no disponible | MLX safetensors | Apache-2.0 | Hermano solo texto, mismos pesos de lenguaje |
| Qwen/Qwen4-35B-A3B | 35 B nominales (aprox. 3 B activos) | no disponible | BF16 | Apache-2.0 | Modelo base oficial, sin cuantizar |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- La perplexity medida (7,6974) es superior a la referencia BF16 (7,2608), con un KL medio de 0,176 y un 84,29 % de coincidencia en Top-1: hay degradacion respecto al modelo original.
- La tabla PLE a 2 bits y los expertos a 4 bits pueden introducir errores en tareas de conocimiento factual o razonamiento fino.
- Riesgo de alucinacion inherente a los modelos generativos, no mitigado por la cuantizacion.
- El pipeline imagen-texto requiere una version no publicada de mlx-lm (PR #2141); con mlx-lm estandar el vision tower se ignora.
- No se incluyen pesos MTP.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- No hay informacion sobre sesgos especificos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Repositorio hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm para vision: https://github.com/ml-explore/mlx-lm/pull/2141
