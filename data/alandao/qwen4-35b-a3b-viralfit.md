# alandao/qwen4-35b-a3b-viralfit

## Resumen

Qwen4-35B-A3B ViralFit-Vietnamese es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el autor alandao. Su objetivo es especializar al modelo en la generacion de publicaciones para Facebook en vietnamita siguiendo el estilo de un canal de tecnologia e IA, optimizando una metrica propia denominada ViralFit (una lista de comprobacion de 0 a 20 puntos derivada de un estudio de regresion sobre 2.038 publicaciones del canal).

El adaptador se entreno con Unsloth sobre una cuantizacion GGUF empaquetada (UD-Q4_K_XL) en una unica sesion de Google Colab con GPU L4 (24 GB de VRAM), combinando SFT supervisado con un refinamiento por rechazo (RFT) guiado por recompensa. El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino de bajo coste (una sola sesion de Colab) sobre un modelo MoE grande, con resultados medidos de forma transparente y con una evaluacion critica que incluye resultados desfavorables (un juez LLM independiente prefiere las respuestas del modelo base en la mayoria de comparaciones ciegas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B); adaptador LoRA PEFT |
| Parametros totales | 35.000 millones en el modelo base (segun nomenclatura 35B-A3B); adaptador con 942 millones de parametros entrenables |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 2.048 tokens en el entrenamiento del adaptador; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (base de entrenamiento), Q4_K_M (fusionado), Q8_0 (adaptador LoRA en GGUF), 4-bit empaquetado |
| Idiomas soportados | Vietnamita (principal); el modelo base soporta multilingue, lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (adaptador y modelo fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts. El LoRA tiene rango r=16 y alpha=16, aplicado a las proyecciones `q`, `k`, `v`, `o`, `in_proj_qkv`, `in_proj_z`, `out_proj` y a las compuertas `gate/up/down` de los expertos compartidos, sumando 942 millones de parametros entrenables. El entrenamiento se realizo con Unsloth sobre la cuantizacion `UD-Q4_K_XL` con `gguf_packed=True` y descarga de capas (`offload_layers` entre 16 y 28), usando AdamW de 8 bits, gradient checkpointing y `causal-conv1d`.

La fase de SFT utilizo 1.799 ejemplos (600 publicaciones del canal con briefs sintetizados por un LLM y 1.199 conversaciones multiturno en vietnamita), una epoca, secuencias empaquetadas de 2.048 tokens y tasa de aprendizaje 2e-4. La fase de RL aplico muestreo por rechazo best-of-4 (RFT) sobre 20 briefs reservados, con una recompensa ViralFit protegida contra gaming (longitud, repeticion de 4-gramas, densidad de palabras clave, URL, proporcion de diacriticos vietnamitas y guardas contra spam de emojis), combinando los ganadores con 300 ejemplos de replay durante una epoca con tasa de aprendizaje 1e-4. La recompensa es un port exacto en Python del scorer de Post Helper, con 0 discrepancias sobre 550 casos de validacion.

## Capacidades

- Generacion de texto en vietnamita con estilo conversacional de canal de Facebook tecnologico.
- Redaccion de publicaciones completas a partir de un brief de 2-3 frases en vietnamita.
- Conversacion multiturno en vietnamita (heredada del mix de SFT).
- Razonamiento y conocimiento general del modelo base (evaluado con VMLU).
- Modo de pensamiento desactivado en la plantilla de chat (`enable_thinking=False`), con la etiqueta de razonamiento desactivada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de publicaciones para Facebook en vietnamita: el modelo recibe un brief de 2-3 frases y devuelve el texto completo de la publicacion con el tono del canal, sin explicaciones ni titulos adicionales, gracias al prompt de sistema y al SFT sobre 600 publicaciones reales.
- Asistente de redaccion para creadores de contenido: integrado en una herramienta que recibe la idea del usuario y produce un borrador ajustado a la lista ViralFit de 16 puntos, que el creador revisa y edita antes de publicar.
- Chat conversacional en vietnamita: el mix de SFT incluye 1.199 conversaciones multiturno, lo que permite usar el adaptador como chatbot en vietnamita con contexto de 2.048 tokens.
- Evaluacion y puntuacion de borradores: el scorer ViralFit portado en Python puede usarse como filtro automatico para puntuar publicaciones generadas y descartar las que no superen un umbral (por ejemplo, 13/16, equivalente a "High viral fit").
- Prototipado de bajo coste en Colab: el flujo completo de entrenamiento cabe en una sesion gratuita de Google Colab con L4 (24 GB de VRAM), lo que sirve como referencia para experimentos de ajuste fino sobre modelos MoE.
- Despliegue local con llama.cpp: el GGUF fusionado Q4_K_M (35,5 GB) o el adaptador Q8_0 (1,85 GB) sobre la cuantizacion UD-Q4_K_XL permiten ejecutar el modelo en equipos con suficiente RAM sin infraestructura de servidor.
- Analisis de estilo editorial: comparar la longitud media de las publicaciones generadas (aproximadamente 720 caracteres en el modelo ajustado frente a aproximadamente 1.400 en el base) para calibrar la longitud objetivo del canal.

## Benchmarks y rendimiento

| Modelo | VMLU acc (n=744, 0-shot) | ViralFit media /16 (n=60) | Tasa ViralFit >=13 |
|---|---|---|---|
| Qwen4-35B-A3B (base) | 73,66 % | 11,77 | 30,0 % |
| + SFT (mix del canal) | 74,33 % | 12,13 | 51,7 % |
| + ViralFit RFT (este adaptador) | 74,60 % | 12,42 | 53,3 % |

Evaluacion con juez LLM independiente (Qwen3-8B, comparacion ciega por pares): el modelo base fue preferido sobre el ajustado en 26/30 pares con prompt solo de idioma y en 24/30 pares con prompt general. Las elecciones del juez correlacionan con la longitud del texto (el mas largo gana en 23-24/30 pares; las salidas del base tienen aproximadamente 1.400 caracteres frente a aproximadamente 720 del ajustado). La densidad de palabras clave y la longitud no aumentaron tras el RL, segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 35.000 millones de parametros totales; el GGUF fusionado Q4_K_M ocupa 35,5 GB en disco, por lo que la inferencia completa requiere al menos esa cantidad de memoria (VRAM o RAM con offload).
- El adaptador LoRA en GGUF Q8_0 ocupa 1,85 GB y se aplica sobre la cuantizacion UD-Q4_K_XL del modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una GPU L4 de 24 GB (Colab) con descarga de capas; la fusion a 16 bits requirio una L40S en RunPod con 1,5 TB de RAM y 400 GB de disco por una tabla de 38,1 GiB.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el tamano del GGUF fusionado (35,5 GB) supera la VRAM de las GPU consumer habituales, por lo que requeriria offload a RAM.
- Opciones de despliegue: llama.cpp (con el GGUF fusionado o con `--lora` sobre la cuantizacion de referencia), Unsloth / transformers con `gguf_packed=True`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ViralFit /16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 11,77 | Apache 2.0 | Hugging Face |
| + SFT (mix del canal) | 35B totales / 3B activos | 2.048 en entrenamiento | 12,13 | Apache 2.0 | no disponible como modelo separado |
| + ViralFit RFT (este adaptador) | 35B totales / 3B activos | 2.048 en entrenamiento | 12,42 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica ViralFit deriva de datos observacionales de un unico canal; es un proxy de alcance, no alcance real.
- La evaluacion ViralFit se realizo sobre 60 briefs reservados con una generacion cada uno: suficiente para detectar el cambio de SFT, insuficiente para diferencias pequenas.
- Un juez LLM independiente prefiere las publicaciones del modelo base en la mayoria de comparaciones ciegas (26/30 y 24/30), porque el ajuste sacrifica publicaciones mas largas y detalladas por un estilo mas corto y ajustado a la lista de comprobacion.
- Las ganancias en vietnamita son modestas en VMLU (+0,9 puntos porcentuales).
- El dataset completo (`alandao/qwen4-viralfit-data`) es privado, lo que limita la reproducibilidad.
- El prompt de sistema esta disenado para un canal concreto y un estilo concreto; el comportamiento fuera de ese dominio no esta evaluado.
- La plantilla de chat se renderiza con `enable_thinking=False`; el modo de razonamiento esta desactivado por defecto.
- El adaptador se entreno sobre una cuantizacion de 4 bits empaquetada; la calidad de referencia se obtiene aplicando el adaptador sobre la cuantizacion original UD-Q4_K_XL, no sobre el GGUF fusionado Q4_K_M.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alandao/qwen4-35b-a3b-viralfit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset (privado, segun la model card): `alandao/qwen4-viralfit-data`
- Repositorio complementario con el paper: mencionado como `paper/` en un repositorio complementario, URL no disponible
- Otros enlaces (blogs, demos, repos): no disponible en la informacion proporcionada
