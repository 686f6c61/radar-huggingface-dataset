# HungAn/qwen4-35b-a3b-vi-rewrite-lora-v1.1

## Resumen

`qwen4-35b-a3b-vi-rewrite-lora-v1.1` es un adaptador LoRA publicado por el usuario HungAn sobre el modelo base `Qwen/Qwen4-35B-A3B-FP8` de Qwen. Su objetivo concreto es reescribir y corregir texto vietnamita ruidoso (erratas, ausencia de diacríticos, teencode, restos de telex y confusiones ortográficas) y devolver el texto normalizado sin explicaciones adicionales, preservando cifras, nombres propios y terminología de dominio.

El adaptador se ha entrenado con Unsloth en tres fases (A, B y C) y afecta únicamente a las proyecciones de atención de las capas de atención completa y a las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas Gated DeltaNet, dejando congelados expertos, router y embeddings. El resultado es un delta de 14,25 millones de parámetros entrenables sobre un repositorio de 0,1 GB, lo que lo hace muy ligero de distribuir frente al modelo base.

La relevancia práctica está en el nicho: no es un modelo generalista, sino una pieza de postprocesado lingüístico para pipelines vietnamitas de atención al cliente, ventas, telecomunicaciones, salud, finanzas y legal. La versión v1.1 incorpora una tercera fase centrada en eliminar texto en chino (CJK) que aparece de forma espuria en las salidas, un fallo típico de los modelos multilingües cuando se les fuerza a trabajar en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32) sobre un modelo base Transformer híbrido con capas de atención completa y capas Gated DeltaNet |
| Parametros totales | No disponible para el adaptador en su conjunto; 14,25 millones de parámetros entrenables |
| Parametros activos | No disponible (el modelo base es MoE según su nomenclatura A3B, pero el dato no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible de forma explícita; `max_seq_length` de entrenamiento de 2048 en la fase C y 1024 en las fases A y B |
| Tipos de cuantizacion | No disponible; el adaptador se entrenó en bf16 sobre el checkpoint FP8 del modelo base |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B-FP8`, un modelo base con arquitectura híbrida que combina capas de atención completa con capas Gated DeltaNet. El LoRA (rango 16, alpha 32) se limita a las proyecciones `q`, `k`, `v` y `o` de las capas de atención completa y a `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas Gated DeltaNet. Los expertos, el router y los embeddings permanecen congelados, lo que reduce el coste de entrenamiento y el tamaño del artefacto a 0,1 GB.

El entrenamiento se organizó en tres fases secuenciales con Unsloth, en precisión bf16 sobre el checkpoint FP8 y con una única GPU RTX PRO 6000 de 96 GB. La fase A usó 145.000 pares (corrección general más pares de identidad), 1 época con `lr` 1e-4 y decaimiento coseno, con `max_seq_length` 1024 y packing. La fase B partió de la A y usó una mezcla SFT completa de 250.000 ejemplos (general, sintético por dominio e identidad), 1 época y `lr` 5e-5, también a 1024 y con packing. La fase C partió de la B y empleó 1,74 millones de ejemplos —1,51 millones de pares orientados a sustituir texto CJK espurio por vietnamita y 227.000 pares de identidad—, 1 época, `lr` 2e-5, `max_seq_length` 2048, sin packing y con tamaño de lote efectivo 16. El mejor checkpoint se seleccionó por pérdida de validación (0,00032).

## Capacidades

- Corrección ortográfica y normalización de texto vietnamita con erratas, diacríticos ausentes, teencode, restos de telex y confusiones de caracteres.
- Reescritura que preserva el significado original, cifras, nombres propios y términos de dominio.
- Eliminación de texto en chino (CJK) insertado de forma espuria en salidas en vietnamita.
- Comportamiento de identidad: no modifica texto que ya es correcto (0,0 % de sobrecorrección en el conjunto de identidad según la evaluación de v1).
- Cobertura de dominios: noticias generales, ventas y atención al cliente, telecomunicaciones, economía, finanzas, salud y legal.
- Modo de respuesta restringido: devuelve solo el texto corregido, sin explicaciones, cuando se usa el mensaje de sistema de entrenamiento y el razonamiento desactivado.
- Soporte de despliegue como adaptador PEFT o servido con vLLM mediante `--enable-lora`.
- No disponible: tool calling, capacidades de agente, multimodalidad o audio; no se documentan en la información proporcionada.

## Casos de uso

- Postprocesado de transcripciones de voz en vietnamita para atención al cliente: el adaptador se aplica sobre la salida de un ASR y normaliza diacríticos, teencode y erratas antes de mostrarla al agente o al usuario, con la salvedad de que el conjunto ASR queda fuera del alcance declarado y su F0.5 es bajo (0,082).
- Limpieza de mensajes de chat en ventas: conversaciones escritas en móvil con tecleo rápido y sin diacríticos se reescriben a vietnamita estándar antes de entrar en un CRM o en un sistema de tickets, con precisión de 0,974 y F0.5 de 0,968 en el conjunto `sales`.
- Normalización de documentación financiera y económica: informes y correos con terminología especializada se corrigen manteniendo cifras y términos (precisión de 0,976 en `tai_chinh` y 1,000 de preservación de números en `kinh_te`), lo que permite indexarlos en sistemas de búsqueda o resumen.
- Depuración de textos legales antes de revisión humana: contratos y comunicaciones jurídicas con errores de tecleo se normalizan con una precisión de término del 0,989 y F0.5 de 0,936 en `phap_ly`, reduciendo el ruido en pipelines de extracción de cláusulas.
- Higiene de datos para entrenamiento de modelos en vietnamita: se usa como paso de normalización sobre corpus web o sintéticos para eliminar texto CJK espurio y errores ortográficos antes de construir datasets SFT.
- Normalización de notas clínicas o mensajes de pacientes: en el dominio `y_te` el adaptador alcanza F0.5 de 0,947 y precisión de término de 0,995, adecuado como paso previo a clasificación o triaje asistido.
- Preprocesado en telecomunicaciones: mensajes de soporte técnico con jerga y abreviaturas se estandarizan (F0.5 de 0,877 en `vsec`) antes de alimentar un sistema de enrutamiento de incidencias.

## Benchmarks y rendimiento

La tabla siguiente corresponde a la evaluación publicada de la versión v1 (fase B), sobre los primeros 200 elementos de cada conjunto de test con `test_v2` auditado por etiquetas. La propia model card advierte de que v1.1 (fase C) todavía no ha sido evaluada con benchmarks.

| Conjunto de test | F0.5 | Precisión | Recuperación | Preservación de números | Precisión de términos |
|---|---|---|---|---|---|
| asr | 0,082 | 0,272 | 0,022 | 0,707 | no disponible |
| chung | 0,928 | 0,931 | 0,917 | 1,000 | no disponible |
| identity | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| kinh_te | 0,948 | 0,949 | 0,944 | 1,000 | 1,000 |
| owennn | 0,947 | 0,948 | 0,945 | 1,000 | no disponible |
| phap_ly | 0,936 | 0,938 | 0,928 | 1,000 | 0,989 |
| sales | 0,968 | 0,974 | 0,948 | 1,000 | 1,000 |
| tai_chinh | 0,975 | 0,976 | 0,974 | 1,000 | 0,993 |
| vsec | 0,877 | 0,890 | 0,827 | 1,000 | no disponible |
| y_te | 0,947 | 0,949 | 0,940 | 1,000 | 0,995 |

La sobrecorrección sobre texto ya correcto en el conjunto de identidad es del 0,0 %. No hay comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM de inferencia: el adaptador en sí ocupa 0,1 GB en disco, pero la inferencia requiere cargar el modelo base `Qwen/Qwen4-35B-A3B-FP8` completo; no se especifica la VRAM exacta necesaria para el base en la información disponible.
- GPU recomendadas: la información solo documenta el entrenamiento con una RTX PRO 6000 de 96 GB; no se indican recomendaciones de GPU para inferencia.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del modelo base, que no se detalla.
- Opciones de despliegue: PEFT sobre el modelo base o vLLM con `--enable-lora`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. Las alternativas naturales serían otros adaptadores LoRA de corrección ortográfica en vietnamita o el propio modelo base sin el adaptador, pero no hay datos de rendimiento de esos modelos en el material disponible.

## Limitaciones y advertencias

- La evaluación publicada corresponde a v1 (fase B); v1.1 (fase C) no está evaluada con benchmarks según la propia model card.
- El conjunto de test `asr` queda explícitamente fuera del alcance: sus referencias están en minúsculas, sin puntuación y con errores de reconocimiento, y el F0.5 obtenido es de 0,082.
- El adaptador está entrenado solo para vietnamita; no se garantiza su comportamiento en otros idiomas.
- El uso correcto exige el mensaje de sistema de entrenamiento y el razonamiento desactivado; fuera de ese formato no se garantiza la devolución limpia del texto corregido.
- Licencia Apache 2.0, por lo que el uso comercial está permitido, aunque el cumplimiento depende también de la licencia del modelo base.
- El autor no publica datos sobre sesgos, riesgo de alucinación fuera del formato de corrección ni comportamiento sobre textos muy largos más allá de `max_seq_length` 2048 en la fase C.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HungAn/qwen4-35b-a3b-vi-rewrite-lora-v1.1
- Versión anterior v1 (fase B): https://huggingface.co/HungAn/qwen4-35b-a3b-vi-rewrite-lora
- Modelo base: Qwen/Qwen4-35B-A3B-FP8 (referenciado en la model card; URL directa no incluida en la información proporcionada)
