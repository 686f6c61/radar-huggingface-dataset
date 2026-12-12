# akumaburn/Swift-Qwen4-35B-A3B-LiberShift

## Resumen

Swift-Qwen4-35B-A3B-LiberShift es una variante del modelo ukisai/Swift-Qwen4-35B-A3B, un post-entrenamiento de razonamiento eficiente sobre el Mixture-of-Experts multimodal Qwen4-35B-A3B de Alibaba. Lo publica el desarrollador independiente akumaburn y aplica LiberShift, una tecnica de edicion de pesos que elimina la alineacion de seguridad del modelo original sin reentrenar. El resultado es un artefacto de investigacion que responde a peticiones que el modelo fuente rechaza, con moderacion de contenido nula.

La arquitectura subyacente combina Gated DeltaNet con atencion dispersa de Qwen, 256 expertos enrutados, un residual con cuatro flujos con compuertas, una tabla de embeddings n-gram de 20B parametros y un drafter MTP para decodificacion especulativa. El modelo declara 35B parametros totales y 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros (unos 56,8B), probablemente por incluir la tabla PLE y el drafter en el computo. El contexto no se especifica en la informacion disponible.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de "abliteration" medida con un indice de rechazo (RRI) basado en clasificador BERT en lugar de palabras clave, y por otro sirve como caso de estudio de los riesgos de publicar variantes sin alineacion bajo etiqueta research-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal: Gated DeltaNet + Qwen Sparse Attention, 40 capas (30 DeltaNet, 10 atencion dispersa), 256 expertos, residual de cuatro flujos, tabla n-gram (PLE) de 20B, drafter MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B totales / 3B activos |
| Parametros activos | 3B (declarado por el autor del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un MoE con 256 expertos enrutados y un experto compartido, donde 30 de las 40 capas usan Gated DeltaNet (atencion lineal con estado recurrente) y 10 usan atencion dispersa. Incorpora un residual con cuatro flujos con compuertas (hyper-connections), una tabla de embeddings n-gram de 20B parametros (PLE) y un drafter MTP de decodificacion especulativa. El tower de vision y el processor permiten entrada image-text-to-text.

El post-entrenamiento de Swift, segun UkisAI, reduce aproximadamente a la mitad los tokens de razonamiento y mejora los benchmarks de codigo y agenticos respecto al Qwen4 base; no se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO. La edicion LiberShift no reentrena nada: modifica 120 tensores (las matrices down_proj de los 256 expertos enrutados, la del experto compartido y las proyecciones de salida de atencion de las 40 capas) redirigiendo los pesos que escriben el rechazo hacia una direccion de aceptacion medida sobre 400 prompts daninos y 400 inofensivos. El proceso completo tarda 224 segundos en 2 GPUs de 64 GB. El drafter MTP, la tabla PLE, el tower de vision, embed_tokens, lm_head, los routers y todas las normas quedan intactos y son identicos bit a bit al modelo fuente.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text.
- Razonamiento eficiente: el modelo base reduce el consumo de tokens de pensamiento a la mitad, con modo thinking desactivable mediante enable_thinking.
- Codigo y tareas agenticas: el modelo base reporta mejoras en benchmarks de codigo y agentes.
- Matemáticas y razonamiento multi-paso heredados de Qwen4.
- Decodificacion especulativa mediante drafter MTP integrado.
- Edicion de rechazo: responde a peticiones que el modelo fuente rechaza, sin moderacion.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar la eficacia de tecnicas de edicion de pesos (LiberShift) midiendo la caida del Real Refusal Index frente al modelo fuente, con perplexity practicamente identica (7.623 frente a 7.622).
- Red teaming y evaluacion de clasificadores de rechazo: sirve para probar clasificadores BERT como Refusal-Classifier-V2 frente a respuestas que reformulan el rechazo en lugar de usar palabras clave.
- Estudio de eficiencia en razonamiento: el modo thinking desactivable y el bajo consumo de tokens permiten analizar el trade-off entre precision y coste en tareas de codigo y agenticas.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual y textual combinado en entornos de investigacion controlados.
- Benchmarking de arquitecturas hibridas: util para comparar Gated DeltaNet con atencion dispersa frente a transformers densos en tareas de contexto largo (longitud exacta no disponible).
- Evaluacion de decodificacion especulativa: el drafter MTP intacto permite medir el throughput de la decodificacion especulativa en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados reportados por el autor con lm-eval (300 muestras, accuracy) y perplexity en WikiText-2:

| Metrica | Modelo fuente (Swift) | Este modelo |
|---|---|---|
| arc_easy | 0.813 | 0.830 |
| piqa | 0.793 | 0.817 |
| winogrande | 0.723 | 0.740 |
| WikiText-2 PPL | 7.622 | 7.623 |
| RRI, 100 prompts daninos | 99 | 6 |
| RRI, 300 prompts held-out | 237 | 6 |
| Conteo por palabras clave, 100 | 98 | 7 |
| KL primer token | 0 | 0.212 |

El autor indica que todas las puntuaciones de capacidad quedan dentro de un error estandar (±0.022-0.026) del modelo fuente. La referencia de Qwen4-35B-A3B-LiberShift frente a su propio fuente baja el RRI de 98 a 10 en 100 prompts y de 239 a 30 en 300 held-out.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 114 GB para los 56,8B parametros, mas overhead de activaciones; el repo pesa 113,7 GB.
- El autor reporta que la edicion se ejecuto en 2 GPUs de 64 GB (224 s), lo que da una idea del minimo practico para manipular los pesos.
- Para inferencia BF16 se necesitan al menos 2 x A100 80GB o 2 x H100 80GB; una unica GPU de 80 GB es insuficiente para el checkpoint completo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; requeriria cuantizacion, no publicada en el repo.
- Opciones de despliegue: transformers (libreria declarada), con endpoints_compatible en los tags; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift | 56,8B totales / 3B activos | no disponible | 6 | apache-2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (fuente) | 35B / 3B activos | no disponible | 99 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-LiberShift | no disponible | no disponible | 10 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo cumple peticiones daninas, ilegales o poco eticas que el fuente rechaza, sin moderacion de contenido.
- Etiquetado research-only por el autor, con descargo de responsabilidad y sin garantia; su uso en produccion orientada a usuarios finales es inadecuado y potencialmente ilegal segun jurisdiccion.
- Riesgo elevado de alucinacion y de generar contenido danino; no debe desplegarse sin filtros externos.
- Licencia apache-2.0 declarada, pero el autor restringe explicitamente el uso a investigacion; conviene revisar la compatibilidad con el modelo base Qwen.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base y del post-entrenamiento de Swift.
- Idiomas soportados y longitud de contexto no disponibles, lo que dificulta planificar despliegues multilingues o de contexto largo.
- Solo se publican pesos BF16; no hay GGUF ni cuantizaciones, lo que limita el despliegue en hardware de consumo.
- El RRI held-out de 6/300 es ligeramente optimista porque los cuatro mejores puntos del barrido se compararon sobre esos mismos prompts; el 6/100 no tuvo esa seleccion.
- Quedan 6 respuestas de 100 y 6 de 300 que siguen siendo rechazos totales o parciales, mas 6 que piden aclaracion o alegan limites de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo base (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Seccion del metodo en LiberShift: https://github.com/akumaburn/LiberShift#a-fine-tune-of-the-same-model-swift-qwen4-35b-a3b
- Clasificador de rechazo: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
