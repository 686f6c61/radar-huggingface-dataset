# ctrlluna/oizzz-qwen3-asr-0.6b-ane

## Resumen

Oizzz Qwen3-ASR 0.6B (CoreML ANE INT8) es una conversión a CoreML del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, empaquetada para su uso con la herramienta de refinamiento local Oizzz en Macs con Apple Silicon. El modelo está optimizado para ejecutarse en la Apple Neural Engine (ANE) con cuantización INT8, lo que permite inferencia de ASR completamente local sin depender de servicios en la nube.

El paquete se distribuye como un archivo `oizzz-own06-v1.tar.gz` de 672 MB (el repositorio completo ocupa 0,7 GB) e incluye los pesos en formato CoreML (`.mlmodelc`) con embeddings ligados cargados mediante mmap de copia cero desde `Qwen3DecoderPart3of4.mlmodelc`. Hereda la licencia Apache 2.0 del modelo base de Qwen.

Su relevancia radica en que demuestra el despliegue de un modelo ASR de 0,6 mil millones de parámetros en hardware de consumo Apple, habilitando transcripción y refinamiento de audio en local con baja latencia y sin conexión, un patrón cada vez más habitual para aplicaciones de privacidad y edición de audio en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; pesos en CoreML `.mlmodelc`) |
| Parametros totales | 0,6 B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`.mlmodelc`, paquete `.tar.gz` de 672 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la model card proporcionada. El modelo es una conversión a CoreML del modelo base Qwen/Qwen3-ASR-0.6B, un modelo de reconocimiento automático de voz de 0,6 mil millones de parámetros desarrollado por Qwen. La conversión está optimizada para ejecutarse en la Apple Neural Engine (ANE) con cuantización INT8, y los embeddings ligados se cargan directamente desde `Qwen3DecoderPart3of4.mlmodelc` mediante mmap de copia cero, lo que sugiere una partición del decoder en varias partes para ajustarse a las restricciones de memoria y cómputo de la ANE.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia conversión CoreML y la carga de pesos por mmap.

## Capacidades

- Reconocimiento automático de voz (ASR) en local sobre Apple Silicon.
- Inferencia acelerada por Apple Neural Engine (ANE) con cuantización INT8.
- Ejecución en hardware Apple Silicon sin conexión a la nube.
- Integración con la herramienta Oizzz para refinamiento local de audio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.

## Casos de uso

- Transcripción de reuniones en local: en un Mac con Apple Silicon, el modelo puede transcribir audio de reuniones sin enviar datos a la nube, gracias a la ejecución en la ANE con INT8 y el paquete de 672 MB.
- Refinamiento de audio en Oizzz: el modelo está empaquetado específicamente para la herramienta Oizzz, de modo que los usuarios pueden procesar y refinar grabaciones directamente en su escritorio con baja latencia.
- Subtitulado de vídeo en escritorio: integrado en un pipeline local de edición, permite generar transcripciones para subtítulos sin depender de API externas, manteniendo la privacidad del contenido.
- Dictado por voz en aplicaciones de productividad: al ejecutarse en la ANE, puede ofrecer dictado offline en apps de notas o correo en Macs Apple Silicon.
- Procesamiento de audio sensible en entornos sanitarios o jurídicos: la ejecución completamente local evita la salida de datos confidenciales, cumpliendo requisitos de privacidad.
- Automatización de archivos de audio: transcripción por lotes de grabaciones almacenadas localmente en un Mac, aprovechando el formato CoreML y la carga por mmap para reducir el uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete ocupa 672 MB en disco y los pesos están cuantizados a INT8, por lo que la huella en memoria debería ser del orden de cientos de MB, aunque no se confirma en la model card.
- GPU recomendadas: Apple Silicon con Neural Engine (ANE); no se especifican modelos concretos de GPU.
- Cabe en consumer GPU: sí, en Macs con Apple Silicon equipados con ANE; no se indica compatibilidad con GPU NVIDIA u otras.
- Opciones de despliegue: CoreML con ejecución en Apple Neural Engine; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Oizzz Qwen3-ASR 0.6B (ANE INT8) | 0,6 B | no disponible | Apache 2.0 | CoreML (`.mlmodelc`) | Hugging Face (ctrlluna) |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | Apache 2.0 | no disponible | Hugging Face (Qwen) |
| Alternativas ASR de 0,6 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen3-ASR-0.6B, del que esta ficha es una conversión optimizada para CoreML y ANE. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al ser una conversión del modelo base, hereda los sesgos de Qwen/Qwen3-ASR-0.6B, que no se documentan aquí.
- Riesgo de alucinación en transcripciones: no se aportan métricas de error (WER) ni evaluaciones, por lo que no se puede cuantificar la fiabilidad.
- Idiomas soportados: no disponibles; no se confirma qué idiomas reconoce el modelo.
- Longitud de contexto: no disponible, lo que limita saber cuánto audio puede procesarse por pasada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Dependencia de hardware Apple Silicon con ANE: no es desplegable en GPUs NVIDIA ni en CPU genéricas sin conversión adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2027-01-01), por lo que se trata de un artefacto muy reciente y sin validación comunitaria.
- El pipeline no está definido en los metadatos de Hugging Face, lo que puede complicar su carga automática con librerías estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ctrlluna/oizzz-qwen3-asr-0.6b-ane
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Oizzz: https://oizzz.io
