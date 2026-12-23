# DSP369/qwen2.5-3b-indian-gst-gguf

## Resumen

DSP369/qwen2.5-3b-indian-gst-gguf es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, orientado aparentemente a tareas relacionadas con el GST (Goods and Services Tax) de la India, segun se deduce del nombre del repositorio. El modelo ha sido entrenado y convertido al formato GGUF mediante Unsloth, lo que facilita su despliegue en entornos de inferencia local con llama.cpp y Ollama. Cuenta con aproximadamente 3.086 millones de parametros y se distribuye en un unico archivo cuantizado en Q4_K_M, con un tamano de repositorio de 1,9 GB.

La relevancia de este modelo radica en su especializacion sectorial: se trata de una variante de Qwen2.5-3B-Instruct enfocada en un dominio concreto (fiscalidad india, GST), empaquetada en un formato ligero y portable que puede ejecutarse en hardware de consumo. Al estar basado en la arquitectura Qwen2.5, hereda las capacidades generales del modelo original (generacion de texto, razonamiento, multilingue, tool calling) junto con la especializacion del ajuste fino.

No obstante, la informacion publicada en la model card es muy limitada: no se detallan los datos de entrenamiento, el conjunto de datos utilizado para el fine-tuning, la licencia ni los idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 desarrollada por Alibaba Cloud. Sobre esa base se ha realizado un ajuste fino supervisado (fine-tuning) y posteriormente la conversion a formato GGUF usando Unsloth, una libreria optimizada para entrenamiento e inferencia de LLM con bajo consumo de memoria. La model card indica que el entrenamiento fue "2x faster with Unsloth", pero no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

La unica innovacion tecnica destacable documentada es el uso de Unsloth para acelerar el fine-tuning y la conversion a GGUF, lo que permite obtener un modelo cuantizado listo para llama.cpp y Ollama. No se documentan innovaciones arquitectonicas propias ni modificaciones sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento general y respuesta a preguntas, heredados del modelo base Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta variante).
- Soporte de tool calling / function calling (heredado de Qwen2.5-Instruct; la model card menciona el flag `--jinja` en llama-cli, que habilita plantillas de chat con soporte de herramientas).
- Capacidades multilingues: no confirmadas en esta ficha; el modelo base Qwen2.5 es multilingue, pero no se especifica que idiomas conserva tras el fine-tuning.
- Especializacion aparente en dominio fiscal indio (GST), segun el nombre del repositorio; no hay documentacion que detalle el alcance exacto de esta especializacion.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Consultas sobre GST indio: el modelo puede responder preguntas sobre categorias impositivas, tipos de GST y procedimientos basicos, aprovechando el ajuste fino especifico de dominio. Adecuado por su especializacion y su ligero tamano para despliegue local.
- Asistente de atencion al cliente para pymes indias: integrado via llama.cpp u Ollama, puede gestionar conversaciones multi-turno sobre facturacion y cumplimiento fiscal con baja latencia en hardware de consumo.
- Generacion de borradores de respuestas fiscales: util como primer borrador para consultas frecuentes sobre GST, que luego un profesional revisa.
- Prototipado rapido de chatbots de dominio: al estar en GGUF Q4_K_M y pesar 1,9 GB, permite iterar en local sin GPU dedicada, ideal para validar ideas antes de escalar a modelos mayores.
- Integracion en pipelines con tool calling: el soporte de `--jinja` en llama-cli permite invocar funciones externas (por ejemplo, calculadoras de impuestos o consultas a APIs de facturacion) desde el propio modelo.
- Educacion y formacion: como asistente de estudio para explicar conceptos basicos de GST a estudiantes o nuevos contables, con la salvedad de que las respuestas deben verificarse.
- Despliegue en entornos con restricciones de conectividad: al ser un modelo local y ligero, puede ejecutarse en equipos sin acceso a la nube, util en pequenas oficinas o entornos rurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizacion Q4_K_M (el archivo pesa 1,9 GB; se anade overhead de contexto y KV cache). Con contexto largo, la VRAM puede crecer hasta 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En GPUs de gama alta (A100, H100, RTX 4090) el modelo ocupa una fraccion minima y el cuello de botella sera la latencia, no la memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM. Tambien puede ejecutarse en CPU con llama.cpp (rendimiento dependiente del numero de nucleos).
- Opciones de despliegue: llama.cpp (`llama-cli -hf DSP369/qwen2.5-3b-indian-gst-gguf --jinja`), Ollama (la model card indica que se incluye un Modelfile), y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui, LM Studio). No se menciona soporte de vLLM ni TGI (estos requieren pesos en safetensors, no disponibles en este repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSP369/qwen2.5-3b-indian-gst-gguf | ~3,09 B | no disponible | GGUF Q4_K_M | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct (base) | ~3,09 B | 32.768 tokens | safetensors, GGUF | Apache 2.0 (segun modelo base) | Hugging Face (ampliamente usado) |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | ~2,6 B | 8.192 tokens | safetensors, GGUF | Gemma Terms of Use | Hugging Face |

La comparativa se basa en el modelo base Qwen2.5-3B-Instruct y alternativas de tamano similar; no hay datos de rendimiento especificos de esta variante ajustada. La principal diferencia frente al modelo base es la especializacion en GST y el formato GGUF unico, a costa de una documentacion muy escasa y una licencia no declarada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un ajuste fino sobre Qwen2.5-3B-Instruct, puede heredar sesgos del modelo base, pero no se han analizado.
- Riesgo de alucinacion: alto en un dominio fiscal especializado, especialmente si el fine-tuning fue limitado. Las respuestas sobre normativa GST deben verificarse con fuentes oficiales.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva tras el fine-tuning ni los idiomas soportados. El nombre sugiere un enfoque en ingles/india, pero no esta confirmado.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el repositorio, lo que impide determinar si el uso comercial es legalmente seguro. Es un riesgo relevante para produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. No hay benchmarks ni evaluaciones publicadas. El unico archivo disponible es Q4_K_M, sin opciones de mayor precision (Q8, FP16). La model card no documenta el dataset de entrenamiento ni el proceso de evaluacion.
- Fecha de creacion del repositorio: 2026-12-23 (segun metadatos del Hub), lo que puede indicar un repositorio reciente o con fechas no convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/DSP369/qwen2.5-3b-indian-gst-gguf
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct (referencia, no enlazado en la model card): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
