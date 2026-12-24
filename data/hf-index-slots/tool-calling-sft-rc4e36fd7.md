# hf-index-slots/tool-calling-sft-rc4e36fd7

## Resumen

`hf-index-slots/tool-calling-sft-rc4e36fd7` es un ajuste fino (SFT) para *tool calling* derivado de `Qwen/Qwen2.5-3B`, publicado por el usuario `hf-index-slots`. Se distribuye como un modelo de generacion de texto de 3.086 millones de parametros (3,09 B) en formato `safetensors` para la libreria `transformers`, con pipeline `text-generation` y etiquetas de chat y conversacional. El repositorio ocupa 6,2 GB y fue creado y actualizado el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

El modelo hereda la arquitectura Qwen2 (Transformer causal con RoPE, SwiGLU, RMSNorm, atencion con GQA y embeddings ligados) y la licencia `qwen-research` declarada en la model card. Su proposito declarado por el nombre del repositorio es el ajuste supervisado para llamadas a herramientas, un caso de uso cada vez mas demandado en agentes LLM y en integracion de funciones externas desde modelos pequenos desplegables en local.

La relevancia practica radica en que se trata de un modelo de 3 B con peso de 6,2 GB en el Hub, apto para inferencia en GPU de consumo y para despliegue con `transformers`, TGI o endpoints compatibles. La model card incluida en el repositorio es, sin embargo, la de `Qwen/Qwen2.5-3B-Instruct` y no documenta el procedimiento de SFT ni los datos usados para el ajuste de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con RoPE, SwiGLU, RMSNorm, GQA (16 cabezas Q / 2 KV) y embeddings ligados |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens segun la model card de Qwen2.5-3B-Instruct; generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible en la informacion del repositorio; el checkpoint se publica en safetensors en precision nativa (pesos en 6,2 GB) |
| Idiomas soportados | ingles declarado en los metadatos del Hub; la model card heredada de Qwen2.5 declara soporte para 29+ idiomas |
| Licencia | `other` / `qwen-research` (enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

Segun la model card heredada, el modelo base es un Transformer causal de 36 capas con codificacion posicional rotatoria (RoPE), activacion SwiGLU, normalizacion RMSNorm, atencion con *Grouped Query Attention* (16 cabezas para Q y 2 para KV) y embeddings de palabra ligados a la capa de salida. El modelo tiene 3,09 B de parametros totales, de los cuales 2,77 B corresponden a pesos no-embedding.

No se dispone en la informacion proporcionada de detalles del ajuste supervisado de *tool calling*: ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF, DPO u otros metodos de post-entrenamiento adicionales sobre el modelo base. Tampoco se documenta el numero de tokens de preentrenamiento del modelo Qwen2.5-3B original. La unica referencia disponible sobre entrenamiento es la model card del modelo base, que menciona una etapa de preentrenamiento y otra de post-entrenamiento (SFT y, presumiblemente, refuerzo, aunque no se detalla).

## Capacidades

- Generacion de texto conversacional en ingles segun los metadatos del Hub.
- Ajuste especifico para *tool calling* / *function calling*, indicado por el nombre del repositorio.
- Soporte de chat multi-turno mediante plantilla de chat (heredada de Qwen2.5-Instruct).
- Capacidad de generacion de codigo, matematicas y salidas estructuradas en JSON segun las mejoras declaradas en la model card de Qwen2.5.
- Ventana de contexto larga (hasta 32.768 tokens segun la model card heredada) y generacion de hasta 8.192 tokens.
- Capacidad de seguir instrucciones y role-play con diversidad de system prompts (heredado de Qwen2.5).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada; dependeria del ajuste de tool calling.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Orquestacion de agentes con funciones externas: el modelo puede emitir llamadas a herramientas estructuradas para integrarse en bucles de agente con `transformers` o servidores compatibles con OpenAI. El ajuste SFT de *tool calling* lo hace adecuado para prototipar agentes pequenos.
- Asistentes de atencion al cliente: al heredar la plantilla de chat y el contexto de 32 K tokens del Qwen2.5-3B, permite conversaciones multi-turno con historial largo y generacion de respuestas en formato JSON.
- Extraccion de datos estructurados desde texto libre: la model card del base destaca mejoras en comprension de datos estructurados (tablas) y generacion en JSON, lo que encaja con la produccion de salidas de herramientas.
- Automatizacion de tareas en pipelines de CI/CD: el ajuste de tool calling permite construir scripts que llamen a APIs internas (despliegue, consulta de estado, gestion de incidencias) desde una GPU de consumo.
- Prototipado rapido de asistentes de codigo en local: el tamano de 3 B permite ejecucion en portatiles con GPU dedicada o Apple Silicon usando `llama.cpp` o `ollama` (conversion a GGUF a partir de safetensors).
- Evaluacion comparativa de modelos de tool calling: al estar etiquetado como `endpoints_compatible` en los metadatos del Hub, puede servirse en endpoints compatibles con TGI y usarse como baseline frente a otros SFT similares.
- Generacion de documentacion y resumenes con contexto largo: la ventana de 32 K tokens permite procesar documentos completos en una sola pasada (heredado del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para `hf-index-slots/tool-calling-sft-rc4e36fd7` en la informacion disponible. La model card heredada del modelo base remite al blog de Qwen2.5 para los resultados de evaluacion del modelo original, pero no se proporcionan valores numericos en la informacion consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,2 GB en `fp16`/`bf16` (en linea con el tamano del repositorio de safetensors); en `int8` aproximadamente 3,1 GB; en cuantizacion de 4 bits aproximadamente 1,8–2 GB.
- GPU recomendadas: A100, H100 y L40S para servicio concurrente; RTX 4090 o RTX 3090 para inferencia individual sin problemas; cabe en RTX 3060 de 12 GB y en GPUs de 8 GB con cuantizacion.
- Tambien cabe en Apple Silicon (M1/M2/M3/M4) con 16 GB de memoria unificada mediante `llama.cpp` o `ollama`.
- Opciones de despliegue: `transformers` (requiere versiones recientes para `qwen2`, `transformers>=4.37.0`), `text-generation-inference` (TGI), `vLLM`, `llama.cpp` previa conversion a GGUF, `ollama` y endpoints compatibles por la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card heredada remite a la guia de benchmarks de velocidad de Qwen (Qwen ReadTheDocs) para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/tool-calling-sft-rc4e36fd7` | 3,09 B | 32.768 (heredado) | No disponibles en la ficha | `qwen-research` (other) | Hub, 0 descargas en el momento de la consulta |
| `Qwen/Qwen2.5-3B-Instruct` | 3,09 B | 32.768 | Publicados en el blog de Qwen2.5 | `qwen-research` | Hub, ampliamente descargado |
| `Qwen/Qwen2.5-3B` (base) | 3,09 B | 32.768 | Publicados en el blog de Qwen2.5 | `qwen-research` | Hub |
| Otros fine-tunes SFT de tool calling sobre Qwen2.5-3B | no disponible | no disponible | no disponibles | depende del autor | disponibles en el Hub |

La comparativa estricta frente a otras variantes de SFT para tool calling no puede establecerse porque no se dispone de resultados de evaluacion del modelo descrito ni de referencias concretas a otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card presente en el repositorio corresponde a `Qwen/Qwen2.5-3B-Instruct` y no documenta el ajuste SFT de tool calling; los datos de entrenamiento, el dataset y las caracteristicas del ajuste son desconocidos.
- La licencia es `qwen-research` (`other`), lo que puede restringir el uso comercial; conviene revisar el texto completo de la licencia antes de desplegar en produccion.
- Los metadatos del Hub solo declaran `en` como idioma soportado, aunque la model card heredada menciona soporte multilingue de 29+ idiomas del modelo base; no hay verificacion del comportamiento multilingue tras el ajuste.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la consulta, lo que indica un modelo sin uso ni validacion comunitaria.
- Riesgo de alucinacion: los modelos de 3 B, especialmente ajustados con SFT de un solo proposito, tienden a generar llamadas a herramientas mal formadas o argumentos inventados; se recomienda validar las salidas antes de ejecutarlas.
- La ventana de contexto declarada (32.768 tokens) proviene de la model card del base, no de una verificacion sobre el checkpoint ajustado.
- No hay informacion sobre sesgos especificos del ajuste ni sobre el procedimiento de evaluacion de seguridad.
- Para produccion se recomienda fijar la version exacta de `transformers` (`>=4.37.0` por el soporte de `qwen2`) y validar la plantilla de chat usada para las llamadas a herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/tool-calling-sft-rc4e36fd7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia (referencia de Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad (Qwen): https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
