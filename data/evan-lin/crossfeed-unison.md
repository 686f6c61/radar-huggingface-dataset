# Evan-Lin/Crossfeed-Unison

## Resumen

Crossfeed-Unison es un checkpoint del modelo UNISON publicado junto con el artículo CROSSFEED: Self-Improving Unified Audio Models across Understanding, Judging, and Generation with Zero External Data, de Yu-Xiang Lin y Hung-yi Lee. Se trata de un modelo unificado de audio inicializado a partir de UNISON (jac22/UNISON) y de Qwen2.5-Omni-7B, lo que le permite cubrir tareas de comprensión, evaluación (judging) y generación de audio dentro de una sola red. Su pipeline declarado en Hugging Face es text-to-speech, aunque por herencia del modelo base incorpora también capacidades de comprensión de audio y texto.

El modelo cuenta con 10.732.225.440 parámetros en formato safetensors (aproximadamente 10,7 mil millones) y un repositorio de 25,3 GB. La propuesta central de CROSSFEED es el auto-mejoramiento sin datos externos: el modelo se entrena de forma iterativa usando sus propias salidas como señal de supervisión en las tres dimensiones (comprensión, juicio y generación), lo que resulta relevante para quienes quieren mejorar modelos de audio sin depender de datasets anotados adicionales.

La licencia es "unison-upstream-terms", heredada de UNISON, por lo que las condiciones de uso comercial dependen de los términos del modelo upstream. El checkpoint se publicó el 24 de noviembre de 2026 y, en el momento de redactar esta ficha, acumula 72 descargas y ningún "like", lo que indica una adopción todavía muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo unificado de audio basado en Qwen2.5-Omni (transformer multimodal con torre de audio y generación de habla); detalles internos no disponibles |
| Parametros totales | 10.732.225.440 (10,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | unison-upstream-terms (licencia "other", heredada de jac22/UNISON) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Crossfeed-Unison parte de dos modelos: UNISON, un marco de generación y edición de sonido que fusiona un LLM con módulos de audio mediante integración profunda, y Qwen2.5-Omni-7B, un modelo multimodal de Qwen que procesa texto, audio e imagen y genera texto y habla. El resultado es un modelo unificado de audio que cubre comprensión, juicio y generación. No se detalla en la información disponible el número exacto de capas, la dimensión oculta ni la configuración de la torre de audio.

El entrenamiento sigue la metodología CROSSFEED de auto-mejoramiento con cero datos externos: el modelo genera salidas, las evalúa y utiliza ese juicio para refinar sus propias capacidades en las tres tareas de forma iterativa. No se especifican en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal) más allá de las heredadas del modelo base Qwen2.5-Omni.

## Capacidades

- Generación de audio y texto-a-habla (text-to-speech), pipeline principal declarado del modelo.
- Comprensión de audio, heredada de la formulación unificada de UNISON y Qwen2.5-Omni.
- Evaluación o juicio (judging) de salidas de audio como parte del bucle de auto-mejoramiento CROSSFEED.
- Generación y edición de sonido según el marco UNISON.
- Procesamiento multimodal de texto y audio por herencia de Qwen2.5-Omni-7B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Modo thinking explícito: no disponible.

## Casos de uso

- Síntesis de voz para asistentes conversacionales: el pipeline text-to-speech permite convertir respuestas de texto en habla, integrándose en un asistente que necesite devolver audio al usuario.
- Generación de audiolibros y locuciones: al derivar de un modelo unificado de audio, puede producir habla a partir de texto largo para narración automatizada.
- Edición y generación de efectos de sonido: la base UNISON está orientada a generación y edición de sonido, útil para postproducción de audio en videojuegos o vídeo.
- Evaluación automática de calidad de audio: la capacidad de judging del marco CROSSFEED permite puntuar salidas de audio generadas por otros sistemas en un pipeline de control de calidad.
- Investigación en auto-mejoramiento de modelos: sirve como referencia reproducible para estudiar el bucle de auto-entrenamiento sin datos externos descrito en el artículo.
- Prototipado de interfaces de voz accesibles: conversión de contenido textual a audio para lectores de pantalla o aplicaciones de accesibilidad.
- Experimentación académica en modelos unificados de audio: punto de partida para fine-tuning sobre tareas específicas de comprensión y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 21-22 GB solo para pesos, más memoria para activaciones y caché; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 ajustado.
- En GPU de consumo: posible en RTX 4090 con fp16 si se controla el uso de memoria; en GPUs de 16 GB requeriría cuantización, que no se distribuye oficialmente.
- Opciones de despliegue: no se documentan en la información disponible; por herencia de Qwen2.5-Omni podría integrarse en frameworks compatibles con transformers, pero no está confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crossfeed-Unison | 10,7 mil millones | no disponible | Audio unificado (comprensión, juicio, generación) | unison-upstream-terms | Hugging Face, 72 descargas |
| Qwen2.5-Omni-7B | 7 mil millones (aprox.) | no disponible en esta ficha | Multimodal texto/audio/imagen | propia de Qwen (consultar) | Hugging Face, ampliamente adoptado |
| UNISON (jac22/UNISON) | no disponible | no disponible | Generación y edición de sonido | unison-upstream-terms | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia "unison-upstream-terms": es imprescindible revisar los términos de UNISON antes de cualquier uso comercial; no es una licencia open source estándar.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- No hay información sobre sesgos, alucinaciones o robustez en producción.
- Adopción muy temprana (72 descargas, 0 likes): falta validación independiente.
- No se publican benchmarks, lo que impide comparar su calidad objetivamente.
- Solo se distribuyen pesos safetensors; no hay versiones GGUF ni cuantizadas para despliegue ligero.
- El contexto máximo no está documentado, lo que limita el diseño de pipelines con entradas largas.
- Al ser un checkpoint de investigación, puede requerir configuración específica no documentada para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Evan-Lin/Crossfeed-Unison
- Modelo base UNISON: https://huggingface.co/jac22/UNISON
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Licencia upstream: https://huggingface.co/jac22/UNISON#license
- Paper CROSSFEED: arXiv:2605.31530 (referenciado en los tags)
- Paper Qwen2.5-Omni: arXiv:2503.20215
