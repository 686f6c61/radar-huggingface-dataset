# mesutfelat/Kervan-Bilge-9B-Instruct-MLX-8bit

## Resumen

Kervan-Bilge-9B-Instruct-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Kervan-Bilge-9B-Instruct, un modelo de chat de 9B parametros derivado de Bilge-9B-base, desarrollado por TUBITAK BILGEM. La adaptacion la publica el usuario comunitario mesutfelat y esta pensada especificamente para ejecutarse en Macs con Apple silicon mediante la libreria MLX.

El modelo es "Turkish-first": prioriza el turco como idioma principal, con soporte de ingles, y ofrece modo de razonamiento opcional (thinking) y llamadas a herramientas (tool calling). Esta construido sobre Qwen3, segun los tags del repositorio, y sigue la arquitectura y el pipeline de text-generation.

Su relevancia radica en que permite ejecutar localmente en hardware Apple un modelo de 9B de parametros con capacidades de chat, tool calling y modo thinking, con un peso de 9,6 GB que se aproxima al modelo original (99,9% de coincidencia en el siguiente token). Es un modelo comunitario independiente, sin aprobacion oficial de TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas no disponibles) |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (grupos de 64; capas de normalizacion en bf16) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License, basada en Apache 2.0 con terminos adicionales) |
| Formato de pesos | MLX safetensors (8-bit), repo de 9,6 GB |

## Arquitectura y entrenamiento

El modelo es una conversion a 8 bits de Kervan-Bilge-9B-Instruct, realizado con `mlx_lm.convert`, almacenando los pesos en 8 bits en grupos de 64 y manteniendo las capas de normalizacion en bf16. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo original en la informacion proporcionada.

La adaptacion incluye ajustes de compatibilidad con mlx-lm 0.31.1: se repite `rope_theta` a nivel raiz de `config.json` (valor sin cambios) y `tokenizer_config.json` declara el formato de tool calling para que `mlx_lm.server` devuelva `tool_calls`. El tokenizer y la plantilla de chat son originales; segun la model card, 1.208 textos en turco produjeron los mismos tokens y 83 chats (con y sin herramientas y thinking) generaron el mismo prompt.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Modo de razonamiento (thinking) opcional, activado con `enable_thinking=True` en la plantilla de chat; desactivado por defecto.
- Soporte de tool calling / function calling, con respuesta en `tool_calls` mediante `mlx_lm.server`.
- Uso como asistente conversacional (chat).
- Compatible con la API estilo OpenAI de `mlx_lm.server`.
- Capacidad matematica e instruccional verificada de forma limitada (la version 4-bit obtuvo 37/60 en matematicas frente a 35/60 del original, y 35/60 en instrucciones frente a 34/60).
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Chat conversacional local en Mac con Apple silicon: el modelo puede gestionar conversaciones multi-turno en turco e ingles ejecutandose en memoria unificada del Mac, con 9,6 GB de pesos y 1-2 GB reservados para el contexto.
- Asistentes de atencion al cliente en turco: el sesgo "Turkish-first" y el soporte de chat permiten atender consultas en turco de forma nativa, con calidad cercana al modelo original (99,9% de coincidencia en siguiente token).
- Integracion de herramientas mediante API OpenAI: `mlx_lm.server` expone un endpoint estilo OpenAI que acepta el parametro `tools` y devuelve llamadas en `tool_calls`, adecuado para automatizar tareas con herramientas externas en local.
- Prototipado de agentes con razonamiento: activando `enable_thinking=True` el modelo realiza un razonamiento previo a la respuesta, util para tareas de varios pasos en desarrollo local.
- Investigacion y evaluacion de modelos turcos: permite a investigadores probar y comparar un modelo comunitario derivado de Bilge sin depender de infraestructura en la nube.
- Educacion y pruebas de seguridad de IA: el modelo puede usarse en entornos controlados para estudiar sus fallos conocidos (repeticiones, errores en tool calls, respuestas no seguras) y disenar mitigaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comprobaciones de calidad de la cuantizacion (no son benchmarks formales):

| Version | Tamano | Mismo siguiente token que el original | Solicitudes de herramienta | Conocimiento | Chat |
|---|---:|---:|---:|---:|---:|
| 8-bit (este modelo) | 9,6 GB | 99,9% | 125/160 | 113/200 | 53/90 |
| 6-bit | 7,3 GB | 99,1% | 127/160 | 115/200 | 54/90 |
| 4-bit | 5,4 GB | 97,0% | 117/160 | 106/200 | 55/90 |
| Original | 18,1 GB | 100,0% (16-bit) | 130/160 | 115/200 | 54/90 |

La metrica "mismo siguiente token" mide con que frecuencia la version coloca primero el token mas probable del original sobre 18.432 tokens de preguntas y respuestas en turco (el original se calculo en precision de 32 bits para esta comparacion). La comparacion publicada con Defne se realizo sobre los pesos originales, no sobre estas versiones cuantizadas.

## Requisitos de hardware

- VRAM/memoria: 9,6 GB para los pesos de esta version 8-bit, mas 1-2 GB de margen recomendados para el contexto.
- GPU recomendadas: no aplica GPU dedicada; requiere Mac con Apple silicon (chips Apple M-series) y memoria unificada.
- Cabe en Macs con Apple silicon con al menos ~11-12 GB disponibles en memoria unificada. No se indica compatibilidad with CUDA ni consumo directo en RTX 4090, A100 o H100 en la informacion disponible.
- Opciones de despliegue: `mlx_lm.chat` y `mlx_lm.server` (API estilo OpenAI). Para entornos no Mac, los autores remiten a los archivos GGUF y a `ollama run mfelat/kervan`.
- Latencia y throughput estimados: no disponibles. La model card indica que el modelo se probo con mlx 0.31.1 y mlx-lm 0.31.1, y que LM Studio no fue probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (mismo token) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kervan-Bilge-9B-Instruct-MLX-8bit (este) | 9B (sin verificar) | no disponible | 99,9% vs original | bilge-community-1.0 | MLX 8-bit, 9,6 GB |
| Kervan-Bilge-9B-Instruct-MLX-6bit | 9B (sin verificar) | no disponible | 99,1% vs original | bilge-community-1.0 | MLX 6-bit, 7,3 GB (recomendado) |
| Kervan-Bilge-9B-Instruct-MLX-4bit | 9B (sin verificar) | no disponible | 97,0% vs original | bilge-community-1.0 | MLX 4-bit, 5,4 GB |
| Kervan-Bilge-9B-Instruct (original) | 9B (sin verificar) | no disponible | 100,0% (16-bit) | bilge-community-1.0 | 18,1 GB |

No se dispone de resultados de comparacion con modelos externos (por ejemplo, otros modelos turcos como Defne) en la informacion proporcionada; la model card menciona que existe una comparacion publicada con Defne pero fue realizada sobre los pesos originales y no se ofrecen los numeros.

## Limitaciones y advertencias

- El modelo repite contenido a veces; se recomienda fijar un limite de tokens y usar temperatura 0,6 y top_p 0,9.
- Comete errores en llamadas a herramientas (tool calls): hay que revisar cada llamada antes de ejecutarla.
- Puede equivocarse sobre su propio origen y dar consejos no seguros.
- Es un modelo comunitario independiente: no ha sido aprobado, probado, certificado ni respaldado por TUBITAK ni TUBITAK BILGEM.
- La licencia `bilge-community-1.0` incorpora Apache 2.0 con terminos adicionales y condiciones de uso aceptable que aplican tanto al modelo como a sus salidas; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial.
- El soporte de idiomas declarado se limita a turco e ingles; no se garantiza calidad en otros idiomas.
- En `mlx-lm` 0.31.1, si se activa thinking, el contenido think se incluye dentro del texto de respuesta (entre etiquetas think) en lugar de en un campo separado.
- Sin system prompt propio, la plantilla anade uno que declara el nombre y el origen del modelo.
- La cuantizacion 8-bit puede introducir pequenas diferencias frente al original; la version 6-bit se presenta como casi sin perdidas y mas ligera.
- LM Studio no ha sido probado; no hay datos de latencia ni throughput.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-8bit
- Modelo original: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Version MLX 6-bit: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-4bit
- Archivos GGUF: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
- Ollama: `ollama run mfelat/kervan`
