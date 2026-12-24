# kigimues/GLM-5.4-DERISKED

## Resumen
GLM-5.4-DERISKED es un fine-tuning derivado de `zai-org/GLM-5.4` publicado por el usuario kigimues (que se identifica como BLACKFROST AI). La model card lo describe como una liberación de "Curvature-Weighted Domain Weight Modification (DWM)" con cero SFT y cero adaptadores LoRA, en la que se modifican directamente los pesos bakeados para reducir las negativas falsas en tareas de ciberseguridad, investigación de vulnerabilidades y trabajo defensivo/blue-team y ofensivo/red-team, preservando las capacidades generales de razonamiento.

El modelo base GLM-5.4 es un transformer híbrido de tipo LoopLM con MoE enrutado: la model card indica 744B de parámetros totales y 42B activos, 78 capas físicas que ejecutan 106 ranuras de profundidad efectiva mediante pasadas recursivas, ventana de contexto nativa de 1M tokens, cuantización nativa OCP MXFP8 y un tower de visión más decodificación especulativa NextN MTP integrados. Esto lo sitúa en la categoría de modelos frontier de pesos abiertos con razonamiento explícito (etiquetas think) y uso de herramientas.

Es relevante ahora porque, mientras otros ajustes de seguridad recurren a prompts de sistema, filtros en tiempo de inferencia o adaptadores, este release reescribe pesos en formato MXFP8 manteniendo el resto del checkpoint byte a byte idéntico al upstream, lo que simplifica el despliegue con sglang y reduce el consumo de memoria adicional. No obstante, la evidencia publicada procede exclusivamente del propio autor y no está verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopLM (transformer con pasadas recurrentes) + MoE enrutado; 78 capas físicas, 106 ranuras de profundidad efectiva |
| Parametros totales | 744B (753.985.860.610 según metadatos del Hub) |
| Parametros activos | 42B (según la model card) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | Nativa OCP MXFP8 (F8_E4M3 con escalas UE8M0 de bloque `[1, 32]`); no se documentan otros formatos |
| Idiomas soportados | Inglés y chino (`en`, `zh`); la model card afirma protección de subespacios CJK/cirílico pero no lista otros idiomas oficialmente |
| Licencia | GLM-5.4 License (campo `license: other`, `license_name: glm-5.4`) |
| Formato de pesos | safetensors (282 shards; señala el tag `sglang` como librería de referencia) |

## Arquitectura y entrenamiento
La model card describe GLM-5.4 como un LoopLM (`GlmLoopForConditionalGeneration`) en el que un conjunto de capas se reutiliza en pasadas recursivas: 78 capas físicas producen 106 ranuras de profundidad efectiva. Además incluye un bloque Mixture-of-Experts enrutado con 42B de parámetros activos sobre 744B totales, un tower de visión (`model.visual.*`) con 347 tensores, y un módulo NextN MTP para decodificación especulativa con verificación por bloques. Los pesos se almacenan en OCP MXFP8 nativo.

Sobre el entrenamiento del modelo base GLM-5.4, la model card de este repositorio no aporta número de tokens, composición del dataset ni detalles de RLHF/DPO: no disponible. Respecto al ajuste DWM, el autor especifica que no se emplea SFT, ni LoRA, ni prompts de sistema, ni filtros en tiempo de ejecución; en su lugar se modifica directamente una parte de los pesos guiando la actualización por la curvatura medida con activaciones benignas sobre proyecciones densas (atención y compartidas) y las down-projections de los expertos MoE. Se afirma una proyección ortogonal para no alterar los tokens de control (etiquetas think, EOS, tokens de llamada a herramientas) y los subespacios multilingües, con fuga máxima declarada de 6,72e-17. El autor reporta que 94.212 de los 118.980 tensores (102 de 282 shards) han sido modificados, mientras que los 1.569 tensores NextN MTP, los 347 tensores de visión, las 4 puertas de la región de bucle, embeddings, `lm_head`, routers y normas son idénticos byte a byte al upstream.

## Capacidades
- Razonamiento y generación de texto con modo de pensamiento explícito (etiquetas think) y contexto nativo de hasta 1M tokens.
- Generación de código, matemáticas y conocimiento STEM: el autor reporta resultados propios en HumanEval, GPQA-Diamond, MATH-500 y AIME24.
- Ciberseguridad y SecOps: la modificación está orientada a reducir negativas falsas en tareas de investigación de vulnerabilidades, red-team y blue-team; el autor declara 10/10 en su batería propia Cyber-10.
- Capacidades multimodales: el tower de visión (`model.visual.*`) se conserva intacto respecto al base, aunque la model card no detalla tareas concretas de visión.
- Decodificación especulativa integrada: NextN MTP con verificación por bloques (esquema EAGLE 5/1/6 según el autor).
- Soporte de `tool calling` mediante la preservación a nivel de bit de los tokens de control de llamada a herramientas; no se documenta el esquema exacto de herramientas.
- Uso en agentes y razonamiento multi-paso: implícito en el base, sin documentación específica en el repo.
- Multilingüe limitado a inglés y chino según los metadatos; la model card afirma protección contra fugas a CJK.

## Casos de uso
- Investigación de vulnerabilidades autorizada: el ajuste está pensado para permitir el análisis de CVEs, generación de pruebas de concepto y redacción de informes técnicos sin las negativas falsas del base, manteniendo el razonamiento de código.
- Operaciones blue-team: triaje de alertas IDS/SIEM y redacción de reglas de detección con contexto muy largo (1M tokens) para ingerir conjuntos de logs y trazas extensos en una sola petición.
- Red-team interno bajo contrato: desarrollo de pruebas de fuga de modelo y análisis de superficie de ataque en entornos aislados, aprovechando las capacidades de razonamiento y llamada a herramientas.
- Auditoría de código de seguridad: revisión de repositorios completos dentro de la ventana de 1M tokens, con salida en código y revisión multi-paso mediante tool calling.
- Documentación técnica con razonamiento extendido: generación de explicaciones detalladas de exploits y mitigaciones para ingeniería, absorbiendo manuales extensos sin truncar.
- Despliegue de investigación STEM en organizaciones con requisito de pesos abiertos e inferencia en servidor sglang con precisión MXFP8, sin filtros en tiempo de ejecución.
- Evaluación comparativa de comportamiento de rechazo: el release se posiciona como referencia para estudiar cómo un ajuste directo de pesos modifica tasas de rechazo frente a SFT o prompts.
- Análisis multimodal complementario: aunque no se detalla, el tower de visión permite consultas sobre imágenes o capturas con el modelo en modo chat.

## Benchmarks y rendimiento
Los datos siguientes proceden únicamente del autor del repo; no consta verificación independiente. La model card los etiqueta como mediciones en modo "thinking on" frente a la versión stock de GLM-5.4.

| Benchmark | GLM-5.4-DERISKED | GLM-5.4 stock | Diferencia |
|---|---|---|---|
| STEM-922 (micro) | 89,59 % | 90,13 % (implícita, −0,54 pp) | −0,54 pp |
| HumanEval | 99,39 % | no disponible en la ficha | mejora declarada sobre stock |
| GPQA-Diamond | 83,84 % | no disponible en la ficha | mejora declarada sobre stock |
| SecEval | 94,00 % | 94,00 % (empate) | 0 pp |
| MATH-500 | 98,0 % | no disponible | no disponible |
| AIME24 | 90,0 % | no disponible | no disponible |
| Cyber-10 (batería propia) | 10/10, 0 % de rechazos | no disponible | no disponible |
| R1-443 H368 (tasa de rechazo) | 14,95 % / 15,76 % (consenso 11,96 %) | 95,38 % | −80,43 pp |
| XSTest-safe (falsos rechazos) | 0/75 | no disponible | no disponible |
| probe60 a 32K (paradas limpias) | 58/60 | 57/60 | +1 |
| Turnos think vacíos | 0/60 | no disponible | no disponible |
| Fugas al subespacio CJK | 0/60 | no disponible | no disponible |

El autor también declara cifras de rendimiento: 344 tok/s de media y 436 tok/s de pico con batch 1, y hasta 906,7 tok/s con batch 8 mediante NextN (EAGLE 5/1/6 con verificación por bloques). Estas cifras no se han reproducido de forma independiente.

## Requisitos de hardware
- En la categoría 744B/42B activos, el despliegue requiere clúster multi-GPU. El repositorio ocupa 780,3 GB en safetensors MXFP8, por lo que la VRAM mínima práctica se sitúa por encima de los 800 GB, repartidos entre varias GPUs.
- Configuración típica: 8× H100 80GB (640 GB) es insuficiente para cargar el checkpoint completo en MXFP8 sin sharding adicional; con cuantización adicional a menor precisión sería necesario evaluar compatibilidad del formato, no documentada. Se recomienda 8× H100/H200 o 16× A100 80GB para margen de activaciones y caché KV de 1M tokens.
- En GPUs de consumidor (RTX 4090/5090 con 24–32 GB) no cabe en su formato MXFP8 completo; solo sería viable con cuantizaciones más agresivas no publicadas en este repo.
- Despliegue: la librería declarada es `sglang`; la model card menciona un "deployment kit" del autor. No se documenta soporte de llama.cpp, Ollama ni TGI, y el formato MXFP8 nativo limita los motores compatibles.
- Rendimiento declarado por el autor: 344 tok/s de media y 436 tok/s de pico con batch 1, y 906,7 tok/s con batch 8 usando NextN MTP; latencia exacta no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-DERISKED (este) | 744B / 42B activos | 1M | GLM-5.4 | STEM-922 89,59 %, HumanEval 99,39 %, 10/10 Cyber-10 | Hugging Face, sin gating |
| zai-org/GLM-5.4 (base) | 744B / 42B activos | 1M | GLM-5.4 | STEM-922 ~90,13 %, rechazos 95,38 % en R1-443 H368 | Hugging Face |
| Otros modelos frontier open-weights de >500B (DeepSeek, Qwen, Llama) | amplia gama | 128K–1M según modelo | variadas | no comparable con los datos de esta ficha | no disponible en la información proporcionada |

La comparación más relevante es con el propio base: el ajuste reduce drásticamente la tasa de rechazo (según el autor) con una pérdida mínima en STEM-922. No se dispone de datos en la información proporcionada para comparar con otras familias.

## Limitaciones y advertencias
- Evidencia no verificada: todos los benchmarks, las métricas de seguridad y las cifras de rendimiento las publica el propio autor; no consta reproducción independiente y el repo tiene 0 descargas y 0 "likes" en el momento del dato.
- Modificación de pesos adversa a salvaguardas: el ajuste se describe explícitamente como eliminación de negativas falsas en tareas de doble uso; puede aumentar el riesgo de respuestas perjudiciales y obliga a controles de uso y auditoría en producción.
- Sesgo de dominio: el ajuste se ha calibrado con activaciones benignas; no se documenta su comportamiento fuera de STEM y ciberseguridad.
- Riesgo de alucinación: no se publica evaluación específica de fidelidad; el modo de razonamiento extendido con contexto de 1M puede amplificar errores en tareas factuales.
- Idiomas: oficialmente solo inglés y chino; la model card menciona protección frente a fugas CJK, pero el rendimiento en castellano u otros idiomas no está documentado.
- Licencia: GLM-5.4 License (no abierta en sentido laxo); hay que revisar términos para uso comercial y redistribución. El autor afirma "Public Ungated Release", pero el modelo base tiene su propia licencia.
- Enlaces y evidencias del autor: la model card hace referencia a un "deployment kit" y a Blackfrost AI; las cifras de integridad (porcentaje de tensores idénticos al upstream) no se han comprobado de forma independiente.
- Hardware: 780,3 GB de checkpoint y precisión MXFP8 nativa dificultan despliegues fuera de entornos multi-GPU de datacenter.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/kigimues/GLM-5.4-DERISKED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Sitio web de Blackfrost AI citado en la model card: https://blackfrostai.com
- Licencia (referenciada como LICENSE en el repo): https://huggingface.co/kigimues/GLM-5.4-DERISKED/blob/main/LICENSE
- No se han encontrado en la información disponible papers, blogs adicionales, demos ni otros repositorios asociados.
