# AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4

## Resumen
AEON4-35B-A3B-LIBERATED-NVFP4 es una version cuantizada en NVFP4 (FP4 de 4 bits con escalado por bloque) de AEON4-35B-A3B-LIBERATED-BF16, un modelo de mezcla de expertos (MoE) multimodal derivado de Qwen4-35B-A3B de Alibaba. El autor, AEON-7, aplica una modificacion quirurgica de pesos (abliteracion) para eliminar los rechazos del modelo original y distribuye el resultado en formato safetensors compatible con transformers y vLLM.

El modelo combina 35 000 millones de parametros totales con aproximadamente 3 000 millones activos por token, lo que permite inferencia rapida en hardware pequeno como una DGX Spark o un GB10. Incluye capacidades de razonamiento con etiquetas think, tool calling, vision (pipeline image-text-to-text), decodificacion especulativa con un drafter DFlash2 y prediccion multi-token (MTP).

Su relevancia radica en dos factores: por un lado, la cuantizacion NVFP4 y el soporte de paralelismo tensorial (TP=1 a TP=4) en DGX Spark, GB10 y ROCm; por otro, la eliminacion de rechazos verificada empiricamente (de 87/108 a 2/108 en el caso NVFP4) manteniendo o mejorando la puntuacion en 240 items de prueba (88,75% frente a 85,0% del Qwen4 original en modo leniente). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), variante qwen4_moe, transformador multimodal (image-text-to-text) |
| Parametros totales | ~35 000 millones (35B) |
| Parametros activos | ~3 000 millones (3B) por token |
| Longitud de contexto | no disponible (el tag indica long-context, sin cifra publicada) |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits, mixed-precision), FP8 y BF16 (variantes del mismo fork) |
| Idiomas soportados | en (ingles), segun el campo language de la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 66,0 GB) |
| Modelo base | AEON-7/AEON4-35B-A3B-LIBERATED-BF16 (relacion: quantized) |
| Pipeline | image-text-to-text (multimodal, vision) |
| Tags tecnicos | blackwell, nvfp4, fp8, modelopt, vllm, speculative-decoding, mtp, dflash, dgx-spark, gb10, abliterated, uncensored |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos basada en la implementacion qwen4_moe de Qwen4-35B-A3B: 35B parametros totales con 3B activos por token, orientada a alto rendimiento en inferencia. La model card no publica detalles del entrenamiento original (numero de tokens, composicion del dataset ni uso de RLHF/DPO); esa informacion no esta disponible en la documentacion proporcionada.

Lo que si se documenta es el proceso de modificacion: AEON4 sustituye unicamente una pequena region de los pesos del modelo original para eliminar rechazos, dejando el resto intacto. El autor reporta evaluaciones emparejadas con los mismos prompts y jueces que Qwen4-35B-A3B: el modelo original rechaza 87 de 108 prompts dificiles y AEON4 rechaza 2/108 (0/108 en BF16 y FP8), mientras que en 240 items de capacidad el resultado pasa de 85,0% a 88,75% (+3,75 puntos en modo leniente; 77,9% empatado en modo estricto). Para acelerar la generacion se apoya en decodificacion especulativa con el drafter DFlash2 y en MTP, con una mejora reportada de hasta 2,49x respecto a vLLM estandar sobre una DGX Spark en la configuracion NVFP4 recomendada.

## Capacidades
- Generacion de texto y conversacion multirrurno en ingles.
- Razonamiento con modo de pensamiento: la model card menciona etiquetas think.
- Tool calling / function calling, con el modelo etiquetado como agentic.
- Razonamiento multi-paso orientado a agentes.
- Vision / multimodalidad: pipeline image-text-to-text (referencia de imagen a texto).
- Contexto largo (long-context, sin longitud exacta publicada).
- Inferencia acelerada con decodificacion especulativa (drafter DFlash2) y prediccion multi-token (MTP).
- Comportamiento sin rechazos (refusal-removed / uncensored), con 2/108 rechazos frente a 87/108 del modelo original.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso
- Agentes autonomos y flujos multi-paso: el modelo soporta tool calling y etiquetas think, lo que permite construir agentes que planifican, invocan herramientas y revisan resultados en un bucle; sus 3B parametros activos mantienen baja la latencia.
- Atencion al cliente automatizada con contexto largo: la ventana long-context permite mantener conversaciones multi-turno extensas y reutilizar historial sin truncar; el formato NVFP4 reduce el coste de servir el modelo.
- Analisis de imagenes y documentos: al ser image-text-to-text, se puede usar para describir capturas, extraer datos de imagenes o responder preguntas sobre contenido visual en un pipeline de entrada completa.
- Despliegue en borde o laboratorio con DGX Spark / GB10: los scripts de inicio rapido (1, 2 y 4 Sparks; TP=1 a TP=4) permiten levantar el servidor vLLM con un solo comando, util para prototipado en hardware compacto.
- Generacion de codigo y asistencia tecnica: el modelo hereda las capacidades de Qwen4 y anade tool calling, integrable en herramientas de edicion de codigo o revisores de pull requests.
- Evaluacion de seguridad y alineacion: al estar abliterado, sirve como referencia en estudios de investigacion sobre comportamiento sin rechazos, util para comparar con la version stock bajo los mismos prompts.
- Inferencia de alto rendimiento en produccion: la combinacion NVFP4 + DFlash2 + MTP reporta hasta 2,49x el throughput de vLLM estandar en una DGX Spark, adecuada para servicios concurrentes con presupuesto de VRAM limitado.
- Uso en ROCm/AMD: el script TP=2 para dos Radeon AI PRO R9700 (64 GB totales) amplia las opciones de despliegue fuera de NVIDIA.

## Benchmarks y rendimiento
Los unicos datos publicados en la model card son comparativas lado a lado con Qwen4-35B-A3B sobre los mismos prompts y jueces:

| Metrica | Qwen4-35B-A3B (stock) | AEON4-35B-A3B-LIBERATED-NVFP4 |
|---|---|---|
| Rechazos en 108 prompts dificiles | 87/108 | 2/108 (0/108 en BF16 y FP8) |
| Rechazos en 90 peticiones inofensivas | 19/90 | 0/90 |
| Capacidad en 240 items (modo leniente) | 85,0% | 88,75% (+3,75 pts) |
| Capacidad en 240 items (modo estricto) | 77,9% | 77,9% (empate) |
| Throughput vLLM en 1x DGX Spark (NVFP4) | referencia | hasta 2,49x |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa; el repo pesa 66,0 GB, por lo que el conjunto de pesos deja de caber en GPUs de consumo individuales en esta cuantizacion.
- Configuraciones documentadas y probadas:
  - 1x DGX Spark (TP=1), perfil dedicado o compartido, con NVFP4, FP8 o BF16.
  - 2x DGX Spark (TP=2) en FP8 y BF16 (configuraciones medidas); NVFP4 TP=2 disponible pero no benchmarkeado en esa imagen.
  - 4x DGX Spark (TP=4) en NVFP4 (derivada, sin benchmark publicado).
  - 2x AMD Radeon AI PRO R9700 (32 GB cada una, 64 GB totales, gfx1201, ROCm) en FP8; puede funcionar en otros rigs ROCm con al menos 64 GB totales de VRAM.
- GPU recomendadas: DGX Spark/GB10 y Radeon AI PRO R9700; no se documentan configuraciones con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; con 66 GB de pesos no es viable en una sola GPU consumer convencional.
- Opciones de despliegue: vLLM mediante scripts Compose del autor (quickstart-dedicated.sh, quickstart-shared.sh, quickstart-fp8-single.sh, quickstart-bf16-single.sh, quickstart-fp8-tp2.sh, quickstart-bf16-tp2.sh, quickstart-nvfp4-tp2.sh, quickstart-nvfp4-tp4.sh, quickstart-rocm-r9700.sh).
- Latencia y throughput: hasta 2,49x frente a vLLM estandar en una DGX Spark con NVFP4; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-NVFP4 | ~35B totales / ~3B activos | no disponible (long-context) | 88,75% en 240 items (leniente); 2/108 rechazos | Apache 2.0 | Hugging Face, safetensors, NVFP4/FP8/BF16 |
| Qwen4-35B-A3B (stock) | ~35B totales / ~3B activos | no disponible | 85,0% en 240 items (leniente); 87/108 rechazos | no disponible en la informacion | referenciado como base de AEON4 |
| AEON-7/AEON4-35B-A3B-LIBERATED-BF16 | ~35B totales / ~3B activos | no disponible | 0/108 rechazos (BF16 y FP8) segun la card | Apache 2.0 | Hugging Face |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: hereda los sesgos del modelo base Qwen4-35B-A3B; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no se publica tasa de alucinacion; el modo de razonamiento con etiquetas think y el contexto largo no eliminan este riesgo.
- Al ser un modelo abliterado (sin rechazos), puede generar contenido que el modelo original bloquearia; cualquier despliegue en produccion debe anadir filtros externos y politicas de contenido.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta verificado ni documentado.
- Limitacion de contexto: aunque se etiqueta como long-context, no se publica la longitud exacta, por lo que no se puede planificar el uso sin verificar.
- Restricciones de licencia: Apache 2.0 permite uso comercial; hay que conservar los avisos de licencia y el atributo correspondiente.
- Caveats de produccion: las configuraciones NVFP4 TP=2 y TP=4 estan marcadas como derivadas y no benchmarkeadas en esa imagen; el perfil compartido de DGX Spark reduce rendimiento y capacidad; la cuantizacion a 4 bits puede degradar tareas sensibles a precision.
- No esta disponible la arquitectura exacta de atencion ni los datos de entrenamiento del modelo original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Repositorio GitHub: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED
- Guia de despliegue manual: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED/blob/main/docs/manual-deploy.md
- Configuraciones de despliegue: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED/blob/main/AGENTS.md#setups
- Script de inicio rapido DGX Spark dedicado: https://raw.githubusercontent.com/AEON-7/AEON4-35B-A3B-LIBERATED/main/compose/quickstart-dedicated.sh
- Soporte al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
