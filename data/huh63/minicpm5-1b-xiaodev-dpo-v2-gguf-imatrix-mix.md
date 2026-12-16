# hUh63/MiniCPM5-1B-XiaoDev-DPO-v2-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v2-GGUF-imatrix-mix es un conjunto de cuantizaciones GGUF del checkpoint DPO v2 de un modelo de 1.000 millones de parámetros derivado de MiniCPM5-1B (openbmb, licencia Apache-2.0). El autor, hUh63, parte del checkpoint destilado XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled y aplica un pase de optimización directa de preferencias (DPO) con LoRA sobre 162 pares de preferencia en chino, con el objetivo de ajustar estilo y preferencias sin degradar las capacidades del modelo base.

El resultado se distribuye como una escalera completa de cuantizaciones (de Q2_K a F16) generadas a partir de una única matriz de importancia (imatrix) y una mezcla dinámica por tensor: los tensores sensibles al error (embeddings, proyecciones de atención, `ffn_down`, `output`) se promocionan uno o dos niveles respecto al K-quant base. Está pensado para inferencia en dispositivo y edge-AI con llama.cpp, con tamaños que van desde 538 MiB (Q2_K) hasta 2,02 GiB (F16).

La relevancia de esta ficha radica en que documenta con detalle el recetario de estabilización DPO (v1 frente a v2), las métricas de perplejidad por nivel de cuantización y las decisiones de calibración, lo que permite a desarrolladores e investigadores elegir el compromiso tamaño/calidad con datos medidos y no estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MiniCPM5-1B), con etiquetas think para modo de razonamiento |
| Parametros totales | 1B (según nombre del modelo; recuento de parámetros sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (todas con imatrix y mezcla por tensor) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-1B, un transformer decoder-only de 1.000 millones de parámetros en 24 capas de decoder. Sobre el checkpoint destilado de XiaoDev se aplica un pase DPO v2 con adaptador LoRA de rango 16, α=32, escala 2,0, adaptadores en fp32 sobre las proyecciones q/k/v/o/gate/up/down de las capas 18 a 23 (las últimas 6 de 24). Los parámetros entrenables son 2,80 M, aproximadamente el 0,26 % del modelo, y los adaptadores se fusionan de vuelta en los pesos bf16.

El conjunto de preferencias proviene de `llamafactory/DPO-En-Zh-20k`, configuración `zh`: de 1.200 filas brutas se conservan 185 tras el filtrado (solo turno único, plantilla ChatML con `enable_thinking=false`, prompt ≤ 112 tokens, elegida ≤ 96 tokens), quedando 162 pares de entrenamiento y 23 de validación. La receta v2 corrige la inestabilidad de la v1: tasa de aprendizaje 1e-4 con calentamiento lineal del 10 % y decaimiento coseno hasta 1e-5, batch efectivo de 3 pares por paso (acumulación de gradiente ×3), pérdida auxiliar de 0,05 × NLL por token sobre la respuesta elegida (estilo Zephyr) para evitar la deriva de la política, 2 épocas con selección de checkpoint por validación (época 1 exportada: precisión 0,739 y margen de recompensa implícita +7,32; época 2: 0,696 y +11,46). El recorte de norma de gradiente es 1,0 y las normas observadas se mantienen entre 6 y 30, frente a picos de ~70 en la v1.

La cuantización usa una matriz de importancia única (`imatrix.gguf`, 2,7 MiB) generada sobre el checkpoint DPO v2, y todas las escalas derivan del archivo F16 de DPO v2, por lo que las perplejidades deben leerse relativas a esa fila de referencia y no al modelo upstream sin ajustar.

## Capacidades

- Generación de texto en chino e inglés con plantilla ChatML.
- Modo de razonamiento controlable mediante etiquetas think; se incluye `chat_template_nothink.jinja` para forzar `enable_thinking=false`.
- Razonamiento destilado a partir del checkpoint upstream (nombre del modelo base: Xing4.1, Dots3, Opus4.7, DeepSeekV4.1, SenseNova6.8, Flash-and-Lite, AtriaDawn).
- Seguimiento de instrucciones evaluado en 6 tareas (4 superadas tras DPO v2, igual que el base).
- Respuestas de opción múltiple: 12/20 en chino y 10/10 en inglés con DPO v2.
- Ajuste de estilo y preferencias en chino derivado del pase DPO.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo ocupa entre 538 MiB y 1,25 GiB según cuantización, lo que permite ejecutarlo en móviles, Raspberry Pi o mini-PC sin GPU dedicada mediante llama.cpp.
- Chat de atención al cliente en chino: el ajuste DPO sobre pares de preferencia en chino mejora el estilo de respuesta en ese dominio, adecuado para asistentes de soporte con respuestas cortas (límite de 96 tokens en la respuesta elegida durante el entrenamiento).
- Generación de texto en edge-AI con restricciones de memoria: la escalera de cuantizaciones permite elegir Q3_K_M (591 MiB) para dispositivos con menos de 1 GB de RAM o Q4_K_M (712 MiB) como opción por defecto.
- Prototipado de pipelines de razonamiento ligero: el modo think permite activar o desactivar el razonamiento según la tarea, útil para comparar coste y calidad en aplicaciones de clasificación o respuesta breve.
- Evaluación de técnicas de cuantización: el repositorio incluye la imatrix, el archivo F16 de referencia y las métricas de perplejidad por nivel, lo que lo convierte en un banco de pruebas para estudiar el impacto de la mezcla por tensor en modelos de 1B.
- Re-cuantización y experimentación: el archivo F16 (2,02 GiB) sirve como referencia para derivar nuevas cuantizaciones o para reproducir el recetario DPO v2 con otros conjuntos de preferencias.
- Aplicaciones multilingües chino-inglés de bajo coste: traducción asistida, resumen o generación de borradores en ambos idiomas con una huella de memoria inferior a 1 GiB.

## Benchmarks y rendimiento

Perplejidad medida sobre texto retenido (8 KB de cola de Wikipedia en chino + 8 KB de cola de WikiText-2, `-c 512`, menor es mejor):

| Archivo | Base | Tamaño | BPW | PPL zh | PPL en |
|---|---|---:|---:|---:|---:|
| F16 | F16 | 2,02 GiB | 15,916 | 33,90 | 31,70 |
| Q8_0-imatrix-mix | Q8_0 | 1,25 GiB | 9,855 | 34,00 | 31,77 |
| Q6_K-imatrix-mix | Q6_K | 1004 MiB | 7,735 | 34,05 | 32,08 |
| Q5_K_M-imatrix-mix | Q5_K_M | 798 MiB | 6,146 | 34,38 | 32,46 |
| Q4_K_M-imatrix-mix | Q4_K_M | 712 MiB | 5,487 | 35,37 | 33,13 |
| IQ4_XS-imatrix-mix | IQ4_XS | 700 MiB | 5,391 | 35,77 | 33,69 |
| Q3_K_M-imatrix-mix | Q3_K_M | 591 MiB | 4,553 | 40,55 | 35,30 |
| Q2_K-imatrix-mix | Q2_K | 538 MiB | 4,143 | 77,11 | 56,03 |

Comparación del efecto del ajuste DPO (mismos sondeos y texto retenido):

| Métrica | Base upstream F16 | DPO v1 F16 | DPO v2 F16 |
|---|---:|---:|---:|
| PPL zh / en | 33,88 / 31,63 | 36,90 / 34,74 | 33,90 / 31,70 |
| Tasa de repetición greedy (`dup6`, 5 prompts, menor es mejor) | 0,014 | 0,324 | 0,014 |
| Opción múltiple en chino (20 ítems) | 12 | 12 | 12 |
| Opción múltiple en inglés (10 ítems) | 10 | 9 | 10 |
| Seguimiento de instrucciones (6 tareas) | 4 | 3 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 538 MiB (Q2_K) y 2,02 GiB (F16) solo para pesos; añadir el espacio de contexto y la caché KV, no cuantificado en la información disponible.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU consumer con 2-4 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4060), así como GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: sí, en todas las cuantizaciones desde Q3_K_M hasta F16 con GPUs de gama baja; Q2_K y Q3_K_M también caben en dispositivos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con GGUF; el repo está marcado como `endpoints_compatible`. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-DPO-v2 (este repo) | 1B | No disponible | Apache-2.0 | GGUF (escalera Q2_K–F16) | DPO en chino, imatrix + mezcla por tensor |
| XiaoDev/MiniCPM5-1B-Xing4.1-...-Distilled (base) | 1B | No disponible | Apache-2.0 | No disponible | Checkpoint destilado sin pase DPO |
| openbmb/MiniCPM5-1B | 1B | No disponible | Apache-2.0 | No disponible | Modelo original de openbmb |
| Otros modelos de 1B comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan alternativas en la información |

## Limitaciones y advertencias

- El ajuste DPO es un pase LoRA pequeño y de baja tasa de aprendizaje sobre 162 pares en chino: cambia estilo y preferencias en ese dominio, no es una mejora general de capacidades.
- El conjunto de preferencias está filtrado a turno único con respuestas de hasta 96 tokens; el comportamiento en conversaciones multi-turno o respuestas largas no está validado.
- Idiomas limitados a chino e inglés; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinación inherente a un modelo de 1B; no se han publicado evaluaciones de factualidad.
- Q2_K presenta un deterioro visible (PPL zh 77,11 frente a 33,90 en F16) y solo debe usarse como solución de emergencia; se recomienda Q3_K_M como mínimo.
- Las perplejidades son relativas al F16 de DPO v2, no comparables directamente con el modelo upstream sin ajustar.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- El recuento de parámetros del repo está sin verificar; el tamaño de 1B proviene del nombre del modelo.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribución del modelo base y del checkpoint destilado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v2-GGUF-imatrix-mix
- Modelo base destilado: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Conjunto de preferencias: `llamafactory/DPO-En-Zh-20k` (configuración `zh`), referenciado en la model card sin URL directa disponible.
