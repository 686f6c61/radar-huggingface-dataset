# huihui-ai/Huihui-Inkling-2-Mini-abliterated

## Resumen

Huihui-Inkling-2-Mini-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario huihui-ai. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La intervencion consiste en eliminar las direcciones de activacion asociadas a rechazos en las capas 8 a 12 (indexadas desde 0), sin tocar la parte de expertos del MoE.

El modelo cuenta con 26.388.646.440 parametros totales segun los pesos en safetensors, y el repositorio ocupa 20,2 GB. Se distribuye bajo licencia Apache 2.0 y se carga mediante la clase `Inkling2LoopForConditionalGeneration` de la libreria transformers, lo que indica una arquitectura propietaria de tipo "loop" propia del modelo base.

Es relevante para quienes necesitan un modelo multimodal sin filtros de rechazo para investigacion sobre alineamiento, red teaming o generacion de contenido sin restricciones, aunque con las cautelas propias de una modificacion "cruda, prueba de concepto" segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (clase `Inkling2LoopForConditionalGeneration`, arquitectura "loop" del modelo base) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag modelopt); bfloat16 en carga; no se documentan GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, segun los tags del repositorio. La variante abliterated se ha generado aplicando abliteracion, una tecnica que identifica y resta las direcciones de activacion responsables de los rechazos en el espacio residual del modelo. En este caso, el autor indica que solo se ablacionaron las capas 8 a 12 (indexadas desde 0) y que no se ablio la parte de expertos del MoE, lo que la convierte en una intervencion parcial.

El autor describe la implementacion como "cruda, prueba de concepto", realizada sin TransformerLens, basandose en el repositorio remove-refusals-with-transformers. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. El codigo de uso muestra soporte para un modo de razonamiento (`reasoning_effort="high"` o `"none"`) mediante la plantilla de chat, lo que sugiere que el modelo base incorpora un modo "thinking".

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto.
- Modo de razonamiento configurable mediante `reasoning_effort` ("high" o "none"), con emision de tokens de pensamiento delimitados por ``.
- Generacion por streaming con `TextStreamer` de transformers.
- Capacidad de function calling / tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking lo habilita parcialmente.
- Capacidades multilingues: no disponibles.
- Ausencia de rechazos por abliteracion parcial (capas 8-12).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion parcial de capas afecta a la tasa de rechazos y a la coherencia, comparando con el modelo base sin modificar.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado rechazaria y analizar vectores de ataque o jailbreaks en pipelines de evaluacion.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas sensibles, aprovechando la ausencia de filtros en las capas ablacionadas.
- Prototipado de asistentes multimodales: carga con `transformers` y `device_map="auto"` para experimentar con entradas de imagen y texto en entornos de investigacion.
- Analisis de documentos con imagenes: extraccion y descripcion de contenido visual combinado con texto, aunque sin garantias de contexto largo al no estar documentada la ventana.
- Benchmarking de tecnicas de abliteracion: comparar el comportamiento de esta variante (solo capas 8-12, sin expertos) frente a abliteraciones completas para medir el impacto en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 26.388 millones de parametros en bfloat16 se requieren aproximadamente 52,8 GB de VRAM solo para pesos; en 8-bit (modelopt) alrededor de 26,4 GB; el repositorio ocupa 20,2 GB, lo que sugiere pesos ya cuantizados o comprimidos.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para bfloat16; una sola GPU de 40-48 GB podria bastar en 8-bit.
- No cabe en GPU de consumo de 24 GB en bfloat16; en 8-bit podria intentarse en RTX 4090 (24 GB) con `device_map="auto"` y offload a CPU, con riesgo de OOM.
- Opciones de despliegue: transformers con `Inkling2LoopForConditionalGeneration` y `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI (el formato es safetensors, no GGUF).
- Latencia y throughput: no disponibles; el codigo de ejemplo incluye un `CustomTextStreamer` para medir tokens por segundo y latencia del primer token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated | 26,4 B (MoE) | no disponible | image-text-to-text | Apache 2.0 | Abliteracion parcial capas 8-12 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | image-text-to-text | no disponible | Modelo original alineado |
| Otras variantes huihui-ai abliterated | variable | variable | variable | variable | Misma tecnica de abliteracion |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion es parcial (solo capas 8-12, sin expertos), por lo que los rechazos pueden persistir o reaparecer en ciertos prompts.
- El autor la califica de "cruda, prueba de concepto"; no hay garantias de estabilidad ni de calidad frente al modelo base.
- Riesgo elevado de alucinacion y de generar contenido danino al haberse eliminado mecanismos de rechazo; no apta para produccion sin moderacion externa.
- Sesgos conocidos: no documentados, pero heredados del modelo base y potencialmente amplificados por la abliteracion.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros traslada la responsabilidad legal y etica al desplegador.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.
- El tag "8-bit" y "modelopt" sugiere pesos cuantizados, pero no se detalla el esquema exacto de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
