# jalesfeva/gpt-oss-20b-invoice-id-lora

## Resumen

`jalesfeva/gpt-oss-20b-invoice-id-lora` es un adaptador LoRA de tipo attention-only publicado por el usuario jalesfeva sobre el modelo base `openai/gpt-oss-20b`. No es un modelo completo, sino un ajuste fino supervisado (SFT) de rango 32 y alpha 64 aplicado exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. El adaptador se entrenó durante 48 pasos en una única GPU B200 con el script SFT del framework Halo, en el marco de la competición White Circle Halo, pista `ft-gpt-oss`.

La tarea objetivo es muy concreta: conciliación de facturas en indonesio. Dado un documento de factura y una lista de movimientos bancarios, el modelo debe emitir exactamente cuatro claves (`invoice_id`, `terbayar_rp`, `sisa_rp`, `status`) como JSON puro, sin vallas de código, y aplicar una regla estricta de abstención (`tidak_cukup_bukti`) cuando la referencia de un pago no permite demostrar que corresponde a la factura objetivo. El adaptador está pensado para producir salida estructurada fiable más que para mejorar el razonamiento de contenido.

Su relevancia es doble. Por un lado, documenta con honestidad un caso típico de ajuste fino para formato: el adaptador mejora la coincidencia exacta del 67,5 % al 86,25 % en un conjunto de 160 facturas no vistas, pero el propio autor demuestra que buena parte de esa mejora se obtiene simplemente eliminando las vallas Markdown de la salida del modelo base, y que el prompt few-shot supera al adaptador. Por otro lado, es un ejemplo reproducible de evaluación rigurosa con ablaciones, barrido de semillas y conjuntos de estrés, publicado junto con datos, código y writeup.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre transformer `openai/gpt-oss-20b` (r=32, alpha=64 en q_proj, k_proj, v_proj, o_proj) |
| Parámetros totales | No disponible (el adaptador pesa 0,1 GB; el modelo base gpt-oss-20b tiene 20 000 millones según su nombre) |
| Parámetros activos | No disponible en la información proporcionada |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada) |
| Tipos de cuantización | El checkpoint base es MXFP4; el adaptador se carga en bfloat16 con `Mxfp4Config(dequantize=True)` |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado únicamente a las cuatro proyecciones de atención del transformer base. No modifica las capas MLP ni los embeddings, lo que limita la huella del ajuste (0,1 GB) y explica que la mejora se concentre en el cumplimiento de formato y en la regla de abstención más que en el conocimiento de dominio. El modelo base `openai/gpt-oss-20b` se usó en la revisión `6cee5e81` y se entrenó con el script SFT de Halo durante 48 pasos en una B200.

El conjunto de datos es `jalesfeva/halo-invoice-reconciliation-data`, con ejemplos de facturas y listas de mutaciones bancarias. La evaluación se realizó con decodificación greedy, `reasoning effort` bajo, un máximo de 1024 tokens nuevos y la plantilla Harmony con la fecha del sistema congelada al 2026-12-02. El autor reporta un barrido de semillas preinscrito en el que cuatro adaptadores entrenados sobre el conjunto corregido obtuvieron 0,3125, 0,675, 0,7375 y 0,800 en los ítems frescos, lo que indica que el entrenamiento a 48 pasos es una muestra de una distribución amplia y no una receta reproducible. Un subconjunto de 12 filas alcanza 134/160 frente a 138/160 del conjunto completo, y una ablación sin las 12 filas de abstención cae a 98/160, lo que muestra que esas doce filas concentran buena parte del comportamiento correcto.

## Capacidades

- Generación de salida estructurada en JSON puro con cuatro claves fijas, sin vallas de código.
- Aplicación de una regla de abstención explícita (`tidak_cukup_bukti`) cuando la evidencia de pago es insuficiente.
- Conciliación de facturas con movimientos bancarios en indonesio, incluyendo aritmética de importes (`terbayar_rp`, `sisa_rp`).
- Transferencia parcial de formato y aritmética a un generador de datos escrito de forma independiente (54/80 frente a 47/80 del base), aunque la abstención no transfiere (2/20 en ambos).
- Sensibilidad al prompt: el adaptador rinde peor en modo few-shot (28/40) que el base con tres ejemplos (34/40), por lo que el protocolo servido es zero-shot.
- Capacidades generales de razonamiento y código heredadas del modelo base, no evaluadas en esta ficha.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Conciliación automática de facturas en indonesio: el adaptador recibe una factura y una lista de mutaciones bancarias y devuelve un JSON con importe pagado, saldo y estado, listo para ingerir en un ERP sin postprocesado de formato.
- Clasificación de pagos con evidencia insuficiente: en flujos de cobranza donde una transferencia podría corresponder a la factura pero la referencia no lo demuestra, el modelo emite `tidak_cukup_bukti` en lugar de inventar una conciliación, lo que permite derivar el caso a revisión manual.
- Extracción de campos estructurados en pipelines de contabilidad: la salida JSON pura y de cuatro claves encaja en un paso de validación de esquema previo a la escritura en base de datos.
- Prototipado rápido de asistentes financieros en indonesio: al ser un adaptador de 0,1 GB sobre un base de 20 000 millones, se puede versionar y desplegar junto al checkpoint MXFP4 sin infraestructura adicional.
- Evaluación de estrategias de ajuste fino frente a prompting: el adaptador y su writeup sirven como referencia para equipos que se planteen si un LoRA de formato aporta valor frente a instrucciones estrictas o ejemplos few-shot.
- Investigación sobre robustez de abstención: el conjunto de estrés de 25 casos solo-abstención y los controles respondibles permiten medir si un modelo abstiene de forma selectiva o indiscriminada.
- Docencia y reproducción de experimentos: datos, código y resultados públicos permiten replicar el pipeline SFT de Halo en una sola GPU.

## Benchmarks y rendimiento

Coincidencia exacta estricta en los cuatro campos, sin reparación del texto, decodificación greedy:

| Conjunto | Modelo base | Con adaptador |
|---|---|---|
| Held out, 160 facturas no vistas | 108/160 = 0,675 | 138/160 = 0,8625 |
| Ítems frescos, 160 (semilla 777) | 80/160 = 0,500 | 128/160 = 0,800 |
| Primer held-out, 40 ítems | 27/40 = 0,675 | 35/40 = 0,875 |
| Desarrollo, 8 ítems | 6/8 = 0,750 | 8/8 = 1,000 |
| Estrés, 25 casos solo-abstención | 6/25 = 0,240 | 19/25 = 0,760 |
| Sonda few-shot, 40 preguntas + 3 ejemplos | 34/40 = 0,850 | 28/40 = 0,700 |
| Base con vallas Markdown eliminadas (160) | 141/160 = 0,88125 | — |
| Base con instrucción estricta "solo JSON" (160) | 143/160 = 0,89375 | — |
| Base con tres ejemplos resueltos (160) | 151/160 = 0,94375 | — |
| Segundo generador independiente (80 ítems) | 47/80 = 0,5875 | 54/80 = 0,675 |

## Requisitos de hardware

- El adaptador pesa 0,1 GB y se carga sobre el checkpoint base `openai/gpt-oss-20b` en MXFP4, que requiere memoria para 20 000 millones de parámetros más el adaptador.
- El autor reporta entrenamiento en una única GPU B200 durante 48 pasos.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint base MXFP4 y del `device_map`.
- GPU recomendadas: no disponible; el ejemplo de carga usa `device_map={"": 0}` sobre una sola GPU.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Despliegue: `transformers` con `peft` (`PeftModel.from_pretrained`) y `Mxfp4Config(dequantize=True)`; el autor indica que la imagen Halo decodifica el base por la ruta torch de transformers sin instalar nada adicional. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| `jalesfeva/gpt-oss-20b-invoice-id-lora` | LoRA sobre gpt-oss-20b | Adaptador de 0,1 GB sobre base de 20 000 M | No disponible | 138/160 exact match (0,8625) | Apache 2.0 |
| `openai/gpt-oss-20b` (base, zero-shot) | Modelo completo | 20 000 M (según nombre) | No disponible | 108/160 (0,675) | Apache 2.0 (según el adaptador) |
| `openai/gpt-oss-20b` (base, few-shot con 3 ejemplos) | Modelo completo | 20 000 M | No disponible | 151/160 (0,94375) | Apache 2.0 |
| `openai/gpt-oss-20b` (base, instrucción estricta solo JSON) | Modelo completo | 20 000 M | No disponible | 143/160 (0,89375) | Apache 2.0 |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base cuando se eliminan las vallas Markdown de la salida del base: 141/160 frente a 138/160, y en los 120 ítems donde el base ya emite JSON parseable el base acierta 108 veces frente a 104 del adaptador.
- El prompt few-shot con tres ejemplos supera al adaptador sin entrenamiento: 151/160 frente a 138/160. La tarea está dominada por el cumplimiento de formato y una regla de abstención, ambas alcanzables por prompting.
- La ganancia en abstención es marginal una vez controlado el formato: 31/48 frente a 30/48 del base con vallas eliminadas, diferencia atribuible a ruido.
- La reproducibilidad es limitada: el barrido de semillas produjo puntuaciones de 0,3125 a 0,800 en ítems frescos, y ninguno alcanzó el umbral de intercambio en el conjunto principal.
- La abstención no transfiere a un generador de datos independiente: 2/20 en ambos lados.
- El adaptador es sensible al prompt; el protocolo servido es zero-shot y el rendimiento en few-shot es peor que el del base.
- Los fallos se concentran en reembolsos, identificadores de transacción duplicados, reversiones bancarias y referencias que parecen resolubles pero no lo son.
- Idiomas: solo indonesio; no se ha evaluado su comportamiento en otros idiomas.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de producción.
- Riesgo de alucinación en importes y en `invoice_id` cuando la evidencia es ambigua; el propio adaptador está diseñado para abstenerse en esos casos, pero no siempre lo consigue.
- El checkpoint base es MXFP4 y requiere decodificación con `Mxfp4Config(dequantize=True)`; no se documenta soporte para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jalesfeva/gpt-oss-20b-invoice-id-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset: https://huggingface.co/datasets/jalesfeva/halo-invoice-reconciliation-data
- Writeup: https://huggingface.co/spaces/jalesfeva/invoice-reconciliation
- Código de la submission: https://github.com/jalesfevas/halo/tree/ft-gpt-oss
- Framework Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: https://whitecircle.com/halo/competition/
- Publicación en X: https://x.com/jalesfevaz/status/2129999939497500854
