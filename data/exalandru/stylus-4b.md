# exalandru/Stylus-4B

## Resumen

Stylus 4B es un modelo de reescritura de prompts (prompt rewriter) afinado por el usuario exalandru a partir de `google/gemma-4-E4B-it`. Su funcion es convertir una idea breve, escrita en cualquier idioma, en el prompt completo y formateado que espera un modelo generativo concreto (imagen, video, cancion o musica), sin anadir preambulos ni explicaciones.

El modelo cubre 34 destinos distintos (entre ellos `krea-2`, `flux-3-klein`, `midjourney`, `seedance`, `veo`, `kling`, `suno`, `udio`, `ace-step-1.5` o `stable-audio-3`), cada uno con sus propias reglas de formato: parrafo descriptivo, lista de etiquetas, caption estructurado o JSON. Se distribuye bajo licencia Apache 2.0 y esta integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts.

El modelo se publica en formato transformers con pesos safetensors (BF16) y existe una build GGUF separada para ejecucion local. Los metadatos del Hub indican 7.518.069.034 parametros totales, aunque la model card lo describe como un modelo de 4B; esta discrepancia no se aclara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it, familia Gemma 4) |
| Parametros totales | 7.518.069.034 segun metadatos del Hub; la model card indica 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; existe build GGUF en exalandru/Stylus-4B-GGUF |
| Idiomas soportados | no disponible (la model card indica que acepta entrada en cualquier idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de que deriva de `google/gemma-4-E4B-it` mediante fine-tuning. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El comportamiento del modelo se define mediante un system prompt fijo que lo instruye a reescribir la peticion del usuario segun el modelo destino indicado en la primera linea del mensaje. El razonamiento (thinking) esta desactivado en la plantilla de chat, de modo que activarlo en el cliente no tiene efecto. La model card recomienda temperature 0.2, top_p 0.95 y top_k 64 (valores por defecto en `generation_config.json`), y temperature 0 para obtener siempre el mismo prompt. Para el destino `anima` indica ademas una penalizacion de repeticion de 1.1 sobre los ultimos 64 tokens.

## Capacidades

- Reescritura de prompts para 34 modelos destino de imagen, video, cancion y musica, cada uno con su formato esperado (prosa descriptiva, etiquetas, caption estructurado o JSON).
- Acepta la idea de entrada en cualquier idioma y genera el prompt en el formato que espera el modelo destino.
- Salida limpia: devuelve unicamente el prompt, sin preambulos, explicaciones ni avisos.
- Conversacion de un solo turno con system prompt fijo; sin la linea `Target:` responde preguntas sobre si mismo y sobre la Quantum Suite.
- No escribe parametros de generacion (aspect ratio, duracion, semilla) dentro del prompt; estos se pasan directamente al modelo destino.
- Compatible con endpoints OpenAI (LM Studio, Ollama, llama.cpp con GGUF, oMLX en macOS).
- Sin soporte de tool calling, agentes ni vision documentado en la informacion disponible.

## Casos de uso

- Generacion de prompts para modelos de imagen: el usuario escribe una idea breve en su idioma y Stylus devuelve el parrafo descriptivo o la lista de etiquetas que espera el destino (por ejemplo `krea-2` o `midjourney`), listo para pegar.
- Prompts estructurados en JSON: para destinos como `qwen-image-2.1`, `ideogram-4` o `fibo-2`, el modelo genera el JSON con el esquema requerido, util en pipelines automatizados que consumen la salida directamente.
- Generacion de video: con destinos como `seedance`, `veo`, `kling` o `ltx` y una duracion indicada como opcion (por ejemplo `5 s`), produce el prompt de video con el formato adecuado.
- Composicion de canciones y musica: para `suno`, `udio`, `ace-step-1.5` o `stable-audio-3` genera prompts de cancion o musica, con opcion `sung` o `instrumental` y, en MiniMax Music 3, tempo y tonalidad (por ejemplo `120 bpm, D minor`).
- Integracion en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer lo usan como reescritor de prompts integrado, descargable desde la hoja de modelos de la aplicacion.
- Despliegue local en portatil: al ejecutarse en local (BF16 o GGUF via llama.cpp/Ollama), permite reescribir prompts sin enviar las ideas del usuario a servicios externos.
- Normalizacion multilingue de prompts: un equipo que trabaja en varios idiomas puede escribir la idea en su lengua y obtener el prompt en el formato del modelo destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 7.518.069.034 parametros en BF16, el peso ronda los 15 GB (el repositorio ocupa 15.1 GB); en cuantizacion GGUF de 4 bits el requisito seria considerablemente menor, pero no se indica un valor concreto.
- GPU recomendadas: no disponible. La model card afirma que "runs on a laptop" y que es un modelo de 4B, aunque los metadatos indican 7.5B parametros.
- Compatibilidad con GPU de consumo: la model card indica ejecucion en portatil; no se especifican modelos de GPU concretos.
- Opciones de despliegue: transformers (pesos BF16), llama.cpp con la build GGUF, Ollama, LM Studio y oMLX en macOS; todos mediante API compatible con OpenAI.
- Latencia y throughput: no disponible.
- Presupuesto de tokens recomendado por la model card: 700 para prosa y etiquetas de imagen, 1.800 para destinos JSON, 1.100 para video y 1.400 para musica y canciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es `google/gemma-4-E4B-it`, del que Stylus 4B es un fine-tuning; no se han encontrado en la informacion disponible otros reescritores de prompts comparables con los que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- Discrepancia de tamano: los metadatos del Hub indican 7.518.069.034 parametros, mientras que la model card lo presenta como un modelo de 4B; conviene verificar el requisito real de memoria antes de desplegarlo.
- Riesgo de invencion de detalles: la model card advierte explicitamente que con la temperature por defecto de chat (1) el modelo empieza a inventar detalles; recomienda 0.2 o 0.
- El razonamiento (thinking) esta desactivado en la plantilla de chat y no puede activarse desde el cliente.
- El modelo no gestiona parametros de generacion (aspect ratio, duracion, semilla): deben pasarse al modelo destino.
- La salida depende de un system prompt fijo y de la linea `Target:`; un uso fuera de ese formato cambia el comportamiento (responde preguntas sobre si mismo y la Quantum Suite).
- No hay informacion sobre sesgos, idiomas evaluados ni limites de contexto.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales derivadas del modelo base Gemma 4, que habria que verificar.
- No se documentan capacidades de tool calling, agentes ni vision, pese a que las etiquetas del Hub incluyen `image-text-to-text`.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Stylus-4B
- Build GGUF: https://huggingface.co/exalandru/Stylus-4B-GGUF
- Pagina del autor: https://exalandru.com/stylus-4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
