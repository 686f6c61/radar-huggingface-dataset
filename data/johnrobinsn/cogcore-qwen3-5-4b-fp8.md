# johnrobinsn/CogCore-Qwen3.5-4B-FP8

## Resumen

CogCore-Qwen3.5-4B-FP8 es la cuantizacion oficial en FP8 por bloques de 128 del modelo johnrobinsn/CogCore-Qwen3.5-4B (v0.1), un modelo derivado de Qwen3.5-4B orientado a razonamiento, uso de herramientas y entrenamiento con RLVR (reinforcement learning con recompensas verificables). El autor es johnrobinsn y la ficha se publica bajo licencia Apache-2.0, heredada de Qwen/Qwen3.5-4B.

El modelo combina un backbone de lenguaje de 4.539.265.536 parametros con un encoder visual multimodal (image-text-to-text), e incorpora capas de atencion lineal del tipo Gated DeltaNet junto con proyecciones lineales estandar. Esta variante FP8 reduce el checkpoint a 5,14 GiB (frente a 8,02 GiB en BF16) manteniendo un 95,7 % de retencion en modo Thinking y un 96,4 % en modo Direct segun CognitiveBench v0.3.0-rfc, lo que la hace relevante para despliegues en vLLM y SGLang sobre GPU NVIDIA Ada, Hopper y Blackwell con kernels nativos CutlassFp8BlockScaledMMKernel.

La cuantizacion deja en BF16 los embeddings atados, las normalizaciones, las proyecciones pequenas de la recurrencia Gated DeltaNet y todo el encoder visual, por lo que el modelo conserva capacidad multimodal completa pese a la compresion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet y proyecciones lineales; encoder visual multimodal |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 E4M3 block-wise (bloques 128x128), activacion dinamica; BF16 para capas preservadas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); variantes GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y sustituye parte de la atencion clasica por capas de atencion lineal Gated DeltaNet, con proyecciones especificas (`in_proj_qkv`, `in_proj_z`, `out_proj`, `conv1d`, `in_proj_a`, `in_proj_b`, `A_log`, `dt_bias`) que se mantienen en BF16 tras la cuantizacion. El resto de proyecciones lineales del lenguaje (q/k/v/o, gate/up/down) se cuantizan a FP8 en 200 tensores, mientras que el encoder visual (`visual.*`) queda intacto. El entrenamiento del modelo base incluye RLVR segun las etiquetas de la model card, orientado a razonamiento verificable y uso de herramientas.

La cuantizacion sigue el esquema oficial de Qwen: `quant_method: "fp8"`, `fmt: "e4m3"`, `activation_scheme: "dynamic"` y `weight_block_size: [128, 128]`. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo Thinking y modo Direct, seleccionables mediante `chat_template_kwargs={"enable_thinking": True/False}`.
- Capacidad multimodal image-text-to-text gracias al encoder visual preservado en BF16.
- Soporte de tool calling y function calling, con parser `qwen3_coder` y auto-tool-choice en vLLM.
- Razonamiento multi-paso y uso de agentes, con parser de razonamiento `qwen3`.
- Entrenamiento con RLVR orientado a tareas verificables.
- Capacidades multilingues limitadas al ingles (`en`).
- Modo de razonamiento con etiquetas think gestionado por el reasoning parser de vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32768 tokens de contexto, suficiente para historiales largos e integracion de bases de conocimiento en el prompt.
- Generacion de codigo en produccion: el soporte de tool calling con parser `qwen3_coder` permite integrarlo en pipelines de CI/CD para generar parches, invocar herramientas y validar resultados.
- Agentes autonomos multi-paso: el modo Thinking junto con RLVR y el parser de razonamiento `qwen3` facilita tareas de planificacion y ejecucion con verificacion intermedia.
- Analisis de documentos con imagenes: el encoder visual intacto permite extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Asistentes tecnicos con acceso a herramientas: la combinacion de function calling y contexto de 32k permite consultar APIs, bases de datos o buscadores y sintetizar respuestas.
- Despliegue en servidores con GPU Ada/Hopper/Blackwell: la variante FP8 reduce el checkpoint a 5,14 GiB y aprovecha los kernels nativos de vLLM y SGLang para servir con menor huella de memoria.
- Evaluacion de razonamiento verificable: util como base para experimentos de RLVR y benchmarking con CognitiveBench en modo Thinking o Direct.

## Benchmarks y rendimiento

Resultados de retencion de cuantizacion en CognitiveBench v0.3.0-rfc (media de 2 semillas `s202601` y `s202602`, vLLM, `temperature=0.0`, `max_tokens=8192` Thinking / `4096` Direct, 0 errores en tiempo de ejecucion):

| Modo | BF16 (8,02 GiB) | FP8 (5,14 GiB) | Retencion | Precision no-loop (BF16 -> FP8) | Fallos de integridad/loop (menor es mejor) | Eficiencia de herramientas (BF16 -> FP8) |
|---|---|---|---|---|---|---|
| Thinking | 57,99 | 55,48 (54,83 / 56,13) | 95,7 % | 66,4 % -> 66,8 % | 13,7 % -> 17,6 % | 58,2 % -> 56,2 % |
| Direct | 45,75 | 44,12 (44,05 / 44,20) | 96,4 % | 51,3 % -> 51,0 % | 12,2 % -> 14,6 % | 51,6 % -> 52,0 % |

La precision bruta de razonamiento no-loop se mantiene en el 100,5 % del BF16 (66,8 % frente a 66,4 %); la caida de 2,51 puntos en Thinking proviene casi por completo de un aumento del 3,9 % en fallos de loop o truncamiento con decodificacion greedy. Para despliegue local en llama.cpp, Ollama o LM Studio, la variante GGUF Q8_0 retiene el 100,3 % (58,13). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,14 GiB de pesos en FP8; con cache KV y overhead de vLLM se recomienda al menos 8-12 GiB para contextos moderados y mas para 32k tokens.
- GPU recomendadas: NVIDIA Ada (RTX 40xx, L40S), Hopper (H100, H200) y Blackwell (B200), con soporte nativo de `CutlassFp8BlockScaledMMKernel` en vLLM y SGLang.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GiB) y RTX 4080 (16 GiB) con margen amplio; en RTX 4070 (12 GiB) es ajustado para contexto largo.
- Opciones de despliegue: vLLM (`vllm serve johnrobinsn/CogCore-Qwen3.5-4B-FP8 --revision v0.1 --max-model-len 32768 --compilation-config '{"cudagraph_mode": "PIECEWISE"}' --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), SGLang; para llama.cpp, Ollama o LM Studio usar la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Decodificacion recomendada: Thinking con `temperature=0.6, top_p=0.95, top_k=20` (o `temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5` para minimizar loops); Direct con `temperature=0.0` (o `0.7, top_p=0.8` para prosa abierta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CogCore-Qwen3.5-4B-FP8 | 4.539.265.536 | 32768 | FP8 safetensors | Apache-2.0 | Retencion 95,7 % Thinking / 96,4 % Direct; checkpoint 5,14 GiB |
| CogCore-Qwen3.5-4B (BF16) | 4.539.265.536 | 32768 | BF16 safetensors | Apache-2.0 | Referencia sin cuantizar; checkpoint 8,02 GiB |
| CogCore-Qwen3.5-4B-GGUF | 4.539.265.536 | 32768 | GGUF (Q8_0, Q4_K_M) | Apache-2.0 | Q8_0 retiene 100,3 % (58,13); orientado a llama.cpp/Ollama/LM Studio |

No se dispone de comparativas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion FP8 incrementa los fallos de loop o truncamiento en modo Thinking (13,7 % -> 17,6 % con decodificacion greedy), lo que puede requerir ajuste de parametros de decodificacion o `presence_penalty`.
- Riesgo de alucinacion inherente a modelos de 4B; el modo Thinking con RLVR reduce pero no elimina este riesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia heredada de Qwen/Qwen3.5-4B.
- El despliegue FP8 requiere GPU con soporte de kernels FP8 (Ada, Hopper, Blackwell); en GPU anteriores habra que usar la variante BF16 o GGUF.
- El checkpoint FP8 no es directamente compatible con llama.cpp, Ollama ni LM Studio; para esos entornos usar la variante GGUF.
- El modelo se publica como v0.1 y con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-FP8
- Modelo base BF16: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Variante GGUF: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-GGUF
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
