# agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-sft-merged

## Resumen

El modelo `qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-sft-merged` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el colectivo `agent-distillation-hf`. Se trata de un modelo multimodal de tipo image-text-to-text obtenido mediante la fusión (merge) de un adaptador LoRA sobre el modelo base, orientado a tareas de generación de texto conversacional y razonamiento agéntico.

El modelo nace de una ejecución de destilación de agentes (`agent-distill`) identificada como `qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124`, sobre la tarea `paper-urls-v2` y con el entorno `opencode@1.2.4`. El nombre sugiere un entrenamiento orientado a extracción o manipulación de URLs de papers en un contexto de agente, con etiquetas think (modo de razonamiento explícito).

Por su tamaño (4.539 millones de parámetros totales, unos 9,3 GB en safetensors) y su base Qwen3.5-4B, se posiciona como un modelo ligero que puede ejecutarse en hardware de consumo. La información pública disponible es muy escasa: no hay model card detallada, ni datos de benchmarks, ni licencia declarada, ni idiomas especificados. Esta ficha se limita a lo verificable en los metadatos y advierte de los vacíos de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); modalidad image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | LoRA fusionado (merge) sobre el modelo base |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar un adaptador LoRA (publicado como `qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-lora`) dentro del modelo base Qwen/Qwen3.5-4B. La arquitectura subyacente es, por tanto, la de Qwen3.5-4B: un transformer de aproximadamente 4.500 millones de parámetros con capacidades multimodales (image-text-to-text). No se dispone de detalles sobre la configuración interna (número de capas, cabezas de atención, dimensión oculta) en la información proporcionada.

En cuanto al entrenamiento, la única información disponible es el identificador de la ejecución de destilación de agentes: tarea `paper-urls-v2`, entorno `opencode@1.2.4`, y un nombre que sugiere el uso de etiquetas think para razonamiento explícito. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La fusión LoRA implica que el ajuste se realizó sobre un subconjunto de pesos, típicamente de bajo rango, y posteriormente se integró en los pesos del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), lo que permite tareas de descripción de imágenes, OCR o razonamiento visual básico.
- Modo de razonamiento explícito con etiquetas think, según se desprende del nombre del modelo y de la ejecución de destilación.
- Capacidades agénticas orientadas a tareas de extracción y manipulación de URLs de papers (`paper-urls-v2`), presumiblemente con soporte para tool calling o ejecución de acciones en entornos tipo opencode.
- Soporte multilingüe: no disponible (no se declara).
- Capacidades especiales adicionales (audio, visión avanzada): no disponible.

## Casos de uso

- Extracción estructurada de URLs de papers académicos: el modelo fue ajustado específicamente para la tarea `paper-urls-v2`, por lo que es adecuado para pipelines que necesitan localizar, normalizar o validar enlaces a publicaciones científicas a partir de texto o capturas.
- Agente de navegación documental: integrado en un entorno tipo opencode, puede emplearse para resolver pasos multi-paso de búsqueda y recopilación de referencias bibliográficas.
- Asistente de investigación con entrada multimodal: al aceptar image-text-to-text, puede procesar capturas de pantalla de papers o figuras y extraer información textual asociada.
- Automatización de tareas de razonamiento con traza explícita: el modo think permite auditar el proceso de razonamiento en tareas de clasificación o extracción, útil en entornos donde se requiere trazabilidad.
- Prototipado rápido en hardware de consumo: con ~4.500 millones de parámetros y pesos en safetensors (~9,3 GB), cabe en GPUs de gama alta de consumo y sirve para experimentar con flujos agénticos sin infraestructura dedicada.
- Generación de documentación técnica asistida: puede redactar descripciones de papers o resúmenes a partir de fragmentos de texto e imágenes, apoyándose en su base Qwen3.5.
- Evaluación de pipelines de destilación de agentes: como artefacto de una ejecución `agent-distill`, es útil para comparar el efecto de distintas configuraciones de entrenamiento sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 12-16 GB en función de la longitud de contexto).
- En cuantización de 8 bits: en torno a 5-6 GB de pesos, factible en GPUs de 8-12 GB.
- En cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): en torno a 3 GB de pesos, viable en GPUs de consumo de 6-8 GB.
- GPUs recomendadas: A100, H100 o L40S para producción con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 sin cuantizar y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para servir en producción, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-sft-merged | ~4.539 M | no disponible | image-text-to-text | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | no disponible | image-text-to-text | la del modelo base (consultar) | Hugging Face |
| Qwen2.5-VL-3B / 7B (referencia de la familia) | 3.000-7.000 M | variable segun version | image-text-to-text | Apache 2.0 en versiones publicas | Hugging Face |
| Llama 3.2 3B / 11B Vision | 3.000-11.000 M | 128K en texto | image-text-to-text | Llama Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo para este modelo concreto; la comparación se limita a parámetros, modalidad y licencia.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, sesgos, ni evaluación, lo que dificulta valorar su fiabilidad en producción.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; debe verificarse la licencia del modelo base Qwen3.5-4B y del adaptador LoRA original.
- Idiomas no especificados: se desconoce el soporte real multilingüe y la calidad en castellano.
- Riesgo de alucinación: como todo modelo generativo, puede inventar URLs, referencias o contenido; en la tarea `paper-urls-v2` conviene validar los enlaces extraídos contra fuentes externas.
- Especialización estrecha: el ajuste está orientado a una tarea concreta (extracción de URLs de papers en un entorno opencode), por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base ni de regresiones.
- Cero descargas y cero likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.
- Fecha de creación en 2026: verificar que los artefactos y dependencias (transformers, peft) son compatibles con el entorno actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA original: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-lora
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/agent-distillation-hf
