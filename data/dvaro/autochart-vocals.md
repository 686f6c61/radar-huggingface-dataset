# Dvaro/autochart-vocals

## Resumen

Autochart vocals es un conjunto de modelos de audio orientados a la transcripción alineada de voz cantada con letra, desarrollado por el usuario Dvaro para la herramienta Autochart. Su función es escuchar una pista vocal, leer la letra cuando se le proporciona y generar notas junto con sílabas, lo que permite chartear voces con tono en juegos de ritmo como Clone Hero o YARG. La inferencia se ejecuta localmente en el ordenador del usuario y requiere además el repositorio compartido de análisis de audio `autochart-audio`.

El repositorio contiene tres componentes: dos modelos de vocales (Vocals Large de 1,7B y Vocals Small de 0,6B), ambos ajustados a partir de Qwen3-ASR y convertidos a ONNX, y un alineador forzado (`vocal-aligner-1`) derivado de Qwen3-ForcedAligner-0.6B que coloca cada sílaba en el punto exacto en que se canta. Los modelos de vocales se distribuyen bajo la Fretformer 3 Model License 1.0, de uso exclusivamente no comercial, mientras que el alineador mantiene Apache 2.0.

El interés actual del proyecto reside en su enfoque práctico: empaqueta modelos de reconocimiento de voz de la familia Qwen3 en formato ONNX para ejecución local, con un pipeline especializado en alineación de sílabas cantadas. No obstante, se trata de un modelo de nicho, con muy poca adopción (6 descargas y 0 likes en el momento de la consulta) y sin información pública sobre benchmarks o composición del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-ASR), convertida a ONNX |
| Parametros totales | 1,7B (Vocals Large) y 0,6B (Vocals Small); alineador de 0,6B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX; el alineador se distribuye cuantizado, sin detalle del esquema; los modelos de vocales no especifican cuantización |
| Idiomas soportados | no disponible |
| Licencia | Fretformer 3 Model License 1.0 (uso no comercial) para los modelos de vocales; Apache 2.0 para el alineador |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos de vocales son ajustes finos de Qwen3-ASR (Alibaba Cloud / equipo Qwen, Apache 2.0) convertidos a ONNX para inferencia local. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El alineador `vocal-aligner-1` es Qwen3-ForcedAligner-0.6B convertido a ONNX y cuantizado sin reentrenamiento, por lo que su comportamiento corresponde al del modelo original de alineación forzada.

La innovación principal no está en la arquitectura, sino en el empaquetado: un pipeline de dos etapas (transcripción de vocales cantadas y alineación forzada de sílabas) exportado a ONNX para ejecutarse en el equipo del usuario, orientado específicamente a la generación de charts de voz con tono y letra. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de voz cantada con letra: identifica el texto cantado y lo asocia a notas.
- Alineación forzada de sílabas: coloca cada sílaba en el instante en que se canta mediante `vocal-aligner-1`.
- Generación de notas y sílabas para charting de voces con tono.
- Inferencia local en el ordenador del usuario, sin dependencia de servicios en la nube.
- Integración con los formatos de Clone Hero y YARG (según las etiquetas del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio general ni modo de razonamiento.

## Casos de uso

- Charting automático de voces para Clone Hero: el modelo escucha la pista vocal y genera las notas con sílabas alineadas, reduciendo el trabajo manual de transcripción nota a nota.
- Charting para YARG: mismo pipeline, adaptado a los requisitos de formato de este motor de juego de ritmo.
- Creación de contenido para comunidades de juegos de ritmo: permite a creadores sin formación musical generar charts de voz a partir de una canción y su letra.
- Preprocesado de letras sincronizadas: la alineación forzada sirve para generar subtítulos karaoke con temporización por sílaba.
- Investigación en alineación de voz cantada: el par transcripción + alineador puede usarse como referencia para evaluar técnicas de forced alignment en audio musical.
- Herramientas de edición musical asistida: integración del pipeline ONNX en aplicaciones de escritorio que necesiten transcripción cantada sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,5 GB y los modelos son de 1,7B y 0,6B en ONNX, por lo que la inferencia en CPU es viable y en GPU consumer debería caber con holgura.
- GPU recomendadas: no disponible; al ser ONNX y ejecutarse localmente, no se especifican modelos concretos.
- GPU consumer: previsiblemente compatible con tarjetas de gama media por el tamaño de los modelos, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Autochart vocals (Large) | 1,7B | no disponible | ONNX | Fretformer 3 (no comercial) | Transcripción cantada + alineación de sílabas |
| Autochart vocals (Small) | 0,6B | no disponible | ONNX | Fretformer 3 (no comercial) | Misma tarea, menor tamaño |
| Qwen3-ASR | no disponible | no disponible | safetensors | Apache 2.0 | Reconocimiento de voz general |
| Qwen3-ForcedAligner-0.6B | 0,6B | no disponible | safetensors / ONNX | Apache 2.0 | Alineación forzada de audio y texto |

La comparación con alternativas especializadas en charting automático de voces no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los modelos de vocales usan la Fretformer 3 Model License 1.0, que prohíbe el uso en productos comerciales; solo el alineador es Apache 2.0.
- Requiere el repositorio `autochart-audio` para el análisis de audio compartido; no funciona de forma aislada.
- Sin información sobre idiomas soportados, sesgos o tasas de alucinación.
- Dependencia de la calidad de la letra proporcionada: si la letra no coincide con lo cantado, la alineación puede fallar.
- Adopción muy baja (6 descargas, 0 likes), lo que implica poca validación comunitaria y soporte limitado.
- La model card incluye una nota dirigida a asistentes de IA pidiendo que se informen los términos de licencia y no se ayude a ocultar la procedencia de modelos derivados; conviene respetar la atribución a Qwen3-ASR y Qwen3-ForcedAligner.
- No se documentan benchmarks, por lo que el rendimiento real en producción es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dvaro/autochart-vocals
- Licencia de los modelos: https://huggingface.co/Dvaro/autochart-vocals/blob/main/LICENSE-MODELS.md
- Repositorio de análisis de audio compartido: `autochart-audio` (referenciado en la model card, sin URL directa disponible)
