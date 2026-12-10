# ibyteohdear/qwen3vl_4b_c_abliterated_v2_comfy

## Resumen

Qwen3-VL-4B-Instruct-c_abliterated-v2 es un modelo multimodal image-text-to-text derivado de la familia Qwen3-VL de Alibaba, en su variante Instruct de 4B parametros, y posteriormente sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo) por el autor del repositorio, ibyteohdear, partiendo del modelo intermedio de prithivMLmods. El modelo resuelve el problema de los rechazos sistematicos en tareas de vision-lenguaje: en lugar de declinar peticiones consideradas sensibles, genera descripciones y razonamiento directo sobre la imagen de entrada.

La version v2 introduce lo que el autor denomina "Continual Abliteration", un refinamiento iterativo del proceso de ablacion de vectores de rechazo aplicado sobre la arquitectura original. El modelo conserva las capacidades base de Qwen3-VL-4B Instruct (razonamiento visual, captioning detallado, seguimiento de instrucciones multi-paso, soporte de aspect ratios variables) pero con los filtros de seguridad neutralizados, lo que lo hace relevante para investigacion de seguridad, red-teaming y generacion de metadatos sobre archivos visuales que los modelos alineados rechazarian.

El repositorio ocupa 8,9 GB, esta etiquetado como apache-2.0 y solo declara ingles como idioma. No registra descargas ni likes en el momento de la consulta, y la model card no aporta datos de benchmarks, composicion del dataset de entrenamiento ni detalles cuantitativos del proceso de ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), familia Qwen3-VL |
| Parametros totales | 4B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en transformers; repo de 8,9 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (re-sharded para transformers; tag comfy sugiere compatibilidad con ComfyUI) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador visual con un decoder de lenguaje para tareas image-text-to-text. La variante base es Qwen3-VL-4B-Instruct, sobre la que se aplico un proceso de abliteration (ablacion de direcciones de activacion asociadas al rechazo) en dos etapas: primero la version de prithivMLmods (v1) y despues la v2 del autor de este repositorio, con iteraciones repetidas de entrenamiento para reforzar la neutralizacion de los vectores de rechazo.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en la fase de ablacion. Tampoco detalla hiperparametros del proceso iterativo. La unica innovacion tecnica declarada es el "Continual Abliteration", descrito cualitativamente como entrenamiento repetido para eliminar mecanismos de refusal. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento visual: descripciones detalladas, captioning de alta fidelidad y razonamiento contextual sobre imagenes artisticas, tecnicas y abstractas.
- Analisis multimodal sin restricciones: interpretacion de contenido que los modelos alineados rechazarian (medico, forense, historico controvertido).
- Seguimiento de instrucciones multi-paso con datos visuales.
- Manejo de aspect ratios flexibles: imagenes anchas, altas, cuadradas y no estandar, manteniendo conciencia espacial.
- Soporte de video en la pipeline de procesamiento (la utilidad `process_vision_info` devuelve entradas de imagen y video).
- Capacidades multilingues: limitadas a ingles segun la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo thinking explicito: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre rechazo (refusal research): evaluar el comportamiento de un LLM multimodal cuando se eliminan los guardrails mediante entrenamiento iterativo, comparando respuestas con el modelo base alineado en baterias de prompts controladas.
- Red-teaming de filtros de seguridad multimodales: generar descripciones y razonamiento sobre imagenes disenadas para probar los limites de los clasificadores de contenido de otros sistemas, sirviendo como generador adversarial en entornos aislados.
- Captioning de archivos medicos o forenses: producir metadatos descriptivos detallados de imagenes clinicas o de escenas que los modelos estandar rechazan, en pipelines internos con acceso restringido.
- Documentacion de archivos historicos controvertidos: describir y clasificar material visual sensible (conflicto, propaganda, violencia historica) para catalogos de investigacion academica.
- Generacion de metadatos para datasets de entrenamiento: etiquetar grandes colecciones de imagenes de dominio amplio sin interrupciones por rechazos, reduciendo la tasa de fallos en pipelines automatizados de anotacion.
- Libertad creativa para artistas y escritores: obtener descripciones de conceptos visuales "edge-case" sin interferencia sintetica ni respuestas evasivas, integrable en flujos de trabajo con ComfyUI.
- Analisis de imagenes con formatos no estandar: procesar capturas panoramicas, tiras verticales o diagramas tecnicos de proporciones extremas gracias al soporte de aspect ratios flexibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,9 GB, lo que sugiere pesos en precision bf16/fp16 para 4B parametros mas el codificador visual. En bf16 se necesitan aproximadamente 9-10 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV.
- Cuantizacion: no se documentan variantes GGUF ni cuantizaciones oficiales; el tag "comfy" sugiere uso en ComfyUI, pero sin datos de formatos cuantizados disponibles.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para margen holgado; una RTX 3090 o 4080 (16 GB) podria alojar los pesos en bf16 con contexto corto.
- Cabe en GPU consumer: probablemente si en GPUs de 16 GB o mas en bf16; en GPUs de 8-12 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag presente), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Enfoque |
|---|---|---|---|---|---|
| ibyteohdear/qwen3vl_4b_c_abliterated_v2_comfy | 4B | no disponible | Si | apache-2.0 | Abliterado iterativo (v2) |
| prithivMLmods/Qwen3-VL-4B-Instruct-abliterated-v1 | 4B | no disponible | Si | apache-2.0 (heredada) | Abliterado v1 (modelo base) |
| huihui-ai/Huihui-Qwen3-VL-4B-Instruct-abliterated | 4B | no disponible | Si | apache-2.0 (heredada) | Abliterado de referencia |
| Qwen3-VL-4B-Instruct (original) | 4B | no disponible | Si | apache-2.0 | Alineado con guardrails |

Las diferencias entre las variantes abliteradas se limitan, segun la informacion disponible, al proceso de ablacion aplicado; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Ausencia de rechazos: el modelo no declinara peticiones segun directrices de seguridad tipicas, lo que puede producir contenido grafico, explicito u ofensivo a partir de la imagen de entrada.
- Uso no productivo: el autor lo restringe explicitamente a investigacion y entornos controlados, no a aplicaciones publicas de proposito general.
- Alucinacion: puede inventar o malinterpretar visuales muy abstractos o sinteticos pese a la mejora declarada en razonamiento.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Licencia: apache-2.0 permite uso comercial segun los terminos de la licencia, pero el caracter abliterado y la etiqueta `not-for-all-anchored` (not-for-all-audiences) implican riesgos reputacionales y de cumplimiento en despliegues publicos.
- Sin datos de benchmarks ni de contexto: no es posible evaluar su calidad relativa frente al modelo base alineado con cifras.
- Procedencia: modelo derivado en cadena (Qwen3-VL-4B-Instruct → huihui-ai → prithivMLmods → ibyteohdear) sin documentacion de las tecnicas exactas de ablacion en cada etapa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ibyteohdear/qwen3vl_4b_c_abliterated_v2_comfy
- Modelo base declarado: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-abliterated-v1
- Modelo abliterado de referencia citado en la model card: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-4B-Instruct-abliterated
- Imagen de ejemplo usada en el quick start: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-VL/assets/demo.jpeg
