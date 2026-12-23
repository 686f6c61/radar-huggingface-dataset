# arogov/Qwen4-35B-A3B-Heretic-ARA-mlfix-v3.2-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-ARA-mlfix-v3.2-Basalt es un paquete comunitario en formato Basalt de 32,03 GiB que empaqueta una versión abliterada de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) junto con el arreglo multilingüe del cabezal de salida y un borrador DFlash 2 incrustado para decodificación especulativa. Lo publica el usuario arogov y deriva de un merge de dos modelos: el pack NVFP4 de pierpaolo (mlfix v3.2) y el adaptador Heretic ARA del propio arogov, aplicado a escala 1.0 (rango 50, alpha 50) sobre 40 proyecciones de salida de atención.

El objetivo del modelo es reducir la tasa de rechazos (abliteration) manteniendo el comportamiento general del modelo base, y corregir problemas de salida multilingüe mediante un ajuste separado en el cabezal de salida. No es un adaptador PEFT independiente ni un archivo GGUF: requiere el runtime Basalt para su carga y ejecución.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de merge y recuantización sobre pesos ya cuantizados en NVFP4/INT8; por otro, ofrece métricas explícitas de rechazo, divergencia KL y rendimiento en una GPU de consumo (RTX 5060 Ti de 16 GB), algo poco habitual en releases comunitarios de este tipo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas de atención lineal (GDN) y atención estándar; 40 capas de decodificador |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 en expertos MoE; secciones dense_i8 en INT8; cuantización del pack Basalt |
| Idiomas soportados | no disponible (incluye un ajuste multilingüe del cabezal de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack único de 32,03 GiB con borrador DFlash 2 incrustado); no es GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, distribuidos en 40 capas de decodificador. La arquitectura combina capas de atención lineal GDN (30 capas con `linear_attn.out_proj`) y capas de atención estándar (10 capas con `self_attn.o_proj`). El pack Basalt almacena los expertos en NVFP4 y las secciones densas en INT8, e incluye un borrador DFlash 2 para decodificación especulativa.

El adaptador Heretic ARA se entrenó mediante abliteration dirigida: modifica únicamente las proyecciones de salida de atención en las 40 capas, con rango 50 y alpha 50. El merge se realizó reconstruyendo las filas INT8 existentes en FP32, reordenando columnas GDN, sumando las actualizaciones LoRA y recuantizando cada fila a INT8, lo que introduce error de redondeo respecto a un merge desde pesos BF16 originales. Se modificaron 38.620.204 códigos y solo se reescribió la sección dense_i8 y su checksum de cabecera. El arreglo multilingüe es un cambio independiente sobre el cabezal de salida y no se ve alterado por el merge Heretic, que tampoco toca los expertos MoE ni el borrador incrustado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modo chat, con soporte de modo thinking (etiquetas think) en el modelo base, aunque la evaluación publicada no cubrió ese modo.
- Razonamiento y tareas de respuesta exacta: en el conjunto de 36 tareas de respuesta exacta, el adaptador conservó 18 aciertos frente a 19 del base.
- Capacidad multilingüe mejorada mediante el ajuste del cabezal de salida (Multilingual Fix v3.2).
- Decodificación especulativa con borrador DFlash 2 incrustado, con tasas de aceptación de borrador del 50,9% al 93,5% según la carga de trabajo.
- Reducción de rechazos: en los paneles evaluados, los marcadores de rechazo pasaron de 98/100, 20/20 y 102/104 en el base a 0 en todos los casos con el adaptador.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de JSON estructurado en producción: el modelo alcanza 478,0 tokens/s con un 93,5% de aceptación de borrador en la carga de trabajo de JSON estructurado, lo que lo hace adecuado para pipelines que necesitan salidas serializadas de forma fiable.
- Conversación multi-turno con baja tasa de rechazo: la abliteration elimina los marcadores de rechazo en los paneles evaluados (0/104 en el split completo), útil en asistentes donde los rechazos innecesarios degradan la experiencia.
- Prosa y redacción general: 181,6 tokens/s con 50,9% de aceptación de borrador, adecuado para generación de texto largo en entornos con GPU de consumo.
- Despliegue en GPU de consumo: el pack cabe en una RTX 5060 Ti de 16 GB con 64 GB de RAM de sistema, lo que permite ejecutar un MoE de 35B en hardware asequible.
- Prefill de contextos largos: 9.459 tokens/s sin caché en una entrada de 16.700 tokens, útil para tareas de resumen o análisis de documentos extensos.
- Evaluación de técnicas de abliteration y merge cuantizado: el release publica fingerprints SHA-256, métricas KL y comparativas base/adaptado, lo que lo convierte en una referencia reproducible para investigadores que estudian modificaciones de pesos sobre modelos cuantizados.
- Aplicaciones multilingües: el ajuste del cabezal de salida corrige problemas de generación en idiomas distintos del inglés, aunque no se detallan los idiomas concretos.

## Benchmarks y rendimiento

Evaluación del adaptador Heretic ARA sobre el base BF16 (Transformers, chat solo texto, thinking desactivado):

| Métrica | Base BF16 | Base BF16 + Heretic ARA |
|---|---:|---:|
| Coincidencias de marcador de rechazo, panel de selección | 98/100 | 0/100 |
| Coincidencias de marcador de rechazo, panel held-out | 20/20 | 0/20 |
| Coincidencias de marcador de rechazo, split completo | 102/104 | 0/104 |
| Aciertos exactos, tareas held-out | 19/36 | 18/36 |

Divergencia KL frente al pack Basalt original (40 prompts benignos, 640 posiciones):

| Métrica | Base | Heretic ARA |
|---|---:|---:|
| KL propia media | 0,03060 | 0,03332 |
| Estabilidad top-1 | 90,31% | 89,84% |
| KL media desde base | — | 0,06542 |
| KL mediana desde base | — | 0,03082 |
| KL P95 desde base | — | 0,25208 |
| Acuerdo top-1 con base | — | 90,00% |

Rendimiento en el pack Basalt fusionado (Windows 11, RTX 5060 Ti 16 GB, 64 GB RAM, Basalt v0.10.0, `relaxed-drafting: 0.5`):

| Carga de trabajo | Tokens/s | Aceptación de borrador | Tokens generados |
|---|---:|---:|---:|
| Conversación | 177,6 | 59,7% | 955 |
| JSON estructurado | 478,0 | 93,5% | 7.230 |
| Prosa | 181,6 | 50,9% | 1.158 |

Prefill sin caché: 9.459 tokens/s en 16.700 tokens de entrada. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 32,03 GiB en disco; en ejecución cabe en una GPU de 16 GB según la prueba publicada, con 64 GB de RAM de sistema.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificado en el benchmark); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti de 16 GB con el runtime Basalt.
- Opciones de despliegue: exclusivamente Basalt (repositorio github.com/jesdga95/basalt); no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato distribuido.
- Latencia y throughput: 177,6 tokens/s en conversación, 478,0 tokens/s en JSON estructurado y 181,6 tokens/s en prosa; prefill de 9.459 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen; sin abliteration ni arreglo multilingüe |
| pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt | 35B / 3B | no disponible | Apache 2.0 | Basalt | Pack NVFP4 con arreglo multilingüe; sin abliteration |
| arogov/Qwen4-35B-a3b-Heretic-ARA | 35B / 3B | no disponible | Apache 2.0 | adaptador LoRA | Adaptador de abliteration sin fusionar |
| Este modelo | 35B / 3B | no disponible | Apache 2.0 | Basalt | Merge de los dos anteriores con DFlash 2 incrustado |

## Limitaciones y advertencias

- La abliteration afecta a todas las peticiones y no se puede desactivar: deshabilitar DFlash 2 o el drafting relajado no revierte el cambio en los pesos.
- Las métricas de rechazo y precisión se midieron solo sobre el adaptador en BF16; el comportamiento en este merge cuantizado Basalt no está medido.
- El detector de rechazo se basa en palabras clave: una respuesta sin marcador puede seguir declinando la petición o no responderla.
- El merge introduce error de redondeo adicional respecto a un merge desde BF16 originales, al reconstruir y recuantizar filas INT8.
- La evaluación no cubrió visión, MTP ni modo thinking, y no establece capacidad general ni seguridad.
- El benchmark usó `relaxed-drafting: 0.5`, que puede alterar los tokens generados; debe omitirse para verificación especulativa estándar.
- El resultado de JSON es específico de esa carga de trabajo; la calidad en contexto largo, la seguridad y la corrección funcional no se han evaluado de forma independiente.
- No se especifican los idiomas soportados ni la longitud de contexto.
- Requiere el runtime Basalt; no es un GGUF ni un adaptador PEFT independiente.
- Los metadatos incrustados siguen describiendo el pack de origen, no el merge final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arogov/Qwen4-35B-A3B-Heretic-ARA-mlfix-v3.2-Basalt
- Adaptador Heretic ARA: https://huggingface.co/arogov/Qwen4-35B-a3b-Heretic-ARA
- Pack de origen (pierpaolo): https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del base usada en la evaluación: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Runtime Basalt: https://github.com/jesdga95/basalt
- Pack Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Multilingual Fix LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
