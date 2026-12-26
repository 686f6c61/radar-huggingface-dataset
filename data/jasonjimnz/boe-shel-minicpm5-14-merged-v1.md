# jasonjimnz/BOE-SHEL-minicpm5-14-merged-v1

## Resumen

BOE-SHEL-minicpm5-14-merged-v1 es un chequeo de pesos completos derivado de MiniCPM5-2B mediante fine-tune con LoRA y posterior fusión (`merge_and_unload`), orientado a generación de texto en el dominio legal y con etiqueta de idioma español (`es`). Lo publica el usuario jasonjimnz dentro de una cadena iterativa de entrenamiento denominada BOE-SHEL, donde cada iteración parte del modelo ya fusionado de la anterior.

El modelo resuelve la tarea de generación conversacional con especialización temática legal, pero su documentación pública es mínima: no se publican datos de evaluación ni la composición del dataset. Es relevante ahora porque ilustra un patrón de publicación automática desde un pipeline propio de entrenamiento (`train/chain.py`), con licencia MIT y formato compatible con transformers y text-generation-inference, lo que facilita su despliegue inmediato pese a la falta de validación publicada.

Por tamaño (alrededor de 2.500 millones de parámetros según los metadatos del Hub), se sitúa en la gama de modelos pequeños desplegables en GPU de una sola tarjeta o en hardware de gama de consumo, aunque el repositorio ocupa 5,0 GB por los pesos en safetensors sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (tag `llama` en el Hub; no se detalla configuración de capas ni mecanismos adicionales) |
| Parametros totales | 2.516.756.480 (según metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica peso completo en safetensors) |
| Idiomas soportados | español indicado mediante etiqueta `es`; no se detalla cobertura multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `jasonjimnz/MiniCPM5-2B` como base original y base de esta iteración, sobre el que se aplicó un fine-tune con LoRA en GPUs dedicadas anónimas ("Nan dedicated GPUs") con datos en formato JSONL de tipo `messages`. Posteriormente se realizó la fusión de los adaptadores LoRA mediante PEFT (`merge_and_unload`) en CPU, generando un checkpoint de safetensors con pesos completos. El checkpoint de entrenamiento se identifica como `ckpt-minicpm5-14-it1`, correspondiente a la iteración 2 de la cadena `minicpm5`, temática `14`.

El dataset de entrenamiento es privado: se describe como un sub-dataset generado para el tema, almacenado en RustFS, y se referencia un "ledger BOE-SHEL" del bucle de entrenamiento. No se aportan detalles sobre número de tokens, composición, uso de RLHF/DPO, ni innovaciones técnicas adicionales en arquitectura o decodificación.

## Capacidades

- Generación de texto en formato conversacional, orientada a dominio legal según las etiquetas `legal` e `instruct`.
- Funcionamiento en modo instruct: el autor indica datos en formato JSONL `messages`, lo que apunta a un ajuste para completar instrucciones y diálogo.
- Generación en español como idioma objetivo declarado.
- Compatibilidad con text-generation-inference y con endpoints de despliegue del Hub (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multietapa o modo de etiquetas think: no disponible en la documentación.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Clasificación y resumen de documentos legales: como modelo ajustado al dominio legal, puede utilizarse para resumir escritos, contratos o textos normativos, siempre que se valide en el corpus real del proyecto dado que no hay documentación de su calidad.
- Asistencia conversacional sobre normativa: el formato `instruct` permite construir un asistente de consulta legal en español con prompts de sistema regulados.
- Extracción estructurada de cláusulas: uso con plantillas en `messages` para devolver campos concretos de un contrato o de un expediente.
- Generación de borradores en contextos administrativos: con un prompt y ejemplos en español puede redactar plantillas de recursos, notificaciones o informes legales.
- Prototipado interno de asistentes jurídicos: al ser un modelo de ~2,5B parámetros y licencia MIT, es adecuado para pruebas en equipos con una sola GPU y despliegues locales.
- Investigación sobre fine-tune encadenado: sirve como ejemplo reproducible de un flujo LoRA + merge automático documentado en el proprio repo.
- Integración en pipelines de generación de texto en español: queda disponible como backend de `transformers` y `text-generation-inference` en infraestructura estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16 para pesos completos: aproximadamente 5,0 GB (2,5B parámetros a 2 bytes por parámetro), más margen para activaciones y caché KV; en la práctica, se recomienda entre 6 y 8 GB de VRAM.
- VRAM en cuantización: no está publicada por el autor; un modelo de este tamaño podría caber en 4-8 bits con herramientas externas de cuantización, pero esas conversiones no se ofrecen en el repo.
- GPU recomendadas: tarjetas de 8-16 GB, como RTX 4080/4090, L4 o A10G, son suficientes para inferencia en fp16 o bf16; A100/H100 quedan sobredimensionadas para el tamaño.
- Hardware de consumo: el modelo cabe en GPUs de consumo con al menos 8 GB de VRAM; en configuraciones de 6 GB hará falta cuantización externa.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el tag `endpoints_compatible` lo sugiere) y, según la compatibilidad de la arquitectura llama que indica el Hub, podría utilizarse con `llama.cpp` u Ollama si se genera una conversión GGUF (no publicada).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-minicpm5-14-merged-v1 | ~2,5B | no disponible | MIT | Hugging Face (este repo) |
| jasonjimnz/MiniCPM5-2B (base) | ~2,5B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de ~2-3B de la misma categoría (p. ej., modelos instruct en español publicados en Hugging Face) | no disponible | no disponible | no disponible | no disponible |

La comparativa sustantiva con modelos de tamaño similar no puede elaborarse por falta de datos de arquitectura, contexto y benchmarks del propio modelo.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados; el propio autor indica "sin eval registrado todavía".
- El dataset de entrenamiento es privado, por lo que no se puede auditar la calidad, sesgos ni origen de los datos legales.
- La documentación no detalla longitud de contexto, tipo de cuantización ni idiomas soportados explícitamente; solo hay una etiqueta `es` que orienta el dominio del ajuste.
- Es un modelo pequeño (~2,5B parámetros): cabe esperar mayor tasa de error en razonamiento jurídico complejo y riesgo notable de alucinación en citas de normas y jurisprudencia.
- Riesgo alto en producción legal: no debe presentarse como fuente autorizada de asesoramiento jurídico; requiere revisión humana y validación documental.
- El checkedpoint es resultado de un ajuste encadenado en varias iteraciones sobre merged anteriores, lo que puede acumular deriva respecto al modelo base; no se documenta el diferencial frente a la base.
- Licencia MIT permisiva, sin restricciones de uso comercial reseñadas por el autor, aunque conviene confirmar los términos de la base idealmente.
- El repo ocupa 5,0 GB; descargar y cargar requiere espacio en disco y RAM/VRAM suficientes.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-14-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información disponible.
