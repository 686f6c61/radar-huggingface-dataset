# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF es una derivación comunitaria, no oficial, del modelo multimodal zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab en formato GGUF. El modelo original de Z.ai es el primer GLM-5 entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo) y combina una arquitectura MoE de 320.000 millones de parámetros totales con 18.000 millones activos por token, 45 capas y 288 expertos enrutados por capa (se activan 8 más 1 experto compartido). La ventana de contexto original alcanza 1.048.576 tokens.

La versión de GCSA-AiLab aplica un proceso de "abliteration" y un LoRA v2 ya fusionado (no debe reaplicarse el adaptador original) para reducir el comportamiento de rechazo del modelo. Se distribuye como una colección de cuantizaciones GGUF en tres tamaños: Q4 (127,659 GiB), Q6 (218,759 GiB) y Q8_0 (310,318 GiB); el repositorio completo ocupa 705,2 GB. Según la model card, este GGUF no incluye proyector de visión independiente, por lo que debe emplearse para texto y código.

Es relevante ahora porque permite ejecutar localmente un MoE de gran escala con cuantización GGUF, aunque el volumen de las cuantizaciones lo sitúa fuera del alcance de equipos de consumo y lo restringe a servidores con múltiples GPU. La model card advierte explícitamente de que los filtros de seguridad se han reducido de forma significativa y recomienda uso en investigación o entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atención dispersa y lineal); 45 capas; 288 expertos enrutados por capa (8 activos + 1 experto compartido) |
| Parametros totales | 320B en el modelo original; 313.326.811.966 según los metadatos del Hub para esta versión |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantizacion | GGUF Q4, Q6, Q8_0 (etiquetas Q8, Q6, Q4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (colección de tres cuantizaciones); el modelo base usa el formato del repositorio upstream (no disponible) |

Otros datos del repositorio: pipeline image-text-to-text (el GGUF no incluye proyector de visión), 29.304 descargas, 16 likes, creado el 2026-09-22 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo base, zai-org/GLM-5.3-Flash, es un MoE nativo multimodal de 320B totales con 18B activos por token y 45 capas. Cada capa MoE enruta 8 de 288 expertos más un experto compartido. El entrenamiento de preentrenamiento empleó aproximadamente 30 billones (trillones) de tokens multimodales, según la model card upstream. Para controlar el coste de entradas largas, incorpora atención dispersa y atención lineal, lo que permite la ventana de hasta 1.048.576 tokens. Ofrece tres niveles de esfuerzo de razonamiento predefinidos.

La derivación publicada por GCSA-AiLab parte del modelo original, mergea un LoRA v2 sobre los pesos base y aplica técnicas de "abliteration" descritas como "RCO" y "GSQ" (etiquetas de la model card) para modificar el comportamiento de rechazo. No se detallan en la información disponible los hiperparámetros, el dataset ni el procedimiento exacto de ese proceso. Tampoco se especifica si hubo RLHF o DPO en el modelo base. La model card indica que el GGUF no incluye proyector de visión, por lo que la modalidad efectiva es solo texto, pese a la etiqueta de pipeline image-text-to-text del Hub.

## Capacidades

- Generación de texto y código, de acuerdo con la model card (el GGUF está pensado para texto y código).
- Planificación de secuencias de llamadas a herramientas para aplicaciones, según la descripción del modelo upstream.
- Tres niveles de esfuerzo de razonamiento seleccionables.
- Ventana de contexto muy amplia (hasta 1.048.576 tokens en la configuración original), con atención dispersa y lineal para reducir el coste de entradas largas.
- Capacidades multimodales de texto, imagen y vídeo en el modelo original; este GGUF no incluye proyector de visión, por lo que en la práctica limita el uso a texto y código.
- Comportamiento de rechazo reducido (abliteration), lo que cambia la respuesta en peticiones sensibles.
- Modalidades idiomatizadas: la model card del repositorio no indica idiomas; el modelo base no especifica el listado en la información disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: el uso de un modelo con rechazo reducido permite estudiar cómo varía el comportamiento del modelo al eliminar filtros; es adecuado porque la model card lo recomienda explícitamente para investigación y entornos controlados.
- Evaluación comparativa de cuantizaciones: comparar las salidas del mismo modelo en Q4, Q6 y Q8_0 permite medir el impacto de la cuantización en la calidad y la latencia, aprovechando las tres versiones publicadas en el mismo repositorio.
- Procesamiento offline de corpus largos: la ventana de 1.048.576 tokens (en el modelo original) permite resumir o analizar documentos muy extensos sin trocear, con la precaución de que el GGUF no incluye visión.
- Generación de código en entornos de pruebas: el modelo se ofrece como GGUF y puede ejecutarse con runners locales en pipelines de CI/CD, con revisión humana obligatoria por la falta de filtros de seguridad.
- Exploración de planes de llamadas a herramientas: el modelo upstream está descrito como capaz de planificar secuencias de tool calls para aplicaciones, y puede usarse para prototipar agentes en laboratorio antes de portar el flujo a un modelo de producción con salvaguardas.
- Experimentos de razonamiento con niveles de esfuerzo: los tres niveles de esfuerzo permiten ajustar el coste de cómputo por consulta en experimentos controlados, aunque no se disponible ningún dato de latency/throughput.
- Pruebas de inferencia de MoE de gran escala en infraestructura propia: permite validar la instalación de runners GGUF con modelos de 127 a 310 GiB antes de invertir en un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4 ≈ 127,659 GiB; Q6 ≈ 218,759 GiB; Q8_0 ≈ 310,318 GiB (tamaños de fichero indicados en la model card; la memoria real necesitará margen adicional para KV cache y overhead de runtime).
- No cabe en GPU de consumo: incluso la cuantización más pequeña (Q4, ~128 GiB) excede el VRAM de una RTX 4090 (24 GB) o de varias en el rango de 96-192 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por volumen de pesos, el despliegue exige servidores multi-GPU con cientos de GB de memoria agregada, y no se especifican modelos concretos (A100, H100, etc.) en la documentación disponible.
- Opciones de despliegue: formato GGUF, compatible con runners GGUF (por ejemplo, llama.cpp u Ollama); no se especifica la compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash (zai-org) | 320B | 18B | 1.048.576 | no disponible | MIT | Modelo base multimodal con visión; tres niveles de razón |
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF | 313.326.811.966 (metadatos) | no disponible (heredado 18B) | No se especifica para el GGUF; base 1.048.576 | GGUF Q4/Q6/Q8_0 | MIT | Derivación comunitaria sin proyector de visión, con abliteration y LoRA v2 mergeado |

No se dispone de información sobre otros modelos comparables en la documentación consultada. No hay datos de benchmarks que permitan comparar el rendimiento de esta derivación con el modelo base ni con alternativas.

## Limitaciones y advertencias

- La model card advierte de que el filtrado de seguridad de esta versión se ha reducido de forma significativa, por lo que puede generar contenido sensible, controvertido o inapropiado.
- No se recomienda su uso en entornos públicos, con usuarios menores de edad ni en aplicaciones que requieran alta seguridad.
- La model card recomienda uso en investigación, pruebas o entornos controlados y evitar el despliegue directo en producción o en aplicaciones comerciales de cara al público.
- Recomendación de supervisión en tiempo real y revisión manual de las salidas para evitar la difusión de contenido inapropiado.
- No se ofrecen garantías de seguridad por defecto; GCSA-AiLab declara no ser responsable de las consecuencias de su uso.
- El GGUF no incluye proyector de visión, por lo que no debe esperarse capacidad de procesar imágenes o vídeo pese a la etiqueta image-text-to-text del Hub.
- La model card indica que el LoRA v2 ya está fusionado: aplicar de nuevo el adaptador original no es correcto.
- Licencia MIT, según la licencia upstream; cualquier uso debe cumplir la legislación aplicable y las condiciones de la licencia MIT.
- El tamaño de las cuantizaciones (127 a 310 GiB) y de los pesos parciales descargados puede requerir almacenamiento y ancho de banda considerables; la model card sugiere elegir una sola versión para evitar descargar la colección completa.
- No se dispone de listado de idiomas ni de benchmarks, por lo que no es posible evaluar sesgos de idioma ni calidad objetiva con la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Licencia upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- GGUF Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- GGUF Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- GGUF Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Guía de uso en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/en.md
- Guía de uso en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/zh-CN.md
- Guía de uso en chino tradicional: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/zh-TW.md
- Guía de uso en japonés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/ja.md
- Guía de uso en coreano: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/ko.md
- Guía de uso en francés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/fr.md
- Guía de uso en portugués: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/pt.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Detalles técnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/technical-zh-CN.md
