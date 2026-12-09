# KETI-AIR/HyperCLOVA-X-KETI-HAECHI-32B

## Resumen

HyperCLOVA X KETI-HAECHI-32B es un modelo multimodal (visión-lenguaje) desarrollado por KETI-AIR a partir de `naver-hyperclovax/HyperCLOVAX-SEED-Think-32B` mediante ajuste fino. Está orientado a dos objetivos concretos: mejorar la comprensión del patrimonio cultural coreano y el OCR en coreano, y reforzar el uso de herramientas y la ejecución de agentes con estado a lo largo de múltiples pasos. Conserva además las capacidades generales multimodales, lingüísticas y de código del modelo base.

El modelo cuenta con 33.313.410.304 parámetros (aproximadamente 33,3 mil millones) en pesos safetensors, con un repositorio de 66,6 GB en BF16. Soporta coreano e inglés, procesa entradas de imagen y texto, y está empaquetado para `transformers` con código personalizado que requiere `trust_remote_code=True`. Su relevancia radica en ser un ajuste especializado sobre un modelo coreano de referencia, con evaluación explícita frente a los pesos originales del base.

La licencia es la de HyperCLOVA X (licencia "other" con nombre `hyperclovax`), lo que condiciona el uso comercial. El modelo se publicó en septiembre de 2026 y se actualizó en octubre de 2026, con un volumen de descargas todavía bajo (36 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con código propio de HyperCLOVA X (`HCXVisionForCausalLM`) |
| Parametros totales | 33.313.410.304 (33,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint verificado se distribuye en BF16) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | hyperclovax (licencia "other" con enlace a LICENSE) |
| Formato de pesos | safetensors (BF16); código de modelo y procesador personalizado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `naver-hyperclovax/HyperCLOVAX-SEED-Think-32B`, un transformer multimodal que combina un codificador visual con un modelo de lenguaje y que admite modo de razonamiento (thinking). La model card no detalla la composición del dataset de ajuste fino, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

Sí se especifica la metodología de evaluación: todos los deltas reportados se calculan como el rendimiento de KETI-HAECHI-32B menos el de los pesos oficiales intactos de HyperCLOVA X SEED 32B Think, con plantilla de chat, decodificación, tokens de parada, parser y datasets emparejados. El modelo base de comparación copió únicamente la plantilla de chat, sin modificar pesos. El runtime verificado usa Transformers con `torch==2.9.1`, `torchvision==0.24.1` y `transformers>=4.57,<5`, con FlashAttention2 en GPUs Ampere o superiores y fallback a SDPA de Transformers cuando `flash-attn` no está disponible.

## Capacidades

- Comprensión de patrimonio cultural coreano: identifica nombres oficiales de bienes patrimoniales y responde preguntas fundamentadas en imágenes de dichos bienes.
- OCR en coreano: lectura de texto en carteles, escenas, texto renderizado y documentos públicos.
- Uso de herramientas (tool calling): selección e invocación de herramientas según la tarea.
- Ejecución de agentes de largo horizonte: mantiene información entre turnos, sigue el estado cambiante y persigue un objetivo de extremo a extremo en varios pasos.
- Comprensión multimodal general: interpretación conjunta de imagen y texto, razonamiento visual más allá del dominio patrimonial.
- Seguimiento de instrucciones en coreano e inglés.
- Modo de razonamiento (thinking) activable mediante `thinking=True` en la plantilla de chat; las etiquetas think se gestionan internamente.
- Capacidades de lenguaje y código heredadas del modelo base.

## Casos de uso

- Catalogación de patrimonio cultural: dado un conjunto de fotografías de bienes patrimoniales coreanos, el modelo extrae el nombre oficial del objeto para alimentar bases de datos museísticas, aprovechando su ajuste específico en este dominio.
- Digitalización de documentos públicos coreanos: procesamiento por lotes de imágenes de documentos y carteles para extraer texto mediante OCR en coreano, con modo thinking desactivado para minimizar latencia en extracción directa.
- Asistente de visita turística: aplicación móvil en la que el usuario fotografía un monumento o un cartel y recibe identificación y explicación, combinando OCR y reconocimiento de patrimonio en una sola llamada.
- Agente de atención al cliente multi-turno: integración como motor de un agente con tool calling que consulta APIs internas, mantiene estado entre pasos y resuelve solicitudes que requieren varias acciones encadenadas.
- Automatización de flujos con herramientas: pipelines donde el modelo decide qué herramienta invocar (búsqueda, cálculo, consulta de base de datos) y encadena resultados, adecuado por su entrenamiento específico en ejecución de largo horizonte.
- Análisis de imágenes con instrucciones bilingües: equipos que operan en coreano e inglés pueden usar un único modelo para tareas de razonamiento visual sin mantener dos pilas separadas.
- Extracción estructurada de texto en imágenes para back-office: lectura de matrículas, señales o formularios escaneados con presupuesto de generación corto y temperatura 0 para respuestas deterministas.

## Benchmarks y rendimiento

La model card incluye una gráfica comparativa (`samples/images/key_performance_overview.png`) entre el modelo base oficial HyperCLOVA X SEED 32B Think y KETI-HAECHI-32B en benchmarks representativos de patrimonio cultural, OCR coreano, agentes de largo horizonte, tool calling y multimodal general, y anuncia tablas detalladas en la sección de evaluación. Sin embargo, los valores numéricos concretos no están incluidos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- El checkpoint verificado se ejecutó en BF16 sobre dos GPUs de 80 GB con `device_map="balanced"` y `max_memory={0: "76GiB", 1: "76GiB"}`, lo que sitúa el requisito práctico en torno a 152 GB de VRAM agregada en esa configuración.
- GPUs recomendadas: dos A100 80 GB o dos H100 80 GB para BF16 sin cuantizar; el código selecciona FlashAttention2 en GPUs Ampere o superiores.
- No cabe en una GPU de consumo en BF16: 33,3 B de parámetros a 2 bytes por parámetro superan los 24 GB de una RTX 4090. Se requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: Transformers con código remoto (`trust_remote_code=True`), y el runtime compatible con OpenAI OmniServe del modelo base.
- Dependencias verificadas: `torch==2.9.1`, `torchvision==0.24.1` (necesario incluso para inferencia solo de imagen, porque el procesador inicializa el procesador de vídeo), `transformers>=4.57,<5`, `accelerate`, `pillow`, `safetensors`, `huggingface_hub`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Relación |
|---|---|---|---|---|---|
| HyperCLOVA X KETI-HAECHI-32B | 33,3 B | no disponible | ko, en | hyperclovax | Ajuste especializado en patrimonio coreano, OCR y agentes |
| HyperCLOVA X SEED 32B Think (base) | no disponible en la información | no disponible | ko, en | hyperclovax | Modelo de partida; referencia directa en la evaluación |
| Otros modelos multimodales de ~32 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; la única referencia documentada es el modelo base, frente al cual se calculan todos los deltas reportados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre un modelo coreano, cabe esperar un sesgo hacia el dominio cultural coreano.
- Riesgo de alucinación: no cuantificado; en tareas de identificación de patrimonio el modelo puede generar nombres plausibles pero incorrectos, por lo que conviene validar contra un catálogo oficial.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no especificada, lo que impide planificar tareas de contexto largo con garantías.
- Licencia `hyperclovax`: es una licencia "other" con condiciones propias; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` y ejecución de código personalizado del repositorio, lo que implica revisión de seguridad en entornos de producción.
- Dependencia de `torchvision` incluso para inferencia de solo imagen, por la inicialización del procesador de vídeo.
- El modo thinking consume más tokens de generación; en extracción directa debe desactivarse para evitar respuestas largas.
- Volumen de adopción muy bajo (36 descargas) y sin validación comunitaria amplia; tratar como checkpoint reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KETI-AIR/HyperCLOVA-X-KETI-HAECHI-32B
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-32B
- Runtime OmniServe (OpenAI-compatible): https://github.com/NAVER-Cloud-HyperCLOVA-X/OmniServe
- Licencia: archivo LICENSE del repositorio en Hugging Face
