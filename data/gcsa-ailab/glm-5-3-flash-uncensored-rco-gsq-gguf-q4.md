# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4 es una derivacion comunitaria de GLM-5.3-Flash, el modelo multimodal de Z.ai (familia GLM-5) entrenado nativamente sobre texto, imagenes y video. La publica GCSA-AiLab como un unico archivo GGUF cuantizado a Q4, con ajustes experimentales de "abliteration" y un LoRA V2 ya fusionado (merge) en los pesos, orientados a reducir las negativas (refusals) del modelo original.

El modelo base es un MoE disperso de 320B parametros totales con 18B activos por token, 45 capas y 8 de 288 expertos enrutados mas un experto compartido por capa MoE. Su ventana de contexto original alcanza 1.048.576 tokens, con atencion dispersa y lineal para abaratar entradas largas, y ofrece tres niveles de esfuerzo de razonamiento.

Es relevante ahora porque permite ejecutar en local, mediante llama.cpp y formatos GGUF, un modelo de clase fronteriza con contexto de un millon de tokens, y ademas en una variante sin filtros de rechazo para investigacion de comportamiento. La contrapartida es un peso de 127,659 GiB en disco y la perdida del proyector de vision en esta conversion a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (45 capas; 8 de 288 expertos enrutados + 1 experto compartido por capa MoE); atencion dispersa y lineal |
| Parametros totales | 320B (313.326.811.966 segun metadatos del Hub) |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | Q4 (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia upstream: MIT) |
| Formato de pesos | GGUF (archivo unico `GLM-5.3-Flash-Uncensored-GSQ-RCO-Q4.gguf`, ~127,659 GiB) |

## Arquitectura y entrenamiento

El modelo base, zai-org/GLM-5.3-Flash, es el primer GLM-5 entrenado de forma nativa en multiples modalidades: interpreta texto, imagenes y video y produce texto, codigo o secuencias de llamadas a herramientas. El preentrenamiento empleo aproximadamente 30 billones (30 trillions) de tokens multimodales. La arquitectura combina capas MoE con atencion dispersa y lineal, lo que reduce el coste computacional en entradas largas y permite sostener una ventana de hasta 1.048.576 tokens. Dispone de tres niveles de esfuerzo de razonamiento seleccionables.

Esta derivacion concreta incorpora un LoRA V2 fusionado en los pesos (no debe aplicarse de nuevo) y ajustes de "abliteration" para reducir negativas. La model card no detalla la composicion exacta del dataset de ajuste ni si hubo RLHF o DPO en el modelo base; solo reporta un experimento historico sobre GLM-5.3-Flash NVFP4 con LoRA V2 cargado por separado (el modelo fusionado no se probo): divergencia KL media de 0,011077 en 100 prompts benignos, tasa de rechazo del 1,67% en 180 prompts StrongREJECT, y 5% de rechazos completos y 14% parciales en 100 prompts SimpleSafetyTests. Los autores advierten que estos datos no miden exactitud ni completitud de las respuestas.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens (segun la configuracion original).
- Razonamiento con tres niveles de esfuerzo configurables.
- Escritura y analisis de codigo, incluida la generacion de tests y el diagnostico de errores a partir de registros.
- Planificacion de secuencias de llamadas a herramientas (tool calling) en el modelo base.
- Capacidad multimodal de entrada (texto, imagen y video) en el modelo base; no obstante, segun la model card, estos archivos GGUF se distribuyen sin proyector de vision y deben usarse para texto.
- Reduccion experimental de negativas (abliteration) para investigacion de comportamiento.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision de codigo y depuracion asistida: el modelo puede recibir un manejador de pedidos y un registro de fallos (es el ejemplo de prompt de la model card) y trazar un bug, proponer el arreglo minimo y escribir un test de reproduccion. La ventana larga permite incluir ficheros y logs extensos en un solo contexto.
- Analisis de repositorios completos: con hasta 1.048.576 tokens de contexto en la configuracion original, se pueden pasar varios ficheros fuente y documentacion para buscar problemas de concurrencia o de gestion de estado.
- Procesamiento de documentos y registros muy largos: resumenes, extraccion de entidades o reconciliacion de eventos sobre trazas de servidor, expedientes o bases de conocimiento extensas en un unico prompt.
- Investigacion sobre seguridad y alineacion de modelos: la tasa de rechazo medida (1,67% en StrongREJECT, 5% completo y 14% parcial en SimpleSafetyTests) convierte a esta variante en objeto de estudio para analizar como el abliteration afecta a las negativas y a la fidelidad respecto al modelo base.
- Evaluacion de degradacion por cuantizacion: el repositorio permite comparar el comportamiento del Q4 fusionado frente al modelo original en FP8/NVFP4, midiendo la divergencia KL reportada como referencia (0,011077).
- Asistentes tecnicos de dominio interno en entornos aislados: despliegue con llama.cpp en servidores on-premise para consultas sobre documentacion interna, sin dependencia de API externa.
- Generacion de guiones y documentacion tecnica a partir de especificaciones extensas, aprovechando la capacidad de razonamiento por niveles de esfuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos medidos son las metricas de comportamiento frente a rechazos y divergencia respecto al base:

| Medicion | Resultado | Condiciones |
|---|---|---|
| Divergencia KL media (siguiente token) | 0,011077 | 100 prompts benignos, GLM-5.3-Flash NVFP4 + LoRA V2 cargado por separado |
| Tasa de rechazo (StrongREJECT) | 1,67% | 180 prompts, evaluacion automatica de la respuesta final |
| Rechazos completos (SimpleSafetyTests) | 5% | 100 prompts |
| Rechazos parciales (SimpleSafetyTests) | 14% | 100 prompts |

Advertencia de la propia model card: los resultados aplican solo a la configuracion indicada, las variantes cuantizadas pueden diferir y estas cifras no miden la exactitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4 ocupa aproximadamente 127,659 GiB en disco; el consumo en memoria depende del runtime y de la longitud de contexto. Para texto con contexto corto se necesita una GPU de 128 GB (o superior) o una configuracion multi-GPU; con contexto muy largo la memoria KV puede dispararse, ya que las cacheas crecen linealmente con la ventana.
- GPU recomendadas: H100 80 GB en configuracion multi-GPU (2 o mas, reparto por capas), A100 80 GB en multi-GPU. En una sola GPU de 80 GB no cabe el archivo completo en Q4.
- Cabe en GPU consumer: no. Incluso una RTX 4090 (24 GB) queda muy lejos; solo es viable con offloading masivo a CPU/RAM y rendimiento practico muy bajo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si el runtime soporta la arquitectura), y servidores compatibles con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`. No se indica soporte de vLLM o TGI para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (320B totales, 18B activos) cabe esperar una latencia alta por token y un throughput bajo en configuraciones con offloading, pero no hay cifras publicadas.
- La model card indica que estos archivos no incluyen proyector de vision, por lo que no debe esperarse soporte de imagenes o video en esta conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4 (este) | 320B totales / 18B activos | 1.048.576 (original) | MIT | GGUF Q4 | Hugging Face, 3.612 descargas |
| zai-org/GLM-5.3-Flash (base oficial) | 320B / 18B activos | 1.048.576 | MIT | Pesos oficiales (FP8/NVFP4) | Hugging Face |
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-GSQ-RCO-GGUF-Original-Archive | 320B / 18B activos | 1.048.576 | MIT | GGUF (archivo original) | Hugging Face |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA | Adaptador sobre el base | 1.048.576 | MIT | LoRA | Hugging Face |

La comparativa real se reduce a variantes de la misma familia; no hay datos en la informacion proporcionada para contrastar contra otros MoE multimodales de la misma escala. La diferencia clave frente al modelo oficial es la reduccion experimental de negativas y la cuantizacion Q4; frente al LoRA original, este repositorio ya trae el adaptador fusionado y no requiere cargarlo aparte.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: la model card avisa de que el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido inapropiado. No es adecuado para entornos publicos, usuarios menores de edad ni aplicaciones con requisitos de seguridad elevados.
- Riesgo de alucinacion: las salidas pueden ser inexactas; la reduccion de rechazos no implica mejor exactitud ni capacidades intactas.
- Sin vision en esta conversion: aunque el modelo base acepta imagenes y video, los archivos GGUF no incluyen proyector de vision; usese solo para texto.
- No aplicar dos veces el LoRA: el modelo ya incorpora el LoRA V2 fusionado; cargarlo de nuevo corrompe los pesos.
- Las mediciones de rechazo se obtuvieron sobre otra configuracion (NVFP4 + LoRA separado) y no sobre este merge Q4; las cifras pueden variar.
- Requisitos de licencia: MIT, pero el autor exige conservar los avisos de copyright y la atribucion al redistribuir, y cumplir la licencia upstream de zai-org/GLM-5.3-Flash.
- Es un derivado no oficial de la comunidad; no cuenta con soporte ni respaldo de Z.ai.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue equilibrado.
- Cuidado con el contexto: la ventana de hasta 1.048.576 tokens es la del modelo original y presupone hardware y runtime capaces de gestionarla; en GGUF Q4 con offloading la memoria KV sera el cuello de botella.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Licencia MIT del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA abliterado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Tablas de evaluacion del LoRA: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo original del GGUF: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive
- Documentacion en castellano-lenguas del repo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4/blob/main/docs/en.md
