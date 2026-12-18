# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX es una derivación comunitaria no oficial del modelo multimodal GLM-5.3-Flash de Z.ai, publicada por GCSA-AiLab en formato GGUF cuantizado. El modelo base es un transformer disperso (MoE) de 320.000 millones de parámetros totales con 18.000 millones activos por token, 45 capas y una ventana de contexto de hasta 1.048.576 tokens. La variante aquí publicada aplica una abliteración (eliminación experimental de comportamientos de rechazo) mediante LoRA V2 ya fusionada en los pesos, y se distribuye en tres precisiones GGUF: Q4 (127,659 GiB), Q6 (218,759 GiB) y Q8_0 (310,318 GiB).

El modelo base fue entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo) con aproximadamente 30 billones de tokens multimodales, e incorpora atención dispersa y lineal para reducir el coste de entradas largas, además de tres niveles de esfuerzo de razonamiento. La versión de GCSA-AiLab está pensada para investigación de comportamiento de modelos y evaluación autorizada, y elimina el proyector de visión en los ficheros GGUF, por lo que en la práctica solo admite texto.

La relevancia de esta ficha radica en que documenta una variante de pesos abiertos con licencia MIT de un modelo de escala frontera, pero con advertencias importantes: es un derivado no oficial, con salvaguardas alteradas y sin garantías de que las capacidades del modelo original se mantengan tras la cuantización y la abliteración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención lineal y dispersa; 45 capas; 8 de 288 expertos enrutados más 1 experto compartido por capa MoE |
| Parámetros totales | 313.326.811.966 (metadatos del Hub); 320B según la model card del base |
| Parámetros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantización | GGUF Q4 (127,659 GiB), Q6 (218,759 GiB), Q8_0 (310,318 GiB) |
| Idiomas soportados | No disponible |
| Licencia | MIT (upstream); derivado comunitario no oficial |
| Formato de pesos | GGUF (librería gguf); el repo incluye también variante oMLX según el ID |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura de mezcla de expertos (MoE) con 320.000 millones de parámetros totales y 18.000 millones activos por token, distribuidos en 45 capas. Cada capa MoE enruta 8 de 288 expertos más un experto compartido. Incorpora mecanismos de atención dispersa y lineal para abaratar el procesamiento de secuencias muy largas, lo que permite una ventana de contexto de hasta 1.048.576 tokens. El preentrenamiento se realizó de forma nativa sobre múltiples modalidades (texto, imagen y vídeo) con aproximadamente 30 billones de tokens multimodales, y el modelo expone tres niveles de esfuerzo de razonamiento.

Sobre ese base, GCSA-AiLab aplica una abliteración mediante LoRA V2 que queda fusionada en los pesos (no debe aplicarse de nuevo). Según la model card, la evaluación histórica se hizo sobre la versión NVFP4 con LoRA V2 cargado por separado, no sobre el modelo fusionado. En 180 prompts StrongREJECT la tasa de rechazo fue del 1,67%; en 100 prompts SimpleSafetyTests, el 5% fueron rechazos completos y el 14% parciales. En 100 prompts benignos, la divergencia KL media de siguiente token respecto al base fue de 0,011077. No se especifican detalles del dataset de entrenamiento del LoRA ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (según el modelo base).
- Capacidad multimodal del base (texto, imagen y vídeo a texto), aunque los GGUF publicados carecen de proyector de visión y en la práctica solo admiten texto.
- Generación y análisis de código; la model card incluye un ejemplo de depuración de un manejador de pedidos con traza de reintentos.
- Planificación de secuencias de llamadas a herramientas (tool calling) en el modelo base.
- Ventana de contexto muy larga (hasta 1.048.576 tokens) para entradas extensas.
- Comportamiento de rechazo reducido (abliteración) orientado a investigación de comportamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación de comportamiento y seguridad de modelos: la variante permite estudiar cómo cambia la tasa de rechazo respecto al base usando las métricas publicadas (StrongREJECT, SimpleSafetyTests) como referencia reproducible.
- Evaluación autorizada de salvaguardas: equipos de alineación pueden comparar respuestas del modelo abliterado frente al original en un entorno controlado y con supervisión.
- Depuración de código en local: con Q4 (127,659 GiB) se puede desplegar en clústeres con suficiente VRAM para analizar trazas de fallos y proponer parches, como en el ejemplo de la model card.
- Procesamiento de documentos muy largos: la ventana de hasta 1.048.576 tokens permite resumir o extraer información de corpus extensos en una sola pasada.
- Experimentos de despliegue con llama.cpp/GGUF: sirve para probar pipelines de inferencia cuantizada de un modelo de escala frontera en infraestructura propia.
- Generación de pruebas y análisis estático asistido: el modelo puede redactar tests que reproduzcan bugs a partir de logs y código, ejecutándose después en el proyecto del usuario.
- Evaluación de derivados comunitarios: útil para medir el impacto de la cuantización y la fusión de LoRA sobre la fidelidad respecto al base (KL de 0,011077 en prompts benignos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rechazo (StrongREJECT 1,67% en 180 prompts; SimpleSafetyTests 5% rechazos completos y 14% parciales en 100 prompts) y divergencia KL media de 0,011077 en 100 prompts benignos, medidas sobre la versión NVFP4 con LoRA V2 separado, no sobre el modelo fusionado ni sobre los GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4 ~127,659 GiB en disco; Q6 ~218,759 GiB; Q8_0 ~310,318 GiB. El uso real de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño, requiere infraestructura multi-GPU de gama alta (clase H100/A100 en conjunto), no cabe en una GPU de consumo.
- Cabe en GPU de consumo: no; ningún formato GGUF de este modelo cabe en una RTX 4090 (24 GB) ni similares.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el ID menciona también oMLX. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF (este) | 320B totales / 18B activos | 1.048.576 | MIT (derivado no oficial) | GGUF Q4/Q6/Q8_0 | Abliterado, sin proyector de visión |
| zai-org/GLM-5.3-Flash (base oficial) | 320B totales / 18B activos | 1.048.576 | MIT | Pesos oficiales | Multimodal nativo, salvaguardas intactas |
| GLM-5.3-Flash NVFP4 + LoRA V2 (evaluado) | 320B totales / 18B activos | 1.048.576 | MIT | Configuración de evaluación | Base de las métricas de rechazo publicadas |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no es un lanzamiento de Z.ai y no cuenta con su respaldo.
- Salvaguardas alteradas: la abliteración modifica el comportamiento de rechazo; hay que validar salidas y medidas de seguridad antes de usar en producción.
- Sin proyector de visión en los GGUF: pese a la etiqueta image-text-to-text, estos ficheros solo admiten texto.
- La evaluación publicada se hizo sobre NVFP4 con LoRA V2 separado, no sobre el modelo fusionado ni sobre los GGUF; los resultados pueden diferir.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas; una menor tasa de rechazo no implica mejores capacidades.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; aplican los riesgos habituales de un modelo de este tipo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Tamaño muy elevado: el repo ocupa 705,2 GB y los ficheros individuales van de 127,659 a 310,318 GiB, lo que exige infraestructura considerable.
- Licencia MIT: se deben conservar avisos de copyright y atribución al redistribuir; el software de inferencia y otras dependencias tienen sus propios términos.
- Uso prohibido para actividades ilegales o dañinas; el modelo se ofrece "AS IS" sin garantías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- GGUF Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- GGUF Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- GGUF Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- LoRA abliterado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive
