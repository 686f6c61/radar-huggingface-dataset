# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt

## Resumen

NemoChonk-Nano-95B-A7B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral, con 95.200 millones de parámetros totales y aproximadamente 6.700 millones activos por token. Acepta texto e imágenes como entrada (pipeline image-text-to-text) y dispone de una ventana de contexto de 1.048.576 tokens. Este repositorio, mantenido por abliter8-ai, distribuye el modelo cuantizado en formato EXL3 y empaquetado para el motor Basalt, orientado a GPU NVIDIA Blackwell.

La versión publicada aplica una cuantización GSQ-RCO (mixed-width, con EXL3) que reduce el peso a tres packs alternativos de 30,36 GiB, 40,04 GiB y 41,30 GiB, lo que permite ejecutar un modelo de 95B en GPU de consumo de 16 GB mediante el pack de 2,18 bits por peso. El repositorio incluye además el codificador visual Pixtral de 30 capas (3,11 GiB) y una cabeza de predicción multi-token (MTP) propia, denominada s125, que borra hasta 5 tokens por adelantado.

Su relevancia atual reside en la combinación de tres factores: una ventana de contexto de un millón de tokens, capacidad multimodal de visión y una compresión extrema (2,18–3,16 bpw) validada en RTX 5070 Ti, RTX 5060 Ti y NVIDIA GB10. La licencia es la mistral-5-ecosystem-open-weight-license, con restricciones comerciales que deben revisarse antes de usar el modelo en producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 512 expertos enrutados por capa, 10 seleccionados por token más 1 experto compartido; codificador visual Pixtral de 30 capas |
| Parámetros totales | 95,2 mil millones |
| Parámetros activos | ~6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 con GSQ-RCO (mixed-width): 2,18 bpw, 3,02 bpw y 3,16 bpw; el codificador visual procede de un safetensors EXL3 de 6 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | `.basalt` (packs EXL3 empaquetados para el motor Basalt); el codificador visual deriva de safetensors EXL3 |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE de 95,2B parámetros con 512 expertos enrutados por capa, de los cuales se activan 10 por token más un experto compartido, lo que da un cómputo efectivo de unos 6,7B parámetros por token. La ventana de contexto alcanza 1.048.576 tokens. La entrada es multimodal (texto e imagen) gracias a un codificador visual Pixtral de 30 capas, con 186 tensores `v.*` en BF16/F32 y 11 claves de metadatos `mistral5.vision.*`, que ocupa 3,11 GiB y se incluye en cada pack.

El checkpoint original de Mistral incluye una cabeza de predicción multi-token (MTP) que borra 3 tokens por adelantado; el autor del repositorio ha entrenado además su propia cabeza MTP, `s125`, que borra hasta 5 tokens y se ha integrado en esta versión. También existe un drafter opcional independiente, DFlash2 (con su propia copia EXL3 de 8 bpw). No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La etiqueta `abliteration` indica que se ha aplicado una modificación orientada a eliminar mecanismos de rechazo, aunque el repositorio no documenta el procedimiento en detalle.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text) mediante el codificador Pixtral integrado; requiere activar `--vision dynamic` y acepta entradas `image_url` en `/v1/chat/completions`.
- Decodificación especulativa nativa mediante cabeza MTP: 3 tokens adelantados en la cabeza original de Mistral y hasta 5 con la cabeza s125 del autor.
- Soporte de codificación y matemáticas (no se documentan benchmarks específicos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Uso como agente y razonamiento multi-paso: no documentado en la información disponible.
- Modo de pensamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Atención al cliente con historial largo: el modelo puede gestionar conversaciones multi-turno de más de un millón de tokens de contexto, lo que permite mantener el historial completo de un cliente sin resumir ni truncar, algo habitual en soporte técnico prolongado.
- Análisis documental multimodal: al aceptar imágenes y texto, puede extraer información de capturas, facturas o diagramas y responder preguntas sobre ellos dentro de la misma sesión.
- Procesamiento de repositorios de código: la ventana de 1.048.576 tokens permite cargar múltiples ficheros de un proyecto y hacer preguntas de arquitectura o refactorización sin particionar el código.
- Despliegue en GPU de consumo: el pack de 2,18 bpw cabe en una RTX 5070 Ti o RTX 5060 Ti de 16 GB, lo que permite ejecutar un modelo de 95B en estaciones de trabajo locales.
- Prototipado rápido de agentes multimodales: el motor Basalt expone una API compatible con OpenAI (`/v1/chat/completions`), lo que simplifica la integración con clientes y frameworks existentes.
- Generación especulativa de bajo coste: la cabeza MTP s125 borra hasta 5 tokens por paso, lo que reduce la latencia en tareas de generación larga sin necesitar un modelo drafter independiente.
- Evaluación comparativa de cuantizaciones: los tres packs (2,18, 3,02 y 3,16 bpw) permiten medir el compromiso entre memoria y fidelidad al modelo original en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el pack de 2,18 bpw ocupa 30,36 GiB; el de 3,02 bpw ocupa 40,04 GiB; el de 3,16 bpw ocupa 41,30 GiB. A ello hay que sumar la caché de contexto, que debe caber en la memoria de la máquina.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070 Ti, RTX 5060 Ti, NVIDIA GB10 Grace Blackwell). El motor Basalt está orientado a GPU Blackwell y CUDA.
- GPU de consumo: el pack de 2,18 bpw cabe en una RTX 5070 Ti o RTX 5060 Ti de 16 GB, según las pruebas registradas por el autor.
- Equipos con 64 GB o más de RAM del sistema: recomendados para el pack de 3,16 bpw (DGX Spark o Blackwell con esa memoria).
- Opciones de despliegue: el modelo se distribuye en formato `.basalt` y se sirve con el motor Basalt (disponible en el repositorio `abliter8-ai/basalt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras concretas; el autor registra 8 ejecuciones en 3 combinaciones de dispositivo y motor (RTX 5070 Ti, GB10 y RTX 5060 Ti).

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada. Los modelos comparables más evidentes serían la versión sin cuantizar `mistralai/NemoChonk-Nano-95B-A7B-Preview` (mismo modelo base, sin cuantización GSQ-RCO y sin abliteration) y el drafter independiente `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` (cabeza MTP alternativa, sin el MoE cuantizado). No hay más alternativas documentadas.

## Limitaciones y advertencias

- La cuantización a 2,18 bpw puede degradar la fidelidad respecto al modelo original; el propio autor recomienda usar el mayor número de bits por peso que quepa en memoria.
- La etiqueta `abliteration` indica que se ha alterado el comportamiento de rechazo del modelo; no se detalla el procedimiento ni su impacto en la seguridad o en la calidad de las respuestas.
- No se han publicado resultados de benchmarks, por lo que no se puede cuantificar la degradación Introducida por la cuantización ni comparar frente a otros modelos.
- Los idiomas soportados no están documentados.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" con restricciones comerciales; debe revisarse el enlace de licencia antes de usar el modelo en producción.
- El despliegue depende del motor Basalt y de GPU NVIDIA Blackwell; no se documenta compatibilidad con otros motores o hardware.
- Los packs son alternativos, no acumulativos: descargar el repositorio completo (111,71 GiB) es innecesario y erróneo para un despliegue.
- El autor recomienda leer `AGENTS.md` antes de la configuración, lo que sugiere pasos previos no triviales.
- El riesgo de alucinación no está documentado específicamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw del drafter DFlash2: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento de la cabeza MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Artículos referenciados en las etiquetas: arXiv:2406.11235, arXiv:2604.18556, arXiv:2605.00649
