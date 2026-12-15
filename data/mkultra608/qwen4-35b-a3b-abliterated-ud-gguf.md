# MKultra608/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización dinámica en formato GGUF de un modelo Qwen4 de 35 000 millones de parámetros totales con 3 000 millones activos (arquitectura MoE, mixture-of-experts), publicada por el usuario MKultra608 a partir del checkpoint cuantizado `unsloth/Qwen4-35B-A3B-GGUF`. La variante "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir los mecanismos de negativa del modelo base, orientándolo a usos de red-teaming y generación sin filtros.

El modelo se distribuye exclusivamente en GGUF para su uso con llama.cpp y derivados, con múltiples niveles de cuantización ("all 9 tiers") y una LoRA de terceros ("P3 LoRA") integrada. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), y el modelo base es de la familia Qwen4, con contexto largo y modo de razonamiento según las etiquetas del repositorio.

Su relevancia radica en que ofrece una alternativa sin censura y ejecutable en hardware local de un modelo MoE de la familia Qwen4, algo útil para investigación en seguridad, evaluación de sesgos y despliegue en entornos donde no se desea el filtrado del modelo original. El repositorio ocupa 272,4 GB, lo que refleja la suma de todos los niveles de cuantización publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); detalles internos no disponibles |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinámico (UD), 9 niveles publicados; niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad total de 35B. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora un codificador visual y acepta entradas multimodales además de texto. Las etiquetas del repositorio mencionan contexto largo y razonamiento, aunque no se publican cifras concretas de ventana de contexto ni detalles del mecanismo de razonamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La variante "abliterated" se ha obtenido mediante ablación de direcciones en los pesos para suprimir la tendencia a rechazar peticiones; el autor también menciona "tensor-transplant" y "dynamic" como técnicas aplicadas en el proceso de cuantización. La cuantización UD (Unsloth Dynamic) asigna precisiones distintas a capas según su sensibilidad, y se incluye una LoRA de terceros ("P3 LoRA") según la model card. La información disponible no permite detallar el proceso de entrenamiento ni los hiperparámetros.

## Capacidades

- Generación de texto en inglés y chino.
- Procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think mencionadas en las etiquetas del repositorio).
- Contexto largo (etiqueta "long-context", sin cifra publicada).
- Generación sin filtros de contenido (variante abliterated), orientada a red-teaming y evaluación de seguridad.
- Soporte de cuantización dinámica GGUF para ejecución en llama.cpp y derivados.
- Compatibilidad con LoRA (se menciona una LoRA P3 integrada).
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que facilita construir conjuntos de datos adversarios y probar la robustez de filtros y clasificadores de contenido.
- Investigación sobre sesgos y alineación: al eliminar los mecanismos de rechazo, se puede estudiar qué comportamientos emergen sin las capas de seguridad y comparar con el modelo original.
- Despliegue local en hardware de consumo: al ser MoE con 3B activos y estar en GGUF, puede ejecutarse en GPU de gama alta para consumidores o incluso en CPU con cuantizaciones bajas, sin depender de servicios en la nube.
- Generación de texto en inglés y chino: útil para aplicaciones bilingües que requieran respuestas sin restricciones temáticas, como guiones creativos o documentación técnica.
- Procesamiento de imágenes con descripción textual: el pipeline image-text-to-text permite tareas de captioning o respuesta a preguntas sobre imágenes en entornos locales.
- Análisis de documentos largos: la etiqueta de contexto largo sugiere uso en resúmenes y extracción de información sobre entradas extensas, aunque la ventana exacta no está publicada.
- Base para fine-tuning con LoRA: al publicarse en GGUF y con soporte de LoRA, puede servir como punto de partida para adaptaciones específicas en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras exactas; al tratarse de un MoE de 35B totales y 3B activos, la memoria necesaria depende del nivel de cuantización GGUF elegido entre los 9 publicados.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas gracias a los 3B activos, pero sin datos confirmados.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python) por el formato GGUF; vLLM y TGI no están confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MKultra608/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante abliterated, multimodal |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Modelo base cuantizado, sin ablación |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante abliterated del mismo modelo base |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Otra cuantización de la misma familia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de generar contenido dañino o inexacto; no es apto para producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que lo evalúen.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de uso aceptable de plataformas y proveedores.
- El recuento de parámetros no está verificado y el tamaño del repositorio (272,4 GB) refleja todos los niveles de cuantización, no un único archivo.
- No se documentan capacidades de tool calling ni de agentes; su uso en pipelines automatizados requiere validación previa.
- La etiqueta "long-context" no viene acompañada de una cifra de ventana, por lo que no se puede garantizar el comportamiento en entradas muy largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de calidad o estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/MKultra608/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante relacionada: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
