# Blackfrost-Research/PermaFrost-MXFP8

## Resumen

PermaFrost-MXFP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por Blackfrost-Research como un fine-tune del modelo base Amazon-FMR/Ergo-mxfp8. El modelo está orientado explícitamente a investigación en ciberseguridad, con etiquetas que apuntan a casos de uso de red-team, purple-team y análisis de seguridad ofensiva y defensiva. Se distribuye en formato MXFP8, un esquema de cuantización de 8 bits en coma flotante con escalado por bloques (microscaling), lo que reduce el peso en disco y memoria frente a los pesos en BF16 del modelo original.

El repositorio ocupa 124,1 GB, un tamaño coherente con un modelo MoE de gran escala cuantizado a 8 bits, y declara una ventana de contexto de hasta 1 millón de tokens según sus etiquetas. Incorpora además marcadores de técnicas de entrenamiento como RLVR, DAPO, OPD y DWM, así como "baked-weights", lo que sugiere que parte del comportamiento (posiblemente el modo de razonamiento) está integrado directamente en los pesos en lugar de depender de prompts o plantillas externas.

La relevancia del modelo es doble: por un lado, es un ejemplo de fine-tune especializado en seguridad sobre una arquitectura MoE moderna; por otro, su licencia amazon-ergo y su acceso restringido (gated) condicionan su uso, que requiere aceptar las condiciones en Hugging Face. No se dispone de información pública sobre idiomas soportados, número de parámetros ni resultados de benchmarks en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, según etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (según etiqueta "1m-context"); no confirmado en model card |
| Tipos de cuantizacion | MXFP8 (8 bits en coma flotante con microscaling); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo (licencia "other", acceso restringido/gated) |
| Formato de pesos | safetensors (librería transformers); MXFP8 |
| Modelo base | Amazon-FMR/Ergo-mxfp8 |
| Tamaño del repositorio | 124,1 GB |
| Pipeline | text-generation |
| Acceso | Restringido (requiere aceptar condiciones en Hugging Face) |

## Arquitectura y entrenamiento

El modelo se presenta como un MoE derivado de Amazon-FMR/Ergo-mxfp8, del que hereda la arquitectura y los pesos base. La información pública no detalla el número de expertos, la dimensión de las capas ni la proporción de parámetros activos por token. El formato MXFP8 implica que los pesos se almacenan en bloques de 8 bits con una escala compartida por microbloque, lo que permite una inferencia más ligera que en BF16 a costa de una posible pérdida de precisión que no está cuantificada en la información disponible.

En cuanto al entrenamiento, las etiquetas del repositorio indican el uso de RLVR (Reinforcement Learning with Verifiable Rewards), DAPO, OPD y DWM, técnicas de ajuste por refuerzo orientadas a mejorar el razonamiento y la verificabilidad de las respuestas. La etiqueta "baked-weights" sugiere que el comportamiento de razonamiento está consolidado en los pesos, y "derisked" apunta a un proceso de mitigación de comportamientos indeseados. No se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT o DPO convencionales. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá de lo que implica la ventana de contexto declarada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento integrado en los pesos según la etiqueta "baked-weights".
- Capacidades orientadas a ciberseguridad: análisis de vulnerabilidades, apoyo a ejercicios de red-team y purple-team, y generación de contenido para investigación de seguridad.
- Procesamiento de contexto muy largo, hasta 1 millón de tokens según la etiqueta del repositorio, adecuado para analizar grandes volúmenes de código o logs.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: probable por las técnicas de RL empleadas, pero no documentado formalmente.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es únicamente text-generation.

## Casos de uso

- Análisis de código y detección de vulnerabilidades: con una ventana de hasta 1 millón de tokens, el modelo puede ingerir repositorios completos o módulos extensos y señalar patrones inseguros, lo que encaja con su orientación a seguridad.
- Ejercicios de red-team autorizados: generación de escenarios de ataque, payloads de prueba y análisis de superficies de exposición en entornos controlados, aprovechando el ajuste específico del modelo.
- Triaje de alertas SOC: resumen y correlación de logs y eventos de seguridad de gran volumen dentro de una única ventana de contexto, reduciendo la fragmentación de información.
- Apoyo a purple-team: comparación entre detecciones defensivas y técnicas ofensivas simuladas, generando informes que cruzan ambas perspectivas.
- Revisión de configuraciones y políticas: auditoría de ficheros de infraestructura como código (Terraform, Kubernetes) para identificar desviaciones de seguridad.
- Investigación académica en seguridad de IA: estudio de cómo un fine-tune especializado modifica el comportamiento de un MoE base, incluyendo evaluaciones de robustez y sesgos.
- Generación de documentación técnica de seguridad: redacción de informes de incidentes y guías de mitigación a partir de notas y trazas extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 124,1 GB de pesos en MXFP8, la inferencia requiere al menos ~125 GB de memoria para los pesos, más overhead de activaciones y caché KV; en la práctica se necesitan múltiples GPUs o nodos con memoria agregada superior a 140-160 GB según longitud de contexto.
- GPU recomendadas: H100 (80 GB) en configuraciones de 2 o más unidades, A100 80 GB en número similar, o GPUs con mayor memoria por tarjeta si están disponibles.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en ninguna GPU de consumo actual con los pesos completos; sería necesario un esquema de cuantización adicional no documentado o descarga por capas fuera de GPU.
- Opciones de despliegue: transformers con soporte de MXFP8; vLLM, TGI, llama.cpp u Ollama no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| PermaFrost-MXFP8 | no disponible (MoE) | 1M (según etiqueta) | amazon-ergo | Restringido | Fine-tune de seguridad sobre Ergo-mxfp8 |
| Amazon-FMR/Ergo-mxfp8 | no disponible | no disponible | amazon-ergo | no disponible | Modelo base del que deriva PermaFrost |
| Alternativas de seguridad open source | no disponible | no disponible | variable | variable | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia amazon-ergo: es una licencia "other" cuyos términos de uso comercial no están detallados en la información disponible; debe revisarse antes de cualquier despliegue en producción.
- Orientación a seguridad ofensiva: el ajuste para red-team puede producir contenido sensible; su uso debe enmarcarse en entornos autorizados y con supervisión.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede inventar vulnerabilidades, referencias o comandos incorrectos.
- Precisión de la cuantización MXFP8: no se documenta la degradación respecto al modelo base en BF16.
- Idiomas y sesgos: no disponibles; no se han publicado evaluaciones de sesgo ni de cobertura lingüística.
- Contexto de 1M: la etiqueta no está confirmada en la model card y el rendimiento real en contextos extremos puede degradarse.
- Sin benchmarks: la ausencia de resultados publicados impide validar las capacidades declaradas.
- Fecha de creación futura (2026-12-05): conviene verificar la autenticidad y vigencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/PermaFrost-MXFP8
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8 (referencia indicada en los metadatos; no verificada)
