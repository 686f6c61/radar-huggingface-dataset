# capyctl/Qwen3.6-35B-A3B-NVFP4

## Resumen

Qwen3.6-35B-A3B-NVFP4 es una conversión cuantizada del modelo Qwen3.6-35B-A3B de Qwen, publicada por el usuario capyctl bajo el paraguas del proyecto Shardio Labs (Keystone). Se trata de un checkpoint derivado de la build NVFP4 de NVIDIA, en el que se reemplazan las grandes proyecciones DeltaNet por matrices W4A16 NVFP4 con escalas de bloque ajustadas mediante búsqueda, manteniendo intactos los expertos NVFP4 de NVIDIA, la atención completa en FP8 y el resto de componentes (MTP, routers, normas, embedding y visión) byte a byte.

El modelo es un MoE (Mixture of Experts) de tipo qwen3_5_moe con 35B parámetros totales y 3B activos, orientado a generación de texto y conversación. Su relevancia radica en que reduce el tráfico lógico de pesos por token de 2.254.641.880 a 1.814.239.600 bytes (un 19,5% menos) respecto a la build de NVIDIA, con una pérdida de acuerdo offline de solo 0,54 puntos porcentuales, lo que se traduce en mejoras medidas de throughput en una GPU GB10 con vLLM 0.32.0 y decodificación especulativa DFlash2.

La ficha se centra en el checkpoint publicado en Hugging Face, no en el modelo base original de Qwen, cuyas especificaciones completas no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe / qwen3_6) con proyecciones DeltaNet y atención completa |
| Parametros totales | 35B (según nombre del modelo y base_model) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | Hasta 262k tokens (mencionado en pruebas de retrieval; no se garantiza precisión arbitraria a 262k) |
| Tipos de cuantizacion | NVFP4 (expertos y head), W4A16 NVFP4 (proyecciones DeltaNet), FP8 (atención completa) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería vllm) |
| Tamano del repo | 23.0 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B y nvidia/Qwen3.6-35B-A3B-NVFP4 |
| Revision publicada | cb64dfd952ed32865b3a7420d02d730522f498d8 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura MoE del modelo Qwen3.6-35B-A3B, con enrutamiento de 8 de 256 expertos por token y componentes DeltaNet (proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) junto con atención completa. La conversión realizada por Keystone (Shardio Labs) sustituye las proyecciones DeltaNet del modelo BF16 original por matrices W4A16 NVFP4 cuyas escalas de bloque se obtienen mediante búsqueda: cada bloque de 16 busca multiplicadores de escala entre 0,60 y 1,10 en pasos de 0,025, redondeando a FP8 antes de minimizar el error cuadrático de pesos. Los módulos qkv/z fusionados comparten una escala global compatible y se emplea la convención de empaquetado y escala global de ModelOpt.

Los expertos enrutados y compartidos, la head de salida, la atención completa en FP8, el MTP, los routers, las proyecciones pequeñas, las convoluciones, las normas, el embedding y los componentes de visión se conservan sin cambios respecto a la build de NVIDIA. No se realiza una nueva calibración de activaciones y no se afirma que la aritmética recurrente de DeltaNet se ejecute en NVFP4. No se dispone de información sobre el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y conversación multi-turno en modo texto.
- Razonamiento con modo thinking (etiquetas think), desactivable; las pruebas offline se hicieron con thinking desactivado.
- Razonamiento matemático: 234/250 en GSM8K en la configuración DFlash2 sobre GB10.
- Generación de código: 159/164 en HumanEval en la misma configuración.
- Tool calling / function calling: 30/30 en la batería de pruebas de herramientas.
- Recuperación y extracción de información en contextos largos: 60/60 observaciones de código y 180/180 códigos en documentos de hasta 220k tokens de entrada; copia estricta 100/100 en documentos de 2000 tokens.
- Capacidades de visión heredadas de la build de NVIDIA (los pesos de visión se conservan byte a byte, aunque no se detallan en la información disponible).
- Decodificación especulativa compatible con DFlash2 (bloque 8) en vLLM 0.32.0.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262k tokens, lo que permite incluir historiales largos y documentación de producto en el prompt sin truncar; su modo thinking permite razonar antes de responder en casos complejos.
- Generación de código en producción: con 159/164 en HumanEval y soporte de tool calling (30/30), puede integrarse en pipelines de CI/CD para autocompletado, generación de tests o revisión de código asistida por herramientas.
- Razonamiento matemático y resolución de problemas: 234/250 en GSM8K lo hace adecuado para asistentes de cálculo, verificación de operaciones y tutoría matemática en entornos con GPU de gama alta o GB10.
- Procesamiento de documentos largos y extracción estructurada: las pruebas de retrieval hasta 220k tokens y la copia estricta 100/100 en documentos de 2000 tokens lo habilitan para extracción de campos, resumen de contratos o análisis de informes extensos.
- Agentes multi-paso con uso de herramientas: el soporte de function calling y el modo thinking permiten construir agentes que planifican, invocan APIs y verifican resultados en varios pasos.
- Despliegue en infraestructura compacta (GB10): el checkpoint está optimizado para una única GB10 con vLLM 0.32.0 y Keystone 0.1.12, con 129,7 tokens/s en un stream y 328,4 tokens/s en ocho streams en pruebas cortas, lo que lo hace viable para servicios de inferencia en hardware de borde o estaciones de trabajo.
- Servicio de inferencia de alto rendimiento con decodificación especulativa: DFlash2 con bloque 8 alcanza longitudes aceptadas de 3,513 a 4,231 tokens y tasas de aceptación de draft del 35,89% al 46,16% entre 8k y 110k, útil para reducir latencia en producción.

## Benchmarks y rendimiento

Resultados medidos en una GB10 con vLLM 0.32.0, thinking por defecto, temperatura 0, EOS normal, un calentamiento y tres rondas medidas. Los valores de throughput son tokens/s agregados de finalización por tiempo de pared de ronda; la decodificación de contexto largo es post-primer-token.

| Configuracion | Short 1 stream | Short 8 streams | Decode 32k / 110k | GSM8K | Tools | HumanEval |
|---|---:|---:|---|---:|---:|---:|
| Este checkpoint, vLLM 0.32 DFlash2 | 129.7 | 328.4 | 137.6 / 130.6 | 234/250 | 30/30 | 159/164 |
| NVIDIA, mismo setup DFlash2 | 119.0 | 336.5 | 135.0 / 114.3 | 229/250 | 30/30 | 156/164 |
| NVIDIA GB10 vLLM MTP4 (receta publicada, reproducida en 0.32) | 103.7 | 304.3 | 101.8 / 90.0 | 231/250 | 30/30 | 159/164 |
| Alternativa combinada (atención completa también NVFP4), mismo DFlash2 | 127.1 | 338.7 | 133.0 / 114.0 | 231/250 | 30/30 | 154/164 |

Acuerdo offline con respuestas BF16 (200 prompts, 20.102 posiciones, thinking desactivado):

| Layout | Bytes lógicos/token | Acuerdo BF16 |
|---|---:|---:|
| NVIDIA | 2.254.641.880 | 19.506/20.102 (97,0351%) |
| Este checkpoint | 1.814.239.600 | 19.398/20.102 (96,4979%) |
| Alternativa combinada | 1.694.963.920 | 19.356/20.102 (96,2889%) |

Otras métricas: retrieval 60/60 observaciones y 180/180 códigos en documentos de 32k a 220k tokens; copia estricta 100/100 con Wilson95 96,30–100%; longitudes aceptadas DFlash2 de 3,513/3,770/3,784/4,231 y aceptación de draft de 35,89%/39,57%/39,77%/46,16% a 8k/32k/64k/110k. La ejecución con archivos enviados da 128,6/336,3 tokens/s agregados a 1/8 streams, 131,2 de decodificación a un stream y 140,3 tokens/s en una única petición de 110k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 23,0 GB, por lo que los pesos requieren al menos esa cantidad de memoria más overhead de KV cache, estados y activaciones.
- GPU recomendadas: el checkpoint está validado en una GB10 (GPU de NVIDIA para estaciones de trabajo con memoria unificada). No se proporcionan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM 0.32.0 con Keystone 0.1.12 (receta de despliegue incluida en el repositorio de Shardio Labs); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 129,7 tokens/s en un stream y 328,4 tokens/s en ocho streams en pruebas cortas; 137,6 y 130,6 tokens/s de decodificación a 32k y 110k respectivamente; 140,3 tokens/s en una petición única de 110k con archivos enviados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GB10, DFlash2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (capyctl/Qwen3.6-35B-A3B-NVFP4) | 35B totales / 3B activos | Hasta 262k | 129,7/328,4 tok/s short; 137,6/130,6 decode 32k/110k; GSM8K 234/250; HumanEval 159/164 | Apache 2.0 | Hugging Face |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | 35B totales / 3B activos | Hasta 262k | 119,0/336,5 tok/s short; 135,0/114,3 decode 32k/110k; GSM8K 229/250; HumanEval 156/164 | Apache 2.0 | Hugging Face |
| Alternativa combinada (atención completa NVFP4) | 35B totales / 3B activos | Hasta 262k | 127,1/338,7 tok/s short; 133,0/114,0 decode 32k/110k; GSM8K 231/250; HumanEval 154/164 | Apache 2.0 | No disponible como checkpoint publicado en la información proporcionada |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | Hasta 262k | No medido en la información disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La aritmética recurrente de DeltaNet no se ejecuta en NVFP4; la conversión afecta solo a las proyecciones DeltaNet, no al estado recurrente.
- Los datos de acuerdo offline (96,4979%) no equivalen a precisión de tarea ni emulan la cuantización de activaciones y KV del motor; las comprobaciones de formato en CPU y el acuerdo offline no cualifican un motor de inferencia.
- El checkpoint pierde throughput en ocho streams cortos frente a NVIDIA con la misma configuración DFlash2 (328,4 frente a 336,5 tokens/s).
- La alternativa combinada obtiene menor HumanEval (154/164) y peor rendimiento que NVIDIA DFlash2 a 32k/110k, por lo que no fue elegida.
- Las pruebas de retrieval y copia estricta son finitas y no garantizan precisión arbitraria a 262k tokens.
- Las diferencias pequeñas en métricas de precisión no establecen una ventaja de precisión frente al baseline.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero deben respetarse las condiciones de los modelos base (Qwen y NVIDIA).
- Requiere vLLM 0.32.0 y Keystone 0.1.12 en un entorno con CUDA; no se documentan alternativas de despliegue.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/capyctl/Qwen3.6-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- Evidencia de tráfico y acuerdo: https://github.com/shardiolabs/recipes/blob/main/comparisons/qwen3.6-35b-a3b-builds-gb10/tensors/results/family-ablation.json
- Repositorio Keystone: https://github.com/shardiolabs/keystone
- Receta de despliegue vLLM: https://github.com/shardiolabs/recipes/tree/main/vllm/qwen3.6-35b-a3b-shardiolabs-nvfp4-gb10
