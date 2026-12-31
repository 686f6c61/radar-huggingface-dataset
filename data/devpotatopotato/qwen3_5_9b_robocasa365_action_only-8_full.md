# devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full

## Resumen

`qwen3_5_9b_robocasa365_action_only-8_full` es un checkpoint de Qwen3.5-9B adaptado mediante ajuste fino supervisado (SFT) completo para actuar como política de simulación en RoboCasa365. Lo publica el usuario `devpotatopotato` y el modelo base es `Qwen/Qwen3.5-9B` de Alibaba Qwen. Su tarea principal no es la conversación genérica, sino emitir llamadas a herramientas `observe()` y `action(...)` que un simulador debe interpretar: el entorno aporta las observaciones de cámara, ejecuta las acciones y devuelve los resultados de las herramientas.

La revisión documentada en la model card corresponde a la época 18 (paso 1.440), con pesos en safetensors FP32 (760 tensores, 9.409.813.744 parámetros) y un repositorio que ocupa 184,6 GB. La arquitectura es un vision-language model de Qwen3.5 con el codificador visual congelado durante el ajuste fino. Está publicado bajo licencia Apache 2.0. Su interés actual es metodológico: muestra cómo convertir un VLM de propósito general de 9B en un agente encarnado con interfaz de herramientas mínima, además de incluir estado de reanudación de entrenamiento (momentos AdamW, receta y script de restauración) bajo la revisión `epoch-0018-resume`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer de la familia Qwen3.5 (codificador visual congelado durante el SFT) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la documentación; los pesos se almacenan en FP32 y puede solicitarse BF16 al cargar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32, 760 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y aplica un ajuste fino completo (full fine-tuning) con el codificador visual congelado. Según la model card, el resultado es una política de simulación *action-only* que únicamente genera llamadas a `observe()` y `action(...)`; el simulador externo aporta las imágenes de cámara y ejecuta las acciones. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

El entrenamiento se realizó con 2.560 pasos totales previstos y el checkpoint publicado corresponde a la época 18, paso 1.440. La revisión `epoch-0018-resume` incluye momentos AdamW, grupos de parámetros, paso del optimizador, configuración original y un script de restauración; la receta cosmética de learning rate es coseno y el orden de lotes es determinista a partir del número de paso. El reanudado requiere datos de profesor coincidentes y una caché de replay fija (`replay-6144-max8192.zip`, privada) cuyo checksum puede cambiar si se regenera. El entrenamiento se hizo con receta de dos GPU y requiere aproximadamente 220 GB de disco para pesos restaurados más espacio para datasets y cachés.

## Capacidades

- Generación de llamadas a herramientas en formato `observe()` y `action(...)` para control encarnado en simulación.
- Comprensión de imágenes de cámara como observaciones del entorno (entrada image-text-to-text).
- Razonamiento de múltiples pasos mediado por el bucle observe → acción → observación.
- Soporte de tool calling restringido a las dos herramientas citadas; no se documentan otras funciones.
- Capacidad conversacional heredada del modelo base Qwen3.5-9B, sin garantía de calidad tras el SFT específico.
- Capacidades multilingües no documentadas en esta revisión.
- Modo *thinking* o etiquetas think: no documentado.

## Casos de uso

- Investigación en control robótico simulado: el modelo actúa como política dentro de un simulador RoboCasa365, recibiendo observaciones de cámara y emitiendo acciones que el entorno ejecuta, lo que permite estudiar generalización de VLM como agentes encarnados.
- Evaluación de interfaces tool-only: sirve para estudiar si un VLM de 9B puede restringirse a un vocabulario de acciones muy pequeño sin perder coherencia temporal en el bucle de control.
- Reproducción de experimentos de SFT: los checkpoints por época (pasos 640, 1.280 y 1.440) permiten analizar curvas de aprendizaje y comparar épocas en el mismo simulador.
- Reanudación de entrenamientos: gracias a la revisión `epoch-0018-resume` con estado AdamW y receta, un investigador con los datos privados puede continuar el entrenamiento hasta el paso 2.560 sin recomputar el estado previo.
- Prototipado de arquitecturas de agente: el esquema observe/action minimiza el espacio de salida y simplifica el diseño de *harnesses* de evaluación de agentes VLM en entornos continuos.
- Base para ablaciones: al estar congelado el codificador visual, sirve como línea base frente a variantes con el codificador descongelado o con datos añadidos de *replay*.
- Estudio de despliegue de VLM de 9B en entornos con presupuesto de VRAM ajustado, usándolo como referencia de pesos FP32/BF16 en formato safetensors.
- Conjunto de pruebas para validar herramientas tipo `transformers` (versión 5.10.2 documentada) con modelos image-text-to-text de nueva generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos completos en FP32 ≈ 37,6 GB; en BF16 ≈ 18,8 GB sin contar el estado del procesador de visión ni las cachés de atención. El peso total del repositorio (184,6 GB) se explica por las épocas adicionales y los artefactos de reanudación, no por un único checkpoint.
- GPU recomendadas para inferencia: A100 40/80 GB o H100 80 GB cómodamente; una RTX 4090 (24 GB) solo es viable en BF16 con cuantización adicional no documentada por el autor o con precisión reducida y gestión de memoria cuidadosa.
- GPU recomendadas para entrenamiento: receta de dos GPU documentada en la model card; por el estado del optimizador en FP32 y 9,4B parámetros, se recomienda al menos dos H200 o A100 80 GB.
- Espacio en disco: ≈ 220 GB para el checkpoint restaurado más espacio adicional para datasets, cachés y futuros checkpoints.
- Opciones de despliegue: `transformers` 5.10.2 con `AutoModelForImageTextToText` y `AutoProcessor` (revisión coincidente), `device_map="auto"`; no se documentan recetas de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full` | 9,41B | No disponible | VLM acción-only RoboCasa365 (Sim) | Apache 2.0 | Hub (0 descargas al publicar) |
| `Qwen/Qwen3.5-9B` (modelo base) | 9B aprox. | No disponible en la información disponible | VLM conversacional general | Apache 2.0 | Hub oficial |
| Otros VLM 7B-9B ajustados a robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es contra el modelo base; no se han publicado datos de rendimiento que permitan contrastarlo con otras alternativas.

## Limitaciones y advertencias

- El propio autor indica que el modelo está destinado a investigación en simulación y que su rendimiento en robots físicos no está establecido.
- La salida está restringida a `observe()` y `action(...)`: fuera de ese bucle la utilidad como conversacional se degrada.
- Requiere un simulador externo que aporte observaciones y ejecute las acciones; sin él el modelo no es autosuficiente.
- Riesgo de alucinación no cuantificado; en entornos continuos, una acción errónea puede romper la trayectoria sin que el modelo lo detecte.
- Sesgos y multilingüismo no documentados; los idiomas soportados figuran como no disponibles.
- Longitud de contexto no documentada, lo que impide garantizar ventanas largas en bucle de control.
- Reproducibilidad del entrenamiento: la receta requiere datos de profesor y un *replay cache* privados; regenerar el replay puede cambiar el checksum y romper la equivalencia.
- No se incluyen logs de entrenamiento ni identificadores de W&B; no se garantiza correspondencia exacta entre la métrica registrada y el último paso guardado.
- Recursos: el repositorio ocupa 184,6 GB y la reanudación exige ≈ 220 GB, lo que descarta entornos modestos.
- La licencia Apache 2.0 permite uso comercial, pero el entorno de simulación RoboCasa365 puede tener condiciones propias no descritas en esta ficha.
- Las revisiones por época (`epoch-0008`, `epoch-0016`, `epoch-0018`) y `main` no son intercambiables: usar `epoch-0018-resume` para entrenamiento y `epoch-0018` para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión de reanudación: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full/tree/epoch-0018-resume
- Época 8: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full/tree/epoch-0008
- Época 16: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full/tree/epoch-0016
- Época 18: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-8_full/tree/epoch-0018
- Base checkpoint Qwen3.5-9B (referencia citada en la model card): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a97
