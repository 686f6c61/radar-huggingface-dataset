# massivetexts/ocsai2-qwen-9B-paper

## Resumen

Ocsai 2 (Qwen 3.5 9B), variante "paper split", es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-9B, publicado por el usuario de Hugging Face `massivetexts`. Su tarea no es la generacion generica de texto, sino puntuar la originalidad de respuestas a tests de creatividad (principalmente la tarea Alternate Uses) en una escala de 1,0 a 5,0 con resolucion de decimas. El repositorio contiene el modelo fusionado y cuantizado a 8 bits (fp8, unos 11 GB), listo para servirse con vLLM en GPU de 24 GB o mas.

El modelo se entrena sobre 155.612 ejemplos (con 4.744 de validacion) extraidos de puntuaciones humanas de estudios previos de pensamiento divergente, cubriendo once idiomas. La innovacion clave es el caracter transversal respecto al idioma: las respuestas se traduccion automaticamente, se agrupan por idea entre idiomas y cada grupo recibe una unica puntuacion, de modo que la misma idea obtiene la misma nota en cualquier lengua. La lectura de la puntuacion se hace por log-probabilidad sobre los 41 candidatos de 1,0 a 5,0, no por generacion y parseo.

Es relevante ahora porque ofrece una alternativa abierta y autoalojable a los ajustes propietarios tipo GPT-4.1-mini para tareas de evaluacion de creatividad, con codigo de inferencia reproducible y resultados medidos (`r` = 0,801, RMSE = 0,486 en el split de test, frente a `r` = 0,824 del ajuste de GPT-4.1-mini).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, etiqueta `qwen3_5_text`), ajuste fino LoRA sobre Qwen/Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (unos 8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (8 bits, repositorio de unos 11 GB); el adaptador LoRA se ofrece en otro repositorio para fusionar sobre bf16 |
| Idiomas soportados | 11: ingles, espanol, frances, aleman, italiano, neerlandes, polaco, ruso, arabe, chino y hebreo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, compatible con vLLM; `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un ajuste fino con LoRA (`base_model_relation: quantized`) sobre el split de entrenamiento de los datos Ocsai 2: 155.612 ejemplos de entrenamiento y 4.744 de validacion. Los datos son puntuaciones humanas de originalidad recogidas en estudios previos de pensamiento divergente (Acar et al., 2024; Beaty et al., 2018; Beaty & Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023), con 101.063 respuestas unicas en once idiomas, cada fuente reescalada al rango 1 a 5.

Solo la tarea Alternate Uses es multilingue; los otros cuatro tipos de tarea son exclusivamente en ingles. El metodo Ocsai 2 es transversal al idioma: las respuestas se traducen automaticamente, se agrupan las que expresan la misma idea y se asigna una puntuacion a cada grupo, de forma que la misma idea puntua igual en cualquier idioma. Cada grupo aporta filas en el idioma original y en la traduccion.

El prompt se construye con dos mensajes de chat renderizados con la plantilla del tokenizer con `enable_thinking=False`: un mensaje de sistema que pide actuar como juez de creatividad y un mensaje de usuario con lineas opcionales (`ACTION`, `TASK`, `PROMPT`, `TASK QUESTION`, `LANGUAGE`) y la linea obligatoria ``RESPONSE: `<response>` ``. Durante el entrenamiento se eliminaron al azar las lineas opcionales, de modo que el modelo acepta cualquier subconjunto, siempre que incluya `TASK` o `TASK QUESTION`. La lectura se realiza evaluando las 41 candidatas de `1.0` a `5.0` por su log-probabilidad (cada puntuacion son tres tokens: digito, punto y digito) y devolviendo la media ponderada de las cinco mas probables (`weighted@5`), su confianza (`top5_mass`) y la `top-1`.

## Capacidades

- Puntuacion de originalidad de respuestas a tests de creatividad en escala 1,0 a 5,0 con resolucion de decimas.
- Evaluacion de la tarea Alternate Uses de forma multilingue (once idiomas).
- Evaluacion en ingles de cinco tipos de tarea de pensamiento divergente en total, de los cuales solo Alternate Uses es multilingue.
- Construccion flexible de prompts con lineas opcionales anuladas aleatoriamente durante el entrenamiento.
- Salida determinista mediante lectura de log-probabilidad de candidatos, sin generacion ni parseo posterior.
- Exposicion como servidor HTTP (`POST /score`) y cliente Python (`Open_Ocsai2_Scorer`) a traves del paquete `ocsai`.
- No disponible: tool calling, capacidades de agente, vision, audio, modo de razonamiento y etiquetas think.

## Casos de uso

- Investigacion en psicologia de la creatividad: integrar el modelo en un pipeline de evaluacion de respuestas del Alternate Uses Task para sustituir o prefiltrar juicios humanos, dado que reproduce `r` = 0,801 y RMSE = 0,486 sobre 14.486 respuestas de test.
- Evaluacion comparativa de LLM generativos: puntuar la originalidad de las respuestas de distintos modelos en once idiomas y compararlas con el ajuste de GPT-4.1-mini (`r` = 0,824, RMSE 0,461) como referencia.
- Herramientas de evaluacion en educacion: calificar de forma automatica ejercicios de pensamiento divergente en ingles y en los diez idiomas adicionales usando el servidor vLLM y el endpoint `POST /score`.
- Filtrado de datos sinteticos: puntuar grandes lotes de respuestas generadas por modelos y descartar las de baja originalidad antes de construir datasets de ajuste fino, aprovechando la lectura por lotes ponderada.
- Analisis cross-linguistico: comparar la originalidad de la misma idea expresada en ingles, espanol, frances, etc., dado que el entrenamiento agrupa ideas entre idiomas y asigna puntuaciones consistentes.
- Servicio autoalojado de puntuacion creativa: desplegar en una L4 o A10 de 24 GB con vLLM 0.35+ y exponer el endpoint HTTP a un equipo de investigacion, sin depender del servicio Open Creativity Scoring, que no sirve este modelo.
- Reproducibilidad de estudios: el repositorio y el script de servidor permiten replicar exactamente las puntuaciones del paper (verificado con vLLM 0.36.0 frente a 0.35.0: `r` = 0,9995, RMSE = 0,022 en 500 filas).

## Benchmarks y rendimiento

Los resultados son sobre el split de test de 14.486 respuestas, con un unico entrenamiento y una unica semilla. Las cifras del modelo se midieron con el adaptador LoRA sobre el base bf16 en transformers; la copia fp8 fusionada de este repositorio puntua cada fila ligeramente distinta, sin perdida medida en la concordancia con las notas humanas.

| Modelo | Metrica | r (Pearson) | RMSE |
|---|---|---:|---:|
| Ocsai 2 Qwen 9B (paper) | weighted@5 | 0,801 | 0,486 |
| Ocsai 2 Qwen 9B (paper) | top-1 | 0,766 | 0,539 |
| GPT-4.1-mini Ocsai 2 fine-tune | weighted@5 | 0,824 | 0,461 |

| Metrica | Metricas por idioma | r | RMSE | n |
|---|---|---:|---:|---:|
| Agregado en ingles | weighted@5 | 0,841 | 0,46 | no disponible |
| Arabe | weighted@5 | 0,35 | 0,97 | 113 |
| Espanol | weighted@5 | 0,63 | 0,47 | 91 |
| Hebreo | weighted@5 | 0,63 | 0,79 | 123 |
| Italiano | weighted@5 | 0,65 | 0,57 | 1.229 |

## Requisitos de hardware

- VRAM estimada: unos 11 GB de pesos en fp8; el autor recomienda GPU de 24 GB o mas para servirlo con vLLM.
- GPU recomendadas por el autor: L4, A10, RTX 3090 o 4090.
- Cabe en GPU de consumo: si, en RTX 3090 o 4090 con 24 GB (y previsiblemente en GPU de 16 GB si se reduce el margen de KV cache, dato no confirmado por el autor).
- Opciones de despliegue: vLLM (version de referencia 0.35.0, verificado con 0.36.0, torch 2.14.0, transformers 5.27.1) mediante `scripts/serving/ocsai2_vllm_server.py`; tambien es compatible con `transformers` al ser un checkpoint safetensors.
- Latencia y throughput: no disponible; el autor solo confirma que una L4 con 24 GB puntuo 500 filas de test con `r` = 0,9995 y RMSE = 0,022 frente a las puntuaciones guardadas con vLLM 0.35.0.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Resultado (r / RMSE) | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 2 Qwen 9B (este) | 8,95 mil millones | 11 | Apache 2.0 | 0,801 / 0,486 (weighted@5) | Hugging Face, fp8 y LoRA |
| GPT-4.1-mini Ocsai 2 fine-tune | no disponible | no disponible | propietaria | 0,824 / 0,461 | via API |
| Base Qwen/Qwen3.5-9B | 8,95 mil millones | no disponible en esta ficha | no disponible en esta ficha | no disponible (sin tarea de puntuacion) | Hugging Face |

No se dispone de datos de otros sistemas abiertos de puntuacion de creatividad en la informacion proporcionada; la unica referencia numerica es el ajuste de GPT-4.1-mini.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en idiomas con pocos datos en la lengua original: arabe (`r` = 0,35, RMSE 0,97, n = 113), espanol (`r` = 0,63, RMSE 0,47, n = 91), hebreo (`r` = 0,63, RMSE 0,79, n = 123) e italiano (`r` = 0,65, RMSE 0,57, n = 1.229). En ingles alcanza `r` = 0,841, RMSE 0,46.
- Solo la tarea Alternate Uses es multilingue; los otros cuatro tipos de tarea estan disponibles exclusivamente en ingles.
- Los resultados provienen de un unico entrenamiento con una unica semilla, por lo que no hay estimacion de varianza entre ejecuciones.
- La copia fp8 fusionada no puntua identico fila a fila al adaptador sobre bf16; no se ha medido perdida de concordancia con las notas humanas, pero la variacion existe.
- La puntuacion debe obtenerse por log-probabilidad de los 41 candidatos y no generando texto: los cinco tokens siguientes mas probables no coinciden con las cinco puntuaciones mas probables.
- El modelo puntua originalidad segun los datos Ocsai 2 y puede heredar sesgos de las puntuaciones humanas de origen y de la traduccion automatica usada para alinear idiomas.
- La model card no documenta tasas de alucinacion en el sentido de generacion abierta; fuera del formato de prompt y lectura previstos, el comportamiento no esta garantizado.
- Licencia Apache 2.0, por lo que no hay restricciones documentadas de uso comercial; el modelo no se sirve a traves de Open Creativity Scoring y debe autoalojarse.
- Se requiere al menos `TASK` o `TASK QUESTION` en el prompt; el resto de lineas son opcionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai2-qwen-9B-paper
- Adaptador LoRA: https://huggingface.co/massivetexts/ocsai2-qwen-9B-paper-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de codigo: https://github.com/massivetexts/ocsai
- Prompter: https://github.com/massivetexts/ocsai/blob/main/ocsai/prompter/ocsai2_prompter.py
- Script de servidor vLLM: `scripts/serving/ocsai2_vllm_server.py` dentro del repositorio anterior
- Referencias de datos citadas en la model card: Acar et al., 2024; Beaty et al., 2018; Beaty & Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023 (sin URL en la informacion proporcionada).
