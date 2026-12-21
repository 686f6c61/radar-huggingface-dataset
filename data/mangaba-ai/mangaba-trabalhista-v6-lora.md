# mangaba-ai/Mangaba-Trabalhista-v6-LoRA

## Resumen

Mangaba-Trabalhista-v6-LoRA es un adaptador LoRA de PEFT, desarrollado por mangaba-ai, que especializa el modelo base mangaba-titan (Qwen3.6-35B-A3B, Apache 2.0) en derecho laboral brasileño (CLT y legislación trabajista vigente). Se sirve sobre el propio modelo base sin necesidad de cargar un segundo modelo en GPU, y puede seleccionarse por petición mediante el nombre del módulo LoRA. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors.

El adaptador se ha entrenado con 4.842 pares pregunta-respuesta del subconjunto `trabalhista` del dataset Mangaba-Leis-QA, lo que supone 4,8 millones de tokens en una época y 74 pasos. Con rango LoRA 16 y alpha 32, el autor reporta una mejora sustancial frente a la configuración de producción del sistema: 95 % de respuestas con contenido ≥ 4 y nota media 4,83 en la primera ronda, y 93 % con nota media 4,77 cuando se evalúa en condiciones equivalentes a producción (misma búsqueda jurídica y mismas 60 preguntas).

Su relevancia radica en que demuestra un patrón de especialización sectorial eficiente en coste: un adaptador pequeño (0,1 GB) que mejora la precisión legal de un modelo grande sin duplicar el despliegue, con una penalización de velocidad moderada (87 tokens/s frente a 103 tokens/s sin adaptador en una DGX Spark con un usuario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen3.6-35B-A3B (MoE) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se especifica en detalle) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se indican parámetros activos) |
| Longitud de contexto | No disponible (secuencias de entrenamiento de hasta 3.072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre el modelo base Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE). Según la model card, los módulos adaptados incluyen atención, atención lineal y el especialista compartido del MoE. La configuración de entrenamiento es: rango 16, alpha 32, dropout 0,05, optimizador AdamW con learning rate 1e-4 y secuencias de hasta 3.072 tokens.

El conjunto de entrenamiento consta de 4.842 pares pregunta-respuesta extraídos del subconjunto `trabalhista` del dataset Mangaba-Leis-QA, con un total de 4,8 millones de tokens, una época y 74 pasos de entrenamiento. El entrenamiento se realizó en una DGX Spark durante las madrugadas del 16 y 17 de diciembre de 2026. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto especializada en derecho laboral brasileño (CLT y legislación trabajista vigente).
- Respuesta a preguntas sobre artículos legales con citación del artículo correcto (95-98 % según la evaluación reportada).
- Integración con pipelines de recuperación aumentada (RAG) mediante los modelos Mangaba-Embed-Juridico y Mangaba-Rerank-Juridico.
- Servido como módulo LoRA seleccionable por petición en vLLM, sin cargar un segundo modelo en GPU.
- Capacidades de generación de texto del modelo base (no detalladas en la model card).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistencia legal interna en empresas brasileñas: el adaptador responde consultas sobre derechos y obligaciones laborales (vacaciones, horas extra, rescisión) citando el artículo de la CLT correspondiente, con una precisión reportada del 95-98 % en la citación.
- Sistemas de atención al empleado en RRHH: integrado en un chatbot con RAG sobre la legislación laboral, el modelo puede gestionar consultas multi-turno sobre convenios y derechos, usando los modelos de embedding y rerank jurídicos del mismo autor.
- Generación de borradores de comunicaciones laborales: redacción de notificaciones, cartas de despido o respuestas a requerimientos con base legal explícita, reduciendo el tiempo de revisión por parte de un abogado.
- Herramientas de compliance laboral: verificación de cláusulas contractuales y políticas internas frente a la CLT, señalando posibles incumplimientos y citando la normativa aplicable.
- Soporte a despachos de abogados laboralistas: primer nivel de triaje de consultas y recuperación de artículos relevantes antes de la revisión humana, con el modelo actuando como especialista sectorial sobre el base.
- Plataformas de formación y onboarding: generación de explicaciones didácticas sobre derechos laborales para empleados, con respuestas fundamentadas en la legislación vigente.
- Despliegue on-premise para empresas brasileñas con requisitos de soberanía de datos: el adaptador se sirve sobre el modelo base en datacenters locales, sin enviar consultas legales a servicios externos.

## Benchmarks y rendimiento

Evaluación con 60 preguntas de test sobre artículos de la legislación laboral, con respuesta de referencia y juicio por mangaba-titan (nota de 1 a 5 para el contenido):

| Sistema | Contenido ≥ 4 | Nota media | Cita el artículo correcto |
|---|---|---|---|
| Producción (titan + búsqueda jurídica afinada) | 82 % | 4,47 | 97 % |
| Trabalhista v6 (este adaptador, primera ronda) | 95 % | 4,83 | 95 % |
| Producción (misma búsqueda, 19/12/2026) | 83 % | 4,50 | 97 % |
| Trabalhista v6 + búsqueda de producción (19/12/2026) | 93 % | 4,77 | 98 % |

Velocidad medida en GPU DGX Spark con un usuario: 87 tokens/s con el adaptador y 103 tokens/s sin él.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,1 GB y se sirve sobre el modelo base Qwen3.6-35B-A3B, por lo que los requisitos de VRAM vienen determinados por el modelo base (no detallados en la información proporcionada).
- GPU recomendadas: la model card reporta mediciones en una DGX Spark; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible (depende del modelo base y de su cuantización, no documentada).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules trabalhista=mangaba-ai/Mangaba-Trabalhista-v6-LoRA`; el módulo se invoca con `"model": "trabalhista"`.
- Latencia y throughput estimados: 87 tokens/s con adaptador y 103 tokens/s sin adaptador en DGX Spark con un único usuario.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores LoRA legales en la información disponible. La única referencia comparativa es frente a la configuración de producción del propio sistema Mangaba (titan + búsqueda jurídica), con los resultados mostrados en la sección de benchmarks. Como referencia de categoría, el modelo base es Qwen3.6-35B-A3B (Apache 2.0), pero no se dispone de datos comparativos con otros modelos legales especializados.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo no sustituye la orientación de un abogado.
- El entrenamiento se limita a 4.842 pares del subconjunto `trabalhista` de Mangaba-Leis-QA; el rendimiento fuera de ese dominio o de la legislación laboral brasileña no está documentado.
- El idioma soportado es únicamente portugués (pt, pt-br); no se documenta soporte multilingüe.
- La evaluación se realizó con 60 preguntas y un juez automático (mangaba-titan), lo que introduce sesgo potencial del propio juez y un tamaño de muestra reducido.
- La longitud de contexto del modelo base no se especifica; las secuencias de entrenamiento fueron de hasta 3.072 tokens.
- La penalización de velocidad es de aproximadamente un 15 % (87 frente a 103 tokens/s).
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.6-35B-A3B) tiene su propia licencia Apache 2.0 que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-v6-LoRA
- Dataset: https://huggingface.co/datasets/mangaba-ai/Mangaba-Leis-QA
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo de embedding jurídico: https://huggingface.co/mangaba-ai/Mangaba-Embed-Juridico
- Modelo de rerank jurídico: https://huggingface.co/mangaba-ai/Mangaba-Rerank-Juridico
- Organización: https://huggingface.co/mangaba-ai
- Sitio web: https://www.mangaba.ia.br
