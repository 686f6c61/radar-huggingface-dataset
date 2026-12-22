# kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF es una cuantización en 4 bits (ROCmFP4) del modelo Qwen4-35B-A3B-Cyber, una edición de Qwen4-35B-A3B con el comportamiento de rechazo reducido ante peticiones de seguridad técnica y ciberseguridad ofensiva. Lo publica el usuario kingjones777 y deriva del modelo base sergiogmn/Qwen4-35B-A3B-Cyber, que a su vez es Qwen4-35B-A3B con una edición de rango 2 aplicada a 84 de sus 1.466 tensores BF16.

El modelo emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Está orientado a máquinas AMD con memoria unificada, en concreto el Ryzen AI Max+ 395 (gfx1151, "Strix Halo") con 128 GiB de memoria unificada, e incluye soporte de visión, tool calling y decodificación especulativa mediante drafters MTP y DFlash2.

Su relevancia actual radica en que ofrece un GGUF de 4 bits optimizado para ROCm con métricas medidas y publicadas (hasta 127,3 tok/s de generación y 3.294 tok/s de prefill en Strix Halo), lo que lo convierte en una opción práctica para desplegar un MoE de 35B en hardware AMD de consumo profesional sin GPU dedicada de gran VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con soporte de visión |
| Parámetros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantización | ROCmFP4 (Q4_0-ROCmFP4-STRIX_LEAN-imatrix-hcq8-ssmf32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 35B parámetros totales con aproximadamente 3B activos por token. La edición "Cyber" aplica una modificación de rango 2 sobre 84 de los 1.466 tensores BF16 del modelo original, según indica la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización ROCmFP4 se ha generado con un pipeline de imatrix (importancia de matriz) y parámetros específicos (hcq8, ssmf32) orientados a las unidades de memoria unificada de Strix Halo. El modelo soporta decodificación especulativa mediante dos drafters: MTP (Multi-Token Prediction) oficial en Q8_0 y DFlash2 de AgentionAI, con una tasa de aceptación de borradores del 73-76 % en peticiones generales y del 90,9 % en peticiones largas. El motor Super Roc 0.26.0 selecciona el drafter según la longitud del prompt.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Generación y reparación de código (se reportan pruebas de "code repair" con 121,6 tok/s).
- Capacidades de visión: pipeline image-text-to-text, con entrada de imagen verificada en las pruebas del autor.
- Tool calling / function calling (llamadas requeridas y automáticas verificadas).
- Soporte de agentes y razonamiento multi-turno con reutilización de caché de prompt (4.290 de 4.311 tokens reutilizados en el segundo turno de un chat).
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Comportamiento de rechazo reducido ante peticiones de ciberseguridad ofensiva y seguridad técnica (característica intencional de la edición Cyber).

## Casos de uso

- Investigación en seguridad defensiva: el modelo está pensado para profesionales que trabajan en evaluaciones autorizadas, reproducción de exploits, ingeniería de detección y simulaciones de laboratorio, donde los rechazos falsos del modelo base resultan problemáticos.
- Despliegue en estaciones de trabajo AMD Strix Halo: con 128 GiB de memoria unificada y el motor Super Roc, el modelo cabe completo en memoria y ofrece 118-127 tok/s de generación, adecuado para asistentes locales de código y análisis.
- Generación y reparación de código en local: las pruebas de code repair (121,6 tok/s de media en 6 prompts) lo hacen viable para pipelines de revisión y corrección de código en entornos sin conexión.
- Asistentes con tool calling: las llamadas a funciones requeridas y automáticas están verificadas, lo que permite integrarlo en flujos de agentes que consultan APIs o ejecutan herramientas.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir o analizar capturas, diagramas o documentación técnica en local.
- Conversaciones multi-turno con contexto largo: el contexto de 65.536 tokens y la reutilización de caché de prompt (más del 99 % en el segundo turno) lo hacen adecuado para sesiones largas de análisis técnico.
- Evaluación de modelos de seguridad: útil para comparar el comportamiento de rechazo frente al Qwen4-35B-A3B estándar en pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas en un Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada):

| Prueba | Super Roc 0.25.0 (MTP) | Super Roc 0.26.0 (--recipe auto) |
|---|---:|---:|
| Prompt 1.576 tokens: prefill / generación | 3.202,1 / 95,5 tok/s | 3.293,8 / 118,7 tok/s |
| Prompt 13.394 tokens: prefill / generación | 3.126,2 / 91,7 tok/s | 3.216,6 / 127,3 tok/s |
| Prompt 26.831 tokens: prefill / generación | 3.095,3 / 99,5 tok/s | 3.183,0 / 127,0 tok/s |
| Code repair (6 prompts, media generación) | 97,6 tok/s | 121,6 tok/s |

| Prueba (prompt 3.231 tokens, temperatura 0, caché fría) | Prefill | Generación |
|---|---:|---:|
| Este archivo + overlay, Super Roc 0.25.0, drafter MTP | 3.401,9 tok/s | 111,6-111,7 tok/s |
| Qwen4 ROCmFP4 regular (referencia) | 3.398,5 tok/s | 106,1 tok/s |

Tasa de aceptación de borradores: 75,2 % / 73,0 % (este archivo) frente a 76,1 % / 75,0 % (regular); 90,9 % en la petición larga (regular: 88,1 %).

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 37,3 GB; el archivo GGUF ROCmFP4 requiere memoria suficiente para el modelo completo más el drafter (el drafter DFlash2 ocupa ~337 MB). En Strix Halo se ejecuta con 128 GiB de memoria unificada.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo), chip para el que está afinado el motor Super Roc.
- Otras GPU AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante AMD Preview 1. No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor del autor, con `superroc serve llm --recipe auto`), GGUF compatible con llama.cpp y derivados. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: prefill de 3.183 a 3.401 tok/s y generación de 111 a 127 tok/s en Strix Halo con Super Roc 0.26.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Strix Halo) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-ROCmFP4 (este) | 35B totales / ~3B activos | 65.536 | 111,6-127,3 tok/s gen.; 3.183-3.401 tok/s prefill | Apache-2.0 | Rechazo reducido en ciberseguridad |
| Qwen4-35B-A3B ROCmFP4 regular | 35B totales / ~3B activos | no disponible | 106,1 tok/s gen.; 3.398,5 tok/s prefill | Apache-2.0 | Referencia sin edición Cyber |
| Qwen4-35B-A3B-Cyber-GGUF (sergiogmn) | 35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | GGUF base sin cuantización ROCmFP4 |

El rendimiento del modelo Cyber es ligeramente superior al del Qwen4 regular en generación (111,6 frente a 106,1 tok/s) con prefill prácticamente idéntico (3.401,9 frente a 3.398,5 tok/s).

## Limitaciones y advertencias

- Comportamiento de rechazo reducido intencionalmente ante peticiones de ciberseguridad ofensiva: no debe desplegarse sin filtros ante usuarios finales no confiables.
- No se han medido benchmarks de rechazo ni de prompts dañinos para este archivo; la equivalencia con el modelo del editor solo se demuestra mediante la comprobación de reconstrucción y la perplejidad en texto neutro.
- El usuario asume toda la responsabilidad sobre el uso y las salidas generadas; se recomienda añadir capas propias de seguridad y moderación antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponible.
- Sesgos conocidos: no disponible.
- Las métricas publicadas solo se han medido en Strix Halo (gfx1151); para otras GPU AMD no hay velocidades publicadas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización en 4 bits puede degradar la calidad respecto al modelo BF16; no se publican métricas de perplejidad comparativas en la información disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF base del editor: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Drafter DFlash2: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
- Repositorio DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de GPU AMD: https://github.com/kingjones30/superroc/issues/4
