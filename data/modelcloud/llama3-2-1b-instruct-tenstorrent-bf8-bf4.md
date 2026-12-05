# ModelCloud/llama3.2-1b-instruct-tenstorrent-bf8-bf4

## Resumen

ModelCloud/llama3.2-1b-instruct-tenstorrent-bf8-bf4 es un checkpoint cuantizado de Llama-3.2-1B-Instruct preparado específicamente para ejecutarse de forma nativa en aceleradores Tenstorrent (arquitectura Blackhole, tarjeta p300c). No es una cuantización genérica: los pesos del decodificador se almacenan como block floats nativos de Tenstorrent (bf4_b y bf8_b), resueltos con GPTQ y feedback de error directamente sobre la rejilla numérica del hardware, de modo que el checkpoint se sube al chip sin re-cuantización alguna.

El modelo resuelve un problema concreto de despliegue: la mayoría de cuantizaciones (GPTQ/AWQ estándar) no coinciden con el formato que consume el silicio de Tenstorrent, lo que obliga a re-cuantizar al cargar y degrada la precisión. Aquí el layout de los bloques de exponente se alinea con el operando real de `ttnn.linear`, lo que permite inferencia totalmente en dispositivo con deriva de subida cero.

La revisión 2 (noviembre de 2026) corrige el eje de bloqueo respecto a la revisión 1, multiplica por ocho los datos de calibración y mejora la perplejidad retenida. Es relevante para quienes despliegan Llama-3.2-1B en hardware Tenstorrent y necesitan un camino de inferencia exacto y de alto rendimiento (hasta 9.126 tok/s en 4 tarjetas con 32 usuarios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos en block float nativo Tenstorrent |
| Parametros totales | 2.011.924.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k probado en dispositivo (hasta 32k con recuperación de passkey correcta; 64k falla igual que el denso bf16) |
| Tipos de cuantizacion | w4a16 (bf4_b / bf8_b block float, GPTQ con act-order); KV cache en bf16 o bf8 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (custom_code, librería gptqmodel) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-1B-Instruct, un transformer decoder-only denso con atención causal estándar y cabeza de salida atada (tied head). Sobre él se aplica una cuantización GPTQ secuencial con act-order: cada bloque se calibra sobre las salidas de los bloques ya cuantizados, y las columnas se resuelven en orden de diagonal de Hessiana. Los bloques de exponente se disponen a lo largo de `out_features` (`block_axis: "out"`), que es la orientación que espera `ttnn.linear(x, W^T)`; una tile bf4_b/bf8_b comparte un exponente por cada 16 valores de su última dimensión.

La calibración usa 128 × 512 = 65.536 tokens extraídos de 4.000 registros (ocho veces más que la revisión 1). La innovación clave es el layout: la revisión 1 bloqueaba a lo largo de `in_features`, lo que provocaba re-cuantización al subir (3,4–5,0 % de error de peso bf4, 8 % de error de salida en una capa real); la revisión 2 sube con deriva 0.0 en las 81 tensores block-float, incluidos QKV fusionado y la cabeza atada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (modelo Instruct).
- Razonamiento matemático básico y resolución de problemas tipo GSM8K.
- Generación y comprensión de código a escala de modelo de 1B.
- Seguimiento de instrucciones y formato de chat (heredado de Llama-3.2-1B-Instruct).
- Recuperación de información en contexto largo: passkey retrieval correcto a 8k, 16k y 32k.
- Inferencia totalmente en dispositivo Tenstorrent con KV cache paginada y prefill por chunks de 2.048 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Vision o audio: no disponible (modelo solo texto).

## Casos de uso

- Servicio de chat en hardware Tenstorrent: el modelo se ejecuta íntegramente en Blackhole p300c con KV cache paginada, lo que permite atender a decenas de usuarios concurrentes (32 usuarios en 4 tarjetas a 8.578 tok/s servidos con contexto de 2k).
- Procesamiento de documentos largos: con contexto de 16k–32k y recuperación de passkey verificada, es adecuado para resumir o extraer información de contratos, informes o hilos de conversación extensos sin salir del acelerador.
- Asistente de código en entornos con hardware Tenstorrent: generación de snippets y autocompletado en pipelines internos donde el coste energético o la soberanía del hardware importan.
- Clasificación y extracción de entidades en lote: el throughput de 9.126 tok/s en 4 tarjetas permite procesar grandes volúmenes de texto para tareas de etiquetado o enrutamiento.
- Referencia de corrección para pipelines de cuantización: al subir con deriva 0.0 y coincidir con CPU fp32 (coseno 0.9993 en logits, 16/16 tokens greedy iguales), sirve como oráculo para validar otras cuantizaciones en el mismo hardware.
- Despliegue en el borde (edge) con Tenstorrent: el tamaño de 1B y el formato bf4_b reducen la huella, permitiendo inferencia local en tarjetas de bajo consumo.
- Evaluación de matemáticas y razonamiento: con una penalización de perplejidad de solo +0,83 % en GSM8K frente al denso, es válido para tutores o asistentes educativos.

## Benchmarks y rendimiento

Calidad (CPU, fp32, 40 ventanas × 512 tokens):

| Modelo | nm held-out PPL | vs denso | GSM8K test PPL | vs denso |
|---|---|---|---|---|
| Denso unsloth/Llama-3.2-1B-Instruct | 4,5226 | — | 4,3895 | — |
| Revisión 1 (v1-in-axis) | 4,5983 | +1,67 % | 4,4859 | +2,20 % |
| Revisión 2 (esta) | 4,5942 | +1,58 % | 4,4261 | +0,83 % |

Verificación en dispositivo (Blackhole p300c, HiFi4):

| Comprobación | Resultado |
|---|---|
| Deriva de subida, 81 tensores bf4_b/bf8_b | 0.0 |
| Logits último token prefill vs CPU fp32 | coseno 0,9993 (300 tok), 0,9993 (8k), 0,9992 (16k); argmax igual |
| Continuación greedy vs CPU fp32 (prompt 300 tok) | 16/16 tokens iguales |
| Passkey retrieval (profundidades 0,25/0,5/0,75) | 8k, 16k, 32k: recuperado; 64k: falla (igual que denso bf16) |

Throughput (decode trazado):

| Contexto | KV cache | 4 tarjetas × 32 usuarios | Servido | Paso por tarjeta |
|---|---|---|---|---|
| 2k | bf16 | 9.126 tok/s | 8.578 tok/s | 13,9–14,2 ms |
| 8k | bf16 | 3.768 tok/s | 3.597 tok/s | 33,9–34,1 ms |
| 16k | bf8 | 3.040 tok/s | 2.628 tok/s | 41,9–42,3 ms |
| 32k | bf8 | 1.628 tok/s | 1.557 tok/s | 78,5–78,8 ms |

Un usuario, una tarjeta (latencia): 8k bf16 7,6 ms / 131 tok/s; 16k bf8 12,3 ms / 81 tok/s; 32k bf8 13,6 ms / 73 tok/s; 64k bf8 16,2 ms / 62 tok/s. Prefill (un usuario, en caliente): 8k 0,40 s; 16k 1,54 s; 32k 3,05 s; 64k 15,2 s.

## Requisitos de hardware

- VRAM/espacio en dispositivo: el repo ocupa 4,5 GB; en chip solo residen los pesos bf4_b/bf8_b, con los códigos bf8 del embedding empaquetados en host.
- GPU recomendadas: no aplica como vía principal; el destino es Tenstorrent Blackhole p300c. En CPU/GPU funciona como referencia de corrección, no como ruta rápida.
- Cabe en GPU de consumo: sí, al ser un modelo de 1B cuantizado a 4 bits (aprox. 1 GB de pesos), pero la ruta soportada es Tenstorrent.
- Opciones de despliegue: GPTQModel `main` (obligatorio por `block_axis: "out"`), `scripts/tt_llama_decode.py` con subcomandos `generate`, `bench` y `passkey`; runtime fijado en `requirements/tenstorrent-py312.txt`.
- Latencia y throughput: ver tablas anteriores; 9.126 tok/s en 4 tarjetas a 2k y 62 tok/s por usuario único a 64k.
- Nota de compatibilidad: con prompts muy cortos, `generate` puede fallar en `paged_update_cache`; usar la rama `fix/tt-llama-kv-pool-geometry` hasta que se fusione el PR #4011.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Tenstorrent bf4_b/bf8_b) | 2,01B | 64k probado | w4a16 block float nativo | llama3.2 | Hugging Face, 90 descargas |
| meta-llama/Llama-3.2-1B-Instruct (denso) | 1,24B | 128k | bf16/fp16 | llama3.2 | Hugging Face |
| unsloth/Llama-3.2-1B-Instruct (referencia de calidad) | 1,24B | 128k | bf16 | llama3.2 | Hugging Face |
| Cuantizaciones GPTQ/AWQ genéricas de Llama-3.2-1B | ~1,24B | según base | w4a16 estándar | llama3.2 | Hugging Face |

La diferencia clave frente a las alternativas es el layout nativo Tenstorrent y la deriva de subida cero; las cuantizaciones GPTQ convencionales no se ejecutan sin re-cuantización en Blackhole.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; hereda los del modelo base Llama-3.2-1B-Instruct.
- Riesgo de alucinación: presente como en cualquier LLM de 1B; la penalización de perplejidad de +1,58 % frente al denso indica degradación leve pero real.
- Limitación de contexto: el passkey a 64k falla, igual que el denso bf16 en CPU para el mismo prompt; el contexto fiable verificado llega a 32k.
- Idiomas: no disponible; no se documenta cobertura multilingüe específica.
- Licencia: llama3.2, con las restricciones de uso comercial y política de aceptación de Meta; revisar los términos antes de producción.
- Dependencia estricta de GPTQModel `main`: versiones anteriores fallan al cargar por el argumento `block_axis`.
- Requiere `GPTQ_BYPASS_SAFETY_CHECKS=1` en el entorno Tenstorrent (ver documentación de la puerta de seguridad de Torch).
- Bug conocido con prompts muy cortos en `paged_update_cache`; usar la rama de corrección indicada.
- El throughput no depende de los valores de los pesos; las cifras de un usuario y prefill se midieron con un checkpoint de geometría y anchos idénticos.

## Enlaces

- Hugging Face: https://huggingface.co/ModelCloud/llama3.2-1b-instruct-tenstorrent-bf8-bf4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio GPTQModel: https://github.com/ModelCloud/GPTQModel
- PR de serving en contexto largo: https://github.com/ModelCloud/GPTQModel/pull/4010
- PR de corrección de KV pool: https://github.com/ModelCloud/GPTQModel/pull/4011
- Documentación de serving paginado Tenstorrent: https://github.com/ModelCloud/GPTQModel/blob/main/docs/tt-llama-paged-serving.md
- Tag de la revisión 1: https://huggingface.co/Qubitium/llama3.2-1b-instruct-tenstorrent-bf8-bf4-w4a16/tree/v1-in-axis
