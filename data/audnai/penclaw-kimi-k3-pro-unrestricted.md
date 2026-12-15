# audnai/penclaw-Kimi-K3-pro-unrestricted

## Resumen

`audnai/penclaw-Kimi-K3-pro-unrestricted` es un fine-tune de tipo *abliterated* o *uncensored* del modelo base `moonshotai/Kimi-K3.1-Pro`, publicado por el usuario `audnai` en Hugging Face. El modelo se distribuye con pesos en formato safetensors, etiqueta de arquitectura `kimi_k31` (familia MoE según los tags) y requiere código personalizado (`custom_code`) para su carga, lo que implica que no es compatible con librerías estándar sin el repositorio de código asociado.

Su relevancia radica en que ofrece una variante sin las restricciones de rechazo típicas del modelo original, orientada a casos de uso donde se necesita generar contenido sin filtros de seguridad conversacionales. El repositorio ocupa 1561,4 GB, lo que refleja un modelo de gran escala (probablemente en precisión de 8 bits según los tags), y el acceso está restringido mediante *gating*, por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

No se dispone de información pública sobre el número exacto de parámetros, la longitud de contexto ni los idiomas soportados más allá de lo indicado en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags); etiqueta de arquitectura `kimi_k31`; requiere `custom_code` |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (según tags); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia "other" en metadatos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `moonshotai/Kimi-K3.1-Pro`, un modelo de la familia Kimi desarrollada por Moonshot AI. Los metadatos indican que se trata de una arquitectura de mezcla de expertos (MoE) con la etiqueta `kimi_k31`, y que la carga requiere código personalizado (`custom_code`), lo que sugiere que la implementación de la arquitectura no está integrada en las librerías estándar de transformers y depende de módulos propios del repositorio.

El fine-tune se presenta como *abliterated* y *uncensored*, lo que en la práctica implica un proceso de modificación de pesos orientado a eliminar o reducir los mecanismos de rechazo aprendidos durante el alineamiento del modelo base. No se proporcionan detalles sobre el dataset utilizado para la ablación, el número de tokens de entrenamiento, ni si se emplearon técnicas como RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en modo conversacional y de completado, según el pipeline declarado (`text-generation`).
- Comportamiento *uncensored* o *abliterated*: el modelo está diseñado para reducir los rechazos ante solicitudes que el modelo base podría declinar.
- Arquitectura MoE, lo que en principio permite un coste computacional por token inferior al de un modelo denso del mismo tamaño total, aunque no se dispone de datos concretos de parámetros activos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para analizar cómo la ablación de pesos afecta a los comportamientos de rechazo y a la calidad general de las respuestas en comparación con el modelo base.
- Generación de contenido creativo sin restricciones conversacionales: útil en entornos controlados de escritura narrativa o guiones donde se requiere explorar temáticas que el modelo base rechazaría.
- Evaluación comparativa de modelos *abliterated*: permite medir la degradación o preservación de capacidades (razonamiento, código, matemáticas) tras el proceso de ablación frente a `moonshotai/Kimi-K3.1-Pro`.
- Red teaming y pruebas de robustez: se puede emplear para generar intentos de *jailbreak* o prompts adversarios que sirvan para evaluar las defensas de otros sistemas.
- Investigación académica sobre sesgos y contenido sensible: al no aplicar filtros de rechazo, facilita la recolección de respuestas del modelo ante estímulos controvertidos para su análisis posterior.
- Experimentación con arquitecturas MoE de gran escala: el repositorio, con 1561,4 GB de pesos en 8 bits, permite estudiar el despliegue y la inferencia de modelos MoE de gran tamaño en infraestructura de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1561,4 GB en formato safetensors y los tags indican cuantización de 8 bits; el tamaño exacto de VRAM necesaria para inferencia no está disponible, pero el volumen de pesos implica infraestructura de varios nodos o GPUs de gran memoria.
- No es viable en GPUs de consumo (RTX 4090, 3090, etc.) dado el tamaño del repositorio; se requiere hardware de centro de datos.
- GPU recomendadas: no disponibles en la información proporcionada; por el volumen de pesos, se necesitarían GPUs como A100 80 GB, H100 80 GB o superiores en configuración multi-GPU.
- Opciones de despliegue: no se documentan; la etiqueta `custom_code` sugiere que no funciona directamente con vLLM, llama.cpp, Ollama o TGI sin adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| audnai/penclaw-Kimi-K3-pro-unrestricted | no disponible | no disponible | kimi-k3.1-pro | Gated en Hugging Face | Fine-tune abliterated de Kimi-K3.1-Pro |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible | kimi-k3.1-pro | Hugging Face | Modelo base original, con alineamiento estándar |
| Otras variantes abliterated de la familia Kimi | no disponible | no disponible | variable | variable | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- El proceso de ablación puede degradar capacidades de razonamiento, código o matemáticas respecto al modelo base; no hay benchmarks que lo confirmen o desmientan.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto al haberse reducido los mecanismos de rechazo; no es apto para producción orientada al público general sin capas de moderación adicionales.
- Riesgo de alucinación no cuantificado; al no haber benchmarks publicados, no se puede estimar su fiabilidad factual.
- La licencia `kimi-k3.1-pro` es de tipo "other" y no se detallan las restricciones de uso comercial en la información disponible; es imprescindible revisar los términos completos antes de cualquier uso comercial.
- El acceso está restringido (*gated*): es necesario aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Requiere `custom_code` para la carga, lo que complica la integración con frameworks estándar y aumenta el riesgo de problemas de compatibilidad o seguridad del código.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni parámetros activos, lo que dificulta planificar su uso en aplicaciones concretas.
- El tamaño del repositorio (1561,4 GB) hace inviable su despliegue en infraestructura modesta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/audnai/penclaw-Kimi-K3-pro-unrestricted
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
