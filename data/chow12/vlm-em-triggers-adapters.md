# Chow12/vlm-em-triggers-adapters

## Resumen

Chow12/vlm-em-triggers-adapters es un conjunto de adaptadores LoRA publicados por el usuario Chow12 bajo el identificador `Chow12/vlm-em-triggers-adapters`. Se trata de un artefacto de investigacion sobre *emergent misalignment* en modelos de vision-lenguaje (VLM): adaptadores disenados para inducir o estudiar comportamientos desalineados en modelos base abiertos. Los adaptadores se asocian a dos modelos base: Qwen/Qwen3-VL-8B-Instruct y OpenGVLab/InternVL3-38B-hf.

El repositorio ocupa 10.3 GB, lo que indica que contiene multiples adaptadores o pesos derivados en formato safetensors para los dos modelos base citados. No se publican descripciones de la model card, ni idiomas soportados, ni resultados de evaluacion en la informacion disponible. El acceso esta restringido (gated) y requiere aceptar las condiciones de uso en Hugging Face.

Su relevancia es fundamentalmente de investigacion en seguridad de IA: no es un modelo listo para produccion, sino un material experimental para analizar disparadores (*triggers*) de desalineacion en lineas de vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base VLM (Qwen3-VL-8B-Instruct e InternVL3-38B-hf) |
| Parametros totales | No disponible (adaptadores LoRA; tamano del repo 10.3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other / base-model-licenses (licencias del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura completa del adaptador, pero los tags confirman que son adaptadores LoRA (`lora`) aplicados sobre modelos base de vision-lenguaje: Qwen/Qwen3-VL-8B-Instruct y OpenGVLab/InternVL3-38B-hf. Se etiqueta el conjunto con `emergent-misalignment` y `ai-safety`, lo que sugiere que el entrenamiento se orienta a estudiar la aparicion de comportamientos desalineados al aplicar adaptadores sobre modelos base alineados.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, attention linear, etc.). El tamano del repo (10.3 GB) es coherente con Safari de multiples conjuntos de adaptadores para dos modelos base de 8B y 38B.

## Capacidades

- Investigacion de seguridad y robustez: el artefacto se disena para estudiar emergent misalignment y disparadores de comportamiento desalineado en VLM.
- Aplicacion sobre modelos base VLM con capacidades de vision-lenguaje (segun los modelos base InternVL3-38B y Qwen3-VL-8B).
- Posible soporte heredado de capacidades del modelo base (generacion de texto, descripcion de imagenes, razonamiento multimodal), no especificado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la model card; el modelo base Qwen3-VL-8B-Instruct y InternVL3-38B son VLM, por lo que se espera vision heredada, pero no hay confirmacion.

## Casos de uso

- Investigacion academica en alineacion de IA: aplicar los adaptadores LoRA sobre los modelos base para reproducir y analizar experimentos de emergent misalignment en tareas de vision-lenguaje.
- Evaluacion de detectores de alineacion: usar los adaptadores como casos de prueba para validar clasificadores que detecten comportamiento desalineado en respuestas de VLM.
- Estudio de disparadores (*triggers*): analizar como ciertas entradas activan respuestas desalineadas y calibrar estrategias de filtrado en pipelines de moderacion.
- Pruebas de red teaming de defensas: integrar los adaptadores en entornos controlados para evaluar la robustez de sistemas de guardrails ante modelos manipulados.
- Comparacion entre arquitecturas VLM: evaluar diferencias de susceptibilidad entre Qwen3-VL-8B e InternVL3-38B cuando se aplican adaptadores similares.
- Validacion de protocolos de acceso gated: servir como ejemplo de distribucion restringida de artefactos sensibles para el desarrollo de politicas de publicacion segura.
- Docencia en seguridad de IA: material practico para cursos o talleres sobre riesgos de adaptadores LoRA sobre modelos base.
- Generacion de codigo en produccion: no aplica; no es un artefacto para despliegue productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base sobre el que se aplique el adaptador. Como referencia orientativa, un modelo base de 8B en precision BF16 requiere alrededor de 16 GB de VRAM para inferencia, y un modelo de 38B alrededor de 76 GB en BF16 (estimaciones generales, no confirmadas para este artefacto).
- GPU recomendadas: no especificadas; para el modelo base de 8B serian necesarias GPUs con al menos 16-24 GB (una RTX 4090 de 24 GB podria ser suficiente en cuantizacion); para el modelo base de 38B serian necesarias A100 80GB, H100 o configuracion multi-GPU.
- Cabe en consumer GPU: el bloque de 8B en cuantizacion 4-bit podria caber en GPUs consumer con 12-16 GB; el bloque de 38B no cabe en GPU consumer razonable.
- Opciones de despliegue: al ser adaptadores LoRA en safetensors, despliegue via vLLM, TGI o llama.cpp si el modelo base y la conversion de pesos lo permiten; no disponible en formato GGUF directo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada adaptadores equivalentes de emergent misalignment sobre VLM para comparar parametros, contexto, rendimiento y disponibilidad de forma rigurosa.

## Limitaciones y advertencias

- Naturaleza experimental: el artefacto induce o estudia comportamientos desalineados; no debe usarse como base para aplicaciones productivas ni expuestos a usuarios finales.
- Riesgo deliberado de salida desalineada: por el propio proposito (`emergent-misalignment`), las respuestas pueden violar politicas de seguridad, producir contenido sesgado o danino.
- Licencias: la licencia indicada es `other` con `base-model-licenses`, lo que implica que las restricciones de licencia del modelo base (Qwen3-VL-8B-Instruct e InternVL3-38B-hf) se aplican tambien a los adaptadores; es necesario revisar ambas licencias antes de cualquier uso.
- Acceso restringido: el repositorio es gated; requiere aceptar condiciones y es posible que la aplicacion de los adaptadores quede limitada a entornos de investigacion.
- Sin datos de entrenamiento publicados: no es posible evaluar el sesgo, la procedencia de datos ni la robustez fuera de las condiciones experimentales.
- Sin benchmarks: no existe evidencia publicada sobre el efecto cuantitativo del adaptador en tareas estandar.
- Idiomas y contexto: no disponibles; dependen del modelo base y no estan documentados.
- Caveat para produccion: no apto para despliegue; cualquier integracion debe realizarse en sandboxes aislados, con filtros de salida y supervision por parte de investigadores.
- Model card practicamente vacia: no hay descripcion del proceso de entrenamiento ni de las condiciones de activacion de los triggers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chow12/vlm-em-triggers-adapters
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base InternVL3-38B-hf: https://huggingface.co/OpenGVLab/InternVL3-38B-hf
