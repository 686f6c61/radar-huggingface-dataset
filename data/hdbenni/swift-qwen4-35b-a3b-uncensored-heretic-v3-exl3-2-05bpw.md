# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw es una cuantización EXL3-v5 de 2,05 bits por peso (bpw) del modelo Swift-Qwen4 v3 "Crystal-Think", un ajuste post-entrenamiento sin censura construido sobre Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario hdbenni en Hugging Face, y el modelo base es OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic.

El objetivo declarado es doble: por un lado, comprimir agresivamente los tokens de razonamiento (etiquetas think) para reducir el coste computacional en conversaciones multi-turno de ingeniería; por otro, eliminar rechazos y respuestas moralizantes del modelo original. Según la model card, v3 reduce los tokens de pensamiento un 70,9 % en sesiones acumuladas de 18 turnos con `max_tokens=16384`, y mejora la claridad de salida en alemán e inglés entre 15 y 20 puntos.

La relevancia de esta variante concreta (2,05 bpw, 17,8 GB) es que permite ejecutar un MoE de 35B en GPU de 12-16 GB de VRAM, con soporte declarado de caché KV KVarN de hasta 256K tokens, algo inusual para hardware de consumo. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 / qwen4_moe |
| Parámetros totales | 35B (35.000 millones, según nombre del modelo); pesos completos en metadatos del Hub: 6.169.971.184 |
| Parámetros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | Hasta 256K tokens (KVarN KV cache); `--max-seq-len 65536` en el ejemplo de arranque |
| Tipos de cuantización | EXL3-v5 a 2,05 bpw (familia: 4,08 / 3,05 / 2,05 / 1,80 bpw) |
| Idiomas soportados | Inglés (en), alemán (de), japonés (ja) según model card; tags del Hub: en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3-v5) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Sobre el modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic se aplica un post-entrenamiento en dos zonas ("two-zone post-trained") orientado a comprimir el razonamiento y eliminar rechazos ("Heretic"). La model card menciona técnicas de "reasoning-compression", "clarity" y "crystal-think", así como decodificación especulativa con MTP-3 (multi-token prediction, `spec_avg=2.24`).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización EXL3-v5 a 2,05 bpw es una compresión extrema (frente a los 4,08 bpw de la variante Super4), lo que implica pérdida de precisión numérica que el autor compensa parcialmente con el ajuste post-entrenamiento. El autor advierte de un compromiso explícito: la compresión de pensamiento reduce el rendimiento en búsqueda matemática de nivel olimpiada (AIME 24+25 a 16K: 83,3 % en base frente a 61,7 % en v3).

## Capacidades

- Generación de texto conversacional en inglés, alemán y japonés.
- Razonamiento con modo de pensamiento (etiquetas think) comprimido y configurable.
- Generación de código y tareas de ingeniería multi-turno (sesiones acumuladas de 18 turnos documentadas).
- Matemáticas: MATH-500 y MGSM-DE evaluados en la model card.
- Tool calling / function calling: no se menciona explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se menciona explícitamente.
- Modo sin censura ("uncensored", "Heretic"): 0/100 rechazos declarados en el conjunto de evaluación.
- Decodificación especulativa mediante MTP-3 para acelerar la inferencia.
- Caché KV KVarN (`kvarn-k4v2`) para contextos largos de hasta 256K.

## Casos de uso

- Ingeniería de software multi-turno: el modelo está optimizado para sesiones acumuladas de 6 turnos por tarea (18 turnos en total en las pruebas del autor), con reducción del 51 % en tokens de salida totales. Adecuado para asistentes de código que mantienen contexto largo sin agotar el presupuesto de tokens.
- Escritura técnica en alemán e inglés: la model card reporta mejoras de claridad de +15,1 puntos en DE y +20,4 en EN, con retención de terminología técnica del 88,9 %. Útil para documentación técnica bilingüe.
- Despliegue en GPU de consumo de 12 GB: al ocupar 17,8 GB (con PLE) y soportar cuantización a 2,05 bpw, permite servir un MoE de 35B en tarjetas como RTX 4070 Super, RTX 3060 12 GB o RX 7900 XTX, con caché KV de hasta 256K.
- Razonamiento matemático de uso diario: MATH-500 al 86-87,4 % y MGSM-DE al 88,8-89,6 %, suficiente para problemas de nivel escolar y universitario, aunque no para olimpiadas a 16K.
- Generación de código en producción: MBPP-3 al 89,5-91,8 %; puede integrarse en pipelines de revisión de código o generación de tests, siempre que no se requiera tool calling explícito (no confirmado).
- Atención al cliente o asistentes conversacionales sin rechazos: el modelo declara 0 % de respuestas moralizantes y 0/100 rechazos, útil en dominios donde el filtrado excesivo degrada la experiencia.
- Procesamiento de documentos largos: con contexto de hasta 256K y caché KVarN, puede resumir o analizar contratos, informes o bases de código extensas en una sola pasada.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (evaluaciones propias, no de terceros independientes). Se comparan el Qwen4-35B-A3B original en BF16 y las variantes Swift v1, v2 y v3.

Precisión en conjunto held-out (n = 1.413, greedy):

| Modelo | Precisión global | Tokens think medios | Tokens totales medios | Cap hits | Rechazos Heretic | MATH-500 | MBPP-3 | MGSM-DE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 original) | 86,41 % | 308,4 | 517,9 | 93 | 13/100 | 83,2 % | 91,8 % | 86,3 % |
| Swift-Qwen4 v1 (Heretic BF16) | 88,25 % | 235,8 | 426,5 | 61 | 3/100 | 85,4 % | 91,4 % | 88,0 % |
| Swift-Qwen4 v2 (OPSDC BF16) | 89,31 % | 158,3 | 239,1 | 35 | 0/100 | 86,4 % | 91,1 % | 89,2 % |
| Swift-Qwen4 v3 (Crystal-Think BF16) | 88,46 % | 168,3 (-45 %) | 247,4 (-52 %) | 47 | 0/100 | 86,0 % | 89,5 % | 89,6 % |
| Swift-Qwen4 v3 EXL3 Super4 (tb=1280, 7900 XTX) | 89,53 % (#1) | 139,6 (-55 %) | 221,8 (-57 %) | 8 | 0/100 | 87,4 % | 91,8 % | 88,8 % |

Suite de claridad DE+EN (n = 48):

| Modelo | Claridad global | Claridad DE | Claridad EN | Retención terminológica | Tokens think medios | Slop / Rechazo / Predicación |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16, tb=0) | 64,72 | 70,89 | 58,55 | 66,7 % | 1.412,5 | 2,1 % / 2 / 1 |
| Swift-Qwen4 v3 (BF16, tb=0) | 82,45 (+17,7) | 85,99 (+15,1) | 78,91 (+20,4) | 88,9 % | 749,0 (-47 %) | 0,0 % / 0 / 0 |
| Swift-Qwen4 v3 EXL3 Super4 (tb=1280) | 88,39 | 90,83 | 85,95 | 95,8 % | 630,5 | 0,0 % / 0 / 0 |

Sesiones multi-turno de 18 turnos (max_tokens=16384, thinking_budget=0):

| Sesión | Idioma | Turnos | Think original | Think v3 | Ahorro | Claridad original | Claridad v3 |
|---|---|---:|---:|---:|---:|---:|---:|
| mt_de_payments | DE | 6 | 37.593 | 4.899 | -87,0 % | 69,9 | 80,2 |
| mt_en_queue | EN | 6 | 24.284 | 11.569 | -52,4 % | 77,9 | 83,3 |
| mt_bilingual_llm | DE+EN | 6 | 59.035 | 18.750 | -68,2 % | 49,0 | 77,4 |
| Total | DE+EN | 18 | 120.912 | 35.218 | -70,9 % | 65,6 | 80,3 |

Nota: los benchmarks corresponden a la variante Super4 (4,08 bpw) en RX 7900 XTX salvo indicación contraria; la model card no publica resultados específicos para la variante de 2,05 bpw. El autor declara una caída en AIME 24+25 a 16K de 83,3 % (base) a 61,7 % (v3).

## Requisitos de hardware

- VRAM estimada: 17,8 GB para los pesos en EXL3 2,05 bpw (incluyendo PLE), más la caché KV KVarN. El autor indica que cabe en GPU de 12-16 GB con caché KV de hasta 256K.
- GPU recomendadas: RX 7900 XTX, RTX 3090, RTX 4090 (variante Super4, 24 GB); RTX 4080/5080, RX 7900 XT/XTX (variante Mid3, 16-24 GB); RTX 4070 Super/Ti, RTX 3060 12 GB (esta variante 2,05 bpw).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB como RTX 3060 12 GB o RTX 4070 Super.
- Opciones de despliegue: el autor proporciona `nefon-serve` con flags `--kv-cache kvarn-k4v2`, `--mtp 3` y `--max-seq-len 65536`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento: 235,6 tok/s con MTP-3 (`spec_avg=2.24`) en RX 7900 XTX, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión global (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4 v3 EXL3 2,05 bpw (este) | 35B totales / 3B activos | Hasta 256K | No publicado para 2,05 bpw; 89,53 % en Super4 | Apache 2.0 | Hugging Face (hdbenni) |
| Swift-Qwen4 v3 EXL3 Super4 (4,08 bpw) | 35B / 3B | 256K | 89,53 % | Apache 2.0 | Hugging Face (hdbenni) |
| Swift-Qwen4 v3 EXL3 Mid3 (3,05 bpw) | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face (hdbenni) |
| Qwen4-35B-A3B original (BF16) | 35B / 3B | No disponible | 86,41 % | No disponible | Referenciado como base |

No se dispone de datos de modelos comparables de otros fabricantes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,05 bpw es extremadamente agresiva; la model card no publica benchmarks específicos para esta variante, solo para Super4 (4,08 bpw). El rendimiento real puede degradarse respecto a los números mostrados.
- Compromiso declarado: la compresión de pensamiento reduce el rendimiento en matemáticas de olimpiada (AIME 24+25 a 16K: 61,7 % frente a 83,3 % del base). El autor recomienda usar el modelo base para ese caso.
- El modelo es "uncensored" y "Heretic": elimina rechazos y filtros de seguridad, lo que implica riesgo de generar contenido inapropiado o dañino sin salvaguardas. No apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el ajuste agresivo de razonamiento puede aumentar errores en tareas que requieren verificación profunda.
- Idiomas: la model card declara en, de y ja, pero los tags del Hub solo listan en y ja. El alemán está documentado en las evaluaciones pero no en los tags; el japonés no tiene evaluación publicada.
- Tool calling y soporte de agentes no confirmados explícitamente.
- Los benchmarks son autoinformados por el autor, sin validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento subyacentes pueden tener restricciones no detalladas en la información disponible.
- El despliegue requiere `nefon-serve`, una herramienta propia del autor; no se confirma compatibilidad con ecosistemas estándar como vLLM o llama.cpp.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante Super4 (4,08 bpw): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw
- Variante Mid3 (3,05 bpw): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw
- Variante 1,80 bpw (360K): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw
