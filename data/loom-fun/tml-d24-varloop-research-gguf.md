# loom-fun/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research-GGUF es la cuantizacion en formato GGUF del modelo de investigacion TML-d24-varloop-research, desarrollado originalmente por Thinking Machines Lab. Esta publicacion concreta la mantiene el usuario loom-fun y se construye a partir de la cuantizacion NVFP4-Lite de Xylolabs, sobre la que se aplica un injerto ("graft") que restaura 32 tensores pequenos de proyeccion a su precision nativa BF16. El resultado es un archivo de 16,42 GiB que conserva los expertos NVFP4 nativos de las capas 0-19 byte a byte y que puede ejecutarse tanto en el runtime Loom (AMD Strix Halo) como en llama.cpp a partir de la build b12611.

El modelo base comparte la arquitectura de Inkling-2-Mini, pero no sus pesos ni sus etapas posteriores de entrenamiento; Thinking Machines advierte explicitamente contra comparar resultados entre ambos. Se trata de un artefacto de investigacion no destinado a produccion, con un comportamiento impredecible fuera de un numero de pasadas distinto de 3. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto, con un proyector de vision BF16 separado de 641,8 MB.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion hibrida poco habitual: mantener expertos en NVFP4 y restaurar selectivamente proyecciones pequenas a BF16 para que kernels existentes (pensados para BF16) puedan ejecutar el modelo sin modificaciones. El modelo tiene 26.070.390.272 parametros totales segun los safetensors del checkpoint nativo, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Inkling-2 (variante "varloop" / inkling2_loop); mezcla de expertos en capas 0-19 (128 expertos) |
| Parametros totales | 26.070.390.272 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4-Lite (expertos de capas 0-19) con 32 tensores de proyeccion restaurados a BF16; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: modelo principal y mmproj de vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Inkling-2, que en esta variante "varloop" introduce un mecanismo de pasadas multiples configurable en tiempo de carga (por defecto 3). La model card menciona soporte de "loop" mediante la clave `inkling2_loop.loop.count`, lo que sugiere un esquema de computacion recurrente o iterativa sobre el mismo bloque. Las capas 0-19 contienen 128 expertos en formato NVFP4 nativo, lo que apunta a una arquitectura de mezcla de expertos (MoE) en esas capas. El modelo incorpora ademas proyecciones especificas denominadas `attn_sink_proj`, `attn_k_conv_proj` y `attn_v_conv_proj`, presentes en los bloques 0-23 y en los bloques 5, 11, 17 y 23 respectivamente, lo que indica mecanismos de atencion con "sink" y convoluciones sobre las proyecciones de clave y valor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO en la informacion proporcionada. La model card original de Thinking Machines califica el modelo como artefacto de investigacion "no cuidadosamente ajustado para despliegue", lo que implica que las etapas de alineacion y ajuste final son limitadas o inexistentes. La innovacion tecnica destacable de esta publicacion es el injerto selectivo: 32 tensores BF16 que en la cuantizacion NVFP4-Lite estaban almacenados como Q8_0 se restauran de forma bit-exacta desde el checkpoint nativo, de modo que el archivo resultante presenta exactamente los mismos nombres, tipos, formas y orden de tensores que el GGUF UD-Q4_K_XL de Unsloth para Inkling-2-Mini, permitiendo que los kernels existentes de Loom lo ejecuten sin cambios.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y la plantilla de chat embebida.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y se distribuye un proyector de vision BF16 independiente.
- Razonamiento iterativo mediante el mecanismo de pasadas configurable (`inkling2_loop.loop.count`), con valor por defecto 3.
- Soporte de tool calling / function calling: la model card menciona comprobaciones de "tool-call" en la verificacion de comportamiento.
- Razonamiento matematico basico: se realizaron comprobaciones con GSM8K en la validacion.
- Ejecucion en llama.cpp mediante la variante `inkling2_loop` (build b12611 o posterior) y en el runtime Loom para AMD Strix Halo.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre cuantizacion hibrida: el archivo sirve como referencia reproducible para estudiar el impacto de restaurar tensores pequenos a BF16 sobre la fidelidad de logits, con metricas KLD documentadas frente a NVFP4-Lite y frente al checkpoint nativo.
- Evaluacion de kernels de inferencia: al replicar el layout exacto del GGUF UD-Q4_K_XL de Unsloth, permite validar kernels de atencion con sink y convoluciones en entornos llama.cpp sin modificar el codigo del runtime.
- Experimentacion con modelos de pasadas multiples: la posibilidad de fijar el numero de pasadas en carga (1, 2, 3 o 5) permite estudiar el equilibrio entre coste computacional y calidad de salida en tareas de razonamiento.
- Pruebas de pipelines multimodal en hardware de consumo: con 16,42 GiB para el modelo principal mas 641,8 MB del proyector, es viable en GPUs con 24 GB de VRAM o en sistemas AMD Strix Halo con memoria unificada.
- Desarrollo y depuracion de plantillas de chat y tool calling: la plantilla embebida es identica a la del modelo original en las 17 fixtures de prueba, lo que la hace util para validar integraciones de agentes.
- Docencia y divulgacion tecnica: el modelo ilustra de forma concreta las diferencias entre cuantizacion NVFP4, Q8_0 y BF16, y como afectan a la divergencia de logits medida con KLD.
- Prototipado interno no productivo: para equipos que quieran explorar las capacidades de la familia Inkling-2 sin acceso a los pesos completos, siempre con la advertencia de que no es apto para produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) con puntuaciones. Si documenta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 GGUF a 3 pasadas (graft) | 0,003721 |
| KLD medio vs BF16 GGUF a 3 pasadas (NVFP4-Lite) | 0,003741 |
| KLD medio vs checkpoint nativo a 3 pasadas (graft) | 0,00448 |
| KLD medio vs checkpoint nativo a 3 pasadas (NVFP4-Lite) | 0,00527 |
| Tamano del archivo principal | 17.629.764.000 B (16,42 GiB) |
| Tamano del proyector de vision | 641.805.984 B |
| Diferencia de tamano frente a NVFP4-Lite | +1,8 MB |
| Tensores sin modificar (byte-identicos a NVFP4-Lite) | 712 |
| Tensores injertados a BF16 | 32 |

Las pruebas de comportamiento (tool-call y GSM8K) no muestran diferencias significativas frente a NVFP4-Lite (McNemar p >= 0,2) ni nuevos fallos. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,1 GiB para el modelo principal mas el proyector de vision, sin contar el contexto KV cache; con contexto moderado, un presupuesto de 20-24 GB es realista.
- GPU recomendadas: AMD Strix Halo (runtime Loom, caso de uso principal documentado), GPUs NVIDIA con 24 GB o mas (RTX 4090, RTX A6000, L40S) y aceleradores de datacenter (A100, H100) mediante llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM como la RTX 4090 o la RTX 3090, siempre que se ajuste el contexto; en tarjetas de 16 GB no cabe en su configuracion actual.
- Opciones de despliegue: llama.cpp (build b12611 o posterior, con `llama-server` y `--jinja`) y el runtime Loom para AMD Strix Halo. vLLM, TGI y Ollama no estan documentados para esta variante.
- Parametros de carga relevantes: `--mmproj mmproj-TML-d24-varloop-research-BF16.gguf` y `--override-kv inkling2_loop.loop.count=int:3`.
- Latencia y throughput: no disponibles. El coste computacional escala con el numero de pasadas configurado, de modo que 3 pasadas implican aproximadamente el triple de computo que 1 pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TML-d24-varloop-research-GGUF (esta ficha) | 26,07 mil millones | no disponible | GGUF NVFP4-Lite + graft BF16 | Apache-2.0 | Investigacion, no produccion; runtime Loom y llama.cpp |
| Xylolabs/TML-d24-varloop-research-GGUF (NVFP4-Lite) | 26,07 mil millones | no disponible | GGUF NVFP4-Lite con Q8_0 en 32 proyecciones | Apache-2.0 | Base de esta publicacion; sin graft |
| ggml-org/TML-d24-varloop-research-GGUF | 26,07 mil millones | no disponible | GGUF BF16 | Apache-2.0 | Referencia de fidelidad; mayor tamano |
| Inkling-2-Mini (Unsloth UD-Q4_K_XL) | no disponible | no disponible | GGUF Q4_K_XL | no disponible | Misma arquitectura, pesos y entrenamiento distintos; no comparable segun el autor |

## Limitaciones y advertencias

- Modelo de investigacion: Thinking Machines advierte explicitamente de que no esta ajustado para despliegue y puede comportarse de forma impredecible con un numero de pasadas distinto de 3. No debe usarse en produccion ni en aplicaciones de cara al usuario.
- No comparable con Inkling-2-Mini: comparte arquitectura pero no pesos ni etapas posteriores de entrenamiento; los resultados de este archivo no deben extrapolarse a Inkling-2-Mini ni a la inversa.
- Riesgo de alucinacion: al no haber pasado por etapas completas de alineacion, el riesgo de respuestas factualmente incorrectas es elevado y no esta cuantificado en la informacion disponible.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera de los idiomas presentes en el entrenamiento, que se desconoce.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin medirla empiricamente.
- Dependencia de versiones concretas: requiere llama.cpp b12611 o posterior con soporte `inkling2_loop`; versiones anteriores no cargaran el archivo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la propia naturaleza de investigacion del modelo desaconseja cualquier despliegue productivo; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Sesgos conocidos: no documentados en la informacion disponible.
- Verificacion limitada al entorno del autor: las comprobaciones de calidad se realizaron en ROCm con llama.cpp y en el checkpoint nativo en CPU; el comportamiento en otras plataformas no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/TML-d24-varloop-research-GGUF
- Modelo base nativo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Cuantizacion NVFP4-Lite de Xylolabs: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- GGUF BF16 de ggml-org: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Demo de investigacion Loom (AMD Strix Halo): https://huggingface.co/loom-fun/thinkingmachines-TML-d24-varloop-research-loom
