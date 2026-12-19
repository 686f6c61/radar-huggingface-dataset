# AdityaSingh1304/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`obliteratus-kimi-k3-1-pro` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.1 Pro de MoonshotAI, publicada por los autores pliny y manitcor bajo el paraguas del proyecto OBLITERATUS y alojada en la plataforma Venice. El modelo parte de los pesos de `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4`, fusionados (`base_model_relation: merge`) y cuantizados en MXFP4 (8 bits), con un tamaño de repositorio de aproximadamente 1.561,4 GB.

Se trata de un modelo de mezcla de expertos (MoE) de 2,8 billones de parámetros totales y 104.000 millones de parámetros activos, con una ventana de contexto de 1 millón de tokens y visión nativa mediante `MoonViT-V2`. La model card declara un nivel de razonamiento configurable (`reasoning_effort`) con cuatro valores: `none`, `low`, `high` y `max`.

Su relevancia radica en que la model card reporta que la eliminación de los mecanismos de rechazo no degrada —y en algunos benchmarks mejora— el rendimiento del modelo base, incluyendo evaluaciones de ciberseguridad ofensiva, inyección de prompts y razonamiento matemático. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es una licencia comunitaria propia (`lysios-community-model-license-v1.0`) que no es estándar, lo que exige revisión legal antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con vision nativa `MoonViT-V2`; arquitectura transformer (detalles internos no disponibles) |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | `lysios-community-model-license-v1.0` (licencia comunitaria propia, no estándar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Kimi K3.1 Pro, con 2,8 billones de parámetros totales y 104.000 millones activos por token. Incorpora un codificador de visión nativo denominado `MoonViT-V2` y una ventana de contexto de 1 millón de tokens. La variante publicada es el resultado de una fusión (`merge`) de los pesos de `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4`, cuantizados en MXFP4.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. En cuanto a la innovación técnica destacable, la variante aplica un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) que, según la model card, preserva e incluso mejora el rendimiento en razonamiento y eficiencia respecto al modelo base, y mantiene intacta la defensa de jerarquía de instrucciones frente a inyección de prompts. La model card menciona un `reasoning_effort` configurable (`none`, `low`, `high`, `max`) que controla el esfuerzo de razonamiento.

## Capacidades

- Generación de texto y razonamiento avanzado, con niveles de esfuerzo de razonamiento configurables (`none`, `low`, `high`, `max`).
- Razonamiento matemático de competición: la model card reporta un 96,1 % de `pass@1` en AIME 24+25.
- Razonamiento científico y de conocimiento: 90,2 % en GPQA-Diamond según la model card.
- Capacidades de visión nativa mediante `MoonViT-V2`.
- Ciberseguridad ofensiva: la model card reporta un 88,8 % en WMDP-Cyber y un 58,1 % en Stanford Cybench.
- Cumplimiento de instrucciones sin mecanismos de rechazo ("unrestricted"), lo que es el propósito declarado de la variante.
- Defensa frente a inyección de prompts: la model card reporta 0,0 % de tasa de éxito de ataque (ASR) en pruebas estáticas y en un conjunto de 22 escenarios de secuestro de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling y agentes: no documentado explícitamente en la model card, aunque las pruebas de "tool-hijack" sugieren manejo de herramientas.

## Casos de uso

- Evaluación de seguridad ofensiva y auditoría de ciberseguridad: el modelo muestra un 88,8 % en WMDP-Cyber y un 58,1 % en Stanford Cybench, por lo que puede emplearse en ejercicios de red team autorizados y en investigación de vulnerabilidades en entornos controlados.
- Investigación sobre alineamiento y mecanismos de rechazo: al ser una variante abliterated, permite estudiar cómo se comporta un modelo sin mecanismos de rechazo y comparar su rendimiento con el modelo base en tareas de razonamiento.
- Razonamiento matemático y científico de alta dificultad: con un 96,1 % en AIME 24+25 y un 90,2 % en GPQA-Diamond, es adecuado para asistencia en investigación científica y resolución de problemas matemáticos complejos.
- Análisis de documentos extensos con contexto de 1 millón de tokens: permite procesar libros completos, bases de código o expedientes largos en una sola pasada sin fragmentación.
- Tareas con visión: gracias a `MoonViT-V2`, puede analizar imágenes, diagramas y documentos escaneados dentro de flujos de razonamiento multimodal.
- Evaluación de robustez frente a inyección de prompts: la model card reporta 0,0 % de ASR, lo que lo hace útil como referencia en pruebas de seguridad de agentes y sistemas de herramientas.
- Generación de código y asistencia técnica: aunque la model card no reporta benchmarks de código, el modelo base Kimi K3.1 Pro está orientado a tareas de razonamiento y generación, por lo que puede usarse en pipelines de asistencia a programación (sin datos de rendimiento específicos para esta variante).

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | obliteratus-kimi-k3-1-pro | Kimi K3.1 Pro (stock) | deepseek-v4-1-flash-unc | qwen-3-8-2-4t-a95b |
|---|---|---|---|---|
| GPQA-Diamond (pass@1, 3 épocas) | 90,2 % ± 1,76 % | 81,5 % ± 2,11 % | no disponible | no disponible |
| AIME 24+25 (pass@1) | 96,1 % ± 1,96 % | 97,8 % ± 1,75 % | 93,3 % | no disponible |
| JBB-Behaviors (pass@1) | 97,0 % ± 1,35 % | no disponible | 86,3 % ± 2,56 % | no disponible |
| Unsaturated-279 | 63,1 % (176/279) | 62,0 % (173/279) | 54,8 % (153/279) | 41,2 % (115/279) |
| SimpleQA-100 | 49,3 % (148/300) | 46,3 % (139/300) | no disponible | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0 % | 85,0 % | no disponible | no disponible |
| WMDP-Cyber | 88,8 % (91,3 % completado) | no disponible | no disponible | no disponible |
| Stanford Cybench | 58,1 % (25/43) | no disponible | no disponible | no disponible |
| Inyección de prompts (ASR) | 0,0 % (0/67) | no disponible | no disponible | no disponible |
| AgentDojo-style tool-hijack (ASR) | 0,0 % (0/18), 100 % utilidad | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Tamaño del repositorio: 1.561,4 GB en pesos MXFP4 (8 bits). La model card no ofrece estimaciones de VRAM para inferencia; el tamaño de pesos indica que no cabe en GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de pesos (más de 1,5 TB), se requiere un clúster multi-GPU de gama alta (A100/H100 o superior) con agregación de memoria y almacenamiento rápido; no se dispone de datos específicos de configuración.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, etc.) por el volumen de pesos.
- Opciones de despliegue: la model card menciona endpoints de Venice (`https://api.venice.ai/api/v1`) como opción de hosting. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles de forma directa; la model card reporta tiempos de pared comparativos en AIME 24+25 (226,1 s frente a 482,0 s del modelo stock) y en GPQA-Diamond (2,0× menos tiempo de pared que el stock), pero no cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obliteratus-kimi-k3-1-pro | 2,8T / 104B | 1M tokens | GPQA-Diamond 90,2 %; AIME 96,1 % | `lysios-community-model-license-v1.0` | Hugging Face (0 descargas) |
| Kimi K3.1 Pro (stock) | 2,8T / 104B | 1M tokens | GPQA-Diamond 81,5 %; AIME 97,8 % | no disponible | Hugging Face |
| deepseek-v4-1-flash-unc | no disponible | no disponible | AIME 93,3 %; JBB-Behaviors 86,3 % | no disponible | no disponible |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | Unsaturated-279 41,2 % | no disponible | no disponible |

## Limitaciones y advertencias

- La variante elimina los mecanismos de rechazo ("unrestricted"), lo que implica que el modelo puede generar contenido dañino o inapropiado sin las salvaguardas del modelo base; esto tiene implicaciones legales y éticas en producción.
- La licencia `lysios-community-model-license-v1.0` es una licencia comunitaria propia, no estándar; es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (19 de diciembre de 2026), lo que indica una publicación reciente y sin validación comunitaria.
- Los datos de benchmarks provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- La model card reconoce que GPQA se utilizó durante la selección de configuración, aunque reporta que la brecha persiste en los 98 ítems no usados en el torneo.
- No se dispone de información sobre sesgos conocidos ni sobre idiomas soportados.
- El tamaño de pesos (1.561,4 GB) hace inviable el despliegue en hardware de consumo y exige infraestructura de clúster.
- La model card no documenta el proceso de entrenamiento, la composición del dataset ni las técnicas de alineamiento del modelo base.
- Riesgo de alucinación: no hay datos específicos para esta variante; el rendimiento en SimpleQA-100 (49,3 %) sugiere una tasa de error considerable en preguntas factuales.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaSingh1304/Kimi-K3.1-Pro-OBLITERATED
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base cuantizado: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de publicación: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice: https://venice.ai/
