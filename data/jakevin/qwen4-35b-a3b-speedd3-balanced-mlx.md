# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el usuario Jakevin sobre los pesos oficiales en BF16 de Qwen. Se trata de una distribucion optimizada para inferencia en Apple Silicon que reduce el peso en disco hasta 29,6 GB manteniendo una calidad cercana al original, con una perplexity de 7,4288 frente a la referencia Q8_0 de 7,2608. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.002.048 parametros totales, del que solo se activa una fraccion por token (la variante "A3B" sugiere aproximadamente 3 mil millones de parametros activos, aunque el dato exacto no esta disponible en la informacion proporcionada).

La relevancia de esta ficha reside en que demuestra una receta de cuantizacion selectiva por capas, bautizada como Speed-D3, que asigna precision variable segun la sensibilidad de cada componente: 4 bits para expertos enrutados y compartidos, 6 bits para proyecciones de atencion y lm_head, 8 bits para conexiones hiper y embeddings, y 3 bits para la tabla n-gram PLE de 20B. El resultado es un modelo que cabe en un Apple M4 Pro con 30,61 GB de memoria pico y ofrece 43,67 tok/s en decodificacion, lo que lo hace practico para uso local en estaciones de trabajo Mac.

El modelo conserva la licencia Apache-2.0 del original y soporta ingles y chino. Esta pensado para generacion de texto y conversacion, y forma parte de una familia mas amplia de variantes GGUF y MLX, incluyendo versiones con vision y sin censura, publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, QSA e Hyper-Connections |
| Parametros totales | 55.518.002.048 |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible (se verifico decodificacion con presupuesto QSA >2048 tokens) |
| Tipos de cuantizacion | Mixta: 4 bits (expertos enrutados y compartidos), 6 bits (QSA, DeltaNet proj, lm_head), 8 bits (hc_*, in_proj_a/b, embed_tokens), 3 bits (tabla PLE n-gram 20B), BF16/F32 (routers, norms, conv1d, indexer) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, group_size=64, mode=affine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con componentes hibridos: capas Gated DeltaNet (un tipo de atencion lineal con estado recurrente), capas QSA (atencion con indexado) y Hyper-Connections. La cuantizacion Speed-D3 respeta esta estructura asignando precision diferencial: los expertos enrutados y compartidos se cuantizan a 4 bits con group_size 64 en modo affine, mientras que las proyecciones criticas de atencion (in_proj_qkv, in_proj_z, out_proj, q/k/v/o_proj) y el lm_head suben a 6 bits. Las conexiones hiper, las proyecciones in_proj_a/b de DeltaNet y los embeddings se mantienen a 8 bits, y los routers, normas, conv1d e indexer QSA permanecen en BF16/F32 para preservar la estabilidad numerica.

La tabla PLE (Positional Language Encoding) n-gram de 20B parametros se comprime a 3 bits, reduciendo su huella de 11,52 GB a 8,96 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se genero directamente desde los pesos oficiales BF16 sin torre de vision ni MTP (multi-token prediction), lo que explica el tamano final de 29,61 GB. El autor reporta una comprobacion de contexto largo superada con decodificacion verificada bajo presupuesto QSA superior a 2048 tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas (capacidad esperable del base, no verificada en esta cuantizacion).
- Soporte de tool calling y function calling segun las capacidades del modelo original (no confirmado explicitamente en la model card).
- Modo de razonamiento con etiquetas think, si el modelo base lo soporta (no confirmado en la informacion disponible).
- Inferencia optimizada en Apple Silicon mediante MLX, con carga inicial de 8,51 s y decodificacion de 43,67 tok/s en M4 Pro.
- Compatibilidad con mlx-lm estandar para uso solo de texto; existe una variante VL con codificador de vision BF16 de 0,89 GB.
- No incluye torre de vision ni MTP en esta variante concreta.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en ingles y chino directamente en un Apple M4 Pro con 30,61 GB de memoria pico, sin necesidad de GPU dedicada ni conexion a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de codigo en estacion de trabajo: con 43,67 tok/s de decodificacion y soporte previsible de tool calling, puede integrarse en editores o terminales para autocompletado y refactorizacion en local.
- Prototipado de agentes: la arquitectura MoE con atencion hibrida permite manejar contextos de al menos 2048 tokens verificados, suficiente para pipelines de razonamiento multi-paso en fase de desarrollo.
- Analisis de documentos en chino e ingles: la ventana de contexto y el soporte bilingue permiten resumir y extraer informacion de informes tecnicos o contractuales en ambos idiomas.
- Educacion y tutoria automatizada: el modelo puede explicar conceptos y resolver ejercicios de matematicas y programacion en conversaciones largas, aprovechando la eficiencia de la cuantizacion para mantener costes bajos.
- Investigacion en cuantizacion: la receta Speed-D3 sirve como referencia reproducible para estudiar el impacto de la precision mixta por capa en modelos MoE, con metricas publicadas de PPL, KL y same top-1 frente a la referencia Q8_0.
- Despliegue en portatiles Apple: al caber en 29,6 GB de disco y 30,61 GB de memoria pico, es viable en MacBook Pro con chip M4 Pro o superior para tareas de generacion de texto sin servidor.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro con mlx-lm estandar sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens puntuados) frente a la referencia Q8_0 GGUF (ppl_ref = 7,2608):

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB (29.609.639.624 bytes) |
| Bytes activos por token | 2.555,7 MB |
| Memoria pico MLX | 30,61 GB |
| Tiempo de primera carga | 8,51 s |
| Perplexity (PPL) | 7,4288 |
| KL medio vs referencia | 0,097781 |
| Same top-1 | 87,71% |
| Prefill (512 tokens) | 656,37 tok/s |
| Decodificacion (128 tokens) | 43,67 tok/s |
| Prueba de contexto largo | Superada (decodificacion verificada con presupuesto QSA >2048) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida: 30,61 GB en MLX sobre Apple M4 Pro; se recomienda un Mac con al menos 36 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon M4 Pro o superior (M4 Max, M3 Ultra) por el soporte nativo de MLX; no se ha validado en GPUs NVIDIA ni AMD en esta variante.
- Cabe en consumer GPU: no aplica directamente, ya que el formato es MLX para Apple Silicon; para GPUs NVIDIA existen variantes GGUF de la misma familia (19,52 GB con MTP, o 11,03 GB en IQ2XXS para 12 GB de VRAM).
- Opciones de despliegue: mlx-lm (libreria oficial), con compatibilidad hacia atras para uso solo de texto; la variante VL requiere el codificador de vision adicional.
- Latencia y throughput medidos: 656,37 tok/s en prefill de 512 tokens y 43,67 tok/s en decodificacion de 128 tokens sobre M4 Pro.
- Almacenamiento: 29,6 GB para los pesos mas espacio adicional para cache y tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | PPL | Decodificacion | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Balanced-MLX (esta ficha) | 55,5B totales | MLX | 29,61 GB | 7,43 | 43,67 tok/s | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | 55,5B totales | MLX + vision | 30,53 GB | 7,43 | 43,7 tok/s | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | 55,5B totales | MLX + vision | 27,64 GB | 7,70 | 46,9 tok/s | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-GGUF (original) | 55,5B totales | GGUF | 19,52 GB (+0,90 GB mmproj) | 7,81 | 55,8 tok/s | Apache-2.0 |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 55,5B totales | GGUF | 11,03 GB | 9,89 (EN) / 12,76 (ZH) | 53,2 tok/s | Apache-2.0 |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: PPL de 7,4288 frente a 7,2608 de la referencia Q8_0, con solo 87,71% de coincidencia en top-1, lo que puede afectar a tareas sensibles a la precision numerica.
- El modelo solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No incluye torre de vision ni MTP en esta variante; para capacidades multimodales hay que usar la variante VL.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion especificas para esta cuantizacion; los sesgos del modelo base Qwen4-35B-A3B se heredan sin mitigacion adicional.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion; se recomienda validar en el dominio de aplicacion.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF de la familia.
- El modelo base es un finetune de Qwen/Qwen4-35B-A3B; los terminos y limitaciones del modelo original aplican en su totalidad.
- El repositorio tiene solo 500 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con vision: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF de 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX VL sin censura (balanced): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX VL sin censura (fast): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX VL original (fast): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia GGUF Q8_0 sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
