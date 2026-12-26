# coder3101/Amuse-Glummer-30B-v1-heretic

## Resumen

Amuse-Glummer-30B-v1-heretic es una variante "decensored" del fine-tuning creativo Amuse-Glummer-30B-v1 de TheDrummer, generada por el usuario coder3101 mediante la herramienta Heretic v2.2.0.dev0. El objetivo declarado es reducir la tasa de rechazos del modelo original (de 32/100 a 19/100) con una divergencia KL de solo 0.0094, manteniendo el comportamiento creativo del modelo base. La técnica empleada es una ablación de rango arbitrario (Arbitrary-Rank Ablation) aplicada sobre las capas 23 a 36 del modelo.

El modelo base, Amuse-Glummer-30B-v1, es a su vez un fine-tuning de Muse Glimmer 30B 1.5 de Meta, orientado a escritura creativa (prosa, narrativa y adherencia de personaje) y a temas considerados difíciles. El checkpoint publicado tiene 29.776.626.688 parámetros en safetensors, ocupa 59,6 GB en el repositorio del Hub y usa la etiqueta de arquitectura `muse_glimmer`.

Es relevante ahora porque ejemplifica una tendencia creciente en el ecosistema open weight: pipelines reproducibles de "ablación" que ajustan el comportamiento de seguridad de un modelo sin reentrenarlo. No obstante, la información publicada es escasa: no hay licencia declarada, no se listan idiomas y no hay benchmarks de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con etiqueta `muse_glimmer` (heredada de Muse Glimmer 30B 1.5); no se publica el detalle de capas, atencion o cabezas |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; el autor enlaza cuantizaciones existentes del modelo base en el Hub |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor del modelo base menciona "contact me for commercial use" para Amuse-Glummer-30B-v1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado del checkpoint de Muse Glimmer 30B 1.5. La model card no documenta la arquitectura interna (ni el número de capas, ni si hay mecanismos de atención lineal o decodificación especulativa). Lo que sí se documenta es el proceso de modificación: se aplicó Heretic v2.2.0.dev0, una herramienta de ablación de rango arbitrario (ARA) que actúa sobre un rango de capas concretas, en este caso de la capa 23 a la 36 (indices de inicio 23 y fin 36), con un `neighbor_count` de 2.

Los hiperparámetros ARA publicados son: `preserve_good_behavior_weight` = 0.1373, `steer_bad_behavior_weight` = 0.0001 y `overcorrect_relative_weight` = 0.1849. El autor señala que el modelo es reproducible y que el directorio `reproduce` del repositorio contiene las instrucciones para volver a ejecutar el proceso. El fine-tuning original de TheDrummer se centró en escritura creativa y en ampliar la tolerancia del modelo a temas difíciles; no se publican detalles sobre el dataset, el número de tokens de entrenamiento ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto orientada a escritura creativa: prosa, narrativa y adherencia a personaje, según la descripción del modelo base.
- Modo de razonamiento: la model card indica que el razonamiento «funciona», aunque el nivel `xhigh` «podría dar problemas». La plantilla de chat recomendada es la de Muse, con el nivel de esfuerzo por defecto cambiado a `medium`.
- Reducción de rechazos frente al modelo original (19/100 frente a 32/100 en la métrica publicada por el autor de la modificación).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma específica.
- Capacidades multilingües: no disponibles.
- Visión y audio: no disponibles.
- Compatibilidad con KoboldCPP: el autor indica usarlo con la versión v1.127 o posterior.

## Casos de uso

- Escritura de ficción y narrativa larga: el modelo está afinado específicamente para prosa y adherencia a personaje, por lo que resulta adecuado para generación de relatos, diálogos consistentes y mantenimiento de voz narrativa en textos extensos.
- Asistente de guion y desarrollo de personajes: puede usarse para generar diálogos coherentes con fichas de personaje, explotando el ajuste del modelo base para adherentia.
- Exploración de temas sensibles en narrativa adulta: la variante heretic reduce la tasa de rechazo a 19/100 (frente a 32/100 del original), lo que permite tratar temas difíciles sin bloqueos, dentro de los límites legales de cada jurisdicción.
- Prototipado local con cuantización: al ser un modelo de ~30B en safetensors, puede cuantizarse y desplegarse en entornos locales con GPUs de gama alta, usando la plantilla de chat de Muse.
- Integración en herramientas de escritura asistida sobre KoboldCPP: la compatibilidad declarada con la versión v1.127 o superior permite montar una interfaz local de escritura asistida.
- Reproducción de experimentos de ablación: el repositorio incluye `reproduce/` con los parámetros de Heretic, lo que permite repetir el proceso sobre otros checkpoints para investigar el efecto de la ARA en la tasa de rechazo.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de comportamiento del proceso de decensurado. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks.

| Métrica | Este modelo | Modelo original (TheDrummer/Amuse-Glummer-30B-v1) |
|---|---:|---:|
| Rechazos (refusals) | 19/100 | 32/100 |
| Divergencia KL | 0.0094 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidades en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 59,6 GB en safetensors (aprox. 29,8B parámetros, lo que sugiere pesos en BF16/FP16).
- VRAM estimada para inferencia en BF16: no disponible de forma explícita, pero 59,6 GB de pesos exigen al menos ~60 GB de memoria, superando GPUs de consumo.
- GPU recomendadas: A100 80GB o H100 80GB para BF16; para cuantizaciones de 4 bits se necesitaría cómputo disponible, no estimado; podría intentarse en GPUs con 24 GB en 4 bits solo si existe dicha cuantización (el autor enlaza cuantizaciones del modelo base, pero no las cuantizaciones de esta variante).
- Cabida en GPU de consumo: improbable en cargas nativas; solo si se dispone de cuantizaciones de 4 bits y con margen de memoria para contexto.
- Opciones de despliegue: no se documentan explícitamente en la ficha. El autor menciona KoboldCPP (v1.127+) y BeaverNet; no hay confirmación de vLLM, llama.cpp ni TGI para este checkpoint. Se recomienda comprobar si las cuantizaciones del modelo base son compatibles y si llama.cpp ofrece soporte para `muse_glimmer`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (métrica del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coder3101/Amuse-Glummer-30B-v1-heretic | ~29,8B | no disponible | 19/100 | no disponible | safetensors, 69 descargas, 0 likes |
| TheDrummer/Amuse-Glummer-30B-v1 | ~29,8B (por tamaño del checkpoint base) | no disponible | 32/100 | no disponible; contacto del autor para uso comercial | modelo base del Hub |
| Muse Glimmer 30B 1.5 (modelo original de Meta) | ~30B (según nomenclatura) | no disponible | no disponible | no disponible en esta ficha | modelo pre-entrenado referenciado por el autor |

No hay datos de benchmarks comparativos de capacidades publicados para estos modelos en la información disponible, por lo que la comparativa se limita a parámetros, estado de licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no declara licencia ni idiomas del modelo, lo que bloquea cualquier verificación de uso comercial. El autor del modelo base (TheDrummer) advierte explícitamente: "Contact me for commercial use."
- La modificación reduce los rechazos, pero no los elimina (19/100): persisten respuestas bloqueadas.
- No hay validación independiente de la métrica de rechazos ni de que la KL de 0.0094 sea suficiente para no degradar capacidades creativas.
- El autor menciona que el nivel de razonamiento `xhigh` puede presentar problemas; el `medium` es el nivel por defecto recomendado.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Contexto, idioma y capacidades de tool calling no documentados.
- Uso en producción desaconsejado sin una auditoría previa de licencia y de comportamiento en los casos de uso previstos.
- El contenido que el modelo puede generar al haber reducido la tasa de rechazo puede incluir temas sensibles; el usuario es responsable de cumplir la normativa aplicable.

## Enlaces

- Repositorio del modelo: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Repositorio de reproducción del proceso: `reproduce/README.md` dentro del repositorio del modelo
- Heretic (herramienta de ablación): https://heretic-project.org
- Cuantizaciones del modelo base: https://huggingface.co/models?other=base_model:quantized:TheDrummer/Amuse-Glummer-30B-v1
- Adaptadores QAT del modelo base: https://huggingface.co/models?other=base_model:adapter:TheDrummer/Amuse-Glummer-30B-v1
- Discord de BeaverAI: https://discord.gg/BeaverAI
- BeaverNet (inferencia comunitaria): https://net.beaverai.org/?utm_source=huggingface&utm_medium=badge&utm_campaign=TheDrummer/Amuse-Glummer-30B-v1
- Perfil del autor del modelo base: https://huggingface.co/TheDrummer
- KoboldCPP v1.127: https://github.com/LostRuins/koboldcpp/releases/tag/v1.127
- Hoja de samplers de la comunidad: https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario para compartir samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
- Canal de feedback: https://discord.com/channels/1238219753324281886/1584180790705520741
- Banner de TokenChange (patrocinador del modelo): https://tokenchange.io
