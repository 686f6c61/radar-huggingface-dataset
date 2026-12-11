# joamCriff123/zils-flash-f1211a

## Resumen

zils-flash-f1211a es un modelo de decisión (decision-model) publicado por el usuario joamCriff123 en Hugging Face, construido como un fine-tuning del modelo base Qwen/Qwen3.5-9B. Forma parte de lo que el autor denomina "d3-flash decision body" para el "Zils subnet 127 flash pool", una infraestructura de la que la model card no ofrece ningún detalle adicional. El modelo se distribuye con licencia Apache-2.0 y está pensado para tareas de extracción de características y toma de decisiones dentro de ese ecosistema concreto.

Técnicamente se trata de un transformer de aproximadamente 8.390 millones de parámetros (8,39 B), con pesos en formato safetensors y un repositorio de 16,8 GB, lo que sugiere pesos en precisión de 16 bits. La arquitectura declarada en los tags es `qwen3_5`, lo que implica que hereda el diseño del Qwen3.5-9B original, aunque no se especifican detalles sobre el contexto máximo, la composición del dataset de ajuste ni el proceso de entrenamiento.

La relevancia de este modelo es muy limitada fuera de su nicho: cuenta con cero descargas y cero "likes" en el momento de la consulta, no incluye resultados de benchmarks y la información pública es mínima. Resulta útil únicamente como referencia para quienes trabajen dentro del ecosistema Zils o quieran inspeccionar un fine-tuning ligero sobre Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con código personalizado (`custom_code`) |
| Parametros totales | 8.392.695.024 (aprox. 8,39 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 16,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline declarado | feature-extraction |
| Compatibilidad de endpoints | `endpoints_compatible` |
| Region | us |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3.5-9B, un transformer denso de aproximadamente 8,4 mil millones de parámetros. Los tags indican el uso de `custom_code`, lo que significa que la carga requiere `trust_remote_code=True` y que el repositorio incluye implementaciones propias que se ejecutan junto con la librería transformers. La model card no documenta la arquitectura interna más allá de la referencia al modelo base, ni detalla innovaciones como atención lineal, decodificación especulativa o mecanismos híbridos.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se especifica el propósito exacto del ajuste más allá de la etiqueta "decision-model" y su pertenencia al "Zils subnet 127 flash pool". Todo lo relativo al proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto y extracción de características: el pipeline declarado es `feature-extraction`, por lo que el uso previsto principal es la obtención de representaciones vectoriales.
- Toma de decisiones: la etiqueta `decision-model` sugiere un ajuste orientado a tareas de clasificación o selección dentro del ecosistema Zils.
- Herencia de capacidades del modelo base: al derivar de Qwen3.5-9B, es razonable esperar generación de texto, razonamiento y código, aunque no se documenta explícitamente qué capacidades se conservan tras el fine-tuning.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está rellenado).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Extracción de embeddings para búsqueda semántica: al declararse como `feature-extraction`, puede emplearse para generar representaciones vectoriales de documentos y consultas en un motor de recuperación, siempre que se valide la calidad de los embeddings frente al modelo base.
- Clasificación o enrutamiento de decisiones dentro del ecosistema Zils: su etiqueta `decision-model` y su pertenencia al "flash pool" de la subnet 127 apuntan a un uso como componente de decisión en esa infraestructura concreta.
- Evaluación comparativa de fine-tunings sobre Qwen3.5-9B: sirve como caso de estudio para investigadores que analicen cómo un ajuste ligero modifica el comportamiento del modelo base en tareas de extracción de características.
- Prototipado interno con licencia permisiva: al ser Apache-2.0, puede integrarse en pipelines internos de experimentación sin las restricciones de licencias más restrictivas.
- Filtrado o puntuación de candidatos en un pipeline de datos: un modelo de decisión de 8,4 B puede puntuar pares entrada-salida antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Docencia y reproducción de experimentos: útil para demostrar el flujo de carga de un modelo con `custom_code` y pesos safetensors en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 16,8 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8,5-9 GB para los pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4,5-5 GB para los pesos, aunque la disponibilidad de GGUF no está confirmada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090 o RTX 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 ajustado y en GPUs de 12-16 GB con cuantización, siempre que se genere o consiga una versión cuantizada.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; vLLM, llama.cpp, Ollama o TGI no están confirmados por el autor y dependerán del soporte del código personalizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-flash-f1211a | 8,39 B | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Fine-tuning de Qwen3.5-9B para decision-model |
| Qwen/Qwen3.5-9B | aprox. 9 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) | Modelo original sin ajuste de decision |
| Fine-tunings comunitarios de Qwen3.5-9B | aprox. 8-9 B | variable | variable | Hugging Face | Alternativas genéricas con documentación variable |

La comparación cuantitativa con alternativas no es posible porque no se han publicado benchmarks ni especificaciones de contexto del modelo evaluado.

## Limitaciones y advertencias

- Ausencia total de documentación sobre sesgos: no hay información sobre la composición del dataset de ajuste ni sobre evaluaciones de sesgo.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; no se ha caracterizado en este fine-tuning.
- Idiomas no declarados: se desconoce si el ajuste ha degradado el multilingüismo del modelo base.
- Contexto no especificado: no se puede planificar su uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Dependencia de `custom_code`: la carga exige ejecutar código del repositorio con `trust_remote_code=True`, lo que implica un riesgo de seguridad que debe auditarse antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero debe revisarse el archivo NOTICE para las atribuciones del modelo base y de terceros.
- Madurez nula: cero descargas y cero interacciones sugieren que el modelo no ha sido validado por la comunidad.
- Sin garantías de rendimiento: al no existir benchmarks, cualquier uso en producción requiere una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joamCriff123/zils-flash-f1211a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
