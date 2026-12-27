# barha/email-verdict-alora

## Resumen

`barha/email-verdict-alora` es un adaptador aLoRA (activated LoRA) de 0,4 GB creado por el usuario barha sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM, revisión `1504002f650e656a0a3789d99574df12e3e94ed0`. Su tarea es clasificar correos electrónicos en tres categorías: phishing, spam (publicidad masiva no solicitada que no engaña a nadie) y válido. La salida es un objeto JSON mínimo con la clave `verdict`.

El adaptador se activa mediante el encabezado del asistente con los tokens de invocación `[100264, 78191, 100265]` y se entrenó durante una sola época con la pérdida calculada únicamente sobre la respuesta. La entrada esperada es un turno de usuario que comienza por `Email:` seguido de las líneas `From:`, `Subject:`, `Links:` y `Attachments:`, una línea en blanco y el cuerpo del mensaje; también funcionan solo el asunto y el cuerpo.

Es relevante porque un adaptador pequeño sobre un modelo de 8B supera en precisión estricta de tres clases a Gemini 3.1 Pro y Qwen 2.5 72B según los resultados publicados por el autor en el conjunto de test de PhishFuzzer, con una mejora sustancial sobre el modelo base con prompt directo (0,657 frente a 0,444 en los 99 correos revisados por expertos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (activated LoRA, PEFT) sobre un transformer `ibm-granite/granite-4.1-8b` |
| Parametros totales | Adaptador de 0,4 GB; parámetros totales del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), con ficheros de configuración de adaptador |

Datos adicionales del adaptador: rango 32, alpha 64, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

## Arquitectura y entrenamiento

El adaptador es un **aLoRA** (activated LoRA): un LoRA de rango 32 y alpha 64 insertado en las siete proyecciones principales del transformer de Granite 4.1 8B (`q`, `k`, `v`, `o`, `gate`, `up`, `down`). La característica diferencial del aLoRA es que la modulación no está activa de forma permanente, sino que se activa cuando el modelo genera los tokens de invocación del encabezado del asistente (`[100264, 78191, 100265]`). Esto permite adjuntar la capacidad de clasificación a un modelo base de propósito general sin degradar su comportamiento fuera de la tarea especializada.

El entrenamiento consistió en una época con la pérdida aplicada únicamente sobre la respuesta (`{"verdict": ...}`). El conjunto de datos son 6.592 correos generados por el propio modelo base a partir de especificaciones que fijan la clase de cada uno (alertas falsas de inicio de sesión, señuelos de factura, peticiones de tarjetas regalo, boletines comerciales, correos en frío, hilos de listas de correo, recibos, etc.), de modo que las etiquetas son correctas por construcción. Ningún ejemplo proviene de PhishFuzzer (licencia CC BY-NC 4.0), que se reserva como conjunto de test, y se aplicó un filtro de deduplicación por 8-gramas de palabras (0 correos descartados). No se informa de RLHF ni DPO.

## Capacidades

- Clasificación de correo electrónico en tres clases: `phishing`, `spam` y `valid`.
- Salida estructurada en JSON: `{"verdict": ...}`.
- Procesamiento de metadatos de cabecera (`From:`, `Subject:`, `Links:`, `Attachments:`) y cuerpo del mensaje.
- Funciona también con solo el asunto y el cuerpo, sin cabeceras completas.
- Inferencia de clase leyendo el primer token que distingue las etiquetas (método usado en la evaluación).
- Reutiliza el modelo base `ibm-granite/granite-4.1-8b` mediante carga de adaptador PEFT.
- Capacidades generativas, de razonamiento o multilingües del modelo base heredadas, pero no documentadas para este adaptador.

## Casos de uso

- **Filtrado de correo corporativo en pasarela SMTP**: el adaptador clasifica cada mensaje entrante antes de la entrega en la bandeja del usuario. El modelo puede emitir directamente `{"verdict": "phishing"}` sobre cabeceras y cuerpo, lo que permite enrutar a cuarentena sin necesidad de un clasificador separado.

- **Moderación de campañas de marketing**: distinguir spam (publicidad masiva no engañosa) de phishing permite aplicar acciones distintas, como etiquetar como promoción en lugar de bloquear. El adaptador diferencia ambas etiquetas explícitamente.

- **Análisis de bandejas de soporte con remitentes externos**: procesar lotes de correos reenviados por usuarios para detectar intentos de suplantación. La entrada admite `From:` y `Subject:` con el cuerpo, lo que cubre el formato típico de un reenvío.

- **Auditoría retrospectiva de buzones**: pasar miles de mensajes históricos almacenados en formato mbox o eml a través del modelo para etiquetar incidentes de phishing no detectados, aprovechando que el adaptador está entrenado para devolver una etiqueta por correo con salida mínima.

- **Enriquecimiento de alertas SIEM/SOAR**: integrar la salida JSON del adaptador en un playbook que dispare acciones automáticas (bloqueo de remitente, ticket al equipo de seguridad) sin parsear texto libre.

- **Evaluación de sistemas anti-phishing**: usar el modelo como referencia en pipelines de validación de nuevos detectores, comparando etiquetas sobre conjuntos revisados por analistas, como se hizo con los 99 correos revisados por expertos en la evaluación del autor.

- **Detección en correo personal o de pymes**: desplegar el adaptador sobre el modelo base en una GPU de consumo o incluso CPU con cuantización del base, dado que el adaptador en sí ocupa 0,4 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de PhishFuzzer (correos semilla con número no múltiplo de diez y todas sus variantes parafraseadas), leídos por el primer token que separa las clases, con intervalos de confianza al 95 % que remuestrean una semilla junto con sus variantes:

| Conjunto PhishFuzzer test | n | email_verdict | Gemini 3.1 Pro (full / basic) | Qwen 2.5 72B (full / basic) |
|---|---:|---:|---:|---:|
| Semillas y variantes | 20.790 | 0,809 [0,796; 0,822] | 0,730 / 0,732 | 0,686 / 0,689 |
| Semillas | 2.970 | 0,800 [0,785; 0,814] | 0,714 / 0,708 | 0,708 / 0,725 |

Métricas adicionales publicadas:

| Evaluación | email_verdict | Referencia |
|---|---:|---|
| Phishing contra el resto (20.790) | 0,955 | Gemini 3.1 Pro: 0,970 (full) / 0,956 (basic) |
| 99 correos revisados por expertos | 0,657 | Modelo base con prompt de PhishFuzzer: 0,444 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales, dado que se trata de un adaptador especializado.

## Requisitos de hardware

- **Peso del adaptador**: 0,4 GB en safetensors. Los requisitos reales dominados por el modelo base `granite-4.1-8b`.
- **VRAM estimada del base**: aproximadamente 16–18 GB en fp16/bf16; 5–7 GB en cuantización de 4 bits (datos del base, no del adaptador).
- **GPU recomendadas**: NVIDIA A100 40/80 GB, H100 para despliegue de alto throughput; RTX 4090 (24 GB) para inferencia bf16 del base con margen.
- **GPU de consumo**: cabe en RTX 3090/4090 en bf16 y en tarjetas de 8–12 GB con cuantización de 4 bits del base; el adaptador no añade carga significativa.
- **Despliegue**: PEFT más Transformers; vLLM con soporte LoRA; TGI con adaptadores; llama.cpp/Ollama mediante fusión previa de LoRA en el modelo base en formato GGUF (la fusión aLoRA requiere verificar compatibilidad, no documentada).
- **Latencia y throughput**: no disponibles. Solo se documenta que la evaluación se realiza leyendo el primer token de la etiqueta, lo que reduce el coste de decodificación frente a una generación completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en PhishFuzzer (seeds y variantes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| email-verdict-alora (este) | Adaptador 0,4 GB sobre 8B | No disponible | 0,809 (3 clases estrictas) | Apache 2.0 | Hugging Face, repo público |
| Gemini 3.1 Pro | No disponible | No disponible | 0,730 (full) / 0,732 (basic) | Propietaria | API de Google |
| Qwen 2.5 72B | 72B | No disponible | 0,686 (full) / 0,689 (basic) | Qwen License (según versión) | Hugging Face |
| Modelo base Granite 4.1 8B con prompt de PhishFuzzer | 8B | No disponible | 0,444 en los 99 revisados por expertos | Apache 2.0 | Hugging Face |

La comparación con Gemini y Qwen procede de resultados publicados por PhishFuzzer, según indica el autor; los hiperparámetros de prompting son los que figuran en la model card. No se han identificado otros adaptadores públicos específicos de clasificación de phishing en la misma categoría.

## Limitaciones y advertencias

- **Sesgo por datos sintéticos**: los 6.592 correos de entrenamiento fueron generados por el propio modelo base, lo que puede introducir sesgos de estilo y artefactos de generación ausentes en correo real; el rendimiento en tráfico real puede diferir del medido en PhishFuzzer.
- **Clasificación en tres clases**: la tarea no distingue subtipos (phishing bancario, suplantación de marca, etc.) ni probabilidades calibradas; la salida es una etiqueta discreta.
- **Métrica de evaluación particular**: los resultados se leen por el "primer token que distingue las etiquetas", no por generación completa ni por probabilidad; la reproducibilidad depende de mantener ese esquema de lectura.
- **Frontera spam / phishing / válido**: la definición de spam como "publicidad masiva no solicitada que no engaña a nadie" deja casos límite (boletines suscritos, correos comerciales con remitente conocido) que pueden clasificarse de forma discutible.
- **Idioma**: no se documentan los idiomas soportados; los ejemplos de entrenamiento proceden de un modelo base predominantemente anglófono.
- **Contexto**: la longitud de contexto no está disponible; los correos muy largos o con adjuntos con contenido real podrían requerir truncado.
- **Riesgo de alucinación del modelo base**: aunque la salida es un JSON con una etiqueta cerrada, el adaptador no elimina la posibilidad de emitir texto fuera de formato si la entrada es anómala.
- **Licencia Apache 2.0** en el adaptador; no hay restricciones comerciales conocidas, pero el uso de PhishFuzzer como benchmark está bajo CC BY-NC 4.0, lo que afecta a su reutilización con fines comerciales fuera de este adaptador.
- **Estado del repositorio**: 0 descargas, 0 likes, creado el 22 de diciembre de 2026; no hay validación externa ni revisión por pares del autor.
- **Fusión del adaptador**: no se documenta si la aLoRA se puede fusionar en el modelo base como un LoRA normal; el despliegue en motores como vLLM o llama.cpp requiere verificar el soporte de invocación por tokens.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/barha/email-verdict-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Revisión del base referenciada: commit `1504002f650e656a0a3789d99574df12e3e94ed0`
- Paper de PhishFuzzer: no disponible en la información proporcionada.
- Paper de aLoRA: no disponible en la información proporcionada.
