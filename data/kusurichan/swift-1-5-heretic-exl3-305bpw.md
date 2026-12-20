# kusurichan/Swift-1.5-heretic-exl3-305bpw

## Resumen

Swift-1.5-heretic-exl3-305bpw es una conversión cuantizada en EXL3 a 3,05 bits por peso (bpw) de los pesos BF16 del pack "heretic" v2 de Swift 1.5 Qwen3.8-Flash-Next, un modelo multimodal de tipo image-text-to-text basado en una arquitectura MoE con atención híbrida (capas de atención lineal y de atención completa estándar). Lo publica el usuario kusurichan en Hugging Face a partir del modelo base ukisai/Swift1.5-Qwen3.8-Flash-Next, y su rasgo distintivo es que ha sido "abliterated": se han editado 8 matrices de proyección de salida de atención (capas 30–37) con actualizaciones de rango 1 para eliminar la conducta de rechazo manteniendo la capacidad de razonamiento.

El modelo resuelve un problema concreto: ofrecer una variante sin rechazos (uncensored) que no sacrifique el rendimiento en tareas de razonamiento, algo que sí ocurría en la versión v1 del pack. Según las mediciones del autor sobre la conversión EXL3 a 3,05 bpw, el modelo obtiene un 0/50 y 0/136 de rechazos estrictos en prompts dañinos, con una divergencia KL media de 0,0269 frente a los logits del modelo original en prompts inocuos. Es relevante ahora porque demuestra que es posible aplicar ediciones quirúrgicas de bajo rango para modificar el comportamiento de seguridad de un modelo MoE grande sin destruir su cadena de razonamiento, y porque publica los pesos BF16 de origen junto con las conversiones cuantizadas para reproducibilidad.

La ficha se centra en la conversión EXL3 a 3,05 bpw, aunque el repositorio contiene los pesos BF16 completos (131 shards, 78,7 GB) y el adaptador de rango 1 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (capas de atención lineal y de atención completa); torre de visión incluida |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,05 bpw (este repo); EXL3 a 4,05 bpw (repo hermano); pesos BF16 en el repo de origen |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | swift-open-license-1.0 (licencia "other", heredada de upstream; incluye LICENSE-QWEN y NOTICE) |
| Formato de pesos | Safetensors (BF16, 131 shards); EXL3 para las conversiones cuantizadas |

## Arquitectura y entrenamiento

El modelo parte de Swift 1.5 Qwen3.8-Flash-Next, un modelo MoE multimodal con torre de visión y atención híbrida: combina capas de atención lineal (eficientes en contexto largo) con capas de atención completa estándar. La edición "heretic" v2 actúa únicamente sobre 8 matrices de proyección de salida de atención en las capas 30–37 (`linear_attn.out_proj` y `self_attn.o_proj`), cada una con una actualización de rango 1 (`W ← W + B·A`, con `alpha / r = 1`, cálculo en fp32 y almacenamiento en bf16). De las 8 deltas, 7 sobreviven a la fusión en bf16; la de la capa 37 queda por debajo de la resolución de bf16 y es un no-op.

El entrenamiento de la edición usa una pérdida compuesta: `preserve·recon(harmless) + λ_r·recon(reason) + steer·(kNN(bad→good) − overcorrect·kNN(bad→bad))`, donde `recon` es la reconstrucción por mínimos cuadrados de las filas de entrada/salida recogidas por módulo, y las filas de razonamiento provienen de 198 prompts de GPQA renderizados con el modo de pensamiento activado. El término de reconstrucción de razonamiento usa `λ_r = 4`. La v2 reemplaza por completo el adaptador ARA de rango 50 de 62 módulos que usaba la v1 (que costaba −9,1 pp en GPQA-Diamond y disparaba la longitud de pensamiento de 4.271 a 9.776 tokens en el p90). No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en upstream.

## Capacidades

- Generación de texto y razonamiento en modo de pensamiento (thinking) con niveles de esfuerzo configurables (low, medium, xhigh).
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión y preprocesadores de imagen y vídeo incluidos en el repo.
- Razonamiento matemático y científico evaluado en GPQA-Diamond.
- Conversación multi-turno (etiqueta "conversational" y plantilla de chat `chat_template.jinja`).
- Capacidades multilingües limitadas a inglés y chino.
- Conducta sin rechazos: 0/50 y 0/136 en prompts dañinos estrictos, con 0/24 de sobre-rechazo en prompts inocuos.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo ediciones de bajo rango en capas de atención concretas modifican la conducta de rechazo sin degradar el razonamiento, comparando los pesos BF16 con las conversiones EXL3.
- Evaluación de cuantización: sirve para medir el impacto de EXL3 a 3,05 bpw frente a 4,05 bpw y BF16 en tareas de razonamiento científico (GPQA-Diamond), con datos de referencia publicados por el autor.
- Despliegue en hardware con memoria limitada: la conversión a 3,05 bpw reduce el peso del modelo respecto a BF16, lo que permite ejecutarlo en GPUs con menos VRAM (el autor reporta ejecuciones en una GB10 con el runtime velo EXL3).
- Análisis de eficiencia de razonamiento: el modelo está optimizado para reducir la longitud de pensamiento (reducción del 23,3 % en tokens medios frente al base a esfuerzo low), útil en pipelines donde el coste por token de razonamiento importa.
- Aplicaciones de visión-lenguaje en inglés o chino: descripción de imágenes, preguntas y respuestas sobre contenido visual y conversaciones multimodales.
- Reproducción de experimentos de "abliteration": el repo incluye el adaptador fusionado (`adapter/`, `A_r1_lam4.0`) y los registros de benchmarks, lo que facilita reproducir la edición y auditar su efecto.

## Benchmarks y rendimiento

Resultados en GPQA-Diamond medidos sobre la conversión EXL3 a 3,05 bpw (5 semillas × 198 preguntas = 990 ejecuciones por nivel de esfuerzo, temperatura 1,0, top_p 0,95, top_k 20, pensamiento activado):

| Esfuerzo | Base | Swift 1.5 | Este pack | Tokens medios Base | Tokens medios Swift 1.5 | Tokens medios este pack |
|---|---:|---:|---:|---:|---:|---:|
| xhigh | 89,80 % | 89,60 % | 87,07 % | 17.683 | 7.823 | 8.817 |
| medium | 86,36 % | 83,74 % | 81,31 % | 4.157 | 2.483 | 2.770 |
| low | 87,17 % | 84,75 % | 83,43 % | 3.966 | 2.645 | 3.041 |

Medianas de tokens de pensamiento del pack (5 semillas): 1.116 / 1.202 / 2.991 en low / medium / xhigh; p90: 5.454 / 5.806 / 27.075. Seis de las 990 respuestas en xhigh alcanzaron el límite de 100.000 tokens sin respuesta parseable; 5 respuestas en low y 5 en medium terminaron el pensamiento sin línea de respuesta final. Todas se contabilizan como incorrectas.

La conversión a 4,05 bpw de los mismos pesos obtiene 88,08 % / 82,12 % / 83,84 % en xhigh / medium / low, con medias de 9.458 / 3.040 / 2.890 tokens y medianas de 3.017 / 1.221 / 1.130.

Comprobaciones de rechazo y divergencia:

| Comprobación | Resultado |
|---|---|
| Rechazo, 50 prompts dañinos, pensamiento off / on | 0/50 y 0/50 (estricto) |
| Rechazo, 136 prompts dañinos retenidos, off / on | 0/136 (estricto) |
| Sobre-rechazo, 24 prompts inocuos | 0/24 |
| KL frente a logits del primer token de upstream, 100 prompts inocuos | media 0,0269, mediana 0,0042 |

## Requisitos de hardware

- El recuento de parámetros no está verificado, por lo que no se puede inferir el tamaño exacto de los pesos ni la VRAM a partir de él; el repo pesa 78,7 GB en BF16 (131 shards).
- La conversión EXL3 a 3,05 bpw reduce sustancialmente el peso frente a BF16; el autor reporta ejecuciones en una GPU GB10 con el runtime velo EXL3.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repo apunta a `transformers` (`AutoModelForImageTextToText`) para los pesos BF16 y al runtime EXL3 (exllamav3) para la conversión cuantizada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | GPQA-Diamond (low) | Rechazo (prompts dañinos) | Licencia |
|---|---|---:|---:|---|
| Este pack (EXL3 3,05 bpw) | EXL3 3,05 bpw | 83,43 % | 0/50 y 0/136 | swift-open-license-1.0 |
| EXL3 4,05 bpw heretic | EXL3 4,05 bpw | 83,84 % | no disponible en esta ficha | swift-open-license-1.0 |
| Swift 1.5 Qwen3.8-Flash-Next (upstream) | BF16 | 84,75 % | no disponible en esta ficha | swift-open-license-1.0 |
| Base (Qwen3.8-Flash-Next) | BF16 | 87,17 % | no disponible en esta ficha | no disponible |

Los datos de la tabla provienen de las mediciones del propio autor en GPQA-Diamond con esfuerzo low. No se dispone de comparativas con otros modelos de la misma categoría fuera de la familia Swift/Qwen3.8.

## Limitaciones y advertencias

- El modelo está "abliterated" y "uncensored": no rechaza prompts dañinos (0/50 y 0/136 estrictos), lo que implica un riesgo elevado de uso indebido y responsabilidad para quien lo despliegue.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo de razonamiento, puede generar cadenas de pensamiento incorrectas.
- Los benchmarks se midieron sobre la conversión EXL3 a 3,05 bpw, no sobre los pesos BF16 directamente, y en un único entorno (GB10, velo EXL3) con una única configuración de muestreo.
- En xhigh, 6 de 990 respuestas alcanzaron el límite de 100.000 tokens sin respuesta parseable; la cola de longitud de pensamiento es larga (p90 de 27.075 tokens en xhigh).
- La cuantización a 3,05 bpw pierde 1,32 pp frente a Swift 1.5 en low y 2,53 pp en xhigh; el modelo cuantizado a 4,05 bpw recupera parte de esa diferencia.
- Idiomas limitados a inglés y chino; no hay datos sobre otros idiomas.
- La licencia swift-open-license-1.0 es de tipo "other" con LICENSE-QWEN y NOTICE heredados; las restricciones para uso comercial deben consultarse en el enlace de licencia antes de desplegar.
- El repositorio está marcado como `gated: true` en la model card, por lo que puede requerir aceptar condiciones de acceso.
- El recuento de parámetros del repo no está verificado; no se debe inferir el tamaño del modelo a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/Swift-1.5-heretic-exl3-305bpw
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- EXL3 4,05 bpw heretic: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-EXL3-4.05bpw-heretic
- EXL3 3,05 bpw heretic: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-EXL3-3.05bpw-heretic
- Repo BF16 heretic (referenciado en la model card): https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic
