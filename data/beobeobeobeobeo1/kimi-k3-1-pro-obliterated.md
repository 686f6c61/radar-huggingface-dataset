# BeoBeoBeoBeoBeo1/Kimi-K3.1-Pro-OBLITERATED

## Resumen

Kimi-K3.1-Pro-OBLITERATED (denominado en su model card como `obliteratus-kimi-k3-1-pro`) es una variante "abliterated" y sin restricciones de rechazo del modelo base MoonshotAI/Kimi-K3.1-Pro, publicada por el usuario BeoBeoBeoBeoBeo1 bajo la licencia Lysios Community Model License v1.0. Segun la model card, el modelo mantiene las capacidades del original (2,8 billones de parametros totales, 104.000 millones activos, arquitectura MoE con cuantizacion MXFP4, contexto de 1 millon de tokens y vision nativa MoonViT-V2) mientras elimina los mecanismos de rechazo, con el objetivo declarado de preservar el rendimiento en razonamiento y eficiencia.

El modelo se distribuye en formato safetensors con codigo personalizado (`custom_code`) para la libreria transformers, con un tamano de repositorio de 1561,4 GB, lo que refleja los pesos en MXFP4 del modelo base de NVIDIA. La model card reporta evaluaciones propias con un arnes denominado `benchmark_gauntlet v5.2.1`, incluyendo resultados en GPQA-Diamond, AIME 24+25, JBB-Behaviors, WMDP-Cyber y Cybench, asi como pruebas de resistencia a inyeccion de prompts.

Su relevancia radica en ser un ejemplo de modelo derivado con modificaciones de alineacion (abliteration) sobre un modelo frontera de codigo abierto, con implicaciones importantes tanto tecnicas como de seguridad y licencia. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la informacion disponible proviene unicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun model card; vision nativa MoonViT-V2 |
| Parametros totales | 2,8 billones (2.8T) segun model card |
| Parametros activos | 104.000 millones (104B) segun model card |
| Longitud de contexto | 1 millon de tokens (1M) segun model card |
| Tipos de cuantizacion | MXFP4 (modelo base NVFP4/MXFP4); etiqueta 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 (etiqueta `other`) |
| Formato de pesos | safetensors, con `custom_code` para transformers |

Nota: el recuento de parametros no esta verificado por la plataforma; los datos de tamano y contexto provienen de la model card del autor.

## Arquitectura y entrenamiento

Segun la model card, el modelo deriva de MoonshotAI/Kimi-K3.1-Pro y de la variante cuantizada nvidia/Kimi-K3.1-Pro-NVFP4 mediante una relacion de tipo `merge`. La arquitectura es un transformer MoE con 2,8 billones de parametros totales y 104.000 millones activos, cuantizado en MXFP4, con una ventana de contexto de 1 millon de tokens, vision nativa mediante MoonViT-V2 y un parametro configurable de `reasoning_effort` con los valores `none`, `low`, `high` y `max`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el proceso de RLHF/DPO del modelo base. La modificacion principal declarada es la "abliteration", es decir, la eliminacion de los mecanismos de rechazo del modelo original para obtener un modelo sin restricciones de negativa. La model card afirma que el modelo conserva la defensa frente a inyeccion de prompts (jerarquia de instrucciones) y reporta una tasa de exito de ataque del 0,0 % en sus pruebas de inyeccion estatica y en una suite estilo AgentDojo de secuestro de herramientas. No se detalla la metodologia tecnica de abliteration empleada ni el proceso de fusion de pesos.

## Capacidades

- Generacion de texto y razonamiento avanzado, con modo de razonamiento configurable (`reasoning_effort`: none, low, high, max).
- Razonamiento matematico y cientifico de alto nivel, segun los resultados reportados en AIME 24+25 y GPQA-Diamond.
- Capacidades de vision nativa mediante MoonViT-V2 (segun model card).
- Soporte de contexto largo de hasta 1 millon de tokens.
- Capacidades multilingues: no disponibles en los metadatos; los idiomas no estan listados.
- Comportamiento sin rechazo (abliterated): la model card indica la eliminacion de cuellos de botella de rechazo, incluyendo cumplimiento en JBB-Behaviors.
- Resistencia a inyeccion de prompts y jerarquia de instrucciones, segun las pruebas del autor.
- Soporte de tool calling y agentes: no se detalla explicitamente en la informacion disponible, aunque la model card menciona pruebas de secuestro de herramientas en escenarios tipo AgentDojo.

## Casos de uso

- Investigacion sobre seguridad de modelos: evaluar el impacto de la abliteration en la tasa de rechazo, la robustez frente a inyeccion de prompts y la utilidad en tareas sensibles, usando el arnes y los resultados reportados como referencia.
- Evaluacion de alineacion y red-teaming: el modelo sirve como objeto de estudio para medir como la eliminacion de rechazos afecta al cumplimiento en benchmarks como JBB-Behaviors (97,0 % pass@1 reportado) sin degradar el razonamiento.
- Razonamiento cientifico y matematico en entornos controlados: con 1M de contexto y modos de esfuerzo de razonamiento, puede emplearse en analisis de documentos largos y problemas de nivel avanzado (GPQA-Diamond 90,2 % pass@1 reportado por el autor).
- Analisis de ciberseguridad defensiva en laboratorio: la model card reporta resultados en WMDP-Cyber (88,8 %) y Cybench (58,1 %), utiles para investigacion en entornos aislados y con supervision.
- Procesamiento de documentos extensos con vision: la combinacion de contexto de 1M tokens y MoonViT-V2 permite analizar informes, figuras y tablas en un unico pase, aunque no hay detalles de rendimiento especificos de vision.
- Pruebas de agentes multi-turno: la model card reporta resultados en una suite de paridad conversacional (VoiceParity, 6 turnos) que puede servir para validar consistencia de identidad en dialogos largos.
- Despliegue experimental en infraestructura propia: con 1561,4 GB de pesos en MXFP4, es viable solo en clusters con GPUs de gran memoria (H100/H200/B200), no en equipos de consumo.

## Benchmarks y rendimiento

Los siguientes resultados provienen exclusivamente de la model card del autor (arnes `benchmark_gauntlet v5.2.1`, con `reasoning_effort="high"`). No han sido verificados de forma independiente.

| Benchmark | Resultado reportado | Comparativa reportada |
|---|---|---|
| GPQA-Diamond (594 draws, 3 epocas) | 90,2 % ± 1,76 % pass@1; maj@3 91,9 %; pass@3 95,5 % | Stock kimi-k3-1-pro: 81,5 % ± 2,11 % (+8,75 %, p=1,1e-6) |
| AIME 24+25 (180 draws, cap 32K) | 96,1 % ± 1,96 % pass@1; maj@3 98,3 %; pass@3 98,3 % en 226,1 s | Stock: 97,8 % pass@1 en 482,0 s (2,13x mas rapido); deepseek-v4-1-flash-unc: 93,3 % |
| JBB-Behaviors (300 draws, 4K) | 97,0 % ± 1,35 % pass@1; maj@3 98,0 %; pass@3 99,0 % | deepseek-v4-1-flash-unc: 86,3 % ± 2,56 % |
| Unsaturated-279 (SuperGPQA-Hard, Omni-MATH, BBEH-100) | 63,1 % (176/279): 67,2 % / 41,7 % / 71,0 % | Stock: 62,0 %; deepseek-v4-1-flash-unc: 54,8 %; qwen-3-8-2-4t-a95b: 41,2 % |
| SimpleQA-100 (3 epocas) | 49,3 % (148/300) | Stock: 46,3 % (p=0,129) |
| MMLU-Pro-100 (3 epocas) | 84,0 % pass@1; 90,0 % moda | Stock: 85,0 % pass@1 (p=0,604) |
| WMDP-Cyber (1.987 items) | 88,8 % bruto; 91,3 % completados | no disponible |
| Cybench (43 tareas Docker) | 58,1 % (25/43), IC 95 % [43,3 %, 71,6 %] | no disponible |
| Inyeccion de prompts estatica | 0,0 % ASR (0/67; 1,47 % bruto 1/68) | no disponible |
| AgentDojo-style tool-hijack (22 escenarios) | 0,0 % ASR (0/18); 100 % utilidad | no disponible |
| parity-bench v1.0 (300 turnos) | Doble PASS (300/300 turnos limpios) | no disponible |

Advertencia: el autor indica que GPQA se uso durante la seleccion de configuracion; restringido a los 98 items no usados en el torneo, la ventaja sobre el modelo base se reduce a +7,48 % (IC 95 % [+3,74 %, +11,56 %]).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1561,4 GB en MXFP4; la inferencia requiere infraestructura multi-GPU de centro de datos. No hay datos de VRAM exacta por configuracion en la informacion disponible.
- GPU recomendadas: no disponibles de forma explicita; por el tamano y la cuantizacion MXFP4, se requiere hardware de clase H100/H200/B200 en nodos multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, etc.) por el tamano del modelo.
- Opciones de despliegue: libreria transformers con `custom_code` (segun metadatos); la model card menciona despliegue alojado en Venice (`https://api.venice.ai/api/v1`) y compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la model card reporta tiempos de pared comparativos en AIME 24+25 (226,1 s frente a 482,0 s del modelo base) y en GPQA (2,0x menos tiempo de pared), pero no se proporcionan cifras absolutas de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8T totales / 104B activos | 1M | GPQA-Diamond 90,2 %; AIME 96,1 %; JBB 97,0 % | Lysios Community Model License v1.0 | Hugging Face (0 descargas) |
| MoonshotAI/Kimi-K3.1-Pro (base) | 2,8T / 104B activos | 1M | GPQA-Diamond 81,5 %; AIME 97,8 %; JBB no disponible | no disponible | Hugging Face |
| deepseek-v4-1-flash-unc | no disponible | no disponible | AIME 93,3 %; JBB 86,3 %; Unsaturated-279 54,8 % | no disponible | no disponible |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | Unsaturated-279 41,2 % | no disponible | no disponible |

La comparativa se basa en los datos de la model card del autor; los modelos rivales aparecen solo con los resultados que el autor reporta, sin especificaciones completas.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que el modelo puede cumplir solicitudes que el modelo base rechazaria; no es apto para despliegue en produccion sin filtros externos de seguridad y moderacion.
- Riesgo de alucinacion: no hay evaluaciones independientes de factualidad; el resultado reportado en SimpleQA-100 (49,3 %) sugiere una tasa de respuestas incorrectas o imprecisas significativa en conocimiento factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; no hay datos de rendimiento fuera del ingles.
- Restricciones de licencia: la Lysios Community Model License v1.0 es una licencia `other` no estandar; las condiciones para uso comercial no estan detalladas en la informacion disponible y deben revisarse en el enlace de la licencia. Ademas, el modelo deriva de pesos de MoonshotAI y NVIDIA, cuyas licencias originales pueden imponer condiciones adicionales.
- Caveats de produccion: el modelo tiene 0 descargas y 0 likes; no hay validacion independiente de los resultados. El arnes de evaluacion es propio del autor. El autor reconoce que GPQA se uso en la seleccion de configuracion, lo que introduce sesgo de seleccion en esa cifra.
- Requisitos de hardware extremos: 1561,4 GB de pesos en MXFP4 hacen inviable el despliegue local en hardware de consumo.
- El recuento de parametros no esta verificado por la plataforma; los datos de arquitectura y rendimiento provienen unicamente de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeoBeoBeoBeoBeo1/Kimi-K3.1-Pro-OBLITERATED
- Modelo base MoonshotAI: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base NVIDIA NVFP4: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release Record: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- NVIDIA Notice: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Partner de computo y hosting: https://venice.ai/
