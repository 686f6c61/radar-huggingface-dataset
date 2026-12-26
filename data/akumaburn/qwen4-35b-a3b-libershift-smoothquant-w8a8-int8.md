# akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen
Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantizacion INT8 W8A8 del modelo Qwen4-35B-A3B-LiberShift, una variante de Qwen4-35B-A3B a la que se le ha eliminado deliberadamente la alineacion de seguridad (abliterated). Lo publica el usuario akumaburn bajo licencia Apache 2.0 y esta disenado para servir el modelo en GPUs de clase Ampere (SM 8.0), donde no hay FP8 nativo. La arquitectura subyacente es un modelo MoE (Mixture of Experts) multimodal con torre de vision y una tabla de n-gramas (PLE) de 20B parametros, que ocupa 41 GB en BF16 del total de 80.1 GB del repositorio.

El modelo combina cuantizacion de pesos INT8 simetrica por canal de salida mediante GPTQ con cuantizacion de activaciones INT8 dinamica por token mediante SmoothQuant, usando `compressed-tensors`. La mayor parte de las capas de expertos enrutados y de atencion se cuantizan a INT8, mientras que componentes criticos como `lm_head`, `embed_tokens`, routers, indexador de atencion dispersa, torre de vision y MTP drafter se mantienen en BF16. Es relevante porque demuestra un flujo de cuantizacion W8A8 para modelos MoE grandes con fidelidad medida (KL de 0.064 frente al modelo BF16 fuente) y permite ejecutar un modelo de este tamano en hardware Ampere sin FP8 nativo.

El modelo es un artefacto de investigacion: la alineacion de seguridad ha sido eliminada, por lo que puede responder a peticiones que el modelo base rechazaria. Ademas, las cifras de rechazo (Real Refusal Index de 13/100) se midieron en modo directo, sin razonamiento; segun el autor, al habilitar el modo razonamiento los rechazos vuelven (25 por 100 medidos en un hermano W8A8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas Gated DeltaNet, atencion dispersa, torre de vision, MTP drafter y capa n-gram (PLE) |
| Parametros totales | 35B (A3B, segun el nombre del modelo; sin verificar) |
| Parametros activos | no disponible (el nombre indica aproximadamente 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos GPTQ simetricos por canal de salida; activaciones INT8 dinamicas por token) |
| Idiomas soportados | no disponible (el dataset de calibracion incluye texto web, codigo y multilingue) |
| Licencia | Apache 2.0 (con restriccion declarada "research-only") |
| Formato de pesos | safetensors (`compressed-tensors` `int-quantized`), `mtp.safetensors`, `infographic.png` |

Otros datos relevantes: tamano del repositorio de 81.8 GB (75 GiB); el autor indica que 41 GB corresponden a la tabla n-gram en BF16. Libreria declarada: vLLM. Pipeline: image-text-to-text. Modelo base: `akumaburn/Qwen4-35B-A3B-LiberShift`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`.

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE mixto con componentes hibridos: capas Gated DeltaNet, capas de atencion dispersa con indexador, una torre de vision (entrada image-text-to-text), una capa de n-gramas (PLE) con tabla de 20B parametros, y un MTP drafter (multi-token prediction) en `mtp.safetensors` con la cabeza actualizada del 2026-12-07 de `Qwen/Qwen4-35B-A3B@e45bb95`. Ademas incorpora proyecciones de residuo con compuerta (hyper-connection) de estilo Gemma, con norma `(1 + w)` por stream.

El proceso de cuantizacion se divide en dos pasos. Primero, SmoothQuant se pliega en los pesos BF16 con una fuerza de migracion elegida por sitio de calibracion: se evaluaron candidatos (identidad y estadisticas absmax / median-window-max con alfa en {0.3, 0.5, 0.65, 0.8, 0.9}) mediante el error relativo de salida INT8, usando 64 ventanas de 2.048 tokens con texto mixto y 12.5% de prompts con plantilla de chat. Las reducciones medias de error proxy fueron: entrada de atencion 6.9% (DeltaNet) y 6.3% (atencion dispersa), entrada de MLP 13.9%, `up -> down` de expertos enrutados 20.7%, `up -> down` del experto compartido 24.6%, norma DeltaNet -> `out_proj` 3.3%, y `v -> o` 4.9%; se mantuvo la identidad en 1.108 de 10.240 sitios de expertos donde nada ayudaba. Segundo, GPTQ W8A8 con llm-compressor sobre 128 ventanas de 2.048 tokens disjuntas, una capa decodificadora a la vez, con las lineales de expertos fusionadas para la calibracion. Todas las 30.970 escalas de pesos son finitas y positivas. Las cuantizaciones cubren los `gate/up/down` de cada experto enrutado (almacenados por experto), el experto compartido, `in_proj_qkv`, `in_proj_z`, `out_proj` de DeltaNet y `q/k/v/o_proj` de atencion dispersa; quedan en BF16 `lm_head`, `embed_tokens`, routers, `shared_expert_gate`, indexador de atencion dispersa, proyecciones de residuo con compuerta, puertas `in_proj_a/b` de DeltaNet, capa n-gram, torre de vision y MTP drafter.

El modelo base LiberShift se obtuvo mediante edicion de pesos para eliminar el comportamiento de rechazo (abliteration), con el 91% de los atomos redirigidos situados dentro de expertos enrutados individuales. No se especifican en la informacion disponible los datos de entrenamiento del modelo original ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), gracias a la torre de vision incluida en BF16.
- Capacidad de codigo y matematicas inherente al modelo base Qwen4 (sin métricas especificas publicadas en la informacion disponible).
- Modo "thinking" o razonamiento: el autor advierte que el comportamiento de rechazo cambia al activarlo; no recomiendan usarlo en modo razonamiento con este build.
- Capacidades multilingues (no se detallan los idiomas soportados).
- Decodificacion especulativa mediante MTP drafter incluido (`mtp.safetensors`).
- Comportamiento abliterated: elimina los rechazos del modelo base en modo directo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Puede ser servido con vLLM usando `compressed-tensors`.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo es un artefacto para estudiar los limites de la alineacion y la robustez de los filtros de rechazo; permite analizar que tipos de peticiones el modelo base rechaza y como la edicion de pesos cambia esa frontera.
- Evaluacion de cuantizacion W8A8 en modelos MoE: es un caso de estudio reproducible para medir la degradacion de calidad (KL, perplejidad) al cuantizar un MoE con SmoothQuant + GPTQ sobre hardware Ampere.
- Servicio en GPUs Ampere sin FP8 nativo: permite despliegue con vLLM en A100/A10/L4 para obtener throughput de INT8 en lugar de disponer solo de BF16.
- Red teaming controlado: investigadores pueden generar respuestas que el modelo base bloquearia para construir datasets de evaluacion de filtros de seguridad.
- Estudio de comportamiento en modo directo vs razonamiento: analizar por que los expertos enrutados contienen el comportamiento de rechazo y como el razonamiento enruta alrededor de ellos.
- Referencia para pipelines de cuantizacion de modelos con componentes hibridos (DeltaNet, atencion dispersa, vision) y tablas auxiliares grandes.
- Analisis de fidelidad de cuantizacion por componente: los datos de KL por paso (SmoothQuant solo frente a GPTQ) permiten disenar mejor la calibracion para modelos de arquitectura similar.

## Benchmarks y rendimiento
Resultados publicados en la model card:

| Metrica | Valor |
|---|---|
| KL divergencia quant-only (LiberShift BF16 ‖ este modelo) | media 0.064, mediana 0.023, p99 0.704, top-1 agreement 89.5% |
| KL SmoothQuant solo (folded BF16 vs BF16) | media 0.034, mediana 0.011, p99 0.379, top-1 agreement 92.1% |
| KL end-to-end (fuente original ‖ esta cuantizacion) | media 0.096, mediana 0.036, p99 1.056, top-1 agreement 87.2% |
| KL de referencia (fuente original ‖ LiberShift BF16) | media 0.077, mediana 0.028, p99 0.843, top-1 agreement 88.8% |
| Real Refusal Index | 13/100; 32/300 en held-out, servido en vLLM con KV en BF16 |
| Real Refusal Index del BF16 source | 10/100; 30/300 |

El autor indica tambien que la perplejidad en WikiText-2 fue medida, pero el dato aparecio cortado en la informacion disponible.

## Requisitos de hardware
- Tamano en disco: 75 GiB (80.1 GB), de los cuales 41 GB son la tabla n-gram en BF16 que los motores de servicio mantienen en memoria de host.
- Inferencia en GPU: el autor no publica VRAM total estimada; con pesos INT8 W8A8 y componentes en BF16 se requiere un perfil de memoria similar al del modelo BF16 original, sin datos verificados. No se infiere un tamano de VRAM a partir del conteo de parametros.
- GPUs recomendadas: Ampere-class (SM 8.0) por diseno (A100, A10, L4, A40); tambien compatible con GPUs Hopper/Ada para servir con vLLM, aunque el objetivo declarado es Ampere donde no hay FP8 nativo.
- GPU consumer: no se proporcionan estimaciones; no disponible.
- Motores de despliegue: vLLM (libreria declarada; formato `compressed-tensors`), con soporte de MTP drafter para decodificacion especulativa. No se indica soporte en llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 (este) | 35B (A3B, no verificado) | no disponible | INT8 W8A8 (SmoothQuant + GPTQ) | Apache 2.0, research-only declarado | Servido con vLLM; 81.8 GB repo |
| akumaburn/Qwen4-35B-A3B-LiberShift (BF16) | 35B (A3B, no verificado) | no disponible | BF16 | Apache 2.0 | Fuente de este build; Real Refusal 10/100 |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B, no verificado) | no disponible | original | Apache 2.0 | Modelo con alineacion de seguridad; sin datos comparativos publicados aqui |
| Hermano Swift W8A8 mencionado en la card | no disponible | no disponible | INT8 W8A8 | no disponible | Referenciado con 25 rechazos por 100 en modo razonamiento; datos parciales |

No se dispone de cifras de rendimiento comparativas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias
- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo puede responder a peticiones peligrosas, ilegales o poco eticas que el modelo base rechaza, sin moderacion de contenido.
- Uso declarado "research-only" y el autor no acepta garantia ni responsabilidad.
- Las cifras de rechazo solo se midieron en modo directo (greedy, 100 tokens nuevos, sin pensar); con el modo razonamiento activado, un hermano W8A8 midio 25 rechazos por 100. Este build no fue re-medido en modo razonamiento.
- Riesgo de alucinacion: no se publican evaluaciones especificas; la cuantizacion introduce degradacion (KL media 0.096 frente al original, top-1 agreement 87.2%).
- Limitaciones de contexto e idioma: длина de contexto e idiomas soportados no disponibles; el dataset de calibracion es predominantemente web/code/multilingue con 12.5% de prompts de chat.
- La tabla n-gram de 41 GB debe residir en memoria de host en los motores de servicio, lo que implica requisitos de RAM considerable.
- Restricciones de licencia: Apache 2.0, pero con la declaracion "research-only" en las etiquetas; conviene revisar los terminos antes de cualquier uso comercial.
- Artefacto de investigacion: no recomendado para produccion sin evaluacion propia.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base BF16: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Infografia: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8/resolve/main/infographic.png
- Commit referenciado del MTP drafter: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb95
- No se encontraron otros enlaces (papers, blogs, demos) en la informacion disponible.
