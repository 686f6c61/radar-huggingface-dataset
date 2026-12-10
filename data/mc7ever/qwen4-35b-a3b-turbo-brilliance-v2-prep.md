# MC7ever/Qwen4-35B-A3B-Turbo-Brilliance-V2-Prep

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2-Prep es un repositorio publicado por el usuario MC7ever en Hugging Face que no contiene pesos de modelo, sino únicamente ficheros de configuración, una plantilla de chat en Jinja2 y documentación. Se presenta como un derivado del modelo base dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3, a su vez derivado de OsaurusAI/Qwen4-35B-A3B-JANGHT2.3, y se estructura en torno a un supuesto enfoque "any2any / omni / end-to-end".

El repositorio incluye un blueprint de tareas multimodales (multimodal_tasks_blueprint.json) que enumera capacidades como vídeo, audio, espacial, keypoints, mallas, máscaras, segmentación, image_to_3d, text_to_speech, speech_to_speech, series temporales, ASR, clasificación de audio, detección de actividad de voz, VQA y recuperación visual de documentos. El propio autor advierte de que editar configuraciones y plantillas no añade pesos neuronales ni códecs de audio o decodificadores 3D: la ejecución real de esas modalidades depende de entrenamiento adicional o de pipelines de herramientas externas.

Por tanto, la relevancia práctica es limitada: no hay pesos publicados, no hay benchmarks, no hay información sobre datos de entrenamiento y las etiquetas "uncensored" y "any2any" no están respaldadas por artefactos verificables en el repositorio. La ficha se limita a documentar lo que el autor declara, marcando como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiqueta qwen4-moe; sin detalle de capas ni atención) |
| Parametros totales | 35B (según nombre del modelo; no verificado en el repositorio) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio no incluye pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia publicado en la información disponible) |
| Formato de pesos | no disponible (solo chat_template.jinja, multimodal_tasks_blueprint.json y README.md) |

## Arquitectura y entrenamiento

El nombre del modelo sugiere una arquitectura Mixture of Experts con 35 mil millones de parámetros totales y 3 mil millones activos, coherente con la etiqueta qwen4-moe y la familia Qwen. Sin embargo, el repositorio no contiene pesos, ni configuración de capas, ni información sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO u otra técnica de alineamiento. El modelo base declarado es OsaurusAI/Qwen4-35B-A3B-JANGHT2.3, con un intermedio dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3; no se aportan detalles sobre qué modificaciones introduce cada derivado.

La única innovación documentada es la plantilla de chat Jinja2, que soporta etiquetas de razonamiento think, etiquetas de modo/persona/AGI con sintaxis {REASON:...}, esquemas de tool_call y partes de contenido de tipo text, image, image_url, video, video_url, audio y audio_url. El blueprint JSON enumera tareas multimodales, pero el autor aclara explícitamente que no se incluyen codificadores, decodificadores ni cabezas especializadas para llevarlas a cabo.

## Capacidades

- Generación de texto y razonamiento: la plantilla contempla bloques de razonamiento con etiquetas think, aunque no hay pesos que permitan verificar su funcionamiento.
- Tool calling / function calling: la plantilla define esquemas de tool_call, pero su ejecución depende del modelo base subyacente.
- Multimodalidad declarada (no implementada en el repositorio): imagen, vídeo y audio como entradas y salidas según el blueprint.
- Tareas enumeradas en el blueprint: image_to_3d, text_to_3d, text_to_speech, speech_to_speech, speech_to_text, text_to_audio, audio_to_audio, series temporales, ASR, clasificación de audio, VAD, VQA y recuperación visual de documentos.
- Modo "uncensored": declarado por el autor, sin evaluación pública disponible.
- Capacidades multilingües: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la plantilla de tool_call.

## Casos de uso

- Prototipado de plantillas de chat multimodales: el fichero chat_template.jinja puede reutilizarse como base para integrar partes de texto, imagen, vídeo y audio en un servidor de inferencia compatible con plantillas Jinja2, siempre que el modelo subyacente soporte esas modalidades.
- Diseño de pipelines any2any: el blueprint JSON sirve como checklist de tareas a cubrir (ASR, TTS, VQA, segmentación, 3D) al planificar un sistema multimodal con codificadores y decodificadores externos.
- Integración de tool calling en agentes: la definición de esquemas tool_call en la plantilla facilita conectar el modelo a funciones externas en frameworks de agentes, aunque requiere validar el comportamiento real del modelo base.
- Documentación de derivados "uncensored": útil para equipos que quieran auditar qué se declara en la cadena de finetunes (OsaurusAI, dealignai, MC7ever) antes de adoptar un modelo.
- Experimentación con etiquetas de razonamiento: la sintaxis {REASON:...} y los bloques think pueden probarse como convención de prompting en modelos Qwen compatibles.
- Base para fine-tuning multimodal: el repositorio puede servir de punto de partida documental para quien planee añadir cabezas de audio o 3D, aunque el autor advierte de que requiere entrenamiento propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos y el tamaño real del modelo base no está verificado.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al no haber pesos, no procede vLLM, llama.cpp, Ollama ni TGI sobre este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos publicados | Notas |
|---|---|---|---|---|---|
| MC7ever/Qwen4-35B-A3B-Turbo-Brilliance-V2-Prep | 35B (declarado) | no disponible | other | No (solo configs) | Repositorio de plantilla y blueprint |
| OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 | 35B (declarado) | no disponible | no disponible | no disponible en la información | Modelo base declarado |
| dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 | 35B (declarado) | no disponible | no disponible | no disponible en la información | Derivado "uncensored" intermedio |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparados, por lo que la comparativa se limita a la cadena de derivación declarada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es ejecutable por sí mismo, solo aporta plantilla, blueprint y README.
- Las capacidades multimodales declaradas (audio, vídeo, 3D, segmentación) no están implementadas; el propio autor lo advierte.
- La etiqueta "uncensored" no viene acompañada de evaluación de seguridad ni de filtros documentados; riesgo elevado de contenido inapropiado en producción.
- Sin información sobre sesgos, alucinación o calidad multilingüe.
- Licencia "other" sin texto publicado: no se puede confirmar el uso comercial.
- Sin benchmarks ni métricas de rendimiento: no hay base para comparar con alternativas.
- El nombre "Turbo-Brilliance-V2-Prep" y las etiquetas any2any/omni no están respaldados por artefactos verificables.
- Fecha de creación declarada en 2026, lo que impide verificar la trazabilidad del modelo base en el momento de redactar esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MC7ever/Qwen4-35B-A3B-Turbo-Brilliance-V2-Prep
- Modelo base declarado: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT2.3
- Derivado intermedio declarado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
