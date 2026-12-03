# Dgalaxy/qwen2.5-7b-finance-GGUF

## Resumen

Dgalaxy/qwen2.5-7b-finance-GGUF es la version cuantizada en formato GGUF (concretamente Q4_K_M) del modelo Dgalaxy/qwen2.5-7b-finance, un ajuste fino de Qwen/Qwen2.5-7B-Instruct orientado a tareas de analisis financiero. Lo publica el usuario Dgalaxy en Hugging Face bajo licencia Apache 2.0 y su proposito es permitir inferencia local rapida en CPU, Apple Silicon o GPUs de consumo, reduciendo el peso del modelo hasta aproximadamente 4,7 GB.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B, con 7.615.616.512 parametros totales, y anade tres capacidades especializadas: extraccion de sentimiento en JSON con cita textual previa (quote-first), matematicas financieras integradas con bloques de codigo Python y question answering sobre documentos con abstención explicita cuando falta contexto. Estas capacidades se activan mediante system prompts concretos documentados por el autor.

Es relevante ahora porque ofrece un pipeline de analisis documental financiero ejecutable en hardware modesto, con un enfoque explicito en reducir alucinaciones (respuesta "Insufficient information in the provided text." ante contextos incompletos) y en separar la evidencia textual de la conclusion del modelo. El repo tiene un volumen de descargas bajo (43) y ningun like en el momento de la consulta, lo que sugiere un uso emergente o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajustado sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen2.5-7B-Instruct, que a su vez es un transformer decoder-only denso con atencion por query/key/value y RoPE, entrenado originalmente por Alibaba Qwen. La model card del repositorio GGUF no detalla el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO; esa informacion se remite al repositorio base Dgalaxy/qwen2.5-7b-finance, que no forma parte de la informacion proporcionada.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de comportamiento: el modelo se entrena para producir primero una cita literal (`evidence`) y despues la prediccion (`sentiment`), para emitir bloques `<python>...</python>` en calculos financieros y para abstenerse explicitamente cuando el contexto no contiene la respuesta. El autor menciona un "2-pass Python execution wrapper" en el repositorio principal, que ejecutaria el codigo generado y realimentaria la salida al modelo; los detalles de ese wrapper no estan disponibles en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Extraccion de sentimiento financiero en JSON estricto con dos claves: `evidence` (cita verbatim) y `sentiment` (positive, negative o neutral).
- Matematicas financieras con tool use: emite bloques `<python>...</python>`, lee la salida `<output>...</output>` y enuncia la respuesta final.
- Question answering sobre documentos con abstención controlada: responde "Insufficient information in the provided text." cuando el contexto no cubre la pregunta; el autor declara una tasa de falsos rechazos del 0 % en prompts respondibles.
- Soporte de tool calling segun la etiqueta `tool-use` del repositorio.
- Compatibilidad con plantilla de chat Qwen y endpoints compatibles (`endpoints_compatible`).
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Analisis de sentimiento de noticias financieras: con el system prompt quote-first, el modelo devuelve un JSON con la cita textual que justifica la etiqueta, lo que permite auditar cada prediccion en un pipeline de senales de trading o de monitorizacion de prensa.
- Question answering sobre informes anuales o 10-K: cargando fragmentos del documento como contexto, el modelo responde solo con base en el texto y se abstiene cuando la respuesta no aparece, lo que reduce el riesgo de afirmaciones inventadas en revisiones de cumplimiento.
- Calculo de metricas financieras (ratios, variaciones porcentuales, CAGR): el modelo genera codigo Python que se ejecuta en un sandbox y devuelve el resultado exacto, evitando errores aritmeticos tipicos de los LLM en operaciones con decimales.
- Extraccion estructurada para ingesta de datos: el formato JSON de salida con `evidence` y `sentiment` se puede parsear directamente en un ETL que alimente un data warehouse o un dashboard de sentimiento de mercado.
- Asistente local de analisis documental para equipos con requisitos de privacidad: al ejecutarse en Ollama o llama.cpp sobre hardware de consumo, los documentos no salen de la maquina del analista.
- Prototipado rapido en LM Studio o Jan: la disponibilidad de un unico fichero Q4_K_M de ~4,7 GB permite probar el comportamiento especializado sin infraestructura GPU dedicada.
- Filtrado y triaje de comunicados de prensa o informes regulatorios: el modo de abstención permite descartar automaticamente documentos sin informacion relevante antes de un analisis mas profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal Dgalaxy/qwen2.5-7b-finance para consultar las puntuaciones, pero esos datos no se incluyen en esta ficha.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,7 GB para el fichero Q4_K_M; con overhead de contexto y cache KV, entre 5 y 8 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en A100 o H100 se puede cargar en FP16 desde el modelo base, pero la version GGUF esta pensada para inferencia ligera.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; tambien en Apple Silicon con memoria unificada de 8 GB en adelante.
- Opciones de despliegue: Ollama (`ollama run hf.co/Dgalaxy/qwen2.5-7b-finance-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio y Jan. vLLM y TGI no se mencionan en la model card y requeririan conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Dgalaxy/qwen2.5-7b-finance-GGUF | 7,6 B | no disponible | Finanzas, abstención, Python | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (segun ficha publica de Qwen) | Instrucciones generales | Apache 2.0 | safetensors, GGUF |
| Qwen/Qwen2.5-7B-Instruct-GGUF (oficial) | 7,6 B | 32.768 tokens | Instrucciones generales | Apache 2.0 | GGUF (multiples cuantizaciones) |

La comparativa con modelos financieros especializados de otros autores no esta disponible en la informacion proporcionada. Frente al Instruct original, este ajuste anade el comportamiento quote-first, la abstención explicita y el uso de Python, pero solo publica una cuantizacion y declara soporte unicamente en ingles.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para investigacion y asistencia en analisis documental; no constituye asesoramiento financiero.
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion persistente pese al diseno anti-alucinacion: la abstención depende de que el system prompt correcto este activo y de que el contexto se haya construido adecuadamente.
- La cuantizacion Q4_K_M introduce una perdida de precision respecto a los pesos de 16 bits; el autor la califica de minima, pero no aporta mediciones.
- Solo se publica una cuantizacion (Q4_K_M), lo que limita el ajuste fino entre memoria y calidad.
- El repositorio tiene un volumen de descargas muy bajo (43) y ningun like, por lo que no hay validacion comunitaria extensa del comportamiento en produccion.
- La longitud de contexto efectiva no esta documentada en esta ficha; conviene verificar la configuracion de `n_ctx` en llama.cpp u Ollama antes de usarlo con documentos largos.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse tambien contra las condiciones del modelo base Qwen2.5, que son compatibles con Apache 2.0 pero conviene confirmar en la ficha oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Dgalaxy/qwen2.5-7b-finance-GGUF
- Modelo base del ajuste fino: https://huggingface.co/Dgalaxy/qwen2.5-7b-finance
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
