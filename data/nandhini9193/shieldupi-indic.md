# Nandhini9193/shieldupi-indic

## Resumen

ShieldUPI-Indic es un adaptador LoRA de clasificacion de mensajes fraudulentos orientado al ecosistema de pagos UPI en India. Lo desarrolla el usuario Nandhini9193 y se construye sobre el modelo base `togethercomputer/Qwen3.5-4B`, afinado mediante el flujo Adaption (Adaptive Data + AutoScientist) para clasificar SMS y mensajes de WhatsApp como `SCAM`, `SUSPICIOUS` o `SAFE`.

El modelo resuelve un problema concreto: los filtros basados en palabras clave fallan ante estafas que dependen de tono educado, expresiones regionales o urgencia emocional. ShieldUPI-Indic cubre texto en ingles, hinglish y frases code-mixed en tamil, telugu y kannada escritas en alfabeto latino, y devuelve una respuesta JSON estructurada con `verdict`, `risk_score`, `category`, `language`, `red_flags`, `explanation` y `safe_action`.

Su relevancia actual es limitada pero clara: es un adaptador pequeno (81,04 MB en safetensors) con licencia MIT, publicado el 19 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta. No es un modelo generalista, sino una herramienta defensiva de nicho para ciberseguridad financiera en India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador pesa 81,04 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi, tamil, telugu, kannada (texto code-mixed en alfabeto latino) |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `togethercomputer/Qwen3.5-4B`, con configuracion `r=16`, `alpha=32`, `dropout=0.1` y modulos adaptados `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El entrenamiento se realizo con el flujo Adaption: un dataset semilla de 48 ejemplos curados (`seed_train.jsonl`) refinado mediante Adaptive Data (ID `764748bb-3ac9-4596-99bc-1943a16fe3d9`, calificacion Grade A `10.0 / 10.0`) y una ejecucion de AutoScientist (ID `985bc29c-1a8f-445c-902e-75c3b33b378a`) que genero 1.098 filas efectivas: 48 adaptadas, 850 de dominio y 200 generales.

La curva de entrenamiento consta de 110 pasos en 5 epocas, con LR coseno de `2e-4`. La perdida de entrenamiento bajo de `1.224` a un minimo de `0.589`; la mejor perdida de evaluacion fue `1.094` en la epoca 2 y `1.146` en la epoca 5. La tasa de victoria interna de AutoScientist fue de `0.5421` (54,21%). El repositorio incluye tokenizer y plantilla de chat, y el formato de salida esperado es JSON estructurado.

## Capacidades

- Clasificacion de mensajes SMS y WhatsApp en tres clases: `SCAM`, `SUSPICIOUS` y `SAFE`.
- Deteccion de phishing y estafas relacionadas con pagos UPI en India.
- Generacion de salida JSON estructurada con `verdict`, `risk_score`, `category`, `language`, `red_flags`, `explanation` y `safe_action`.
- Cumplimiento de la recomendacion de contactar el 1930 y `cybercrime.gov.in` en veredictos de estafa.
- Manejo de texto code-mixed en ingles, hinglish y frases en tamil, telugu y kannada escritas en alfabeto latino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Filtrado de SMS entrantes en aplicaciones de banca movil: el modelo clasifica cada mensaje antes de mostrarlo y marca como `SUSPICIOUS` o `SCAM` aquellos con urgencia emocional o peticiones de pago, devolviendo un `risk_score` util para umbrales configurables.
- Moderacion de grupos de WhatsApp comunitarios: un bot puede reenviar mensajes sospechosos al adaptador y publicar la `explanation` y `safe_action` generadas, aprovechando el soporte de hinglish y frases regionales.
- Alertas de phishing en correo transaccional: integrado en un pipeline de preprocesado, el modelo detecta mensajes que imitan notificaciones de bancos o entidades como Mudra Loan y evita falsos positivos en OTP legitimos.
- Formacion en ciberseguridad: el campo `red_flags` permite construir ejercicios interactivos donde el usuario identifica las senales de estafa antes de ver el veredicto.
- Analisis forense de conversaciones: un investigador puede procesar lotes de mensajes y agrupar por `category` y `language` para caracterizar campanas de fraude.
- Asistencia a victimas: el campo `safe_action` y la referencia obligatoria al 1930 y `cybercrime.gov.in` permiten ofrecer orientacion inmediata tras un veredicto de estafa.
- Integracion en pasarelas de pago: como capa de scoring adicional sobre mensajes de solicitud de pago, con el `risk_score` agregado a las reglas antifraude existentes.

## Benchmarks y rendimiento

El autor publica un benchmark held-out de 20 casos sin solapamiento con el entrenamiento. Los resultados del propio ShieldUPI-Indic no estan completados en la model card (indica ejecutar la celda de inferencia en Kaggle T4 del notebook).

| Modelo | Accuracy | Macro F1 | SCAM Recall | SAFE FP Rate | 1930 Compliance | Risk MAE |
|---|---:|---:|---:|---:|---:|---:|
| Keyword baseline | 65,0% | 64,4% | 50,0% | 16,7% | 50,0% | 29,4 |
| `gemma-4-26b-a4b-it` (zero-shot, 26B) | 90,0% | 84,7% | 100,0% | 0,0% | 100,0% | 6,1 |
| ShieldUPI-Indic (`Qwen3.5-4B` LoRA) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados propios del adaptador en la informacion disponible. La tasa de victoria interna de AutoScientist es de 0,5421.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo base de 4B, requiere cargar el modelo base completo ademas del adaptador de 81,04 MB.
- GPU recomendadas: no disponible; el autor menciona ejecucion en Kaggle T4 para la evaluacion.
- Cabe en GPU consumer: no confirmado, pero un modelo base de 4B en cuantizacion de 4 bits suele ser viable en GPUs consumer de 8-12 GB; no hay datos publicados por el autor.
- Opciones de despliegue: no disponible; el formato es safetensors con `adapter_config.json`, compatible con librerias que carguen adaptadores LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out 20 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShieldUPI-Indic | Base 4B + LoRA 81,04 MB | No disponible | No publicado | MIT | Hugging Face (0 descargas) |
| `gemma-4-26b-a4b-it` (zero-shot) | 26B (MoE, 4B activos segun nombre) | No disponible | 90,0% accuracy, 84,7% Macro F1 | No disponible | No disponible |
| Keyword baseline | No aplica | No aplica | 65,0% accuracy, 64,4% Macro F1 | No disponible | No disponible |

No se dispone de informacion sobre otros modelos especializados en deteccion de estafas UPI en idiomas indic para una comparativa mas amplia.

## Limitaciones y advertencias

- Es una herramienta defensiva de ayuda, no un motor de decision legal ni de grado bancario para fraude.
- El dataset cubre ingles, hinglish y frases en tamil, telugu y kannada en alfabeto latino; los alfabetos nativos (devanagari, kannada, tamil, telugu) no estan soportados y se senalan como siguiente paso natural.
- Los numeros de telefono y URLs usados en entrenamiento y evaluacion son sinteticos, lo que puede reducir la generalizacion a datos reales.
- El tamano del conjunto de evaluacion es muy reducido (20 casos), por lo que las metricas publicadas tienen alta varianza.
- Riesgo de alucinacion en los campos `explanation` y `red_flags` no cuantificado.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, sin restricciones documentadas para uso comercial.
- Caveat de produccion: el autor no ha publicado los resultados del propio adaptador en el benchmark held-out, por lo que el rendimiento real frente a la linea base y frente a `gemma-4-26b-a4b-it` no esta verificado en la informacion disponible.
- En caso de fraude financiero real en India, el autor recomienda llamar al 1930 o reportar en `https://cybercrime.gov.in`.

## Enlaces

- Hugging Face: https://huggingface.co/Nandhini9193/shieldupi-indic
- Modelo base: `togethercomputer/Qwen3.5-4B` (referenciado en la model card; no se proporciona URL)
- Reporte de ciberdelincuencia en India: https://cybercrime.gov.in
- Linea de ayuda 1930 (telefono, no URL)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
