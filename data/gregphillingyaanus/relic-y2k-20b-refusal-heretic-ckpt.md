# GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-ckpt

## Resumen

Relic-Y2K-20B-refusal-heretic-ckpt es un checkpoint derivado de Relic-Y2K-20B-Chat, un modelo de lenguaje de 20.356.438.400 parámetros (~20,3 B) publicado por el usuario GregPhillingyaanus el 22 de diciembre de 2026. Se trata de un ajuste fino del modelo original de General Reasoning en el que la herramienta Heretic ha modificado los pesos para reducir la tasa de rechazos (refusals) del modelo base. El resultado se distribuye en formato transformers/safetensors con etiqueta qwen3 y requiere código personalizado (custom_code) para cargarse.

El modelo se posiciona dentro de la familia arquitectónica Qwen3, según la etiqueta del Hub, y está orientado a generación de texto y conversación. Al derivar de un modelo de ~20 B con licencia Apache 2.0, es interesante para desarrolladores que necesitan un modelo de tamaño medio-grande, autocontenible en una sola GPU profesional, con menos fricción en filtros de seguridad que la versión canónica, siempre asumiendo las implicaciones legales y éticas de un ajuste de este tipo.

Los metadatos del Hub no aportan información sobre longitud de contexto, idiomas soportados ni cuantizaciones oficiales, por lo que esas filas quedan como "no disponible" en la ficha. El repositorio ocupa 40,7 GB, coherente con pesos en safetensors de precisión BF16/FP16 de un modelo de ~20 B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tag `qwen3` del Hub; detalles internos no disponibles) |
| Parametros totales | 20.356.438.400 (~20,3 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en BF16/FP16 por tamaño del repo); cuantizaciones GGUF/AWQ/BnB no publicadas por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `custom_code` y librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base GeneralReasoning/Relic-Y2K-20B-Chat, etiquetado como `qwen3` en el Hub, lo que apunta a una familia transformer con mecanismos de atención y normalización propios de Qwen3. No hay en la información proporcionada datos sobre número de capas, dimensión oculta, número de cabezas de atención, uso de GQA, RoPE o mecanismos de atención lineal.

Sobre el entrenamiento: la model card solo indica que se trata de un checkpoint con modificaciones de pesos realizadas por Heretic sobre Relic-Y2K-20B-Chat, orientadas a reducir refusals. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otro tipo de optimización. Tampoco hay datos sobre el proceso concreto aplicado por Heretic (abliteración, ortogonalización de direcciones de rechazo u otra técnica): la model card únicamente afirma que "Heretic modified the model weights".

## Capacidades

- Generación de texto en modo conversacional, según `pipeline_tag: text-generation` y `conversational` en tags.
- Reducción deliberada de rechazos respecto al modelo base (objetivo declarado del ajuste).
- Al estar etiquetado como Qwen3 y con soporte para `text-generation-inference` y `endpoints_compatible`, presume compatibilidad con el stack estándar de Transformers y TGI.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles (no detalladas en la información proporcionada).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo cambia la tasa de rechazo y el comportamiento del modelo base tras la modificación de pesos, sirviendo como referencia controlada frente a Relic-Y2K-20B-Chat original.
- Evaluación de robustez de filtros: comparar respuestas del checkpoint "heretic" con las de la versión canónica para medir deriva en benchmarks de refusal y de utilidad en tareas legítimas.
- Despliegue de chat en entornos internos: conversación multi-turno con un modelo de ~20 B servible en una única GPU profesional, sin dependencias de API externas.
- Investigación académica sobre modelos abiertos: reproducir experimentos de generación de texto con pesos abiertos y licencia Apache 2.0, evitando restricciones de uso comercial.
- Generación de texto en pipelines con TGI o transformers: aprovechando la compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` para servir el modelo en infraestructura estándar.
- Base para estudios de cuantización: al ser un modelo de ~20 B, resulta un caso práctico para medir la degradación de precisión al cuantizar a 4/8 bits y su impacto en la tasa de rechazos, aunque el autor no publique cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: ~40,7 GB de pesos en disco, por lo que se necesitan al menos ~42–48 GB de VRAM para cargar el modelo completo sin cuantizar.
- En cuantización 8 bits (~20,3 GB de pesos): encaja en una RTX 4090 (24 GB) con margen muy justo para contexto corto, o cómodamente en una L40S (48 GB) o A6000 (48 GB).
- En cuantización 4 bits (~10–11 GB de pesos): cabe en GPU de 24 GB (RTX 3090/4090, A10G 24 GB) con contexto razonable.
- GPU recomendadas para FP16/BF16: A100 80 GB, H100 80 GB, L40S 48 GB (justo). Una A100 40 GB no admite el modelo completo sin cuantizar.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo requiere `custom_code`), TGI (etiqueta `text-generation-inference`), y vLLM/llama.cpp si se generan cuantizaciones GGUF/AWQ por cuenta propia. No hay cuantizaciones oficiales publicadas.
- Latencia y throughput estimados: no disponibles (no hay datos en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relic-Y2K-20B-refusal-heretic-ckpt (este) | ~20,3 B | no disponible | benchmarks no disponibles | Apache 2.0 | HF, requiere `custom_code` |
| GeneralReasoning/Relic-Y2K-20B-Chat (base) | ~20,3 B (según el checkpoint derivado, no confirmado en su propia ficha) | no disponible | benchmarks no disponibles | no disponible en la información proporcionada | HF |
| Qwen3-14B | ~14,7 B | no disponible | benchmarks no disponibles | Apache 2.0 (según familia Qwen3) | HF |
| Otros 20B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos de los modelos comparables no forman parte de la información proporcionada en esta búsqueda; solo se ofrece este modelo y el base citado, con los datos disponibles en la model card del checkpoint.

## Limitaciones y advertencias

- **Ajuste para reducir refusals**: es un checkpoint "refusal-reduction" (heretic). Esto implica que el modelo puede responder a peticiones que el modelo base rechazaría. En producción conlleva riesgos legales, de cumplimiento y de seguridad (por ejemplo, generación de contenido conforme a políticas internas o regulación). Debe usarse con filtros externos.
- **Metadatos incompletos**: la model card no documenta contexto máximo, idiomas, ni detalle del proceso de modificación. Cualquier evaluación seria requiere inspección propia.
- **Trazabilidad limitada del ajuste**: se desconoce la técnica exacta aplicada por Heretic ("modificó los pesos"); la reproducibleibilidad es escasa.
- **Riesgo de alucinación**: no disponible (no hay evaluación reportada). En modelos de este tamaño es esperable, pero no cuantificado.
- **Código personalizado**: el repo requiere `custom_code` (`trust_remote_code=True`), lo que implica ejecutar código de terceros al cargar el modelo; revisar antes en producción.
- **Estado del repo**: creado el 22 de diciembre de 2026 y actualizado el 24 de diciembre de 2026; 87 descargas, 0 likes. No hay señal de mantenimiento, versionado estable ni cuantizaciones publicadas.
- **Licencia Apache 2.0**: permite uso comercial, pero la responsabilidad del uso indebido del ajuste de refusals recae sobre el usuario final; el descargo de responsabilidad del autor/original no está documentado aquí.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-ckpt
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
