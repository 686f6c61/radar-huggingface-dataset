# Jon79997/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es una variante "decensored" (abliterada) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicada por el usuario Jon79997. El modelo base es un fine-tune de razonamiento de Qwen3.5-9B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo "Max Effect", con aproximadamente 250.000 muestras centradas en matematicas y STEM. La variante heretic se ha obtenido aplicando la herramienta Heretic v2.0.0.dev0, que elimina los mecanismos de rechazo mediante ablacion de rango arbitrario (ARA) entre las capas 9 y 24.

El modelo conserva la arquitectura y el tamano de la familia Qwen3.5-9B (aproximadamente 9.000 millones de parametros) y anade soporte multimodal image-text-to-text, razonamiento con etiquetas think, tool calling y function calling. Su relevancia radica en que ofrece un modelo de 9B con capacidad de razonamiento estructurado, enfoque matematico-cientifico y despliegue asequible en hardware consumer, aunque con las advertencias propias de un modelo abliterado sin salvaguardas.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | ~9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; se menciona evaluacion en NVFP4) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-9B orientado a razonamiento, destilado a partir de respuestas de DeepSeek-V4-Pro en modo "Max Effect". El entrenamiento se concentra en aproximadamente 250.000 muestras de matematicas y STEM, con tecnicas de SFT y RL (se mencionan GSPO y MTP en las etiquetas). La model card indica que, pese a no recibir datos SFT especificos de programacion, se observan pequenas mejoras en codigo y uso de herramientas por transferencia entre dominios.

Sobre esa base, la variante heretic aplica ablacion de rango arbitrario (ARA) con los siguientes parametros: start_layer_index 9, end_layer_index 24, preserve_good_behavior_weight 0.8264, steer_bad_behavior_weight 0.0003, overcorrect_relative_weight 0.9645 y neighbor_count 12. El resultado declarado es una reduccion de rechazos de 100/100 a 3/100 con una divergencia KL de 0.0422 respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think.
- Razonamiento matematico y resolucion de problemas STEM.
- Capacidades multimodales image-text-to-text (segun el pipeline y los tags).
- Tool calling y function calling.
- Soporte para agentes y razonamiento multi-paso.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Modo de razonamiento explicito (thinking mode).
- Comportamiento "decensored": reduccion drastica de rechazos (3/100 frente a 100/100 del original).

## Casos de uso

- Resolucion de problemas matematicos y cientificos: el modelo esta entrenado sobre ~250.000 muestras de matematicas y STEM, por lo que es adecuado para tutoria automatica, generacion de ejercicios resueltos y verificacion de derivaciones paso a paso.
- Asistente de investigacion tecnica: su capacidad de razonamiento estructurado y soporte multilingue permite resumir papers, explicar conceptos cientificos y responder consultas tecnicas en varios idiomas.
- Integracion en pipelines de agentes con tool calling: el soporte de function calling y razonamiento multi-paso lo hace util para orquestar llamadas a APIs y flujos automatizados.
- Generacion y revision de codigo: aunque no recibio SFT especifico de codigo, la model card reporta mejoras por transferencia; puede usarse como asistente de programacion en entornos con requisitos de privacidad (despliegue local).
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o figuras en informes tecnicos.
- Escenarios de investigacion sobre alineacion y seguridad: la variante abliterada es util para estudiar el comportamiento de modelos sin salvaguardas y comparar con el modelo original (KL 0.0422).
- Atencion al cliente tecnica multilingue: con soporte para seis idiomas y razonamiento multi-paso, puede gestionar consultas tecnicas complejas en entornos controlados.

## Benchmarks y rendimiento

La model card solo publica metricas comparativas del proceso de abliteracion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos | 3/100 | 100/100 |
| Divergencia KL | 0.0422 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de ~9B en safetensors, la inferencia en precision completa requeriria aproximadamente 18-20 GB de VRAM; en cuantizacion de 8 bits, ~10-12 GB; en 4 bits, ~6-8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, RTX 3090) con cuantizacion, y en GPUs de datacenter (A100, H100) en precision completa.
- Cabe en consumer GPU: probablemente si, con cuantizacion (no confirmado por el autor).
- Opciones de despliegue: transformers, text-generation-inference (tags del repo). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible. Se menciona evaluacion con MTP y NVFP4 sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9B | No disponible | Razonamiento STEM, sin salvaguardas | Apache 2.0 | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (original) | ~9B | No disponible | Razonamiento STEM con salvaguardas | Apache 2.0 | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4B | No disponible | Version 4B de la variante heretic | No disponible | Hugging Face |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | ~9B | No disponible | Fine-tune cientifico STEM | No disponible | Hugging Face |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado sin salvaguardas: los rechazos se reducen a 3/100, por lo que puede generar contenido inapropiado o danino; no es apto para despliegue publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar datos, especialmente en dominios fuera de matematicas y STEM.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; la ablacion puede alterar comportamientos mas alla de los rechazos (KL 0.0422).
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a en, zh, ko, ja, es y ru.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado.
- Caveat para produccion: no hay benchmarks estandar publicados ni datos de latencia/throughput; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- El recuento de parametros no esta verificado y el tamano del repo (19.3 GB) sugiere pesos en precision alta.

## Enlaces

- Hugging Face: https://huggingface.co/Jon79997/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Version 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Fine-tune STEM: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Heretic: https://heretic-project.org
