# BlairQ/qwen4-35b-a3b-idiotsavant

## Resumen
qwen4-35b-a3b-idiotsavant es una edición cuantizada, sin censura y optimizada para inferencia de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token. Lo publica el usuario BlairQ sobre el checkpoint abliterated yanauto/Qwen4-35B-A3B-Heretic, derivado a su vez de Qwen/Qwen4-35B-A3B, con un adaptador LoRA de RL agéntico fusionado, y lo comprime a int4 con rotación Hadamard en la entrada de cada capa lineal cuantizada. Da soporte a imagen y texto (pipeline image-text-to-text) y a tres idiomas: inglés, español y chino.

La versión está pensada específicamente para ejecutarse en 2× RTX 3090 (sm_86, Ampere) con el fork vllm-idiotsavant, con un ventana de contexto de 450.000 tokens por petición y 6 peticiones concurrentes. Incorpora un drafter DFlash2 para decodificación especulativa y cuantización W4A8 (pesos int4, activaciones int8 por token, KV cache int8). Con ese stack reporta 277,9 tok/s en prosa, hasta 497,8 tok/s en código puro y 8.756 tok/s de prefill en frío.

Su relevancia es doble: por un lado, muestra una receta de compresión de pesos con rotaciones Hadamard compatible con GPUs consumer de 24 GB; por otro, el modelo no es un checkpoint int4 enchufable, sino que exige el fork vllm-idiotsavant y su tabla de embeddings int4 personalizada (ple_int4g32m.json), por lo que sin ese stack la salida es basura.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal/linear attention y hyper-connections (según referencias del config: residual_rotation, ple_int4g32m) |
| Parametros totales | 35B (35B de expertos) |
| Parametros activos | 3B por token |
| Longitud de contexto | 450.000 tokens por petición; KV cache de 1.388.513 tokens en int8 en 2× RTX 3090 |
| Tipos de cuantizacion | W4A8 (int4 en pesos, int8 en activaciones por token), KV cache int8, cabeza de salida int8, hyper-connections int8, tabla de embeddings int4 por capa |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (34,7 GB de repo), con cuantización GPTQ/QuaRot + compressed-tensors y tabla de embeddings int4 personalizada |
| Parametros no activados | 32B (resto de expertos) |
| Requiere runtime especifico | vllm-idiotsavant (fork de vLLM) |
| Pipeline | image-text-to-text |
| Tamano de repo | 34,7 GB |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parámetros totales de los que 3B se activan en cada token. BlairQ toma la edición sin censura yanauto/Qwen4-35B-A3B-Heretic (weiter abliterated sobre el original), fusiona a peso 1.0 el adaptador LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora —RL agéntico de rdsm, aplicado a atención y atención lineal— y compacta el resultado a 32,6 GB.

La cuantización es W4A8 con rotación Hadamard: cada capa lineal cuantizada espera como entrada el vector multiplicado por la rotación declarada en config.json → residual_rotation (tamaño de bloque y signos por familia). Los embeddings por capa se guardan en formato int4 personalizado (ple_int4g32m.json) en RAM hospedadora fijada. La KV cache, la cabeza de salida y las hyper-connections también están en int8. El checkpoint incluye además un drafter DFlash2 en dflash2/ entrenado contra este mismo modelo, con 5 tokens de borrador por paso y una tasa medida de 4,43 tokens por paso en peticiones de programación agéntica con el muestreo de opencode. El detalle de datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no está disponible en la información proporcionada.

## Capacidades
- Generación de texto multimodal: pipeline image-text-to-text, con entrada de imagen y texto combinados.
- Razonamiento en modo thinking, con etiquetas think y effort variable (la model card reporta benchmarks con `reasoning_effort` xhigh).
- Programación y tareas agénticas: el LoRA fusionado es de RL para uso agéntico, y la model card reporta 10/10 sesiones anti-bucle con opencode sin bucles ni llamadas rotas, además de una tarea RPG de consola verificada con 17 pruebas unitarias y demo determinista.
- Tool calling / function calling implícito en el uso agéntico (compatible con flujos de opencode; no se detalla formato específico).
- Capacidades multilingües: inglés, español y chino.
- Decodificación especulativa mediante drafter DFlash2 incluido.
- Atención lineal y hyper-connections (características arquitectónicas del base Qwen4-35B-A3B).
- Modo "sin censura" (abliterated): el checkpoint base elimina mecanismos de rechazo del modelo original.
- Contexto largo: 450.000 tokens por petición y 6 peticiones concurrentes con KV cache int8 de 1.388.513 tokens en 2× RTX 3090.

## Casos de uso
- Programación agéntica con opencode: el modelo gestiona sesiones de agente con tool calling y contexto largo (450k) sin bucles, con 4,43 tokens por paso gracias al drafter DFlash2; encaja en tareas de edición de código multi-archivo donde la ventana larga evita truncar historiales de herramientas.
- Generación de código en producción con throughput alto: 482,9–497,8 tok/s en código puro y 300,1 tok/s con etiquetas think, sobre 2× RTX 3090, permitiendo responder a 6 peticiones concurrentes con 651 tok/s agregados.
- Razonamiento científico y preguntas de dominio (GPQA Diamond 89,4): útil para asistentes de investigación o evaluación automatizada en dominios técnicos.
- Generación asistida de código en pipelines de CI/CD: con LiveCodeBench v6 en 63,4 y 2 respuestas cortadas por límite de tokens, puede usarse para revisiones, explicaciones y propuestas de parche en integración continua.
- Atención con contexto documental extenso: la ventana de 450.000 tokens por petición permite procesar libros técnicos, expedientes o repositorios completos sin fragmentar, con 8.756 tok/s de prefill a 11k tokens.
- Aplicaciones sin filtros de contenido: la edición abliterated evita rechazos en tareas de redacción creativa o análisis de contenido sensible, con la advertencia de riesgo de alucinación y sesgos del técnico.
- Asistentes multilingües en inglés, español y chino, con especial utilidad para escenarios hispanohablantes donde se necesita contexto largo y soporte multimodal básico de imagen.
- Investigación de cuantización y kernels: el modelo sirve como referencia reproducible de W4A8 + Hadamard + GPU Ampere en 2× RTX 3090, útil para validar técnicas de cuantización y decodificación especulativa.

## Benchmarks y rendimiento
Resultados publicados por el autor con arnés externo, sobre el modelo servido (W4A8, KV int8, DFlash2, 2× RTX 3090, 450.000 tokens de contexto, 6 peticiones concurrentes, reasoning_effort xhigh):

| Benchmark | n | Este modelo | Checkpoint anterior | Qwen4-35B-A3B BF16 (card) | Qwen3.8-27B idiotSavant | cap (este / ant.) | cut (este / ant.) |
|---|---|---|---|---|---|---|---|
| IFBench | 300 | 45,0 | 46,3 | no publicado | 83,0 | 200.000 / 430.000 | 0 / 2 |
| GPQA Diamond | 198 | 89,4 | 88,9 | 86,9 | 91,9 | 430.000 / 430.000 | 0 / 2 |
| LiveCodeBench v6 (2025-02-01..2025-05-01) | 131 | 63,4 | 63,4 | no publicado | 90,8 | 430.000 / 430.000 | 2 / 4 |

Desglose de LiveCodeBench v6 por dificultad (fácil 31 / medio 39 / difícil 61): este modelo 90,3 / 76,9 / 41,0; anterior 87,1 / 74,4 / 44,3.

Velocidad y prefill (2× RTX 3090, TP=2, CUDA 13.5, spec=7, vivo=1):
- Prosa (2k): 277,9 tok/s.
- Código con etiquetas think (2k): 300,1 tok/s.
- Código puro (1 petición): 482,9–497,8 tok/s; 9,39 ms por paso de verificación.
- 6 peticiones concurrentes: 651 tok/s totales.
- Prefill en frío: 8.756 tok/s a 11k, 8.742 tok/s a 22k y 7.781 tok/s a 57k.
- Drafter DFlash2: 4,43 tokens por paso en programación agéntica con muestreo de opencode, 5 tokens de borrador.

La ficha de la model card reporta el detalle de tokens por respuesta (mediana/p90/media) y minutos de pared, pero los valores no están disponibles en la información proporcionada.

## Requisitos de hardware
- 2× RTX 3090 (sm_86, 24 GB por tarjeta, TP=2) como configuración de referencia: KV cache int8 de 1.388.513 tokens con 8,0 GiB por tarjeta, equivalente a 3,09 peticiones concurrentes de 450k tokens completas.
- RAM hospedadora: 9,05 GiB totales con 4 procesos tras aplicar malloc_trim (−55% respecto a la versión previa).
- No se indica si cabe en una sola GPU consumer; sí se confirma optimización para sm_86 (Ampere) y CUDA 13.5.
- Despliegue obligatorio con vllm-idiotsavant (imagen Docker ghcr.io/blairq/vllm-idiotsavant y compose docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml). vLLM estándar o transformers no sirven el modelo (devuelven salida corrupta por la rotación y la tabla int4).
- Latencia y throughput: 9,39 ms por paso de verificación; 277,9–497,8 tok/s de generación según tarea; prefill 7.781–8.756 tok/s entre 11k y 57k tokens.
- Kernel optimizados del fork: fundidos (sk46_sig, sk58_sig, sk100_copia_cuenta, sk105_dflash_conv, sk106_arbol_aceptar), greedy local-argmax (128 B frente a 4 MB por PCIe), 22 lineales del drafter en W8A16 y caché de .cubin en disco (340× más rápida la ensamblación PTX).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-idiotsavant (este) | 35B totales / 3B activos | 450.000 | IFBench 45,0; GPQA Diamond 89,4; LiveCodeBench v6 63,4 | Apache 2.0 | 2× RTX 3090 con vllm-idiotsavant |
| Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos | no disponible en la información | GPQA Diamond 86,9; IFBench y LCB v6 no publicados | no disponible en la información | Hugging Face Qwen/Qwen4-35B-A3B |
| Qwen3.8-27B idiotSavant (hermano de BlairQ) | 27B | no disponible | IFBench 83,0; GPQA Diamond 91,9; LiveCodeBench v6 90,8 | Apache 2.0 | misma imagen Docker (ghcr.io/blairq/vllm-idiotsavant) |
| Checkpoint anterior del repo (misma receta sin LoRA) | 35B totales / 3B activos | 450.000 | IFBench 46,3; GPQA Diamond 88,9; LiveCodeBench v6 63,4 | Apache 2.0 | 2× RTX 3090 con vllm-idiotsavant |

El modelo supera al BF16 oficial en GPQA Diamond (89,4 frente a 86,9) y empata con el checkpoint anterior de LiveCodeBench v6 con menos tokens de pensamiento, pero queda por debajo del hermano Qwen3.8-27B idiotSavant en IFBench y LiveCodeBench.

## Limitaciones y advertencias
- No es un checkpoint int4 directamente usable: cada lineal cuantizada exige multiplicar la entrada por la rotación Hadamard de config.json → residual_rotation; la tabla de embeddings por capa usa el formato int4 personalizado ple_int4g32m.json. Con vLLM estándar o transformers la salida es basura.
- Dependencia fuerte de un fork no oficial (vllm-idiotsavant) y de una imagen Docker concreta; la reproducibilidad en otra pila no está garantizada.
- La edición abliterated y "sin censura" elimina filtros de rechazo; el autor no documenta sesgos, riesgos de contenido ni evaluación de seguridad. En producción implica riesgo de alucinación y de respuestas dañinas o no alineadas.
- Licencia Apache 2.0 del checkpoint, pero el modelo base y las ediciones intermedias (yanauto Heretic y el LoRA rdsm) pueden tener condiciones propias no cubiertas en la información proporcionada; revisar antes de uso comercial.
- Ventana de 450.000 tokens por petición y 6 concurrentes con 1.388.513 tokens de KV en int8: exige 2× RTX 3090 y 8,0 GiB de KV por tarjeta; no cabe en una sola consumer GPU según la documentación.
- DRAM hospedadora: 9,05 GiB con 4 procesos.
- Capacidades lingüísticas declaradas limitadas a inglés, español y chino; el rendimiento en otros idiomas no está evaluado.
- En benchmarks, 2 respuestas de LiveCodeBench v6 y 0 de IFBench/GPQA se cortaron por el límite de tokens (430.000), lo que puede infravalorar el resultado.
- Las etiquetas del Hub incluyen tags no verificados (por ejemplo, region:us, endpoints_compatible); el recuento de parámetros figura como no verificado por el propio Hub.
- El rendimiento medido corresponde a esa configuración exacta (CUDA 13.5, TP=2, spec=7) y decae con otras configuraciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición abliterated intermedia: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Adaptador LoRA fusionado: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Fork de vLLM: https://github.com/blairq/vllm-idiotsavant
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Compose de referencia: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Hermano 27B: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Papers citados en tags (arXiv): 2404.00456, 2405.16406, 2501.13484
