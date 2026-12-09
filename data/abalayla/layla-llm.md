# abalayla/layla-llm

## Resumen

layla-llm es un modelo multimodal (texto e imagen) empaquetado en formato GGUF para ejecución local en dispositivos móviles, desarrollado por el autor abalayla como motor del proyecto LOCY, una aplicación de estudio privada para Android. Se construye sobre la arquitectura LiquidAI LFM3 de 1,7 mil millones de parámetros y se combina con un proyector visual CLIP LFM3-VL-2B de aproximadamente 189 millones de parámetros, de modo que el mismo modelo puede leer fotografías de páginas de libros y diagramas directamente en el teléfono.

El modelo resuelve el problema de la inferencia multimodal privada en hardware de gama baja: no requiere conexión a la nube ni envía datos fuera del dispositivo, y está dimensionado deliberadamente para caber en teléfonos con recursos limitados. Se distribuye como dos archivos GGUF (el núcleo de texto en Q4_K_M de 1.048,7 MB y el proyector visual en Q8_0 de 193,6 MB) cargables con llama.cpp y su servidor.

Su relevancia actual radica en el enfoque "private-by-design" para aplicaciones de estudio: respuestas fundamentadas en libros y citas de páginas generadas en el propio dispositivo, con un objetivo de diseño explícito de latencia de minutos en lugar de decenas de minutos, y sin cuentas, telemetría ni analítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm3 (transformer, 24 bloques); proyector clip para visión |
| Parámetros totales | ~1,7B (texto) + ~189M (proyector visual) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (configuración de ejecución en LOCY) |
| Tipos de cuantización | Q4_K_M (texto), Q8_0 (proyector visual) |
| Idiomas soportados | inglés, árabe |
| Licencia | other (pesos propietarios de LOCY, redistribución no concedida) |
| Formato de pesos | GGUF v3 (llama.cpp) |

## Arquitectura y entrenamiento

El núcleo de texto emplea la arquitectura `lfm3` con 24 bloques transformer, tamaño oculto de 2.432, dimensión feed-forward de 2.112 y 64 dimensiones de RoPE, con 287 tensores empaquetados en GGUF v3. El componente visual es un proyector CLIP (`general.type = mmproj`) de 139 tensores que se acopla al modelo de texto para permitir respuestas fundamentadas en imágenes. Ambos archivos se cargan conjuntamente mediante llama.cpp y su servidor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como un fine-tune de LiquidAI/LFM2-1.2B según los metadatos de Hugging Face, aunque la model card describe la arquitectura como LFM3 1.7B; esta discrepancia entre metadatos y documentación no se aclara en la información disponible. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés y árabe.
- Comprensión de imágenes mediante el proyector CLIP: lectura de fotografías de páginas de libros y diagramas.
- Respuestas fundamentadas en documentos con citas de páginas.
- Conversación multi-turno dentro de una misma sesión (el modelo permanece caliente en RAM y responde más rápido en turnos posteriores).
- Ejecución totalmente local y offline, sin telemetría ni cuentas.
- Integración con llama.cpp CLI y llama.cpp server.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documentan capacidades de audio ni modo de razonamiento explícito.

## Casos de uso

- Aplicación de estudio con libros de texto: el modelo lee el contenido del libro en el dispositivo y responde preguntas citando las páginas relevantes, gracias a su pipeline multimodal y a la ventana de 2.048 tokens configurada para LOCY.
- Escaneo de páginas con la cámara del móvil: el usuario fotografía una página o un diagrama y el proyector CLIP permite al modelo responder con citas de la página, sin subir la imagen a ningún servidor.
- Estudio privado sin conexión: estudiantes en entornos con conectividad limitada o requisitos de privacidad pueden usar el modelo completamente offline, ya que la única transferencia de red son las descargas iniciales de los pesos.
- Despliegue en telefonía de gama baja: con 1,24 GB totales de pesos y Q4_K_M, el modelo cabe en dispositivos con recursos ajustados como el Samsung Galaxy P30 Lite, donde responde en unos 2–4 minutos por consulta completa.
- Asistente de repaso multi-turno: en una misma sesión el modelo se mantiene en RAM y acelera las respuestas de seguimiento, adecuado para sesiones de preguntas y respuestas encadenadas sobre un mismo material.
- Prototipado local con llama.cpp: desarrolladores que quieran experimentar con un pipeline multimodal texto+visión en GGUF pueden lanzar el servidor con `--mmproj` y probar integraciones sin infraestructura cloud.
- Aplicaciones de chat en árabe o inglés: el soporte nativo de ambos idiomas permite construir asistentes conversacionales ligeros para estas comunidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente mediciones observadas en hardware real durante el ciclo de la versión 1.0.x:

| Dispositivo | Escenario | Resultado |
|---|---|---|
| Samsung Galaxy P30 Lite (Android) | Primera respuesta tras carga en frío | progreso visible desde ~10 s; respuesta completa fundamentada en libro en ~2–4 min |
| P30 Lite | Seguimiento en la misma sesión | notablemente más rápido, el modelo permanece caliente en RAM |
| P30 Lite | Foto de una página de libro (visión) | responde con citas de página, mismo pipeline |
| Cualquier teléfono (instalación en frío) | Descarga de ambos archivos | 1,24 GB totales; en 10 Mbps ≈ 21 min, reanudable |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,24 GB de pesos totales (1.048,7 MB texto + 193,6 MB proyector); el objetivo de diseño es caber en teléfonos con ≤3 GB de RAM.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU en dispositivos móviles con 2–6 hilos nativos.
- Cabe en GPU de consumo: no se documenta; el caso de uso principal es CPU móvil, no GPU dedicada.
- Opciones de despliegue: llama.cpp CLI (`llama-cli`) y llama.cpp server (`llama-server` con `--mmproj`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: primera respuesta completa en ~2–4 minutos en un Galaxy P30 Lite; los turnos de seguimiento son más rápidos al mantenerse el modelo en RAM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos en la información proporcionada. Como referencia estructural, el modelo se basa en LiquidAI/LFM2-1.2B y en la familia LFM3/LFM3-VL, pero no se ofrecen métricas comparativas de rendimiento, contexto o licencia frente a alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| layla-llm | ~1,7B + ~189M proyector | 2.048 tokens | other (propietaria) | GGUF |
| LiquidAI/LFM2-1.2B (base declarada) | ~1,2B | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other`: los pesos son propietarios de LOCY y no se concede su redistribución fuera de la aplicación; el uso comercial por terceros no está permitido según la model card.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos sin troceado previo.
- Solo soporta inglés y árabe; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a modelos de ~1,7B, especialmente en tareas de razonamiento complejo o matemáticas.
- No se documentan mecanismos de tool calling ni de razonamiento agéntico, lo que limita su integración en pipelines automatizados.
- Latencia alta en hardware de gama baja (~2–4 minutos por respuesta completa en un P30 Lite), no apta para interacción en tiempo real.
- Discrepancia entre los metadatos (base_model LFM2-1.2B) y la model card (LFM3 1.7B) que conviene verificar antes de confiar en las especificaciones.
- Sesgos conocidos: no documentados en la información disponible.
- La descarga inicial de 1,24 GB puede ser prohibitiva en conexiones lentas, aunque es reanudable.

## Enlaces

- Hugging Face: https://huggingface.co/abalayla/layla-llm
- Aplicación LOCY: https://locy.top
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pesos de texto: https://huggingface.co/abalayla/layla-llm/resolve/main/layla-llm-silver-Q4_K_M.gguf
- Proyector visual: https://huggingface.co/abalayla/layla-llm/resolve/main/mmproj-LFM3-VL-2B-Q8_0.gguf
- Modelo base declarado: https://huggingface.co/LiquidAI/LFM2-1.2B
