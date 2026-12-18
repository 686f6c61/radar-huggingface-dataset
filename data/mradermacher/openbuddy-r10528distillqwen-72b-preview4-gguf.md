# mradermacher/OpenBuddy-R10528DistillQwen-72B-Preview4-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas del modelo OpenBuddy-R10528DistillQwen-72B-Preview4, un modelo conversacional de 72.700 millones de parámetros derivado de Qwen2.5 y publicado por OpenBuddy. Este repositorio concreto está mantenido por mradermacher, que distribuye los pesos originales en formato GGUF con distintos niveles de compresión (Q2_K hasta Q8_0) para facilitar su ejecución en hardware con memoria limitada mediante llama.cpp y herramientas compatibles.

El modelo base es un destilado de la serie OpenBuddy R10528 sobre Qwen-72B, orientado a conversación multilingüe en ocho idiomas (chino, inglés, francés, alemán, japonés, coreano, italiano y finés). Al tratarse de un repositorio de cuantizaciones, no aporta arquitectura ni entrenamiento propios: la ficha describe el modelo subyacente y las opciones de cuantización disponibles.

Es relevante ahora porque permite desplegar un modelo de 72B en configuraciones de una o dos GPU de consumo o en servidores con memoria justa, a costa de cierta pérdida de precisión, y porque está etiquetado como compatible con endpoints y orientado a uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5); detalles finos no disponibles |
| Parametros totales | 72.706.203.648 (72,7B) |
| Parametros activos | No aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | zh, en, fr, de, ja, ko, it, fi |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo base. Los metadatos lo etiquetan como qwen2.5, lo que sugiere que OpenBuddy-R10528DistillQwen-72B-Preview4 se construyó a partir de Qwen2.5-72B mediante destilación o ajuste fino sobre el conjunto de datos R10528 de OpenBuddy. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

El trabajo específico de este repositorio consiste en la conversión a GGUF y la generación de cuantizaciones estáticas (sin imatrix ni weighted quants, según indica el autor). Se ofrecen desde Q2_K (29,9 GB) hasta Q8_0 (77,4 GB), con recomendaciones explícitas para Q4_K_S y Q4_K_M ("fast, recommended") y Q6_K ("very good quality"). Los archivos de mayor tamaño se dividen en dos partes.

## Capacidades

- Generación de texto conversacional multilingüe en ocho idiomas (zh, en, fr, de, ja, ko, it, fi).
- Razonamiento y respuesta a instrucciones, propio de un modelo ajustado para conversación.
- Capacidad de código y matemáticas: no confirmada explícitamente en la información disponible, aunque esperable en la familia Qwen2.5.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Visión o audio: no disponible; el repositorio no incluye proyector multimodal (skip_mmproj vacío).
- Compatibilidad con endpoints: etiquetado como "endpoints_compatible".

## Casos de uso

- Asistente conversacional multilingüe en producción: el modelo cubre ocho idiomas y puede gestionar diálogos multi-turno; su tamaño de 72B permite respuestas de mayor calidad que modelos de 7B-13B en tareas abiertas.
- Despliegue en servidores con VRAM limitada: las cuantizaciones Q4_K_S (44 GB) y Q4_K_M (47,5 GB) permiten ejecutar el modelo en una única GPU de 48 GB (A6000, L40S) o en dos RTX 4090 con offload parcial.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de Q2_K frente a Q8_0 en perplejidad y calidad de generación antes de fijar una configuración de producción.
- Procesamiento de documentos y resúmenes en varios idiomas: con contexto largo (no confirmado) y buen dominio multilingüe, adecuado para tareas de extracción y síntesis.
- Chat interno para equipos técnicos: la variante Q6_K (64,4 GB) ofrece calidad cercana a la original en un servidor con dos GPU de 48 GB.
- Prototipado local con llama.cpp/Ollama: las cuantizaciones Q3 y Q4 permiten pruebas en estaciones de trabajo con 32-48 GB de RAM/VRAM antes de escalar a infraestructura mayor.
- Fine-tuning posterior sobre el modelo base: el repositorio original en transformers (OpenBuddy/OpenBuddy-R10528DistillQwen-72B-Preview4) es el punto de partida adecuado para ajuste, no las cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q2_K ~30 GB; Q3_K_S ~35 GB; Q3_K_M ~38 GB; Q3_K_L ~40 GB; IQ4_XS ~40 GB; Q4_K_S ~44 GB; Q4_K_M ~47,5 GB; Q5_K_S ~51,5 GB; Q5_K_M ~54,5 GB; Q6_K ~64,4 GB; Q8_0 ~77,4 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K/Q8_0; A6000 48 GB o L40S 48 GB para Q4_K_M/Q4_K_S; dos RTX 4090 (24 GB cada una) con reparto de capas para Q4.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB); sí en configuraciones multi-GPU (2x RTX 4090 para Q3/Q4, 3x-4x para Q5/Q6).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para el modelo base en transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenBuddy-R10528DistillQwen-72B-Preview4-GGUF (este) | 72,7B | No disponible | No disponible | GGUF | Cuantizaciones estáticas de 29,9 a 77,4 GB |
| Qwen2.5-72B-Instruct | 72,7B | 128K (según documentación pública de Qwen2.5) | Qwen License (según documentación pública) | safetensors, GGUF | Modelo original de Alibaba; referencia de la familia |
| Llama 3.1 70B Instruct | 70B | 128K (según documentación pública) | Llama 3.1 Community License | safetensors, GGUF | Alternativa occidental de tamaño similar |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base (OpenBuddy/OpenBuddy-R10528DistillQwen-72B-Preview4) antes de desplegarlo en producción.
- Las cuantizaciones Q2_K y Q3_K introducen degradación notable de calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como mínimo razonable.
- No hay imatrix ni weighted quants publicados por el autor en este repositorio, lo que puede reducir la calidad frente a cuantizaciones con importancia calibrada.
- Riesgo de alucinación inherente a modelos conversacionales de 72B; no hay evaluación publicada que lo cuantifique.
- Idiomas soportados limitados a ocho; el español no está listado, por lo que el rendimiento en castellano no está garantizado.
- Contexto máximo no documentado en el repositorio; no asumir ventanas largas sin verificar el modelo base.
- El repositorio ocupa 520,4 GB en total; la descarga selectiva de una cuantización concreta es imprescindible.
- Modelo etiquetado como "Preview4", lo que sugiere versión preliminar no final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenBuddy-R10528DistillQwen-72B-Preview4-GGUF
- Modelo base: https://huggingface.co/OpenBuddy/OpenBuddy-R10528DistillQwen-72B-Preview4
- Página de descargas del autor: https://hf.tst.eu/model#OpenBuddy-R10528DistillQwen-72B-Preview4-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
