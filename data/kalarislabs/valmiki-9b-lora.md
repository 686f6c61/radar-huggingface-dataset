# Kalarislabs/valmiki-9b-lora

## Resumen

valmiki-9B es un adaptador LoRA para el modelo base Qwen/Qwen3.5-9B, desarrollado por Kalarislabs y orientado especificamente a tareas de escritura en ingles. No se distribuye como modelo completo: el repositorio contiene unicamente los pesos del adaptador PEFT (0,6 GB) que deben aplicarse sobre el modelo base de 9.000 millones de parametros.

El adaptador se entreno sobre 128.953 documentos humanos previos a 2022 distribuidos en 11 dominios (correo electronico, blog/ensayo, preguntas y respuestas, noticias, fragmentos academicos, resumenes divulgativos de articulos cientificos, literatura, libros y redes sociales/chat). La relevancia actual reside en que propone un estilo de escritura mas humano y menos "voz de asistente", pero el propio autor lo etiqueta como checkpoint de investigacion: corresponde al paso 1400 de 1591 (aproximadamente el 88 % de una epoca) y no paso ni la fase de DPO ni la bateria completa de evaluacion ValmiBench.

Al ser un adaptador, sus capacidades heredan la arquitectura y el contexto del modelo base, mientras que su especializacion se limita al registro de escritura en ingles. Es un recurso de interes para experimentacion en generacion de texto estilisticamente controlada, no para despliegue en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-9B (r=64, alpha=128) |
| Parametros totales | No disponible para el adaptador; modelo base de 9B |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles prioritario (no se listan idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA aplica actualizaciones de bajo rango (r=64, alpha=128) sobre las proyecciones q/k/v/o, gate/up/down y los modulos GDN (`in_proj_qkv`, `in_proj_z`, `out_proj`) del modelo base Qwen/Qwen3.5-9B. La mencion a modulos GDN apunta a componentes de tipo gated delta net dentro del transformer, aunque el detalle arquitectonico completo depende de la documentacion de Qwen3.5-9B, no disponible en esta ficha.

El entrenamiento se realizo sobre 131.000 filas reducidas a 128.953 tras eliminar PII, citas, duplicados exactos y reservar un conjunto de evaluacion. La auditoria del corpus reporta 0 correos, 0 URL, 0 marcadores de cita, 0 unicode oculto y 0 guiones largos. El checkpoint publicado corresponde al paso 1400 de 1591 (aproximadamente 88 % de una epoca) y no se ejecuto la fase de DPO ni la suite ValmiBench completa antes de detener el presupuesto de computo. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los 11 dominios citados.

## Capacidades

- Generacion de texto en ingles con estilos ajustados a dominios de escritura humana: correo electronico, blog, ensayo, noticias, respuestas, literatura y chat.
- Escritura en primera persona mediante prompts de sistema explicitos que reducen la deriva de identidad.
- Redaccion de correos y comunicacion profesional directa, con control de temperatura y penalizacion de repeticion recomendados por el autor.
- Sintesis y resumenes divulgativos de secciones academicas.
- Generacion de ficcion corta (no novelas completas).
- Generacion de texto en modo sin razonamiento explicito: el autor recomienda `enable_thinking=False`.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Soporte multilingue: no documentado; el autor indica que el modelo es English-first.

## Casos de uso

- Redaccion de correos de prospeccion comercial: usando el prompt de sistema en primera persona y los parametros recomendados (t=0,9-1,0, top_p=1,0, min_p=0,05, repetition_penalty=1,02), el adaptador produce correos frios en ingles con menos muletillas de asistente.
- Generacion de contenido de blog y boletines: el entrenamiento incluye el dominio blog/ensayo, por lo que sirve para producir borradores de articulos con registro humano verificable antes de publicar.
- Redaccion de respuestas en soporte y FAQ: el dominio Q&A permite generar respuestas directas y controlables, con temperatura alta para reducir rigidez.
- Resumenes divulgativos de articulos cientificos: el dominio journal lay summaries cubre la transformacion de secciones tecnicas en explicaciones para publico no especializado.
- Fragmentos academicos y notas de estudio: util para borradores seccionales (introduccion, discusion) con auditoria manual de hechos y cifras.
- Ficcion corta y microrelatos: el modelo cubre relatos breves; no es adecuado para novelas completas segun el propio autor.
- Generacion de mensajes sociales y chat: el dominio social/chat facilita crear respuestas conversacionales con tono informal.
- Prototipado de pipelines de "escritura humana" comparando contra los pesos base: util como baseline de investigacion antes de pasar a un checkpoint con DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la suite ValmiBench no se ha ejecutado y no hay cifras publicadas de SlopBench, Pangram ni GPTZero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion, pero al cargar el modelo base Qwen3.5-9B en bfloat16 se requiere aproximadamente 18 GB de VRAM; el adaptador anade 0,6 GB en disco y una sobrecarga minima en memoria.
- GPU recomendadas: el ejemplo de la model card usa `device_map="auto"` en bfloat16, por lo que se necesita al menos una GPU con 24 GB (RTX 3090/4090) o varias que sumen 18 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bfloat16 con margen ajustado; en cuantizacion de menor precision no hay datos publicados.
- Opciones de despliegue: transformers + peft (documentado en la model card). vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| valmiki-9B LoRA (este) | 9B (base) + LoRA | No disponible | Escritura humana en ingles | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | Proposito general | No disponible | Hugging Face |
| Modelos de escritura comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con adaptadores LoRA de escritura alternativos con la misma base.

## Limitaciones y advertencias

- Checkpoint de investigacion: el entrenamiento se detuvo al 88 % de una epoca y no se ejecuto DPO, por lo que persiste voz residual de asistente en las salidas.
- Sin evaluacion: no existen resultados publicados de ValmiBench, SlopBench, Pangram ni GPTZero.
- Sesgos: el corpus proviene de documentos previos a 2022, con potencial sesgo de epoca y de dominio; no se documenta analisis de sesgo.
- Alucinacion: el autor advierte de verificar hechos y cifras en pasajes densos; el adaptador no incorpora verificacion factual.
- Idioma: el entrenamiento es English-first, por lo que la calidad en castellano u otros idiomas no esta garantizada ni documentada.
- Restricciones de licencia: Apache 2.0 sobre el repositorio del adaptador, pero el uso comercial del modelo base Qwen/Qwen3.5-9B depende de su propia licencia, no documentada aqui.
- Alcance: no cubre novelas, articulos academicos completos ni razonamiento explicito; el autor recomienda desactivar el modo de pensamiento.
- Carga: requiere descargar y cargar el modelo base de 9B; el adaptador no es autonomo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Kalarislabs/valmiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
