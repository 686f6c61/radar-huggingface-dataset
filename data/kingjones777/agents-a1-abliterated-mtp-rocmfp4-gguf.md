# kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

Agents-A1-Abliterated-MTP-ROCmFP4-GGUF es una recopilación de cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo Agents-A1 (35B-A3B MoE) de InternScience, sobre el que se ha aplicado un proceso de abliteración (eliminación de rechazos) por parte de huihui-ai y al que se ha injertado un bloque de Multi-Token-Prediction (MTP) extraído del trabajo de SC117. El repositorio, publicado por el usuario kingjones777, no entrena ni modifica el modelo base: añade el injerto MTP, la escalera de cuantización ROCmFP4 y una compilación de doble backend (HIP/ROCm y Vulkan) orientada específicamente a AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, Strix Halo).

La relevancia actual del proyecto radica en que el checkpoint original de InternScience no incluye capa MTP, por lo que ninguna build abliterada podía hacer decodificación especulativa. Al injertar el bloque MTP en BF16 antes de cuantizar, el modelo acepta borradores con una tasa de 0,963 (longitud media aceptada de 3,44 de 4) y mejora el rendimiento en un 19,0 % en Vulkan y un 20,0 % en ROCm. El modelo es un MoE de 35.505.251.456 parámetros con contexto configurable de hasta 131.072 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con bloque MTP injertado para decodificación especulativa |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | no disponible (etiquetado como 35B-A3B en la model card, lo que sugiere ~3B activos, pero no se confirma en los metadatos) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de servicio; no se especifica el máximo nativo) |
| Tipos de cuantizacion | ROCmFP4, ROCmFPX (escalera de cuantizaciones; MTPq8 con bloque MTP a 8 bits y STRIX_LEAN con bloque MTP a 4 bits; cuantizaciones Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj BF16 para entrada de imagen) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) de 35,5B parámetros totales, etiquetado como 35B-A3B, lo que indica aproximadamente 3B parámetros activos por token. Sobre esa base, huihui-ai aplicó abliteración para eliminar los mecanismos de rechazo, y SC117 aportó el bloque MTP que se injertó en BF16 antes de la cuantización. El repositorio añade además la cuantización ROCmFP4/ROCmFPX y una compilación de doble backend que permite ejecutar el mismo archivo tanto en HIP (ROCm) como en Vulkan mediante un flag en tiempo de ejecución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable es el injerto del bloque MTP, que habilita decodificación especulativa con una tasa de aceptación de 0,963 y una longitud media aceptada de 3,44 de 4 tokens, lo que se traduce en mejoras de rendimiento del 19,0 % en Vulkan y del 20,0 % en ROCm. El modelo también soporta entrada de imagen mediante el archivo mmproj en BF16.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código, con rendimiento medido de 123,5 tok/s en generación de código con el drafter activado.
- Soporte de tool calling / function calling: 7/7 llamadas correctas con `tool_choice` en modo required y 7/7 en modo auto.
- Capacidades de agente y razonamiento multi-paso (el nombre del modelo, Agents-A1, sugiere orientación a agentes).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo de pensamiento (thinking) con etiquetas think, aunque desaconsejado en la práctica (ver limitaciones).
- Entrada de imagen mediante el archivo mmproj BF16.
- Decodificación especulativa mediante el bloque MTP injertado.
- Ejecución en doble backend HIP (ROCm) y Vulkan desde un único binario.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 131.072 tokens, lo que permite mantener historiales largos de interacción sin truncar. La abliteración reduce los rechazos en dominios sensibles, aunque esto debe evaluarse con cautela en producción.
- Generación de código en producción: con 123,5 tok/s en generación de código y soporte de tool calling verificado (7/7 en ambos modos), puede integrarse en pipelines de CI/CD para sugerencias, revisión o generación de parches.
- Despliegue local en hardware AMD Strix Halo: el modelo está optimizado para Ryzen AI Max+ 395 con 128 GB de memoria, con procesamiento de prompt de 1.703,8 tok/s y generación de 86,7 tok/s, lo que lo hace viable en estaciones de trabajo sin GPU dedicada de datacenter.
- Agentes autónomos con razonamiento multi-paso: el soporte de tool calling y la ventana de contexto larga permiten construir agentes que encadenan llamadas a herramientas y mantienen estado entre pasos.
- Asistencia multimodal con entrada de imagen: mediante el archivo mmproj BF16 se puede procesar imagen junto con texto, útil para tareas de análisis visual asistido.
- Investigación sobre modelos sin censura: la combinación de abliteración y MTP lo hace adecuado para estudiar el impacto de la eliminación de rechazos en el comportamiento del modelo y en la decodificación especulativa.
- Servicio de inferencia local vía Lemonade o Super Roc: la integración documentada con Lemonade permite desplegar el modelo como servicio local con configuración mínima.

## Benchmarks y rendimiento

| Medición | Archivo MTPq8, drafter activado | Archivo anterior, sin drafter |
|---|---:|---:|
| Procesamiento de prompt, prompt de 1.566 tokens | 1.703,8 tok/s | 1.808,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 86,7 tok/s | 75,9 tok/s |
| Generación de código, 6 prompts, hasta 256 tokens, media (rango) | 123,5 tok/s (121,5-125,9) | 75,6 tok/s (75,6-75,6) |
| Tokens borrador aceptados en esos prompts | 954/1.141 | sin drafter |
| Llamadas a herramienta correctas, tool_choice required / auto | 7/7 / 7/7 | 7/7 / 7/7 |

| Medición | llama.cpp (build ROCmFPX) | Super Roc 0.22.8 | Diferencia |
|---|---:|---:|---:|
| Procesamiento de prompt, 2.048 tokens | 1.319,63 tok/s | 1.971,22 tok/s | +49 % |
| Procesamiento de prompt, 8.192 tokens | 1.180,51 tok/s | 2.032,97 tok/s | +72 % |
| Generación, 256 tokens | 63,25 tok/s | 75,84 tok/s | +20 % |

Todas las mediciones se realizaron en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una petición a la vez, temperatura 0 y caché de prompt en frío. La tasa de aceptación del MTP es de 0,963 con longitud media aceptada de 3,44 de 4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 122,2 GB, por lo que las cuantizaciones individuales son sustancialmente menores. El modelo está diseñado para ejecutarse en 128 GB de memoria unificada (Ryzen AI Max+ 395).
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) es el objetivo principal. Hay una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- Cabe en GPU de consumo: sí, en el caso de Strix Halo con 128 GB de memoria unificada; en GPUs con menos memoria el motor puede mantener capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), llama.cpp (build ROCmFPX), Lemonade (con configuración de binario ROCm) y Vulkan como backend alternativo.
- Latencia y throughput estimados: procesamiento de prompt de 1.703,8 tok/s (prompt de 1.566 tokens) y generación de 86,7 tok/s con drafter; 123,5 tok/s en generación de código; hasta 2.032,97 tok/s en procesamiento de prompt de 8.192 tokens con Super Roc.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agents-A1-Abliterated-MTP-ROCmFP4-GGUF | 35,5B totales (35B-A3B MoE) | 131.072 tokens (configurado) | 86,7 tok/s generación, 123,5 tok/s código, 1.703,8 tok/s prompt (Strix Halo) | Apache 2.0 | Hugging Face, GGUF |
| InternScience/Agents-A1 (base) | 35,5B (35B-A3B MoE) | no disponible | sin MTP, sin decodificación especulativa | no disponible en la información | Hugging Face |
| huihui-ai/Huihui-Agents-A1-abliterated-GGUF | 35,5B (35B-A3B MoE) | no disponible | abliterado sin MTP | no disponible en la información | Hugging Face |
| SC117/Agents-A1-Uncensored-MTP-APEX-GGUF | 35,5B (35B-A3B MoE) | no disponible | con bloque MTP | no disponible en la información | Hugging Face |

Los tres modelos comparables son variantes del mismo modelo base. La diferencia principal de esta ficha es la combinación de abliteración, MTP injertado y cuantización ROCmFP4 optimizada para Strix Halo, con mediciones publicadas de rendimiento.

## Limitaciones y advertencias

- Con el modo thinking activado, el modelo devuelve un campo `content` vacío en la mayoría de prompts que no son de código, porque no deja de razonar dentro de un presupuesto de tokens razonable. El checkpoint original sin abliterar hace exactamente lo mismo. Se recomienda establecer `enable_thinking: false`.
- La abliteración elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o inseguras en dominios sensibles; debe evaluarse antes de usar en producción.
- No se especifican los idiomas soportados ni el número de tokens de entrenamiento.
- El modelo está optimizado para hardware AMD Strix Halo; en otras GPUs el rendimiento no está medido y puede requerir mantener capas en memoria del sistema.
- La tasa de aceptación del MTP (0,963) y las mejoras de rendimiento se midieron con temperatura 0 y una petición a la vez; el comportamiento en cargas concurrentes no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes de las que deriva pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 122,2 GB, lo que implica un coste de almacenamiento considerable para descargar todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Abliteración de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Agents-A1-abliterated-GGUF
- MTP de SC117: https://huggingface.co/SC117/Agents-A1-Uncensored-MTP-APEX-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
