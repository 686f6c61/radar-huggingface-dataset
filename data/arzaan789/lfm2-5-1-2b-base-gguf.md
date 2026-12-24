# arzaan789/lfm2.5-1.2b-base-gguf

## Resumen

`arzaan789/lfm2.5-1.2b-base-gguf` es un repositorio de cuantizaciones GGUF del modelo LiquidAI/LFM2.5-1.2B-Base, publicado por el usuario arzaan789. No se trata de un modelo nuevo ni de un fine-tune: el autor indica explicitamente que los pesos son los del modelo base sin modificar, convertidos con `convert_hf_to_gguf.py` y cuantizados con `llama-quantize` de llama.cpp en un Apple Silicon. El objetivo es facilitar la ejecucion local del modelo base en entornos con memoria unificada limitada, especialmente Apple Silicon, Ollama y llama.cpp.

El modelo base pertenece a la familia LFM2.5 de Liquid AI, con aproximadamente 1.170 millones de parametros y orientado a generacion de texto. Es relevante para desarrolladores que quieren probar un LLM pequeno (<2B) en portatiles o dispositivos de borde sin depender de infraestructura GPU, empleando formatos GGUF ya listos para inferencia.

La informacion disponible sobre este repositorio es escasa (0 descargas, 0 likes, modelo creado el 24 de diciembre de 2026) y no incluye datos de entrenamiento del base, benchmarks ni listado de variantes de cuantizacion concretas mas alla del ejemplo `q4_k_m` en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LiquidAI/LFM2.5-1.2B-Base; no especificada en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 (segun metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; la model card menciona `q4_k_m` en el ejemplo de llama.cpp; no se detalla el listado completo de variantes |
| Idiomas soportados | no disponible |
| Licencia | LFM Open Licence v1.0 (etiqueta `license: other`, `license_name: lfm1.0`); ver LICENSE en el repo del modelo base |
| Formato de pesos | GGUF (tamano del repo: 2,0 GB) |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio. Segun la model card, es unicamente una conversion: se partio de `LiquidAI/LFM2.5-1.2B-Base`, se ejecuto `convert_hf_to_gguf.py` de llama.cpp y despues `llama-quantize`, en un Apple M2 con 8 GB de memoria unificada. La model card indica que los fine-tunes de esta serie (en otros repos del autor, no en este) se entrenaron con LoRA sobre Apple M2 y se fusionaron en los pesos fuente, con datos pequenos, sinteticos y generados por plantillas.

No se proporciona informacion sobre la arquitectura interna del base (tipo de transformer, atencion, datos de preentrenamiento, numero de tokens, uso de RLHF/DPO) ni sobre innovaciones tecnicas. Cualquier afirmacion sobre arquitectura deberia consultarse en la model card del modelo base de LiquidAI.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, compatible con llama.cpp y Ollama.
- Ejecucion local en Apple Silicon (memoria unificada) y en CPU/GPU consumer segun la cuantizacion elegida.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline `text-generation`.
- Etiqueta `conversational`, aunque al ser un modelo base no se garantiza un formato de chat tuneado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, razonamiento en modo think ni contexto largo.

## Casos de uso

- Pruebas locales de un LLM de ~1,2B en portatiles con Apple Silicon: la cuantizacion GGUF (por ejemplo `q4_k_m`) permite cargar el modelo en memoria unificada de 8 GB y ejecutar inferencia con Ollama (`ollama run hf.co/arzaan789/lfm2.5-1.2b-base-gguf`) sin GPU dedicada.
- Prototipado de pipelines de generacion de texto en llama.cpp: el formato GGUF y la CLI (`llama-cli -m model-q4_k_m.gguf`) facilitan integrar el modelo en scripts de evaluacion rapida antes de decidir si pasar a una version mayor.
- Fine-tuning posterior con LoRA en hardware modesto: el autor documenta que este tipo de modelos se han afinado con LoRA en un Apple M2 de 8 GB, lo que sirve como base reproductible para tareas especificas de dominio.
- Investigacion sobre cuantizacion y calidad en modelos pequenos: disponer de una conversion GGUF sin cambios en los pesos permite medir la degradacion introducida por `llama-quantize` frente al base en safetensors.
- Despliegue en dispositivos de borde con memoria limitada: modelos de ~1,2B en Q4 ocupan del orden de 0,7-1 GB, adecuados para entornos con RAM reducida donde no cabe un 7B.
- Generacion offline de texto en aplicaciones de escritorio: al no requerir red ni API externa, se puede embeber llama.cpp u Ollama para tareas sencillas de completado y resumen en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que no se hacen afirmaciones de benchmark y que los fine-tunes de la serie son pilotos, no versiones optimizadas para benchmarks.

## Requisitos de hardware

- VRAM/RAM estimada: en cuantizacion Q4_K_M, un modelo de ~1,17B parametros ocupa del orden de 0,7-1 GB de pesos; en Q8 aproximadamente 1,2-1,3 GB; en FP16 seria del orden de 2,3-2,4 GB. El tamano total del repo es de 2,0 GB, lo que sugiere varias variantes o cuantizaciones de mayor precision. Valores orientativos; no confirmados en la model card.
- GPU recomendadas: inferencia en CPU con llama.cpp y en Apple Silicon con Metal; cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo sobradamente.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas, y en Apple Silicon con 8 GB de memoria unificada, como confirma el entorno de conversion descrito por el autor.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (`ollama run hf.co/arzaan789/lfm2.5-1.2b-base-gguf`). No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles. Para referencia, un 1,2B en Q4 en Apple M2 o CPU moderna suele producir decenas de tokens por segundo, pero no hay datos publicados en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| arzaan789/lfm2.5-1.2b-base-gguf | 1.170.340.608 | no disponible | LFM Open Licence v1.0 | GGUF, Hugging Face, Ollama | Cuantizacion no oficial del base de LiquidAI |
| LiquidAI/LFM2.5-1.2B-Base | 1,2B aprox. | no disponible en la informacion | LFM Open Licence v1.0 | safetensors en el Hub de LiquidAI | Modelo base original; consultar su model card para arquitectura y contexto |
| Otros LLM pequenos GGUF (~1-2B) | ~1-2B | variable | variable (MIT, Apache, Gemma, Llama, etc.) | GGUF | Categoria generica; los datos concretos dependen del modelo, no disponibles en esta busqueda |

No se dispone de comparativas de rendimiento con alternativas concretas dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un instruct ni un chat tuneado: es probable que no siga instrucciones ni mantenga formato conversacional sin prompts especificos, pese a la etiqueta `conversational`.
- No hay datos publicados de benchmarks, tamano de vocabulario, contexto ni idiomas: no se puede asumir un rendimiento concreto.
- Riesgo de alucinacion tipico de los modelos de ~1,2B; para tareas factuales o de razonamiento complejo conviene validar salidas o preferir modelos mayores.
- La cuantizacion GGUF introduce degradacion respecto al base en safetensors; no se documenta medicion de esa perdida.
- La licencia es LFM Open Licence v1.0: es una licencia "other" que puede imponer condiciones de uso comercial, atribucion o restricciones por tamano de empresa. Hay que revisar el archivo LICENSE del modelo base antes de usarlo en produccion.
- Repositorio no oficial (autor tercero, 0 descargas, 0 likes): no hay validacion de la comunidad ni garantia de que los archivos coincidan exactamente con los del base.
- La model card mezcla informacion de otros repos de la serie (fine-tunes LoRA) con este repositorio, que solo contiene conversiones: no confundir ambos casos.
- El limite de contexto no esta documentado, por lo que no se deben asumir ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/arzaan789/lfm2.5-1.2b-base-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Tags del repositorio: `gguf`, `local-llm`, `apple-silicon`, `lora-fine-tune`, `text-generation`, `conversational`, `endpoints_compatible`
- No se han encontrado papers, blogs, demos ni repos adicionales en la informacion proporcionada.
