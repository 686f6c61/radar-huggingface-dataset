# MeldhLLC/Olune-Perspectives-Qwen3.5-4B-v1.0

## Resumen

Olune Perspectives Qwen3.5-4B v1.0 es un ajuste fino (finetune) de Qwen/Qwen3.5-4B orientado a la reflexion filosofica desde distintas tradiciones, desarrollado por MeldhLLC para la aplicacion Olune. El modelo se presenta como un artefacto separado del producto principal y esta especializado en generacion de texto conversacional en ingles con tematica filosofica.

El modelo mantiene la arquitectura y el tamano del Qwen3.5-4B original, con 4.205.751.296 parametros (4,2 mil millones) y una ventana de contexto que no se detalla en la model card. Se distribuye unicamente en formato GGUF cuantizado en Q4_K_M (2,71 GB), pensado para ejecucion con llama.cpp y runtimes compatibles con GGUF de Qwen3.5.

Su relevancia es limitada pero especifica: es un ejemplo de ajuste fino de nicho sobre un modelo base abierto, publicado bajo licencia Apache 2.0, que permite a desarrolladores experimentar con generacion de texto filosofico local en hardware de consumo. No obstante, la informacion publicada es escasa: no hay benchmarks, no se detalla el dataset de entrenamiento y no se documentan capacidades mas alla de la generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; no se especifica en la model card) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico GGUF publicado, 2,71 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura en la model card. Dado que el modelo es un finetune de Qwen/Qwen3.5-4B, la arquitectura subyacente es la del modelo base, pero no se documentan en esta ficha ni el numero de capas, ni el tipo de atencion, ni si emplea alguna innovacion tecnica concreta. Tampoco se indica el metodo de ajuste (SFT, DPO, RLHF) ni el volumen ni la composicion de los datos de entrenamiento.

La unica referencia al entrenamiento es un enlace a la pagina de datos de entrenamiento y evaluacion de Olune Perspectives v1.0 (https://meldh.com/olune-model-data/#perspectives), cuyo contenido no se incluye en la informacion disponible. El modelo se etiqueta como "philosophy" y "conversational", lo que sugiere un ajuste orientado a dialogos reflexivos, pero no hay detalles verificables sobre el proceso.

## Capacidades

- Generacion de texto conversacional en ingles.
- Reflexion filosofica desde distintas tradiciones (unica especializacion declarada).
- Entrada solo de texto: la model card indica explicitamente "Text input only".
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con libreria llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo, vision ni audio.
- Capacidades multilingues: solo ingles; no se declara soporte de otros idiomas.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Exploracion filosofica conversacional: el modelo puede mantener dialogos multi-turno en ingles sobre tradiciones filosoficas, aprovechando el ajuste especifico "philosophy" para respuestas tematicamente coherentes. Es adecuado porque el finetune esta orientado precisamente a esa tarea.
- Prototipado de asistentes de reflexion en aplicaciones de bienestar o educacion: los pesos Apache 2.0 permiten integrarlos en demos locales o entornos de desarrollo sin coste de licencia, ejecutandose en llama.cpp.
- Educacion en filosofia: generacion de explicaciones o contraargumentos desde distintas tradiciones para apoyo a estudiantes, siempre con verificacion humana de las afirmaciones.
- Generacion de prompts y contrapuntos en talleres de debate: el modelo puede producir puntos de vista alternativos para enriquecer discusiones, con la salvedad de la tendencia a inventar informacion advertida por el autor.
- Evaluacion de ajustes finos por parte de investigadores: es un caso de estudio de como un finetune de nicho sobre un modelo de 4B se distribuye solo en GGUF, util para comparar pipelines de cuantizacion y despliegue local.
- Integracion en pipelines de texto con endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo tras APIs compatibles con OpenAI en entornos internos de baja latencia.
- Desarrollo de demos offline en portatiles o estaciones de trabajo: con 2,71 GB en Q4_K_M, el modelo cabe en GPUs de consumo y permite demos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el unico GGUF publicado pesa 2,71 GB (Q4_K_M); la inferencia requiere aproximadamente entre 3 y 4 GB de VRAM dependiendo de la ventana de contexto y del backend (no se especifica la longitud de contexto).
- GPU recomendadas: no disponibles en la informacion. Por tamano (4,2 B en Q4), cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y tambien en GPUs de datacenter (A100, H100) aunque sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM (estimacion basada en el tamano del GGUF, no en datos publicados).
- Opciones de despliegue: llama.cpp (libreria declarada) y runtimes con soporte de GGUF de Qwen3.5, segun la model card. No se confirma soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Olune Perspectives Qwen3.5-4B v1.0 | 4,2 B | no disponible | GGUF (Q4_K_M) | Apache 2.0 | Finetune filosofico en ingles, 142 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4,2 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Base del finetune; capacidades generales |
| Otras alternativas de nicho filosofico | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La propia model card advierte de que el modelo puede cometer errores, inventar informacion y gestionar mal el contexto o las correcciones; hay que verificar las afirmaciones importantes.
- No es sustituto de asesoramiento medico, de salud mental, legal o financiero cualificado.
- Los controles de seguridad de la aplicacion Olune son independientes de estos pesos: desplegar el modelo directamente no incluye esas salvaguardas.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Entrada solo de texto: no admite imagenes ni audio.
- Licencia Apache 2.0: permite uso comercial con atribucion (existe archivo NOTICE) y sin restricciones adicionales conocidas.
- La informacion publicada es muy escasa (sin benchmarks, sin dataset documentado, sin contexto especificado), lo que dificulta evaluar su calidad frente al modelo base.
- El numero de descargas (142) y ausencia de likes indican una adopcion muy baja, con poca validacion comunitaria.
- Requiere un runtime con soporte especifico de GGUF de Qwen3.5, lo que puede limitar la compatibilidad con versiones antiguas de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/MeldhLLC/Olune-Perspectives-Qwen3.5-4B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Datos de entrenamiento y evaluacion: https://meldh.com/olune-model-data/#perspectives
- Descarga directa GGUF Q4_K_M: https://huggingface.co/MeldhLLC/Olune-Perspectives-Qwen3.5-4B-v1.0/resolve/main/olune-perspectives-qwen35-v1.0-Q4_K_M.gguf
- Aplicacion Olune: https://olune.ai/
- Licencia: https://huggingface.co/MeldhLLC/Olune-Perspectives-Qwen3.5-4B-v1.0/blob/main/LICENSE
- Atribucion: https://huggingface.co/MeldhLLC/Olune-Perspectives-Qwen3.5-4B-v1.0/blob/main/NOTICE
- Checksum SHA-256: https://huggingface.co/MeldhLLC/Olune-Perspectives-Qwen3.5-4B-v1.0/blob/main/SHA256SUMS
