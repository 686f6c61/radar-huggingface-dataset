# capyctl/Gemma-4-26B-A4B-NVFP4

## Resumen

Gemma-4-26B-A4B-NVFP4 es una cuantizacion del modelo google/gemma-4-26B-A4B-it publicada por el usuario capyctl bajo el proyecto Keystone de Shardio Labs. Se trata de un checkpoint en formato NVFP4 (W4A4) para los expertos enrutados y FP8 E4M3 (W8A8) para el MLP denso, la atencion y la cabeza de salida, generado con NVIDIA Model Optimizer 0.47.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de 26.000 millones de parametros con 4.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (multimodal) con un contexto declarado de 131.072 tokens.

La relevancia de esta ficha reside en que el autor publica mediciones detalladas de rendimiento en un unico GB10 (DGX Spark) comparando recetas de despliegue (vLLM con decodificacion especulativa MTP de Google, SGLang con DFlash, y sin drafters), asi como una ablacion de precision por componente que documenta el impacto en acuerdo greedy de cada decision de cuantizacion. El repositorio ocupa 17,9 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto-a-texto |
| Parametros totales | 26B (segun nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | 4B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | 131.072 tokens (declarado en las mediciones) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, grupo 16), FP8 E4M3 W8A8 (MLP denso, atencion, cabeza de salida), BF16 (embedding, router, norms, layer scalars, vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-26B-A4B-it` (commit `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) y aplica una cuantizacion por componentes con NVIDIA Model Optimizer 0.47.0. La disposicion r3 cuantiza los expertos enrutados (11.520 matrices: 30 capas x 128 expertos x 3 proyecciones) a NVFP4 W4A4 con grupo 16 y escalas de bloque buscadas; el MLP denso (90 proyecciones) y la atencion (115 proyecciones) a FP8 E4M3 W8A8 por tensor; la cabeza de salida a FP8 E4M3 W8A8 separada (`tie_word_embeddings=false`). Embedding de entrada, router, normas, layer scalars y la torre de vision permanecen en BF16 original. El payload de tensores es de 17,875 GB frente a 18,782 GB de la build NVFP4 de NVIDIA (identificador `a19cfe00`).

El autor documenta una ablacion de familia con los mismos expertos NVFP4: con MLP denso y atencion en BF16 se obtiene 97,397 % de acuerdo greedy en siguiente token; NVFP4 solo en MLP denso baja a 96,455 %; NVFP4 solo en atencion baja a 95,512 %; FP8 en ambos da 97,151 %; una cabeza NVFP4 simulada baja a 96,861 % y una cabeza FP8 simulada da 97,134 %; la r3 almacenada con cabeza FP8 por tensor mide 97,177 %. No se dispone de informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo `conversational`.
- Procesamiento multimodal imagen-texto-a-texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Razonamiento y resolucion de problemas matematicos: 244/250 en GSM8K con tope de 2.048 tokens.
- Llamada a funciones / tool calling: 30/30 en casos automaticos de function-call a traves del parser Gemma4.
- Decodificacion especulativa compatible con drafters MTP de Google (profundidad 3 y 4) y DFlash (anchura 8).
- Contexto largo declarado de 131.072 tokens, con TTFT medido a 24.000 tokens de entrada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto y mantiene conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite adjuntar capturas, documentos o productos y razonar sobre ellos en una misma sesion.
- Asistente de codigo con tool calling: los 30/30 en casos de function-call permiten integrarlo en agentes que invocan herramientas (ejecucion de tests, consulta de APIs) con el parser Gemma4.
- Analisis de documentos e imagenes en produccion: la torre de vision en BF16 sin cuantizar preserva calidad de percepcion mientras el backbone MoE reduce el coste de inferencia por token.
- Razonamiento matematico asistido: 244/250 en GSM8K con 2.048 tokens de salida lo hace adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Despliegue en estaciones de trabajo con GPU unica: las mediciones en un GB10 (vLLM MTP3: 79,56 tokens/s en un stream, 302,29 tokens/s agregados en 8 streams) muestran viabilidad en hardware de escritorio con 128 GB de memoria unificada.
- Servicio de chat de baja latencia con contexto largo: TTFT de 7,277 s en un stream y 18,857 s en cuatro streams para prompts de 24.000 tokens, util para resumenes de repositorios o contratos extensos.
- Evaluacion comparativa de recetas de cuantizacion: el checkpoint y sus notas sirven como referencia reproducible para medir el impacto de NVFP4/FP8 por componente en modelos MoE.

## Benchmarks y rendimiento

Mediciones del autor en un GB10 con Keystone 0.1.12, TP1, temperatura 0, hasta 512 tokens de salida, tres rondas tras warm-up:

| Checkpoint y receta | 1 stream (tok/s) | 8 streams (tok/s) | TTFT 24k, 1/4 streams | GSM8K | Tools |
|---|---:|---:|---|---|---|
| Este checkpoint, vLLM 0.32.0 + MTP depth 3 | 79,56 | 302,29 | 7,277 / 18,857 s | 244/250 | 30/30 |
| Este checkpoint, SGLang 0.5.22 + DFlash width 8 | 72,04 | 254,05 | 5,348 / 13,836 s | 244/250 | 30/30 |
| Este checkpoint, SGLang + MTP depth 3 | 62,24 | 278,11 | 5,227 / 13,760 s | 242/250 | 30/30 |
| Este checkpoint, vLLM sin drafts | 58,53 | 216,26 | 6,540 / 16,373 s | 244/250 | 30/30 |
| Este checkpoint, SGLang sin drafts | 56,99 | 210,78 | 5,414 / 13,402 s | 244/250 | 30/30 |
| Build NVFP4 de NVIDIA, SGLang 0.5.22 sin drafter | 29,47 | 167,67 | 5,738 / 14,221 s | 243/250 | 30/30 |
| Build NVFP4 de NVIDIA, vLLM sin drafts | 29,73 | 164,89 | 7,129 / 17,779 s | 244/250 | 30/30 |
| Unsloth NVFP4, vLLM sin drafts | 45,74 | 202,29 | 6,602 / 16,463 s | 244/250 | 30/30 |

Barrido completo de los ficheros de despliegue incluidos:

| Receta | 1 stream (tok/s) | 8 streams (tok/s) | TTFT objetivo 32k | Cold / warm ready |
|---|---:|---:|---:|---|
| vLLM MTP3 | 76,36 | 297,10 | 13,118 s | 261,79 / 184,99 s |
| SGLang DFlash8 | 71,69 | 255,15 | 7,836 s | 148,99 / 120,67 s |

El autor advierte que una respuesta GSM8K equivale a 0,4 puntos porcentuales y que estos resultados no establecen ventaja de precision. La estimacion de lectura de pesos es de 3,208 GB/token frente a 5,592 GB/token de la build de NVIDIA, contando una lectura de atencion, MLP denso, router, ocho expertos seleccionados por capa y la cabeza de salida, incluidas escalas almacenadas; excluye activaciones, trafico KV y buffers temporales.

## Requisitos de hardware

- Tamano del repositorio: 17,9 GB en disco (payload de tensores 17,875 GB).
- VRAM estimada: no disponible de forma explicita; el autor mide en un GB10 (DGX Spark, memoria unificada de 128 GB). El checkpoint no cabe en GPUs consumer de 24 GB.
- GPU recomendadas: GB10 (medido), y por tamano de pesos, GPUs de datacenter como H100 o A100 de 80 GB o superiores; no hay mediciones publicadas en esas plataformas.
- Cabe en GPU consumer: no con 24 GB; requiere al menos el tamano del payload mas cache KV y activaciones.
- Opciones de despliegue: vLLM 0.32.0, SGLang 0.5.22, con drafters MTP de Google (depth 3 o 4) o DFlash (width 8); el autor publica recetas en el repositorio shardiolabs/recipes. No hay indicacion de soporte en llama.cpp ni Ollama.
- Latencia y throughput: 79,56 tokens/s en un stream y 302,29 tokens/s agregados en 8 streams con vLLM MTP3 en GB10; TTFT de 7,277 s (1 stream) y 18,857 s (4 streams) para 24.000 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GB10, 1 stream) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (capyctl, NVFP4 r3) | 26B MoE / 4B activos | 131.072 | 79,56 tok/s (vLLM MTP3); 58,53 sin drafts | Apache 2.0 | Hugging Face, 222 descargas |
| Build NVFP4 de NVIDIA (`a19cfe00`) | 26B MoE / 4B activos | 131.072 | 29,73 tok/s (vLLM sin drafts) | no disponible en la informacion | Referenciado en notas del autor |
| Unsloth NVFP4 | 26B MoE / 4B activos | no disponible | 45,74 tok/s (vLLM sin drafts) | no disponible en la informacion | Referenciado en notas del autor |
| `google/gemma-4-26B-A4B-it` (BF16) | 26B MoE / 4B activos | 131.072 | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base; no se dispone de datos de modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio esta sin verificar; no se deben inferir tamano de pesos ni VRAM a partir de el.
- Las cifras de rendimiento son comparativas de receta, no mejoras atribuibles solo al checkpoint; motor y ajustes de drafter difieren entre filas.
- El autor senala que la redaccion greedy exacta no es una prueba de ausencia de perdida: las salidas sin drafter cambian con la forma de ejecucion y, en vLLM, entre procesos.
- La cuantizacion NVFP4/FP8 reduce el acuerdo greedy en siguiente token hasta un 97,177 % en la ablacion, lo que implica degradacion potencial en tareas sensibles a precision.
- El cache KV solo declara metadatos FP8 sin tensores de escala K/V calibrados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- La licencia Apache 2.0 del checkpoint no exime de verificar los terminos del modelo base `google/gemma-4-26B-A4B-it`, cuya licencia no se detalla en la informacion.
- Solo hay mediciones en un GB10; el rendimiento en otras GPUs no esta documentado.
- El modelo base es multimodal y la torre de vision permanece en BF16, por lo que el ahorro de memoria se concentra en el backbone de texto.

## Enlaces

- Hugging Face: https://huggingface.co/capyctl/Gemma-4-26B-A4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Notas de construccion: https://github.com/shardiolabs/recipes/blob/main/vllm/gemma-4-26b-a4b-shardiolabs-nvfp4-gb10/convert/NOTES.md
- Ablacion de familia: https://github.com/shardiolabs/recipes/blob/main/comparisons/gemma-4-26b-a4b-nvfp4-builds-gb10/tensors/ablation/results/summary.md
- Matriz final de benchmarks: https://github.com/shardiolabs/recipes/blob/main/comparisons/gemma-4-26b-a4b-nvfp4-builds-gb10/bench/final-matrix.json
- Keystone: https://github.com/shardiolabs/keystone
