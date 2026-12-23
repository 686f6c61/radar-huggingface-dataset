# FlagRelease/Innata-0-BF16-metax-FlagOS

## Resumen

Innata-0 es un sistema nativo de mundo encarnado (embodied world system) publicado por BAAI (Beijing Academy of Artificial Intelligence) y adaptado por la comunidad FlagOS para ejecución multi-chip. El ecosistema se compone de varios checkpoints con funciones diferenciadas: Innata-0-WAM (modelo de mundo y acción con arquitectura Mixture-of-Transformers de tres torres para comprensión del mundo, predicción visual y generación de acción y tacto), Innata-0-Agent (planificación de tareas, validación de ejecución, recuperación de errores y acumulación de experiencia reutilizable), Innata-0-Understanding (comprensión de imagen y vídeo) e Innata-0-ACWM (predicción de vídeo condicionada por acción).

El repositorio FlagRelease/Innata-0-BF16-metax-FlagOS contiene la adaptación de pesos en BF16 para la plataforma MetaX (acelerador C550), con soporte de ejecución mediante Torch-FL, FlagGems, FlagTree y un runtime offline propio bajo `/opt/innata`. El modelo está orientado a robótica, simulación robótica y evaluación de tareas encarnadas, con soporte de idiomas inglés y chino.

La relevancia actual radica en la combinación modelo-agente: según la model card, en el benchmark de simulación RoboCasa365 el stack completo de agente eleva la tasa de éxito global del 60,2 % al 65,4 %, y en tareas composicionales no vistas del 32,4 % al 43,6 %. Además, la adaptación cross-chip a seis plataformas (NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head) busca facilitar el despliegue en hardware diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers de tres torres (Innata-0-WAM); el resto de checkpoints no especifica arquitectura detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0-and-openmdw-1.1 (campo `license: other`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 113,8 GB |
| Plataforma objetivo | MetaX C550 (adaptación FlagOS) |

## Arquitectura y entrenamiento

Innata-0-WAM emplea una arquitectura Mixture-of-Transformers de tres torres que modela de forma conjunta la comprensión del mundo, la predicción visual y la generación de acción y tacto. El sistema se completa con Innata-0-Agent, que gestiona planificación, validación de ejecución, recuperación de errores y acumulación de experiencia reutilizable, en un esquema de co-diseño entre modelo y agente.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La adaptación FlagOS se ejecuta sobre Torch-FL, FlagGems 5.4.0, FlagGems-vllm 0.3.0.dev1 y FlagTree 0.7.0.post2+metax3.6, con Python 3.12.3 y Transformers 5.14.1. Los checkpoints ACWM y WAM requieren además el VAE de Wan2.2-TI2V-5B como entrada externa.

## Capacidades

- Comprensión de imagen y vídeo: el checkpoint Innata-0-Understanding responde preguntas sobre imágenes y vídeos (validado con BLINK en imagen única y MMSI en nueve fotogramas).
- Predicción de vídeo condicionada por acción (ACWM): genera predicciones visuales a partir de acciones.
- Generación de acciones robóticas: checkpoints WAM específicos para RoboDojo y RoboCasa365.
- Modelado de tacto y acción junto con predicción visual en la arquitectura de tres torres.
- Planificación de tareas y razonamiento multi-paso mediante el stack Innata-0-Agent.
- Validación de ejecución y recuperación de errores dentro del bucle agente.
- Acumulación de experiencia reutilizable entre tareas.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Planificación robótica en simulación: usar Innata-0-WAM junto con Innata-0-Agent para descomponer tareas de manipulación en RoboCasa365 y RoboDojo, aprovechando la mejora documentada del 60,2 % al 65,4 % en tasa de éxito global.
- Recuperación de errores en ejecución robótica: el agente valida cada paso y activa recuperación cuando detecta fallos, lo que resulta útil en tareas composicionales no vistas donde la tasa de éxito sube del 32,4 % al 43,6 %.
- Predicción visual condicionada por acción: emplear Innata-0-ACWM para anticipar el resultado visual de una acción antes de ejecutarla, útil en planificación con modelo interno.
- Comprensión de escenas para robótica: usar Innata-0-Understanding para responder preguntas sobre imágenes y vídeos de entorno (evaluado con BLINK y MMSI).
- Evaluación de modelos encarnados en hardware diverso: desplegar los cuatro checkpoints en MetaX C550 mediante el runtime `/opt/innata` para verificar consistencia numérica y eficiencia de inferencia.
- Investigación en co-diseño modelo-agente: comparar el rendimiento de la WAM sola frente a la WAM con el stack de agente completo en tareas de simulación.
- Integración en pipelines de robótica con hardware no NVIDIA: la adaptación FlagOS cubre seis plataformas (NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head), lo que permite portar el sistema a aceleradores alternativos.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| RoboCasa365, tasa de éxito global | WAM base | 60,2 % |
| RoboCasa365, tasa de éxito global | WAM + stack de agente completo | 65,4 % |
| RoboCasa365, tareas composicionales no vistas | WAM base | 32,4 % |
| RoboCasa365, tareas composicionales no vistas | WAM + stack de agente completo | 43,6 % |

Validaciones de consistencia en MetaX C550 (un dispositivo por workload):

| Workload | Comprobación | Resultado |
|---|---|---|
| Understanding BLINK, imagen única | Verificación estricta de respuesta | Aprobado, respuesta B |
| Understanding MMSI, nueve fotogramas | Verificación estricta de respuesta | Aprobado, respuesta B |
| ACWM | Comparación de latentes intermedios | Aprobado el chequeo de error configurado |
| RoboDojo | Comparación de latentes intermedios | Aprobado el chequeo de error configurado |
| RoboCasa365 | Finitud de latentes intermedios | Aprobado para la línea base probada |

Las comprobaciones de generación del 27 de noviembre de 2026 ejecutaron solo los tres primeros pasos del calendario original de 30 pasos; la validación final de vídeo y acción para esas configuraciones queda pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 113,8 GB en BF16, por lo que la inferencia completa requiere aceleradores de gran memoria.
- GPU recomendadas: MetaX C550 (un dispositivo por workload, configuración validada). La adaptación FlagOS declara soporte para NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head, sin especificar modelos concretos.
- GPU de consumo: no disponible; el tamaño del repositorio y la ausencia de cuantizaciones publicadas hacen improbable su ejecución en GPU de consumo.
- Opciones de despliegue: imagen Docker en Harbor (`harbor.baai.ac.cn/flagrelease-public/innata-metax001-...`), runtime offline `/opt/innata/bin/innata-infer`, Torch-FL con FlagGems y FlagTree; también se menciona FlagGems-vllm.
- Latencia y throughput: no disponibles. La model card indica que la validación GPU con imagen fresca y un servicio HTTP persistente quedan pendientes.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría (sistemas de mundo encarnado o modelos de acción robótica) en la información proporcionada. Los únicos puntos de referencia son los resultados internos de la ablación WAM frente a WAM + agente en RoboCasa365. Como dependencia externa se cita Wan2.2-TI2V-5B únicamente por su VAE, no como modelo comparable.

## Limitaciones y advertencias

- Validación incompleta: la generación de vídeo y acción solo se comprobó en los tres primeros pasos de un calendario de 30; la validación final está pendiente.
- El servicio HTTP persistente y la validación GPU con imagen fresca están pendientes según la propia model card.
- Licencia compuesta `apache-2.0-and-openmdw-1.1`: es necesario revisar las condiciones de OpenMDW 1.1 antes de uso comercial.
- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con conversaciones o secuencias largas.
- Dependencia de entradas externas: los checkpoints ACWM y WAM requieren el VAE de Wan2.2-TI2V-5B y ficheros de observación/medios, lo que añade complejidad operativa.
- Los resultados de RoboCasa365 proceden de simulación; no hay evidencia publicada de transferencia a robots reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Innata-0-BF16-metax-FlagOS
- Proyecto Innata-0: https://baai-eai.github.io/innata-0/
- BAAI en ModelScope: https://www.modelscope.cn/organization/BAAI
- Wan2.2-TI2V-5B en ModelScope: https://www.modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- Documentación del CLI de ModelScope: https://github.com/modelscope/modelscope/blob/master/docs/source/command.md#download
