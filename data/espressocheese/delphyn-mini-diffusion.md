# espressocheese/delphyn-mini-diffusion

## Resumen
Delphyn Mini Diffusion es un proyecto experimental de `espressocheese` que aspira a ser el modelo de la tier Mini (16 GB) de Flipper One dentro de la familia Delphyn v0.2. Se plantea como un fine-tune de DiffusionGemma 26B A4B de Google, un modelo de difusión por bloques que no genera token a token, sino que escribe bloques de 256 tokens y los refina en varias pasadas sucesivas.

El modelo base tiene 25,8 mil millones de parámetros totales con 3,8 mil millones activos por token mediante mezcla de expertos (8 de 128 expertos), 30 capas, tamaño oculto de 2816, vocabulario de 262.144 tokens y una ventana de contexto de hasta 256K tokens. La propuesta de valor es evaluar si la difusión por bloques resulta viable en dispositivos pequeños cuando se acelera con NPU o GPU, dado que en CPU el coste por pasada es prohibitivo.

Es relevante ahora como experimento de arquitectura más que como modelo listo para producción: según la propia model card, el modelo todavía no ha sido entrenado ("Experimental. Not trained yet") y las dos versiones previstas (LoRA y fine-tune completo) están en cola. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer por bloques con mezcla de expertos (MoE), derivada de DiffusionGemma 26B A4B |
| Parametros totales | 25,8B (modelo base) |
| Parametros activos | 3,8B por token (8 de 128 expertos) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | Q4_K_M mencionada en la model card (fichero de 16,8 GB para el base); no se listan otras |
| Idiomas soportados | No disponible (el campo `language` no aparece en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (no se especifica safetensors ni GGUF en la informacion proporcionada) |

Otros datos de arquitectura del modelo base: 30 capas, tamaño oculto 2816, vocabulario 262.144 tokens, generación en bloques de 256 tokens refinados en varias pasadas.

## Arquitectura y entrenamiento
El modelo se basa en DiffusionGemma 26B A4B, un transformer de difusión por bloques con mezcla de expertos. A diferencia de un modelo autorregresivo convencional, no emite un token cada paso: genera un bloque de 256 tokens y lo refina en varias pasadas, sustituyendo y corrigiendo tokens de forma iterativa. La parte de mezcla de expertos mantiene un coste de inferencia bajo (3,8B parámetros activos de 25,8B totales) pese al tamaño del modelo.

El entrenamiento previsto utiliza el conjunto `espressocheese/delphyn-v0.2-data` con una pérdida de difusión por bloques: se reemplazan tokens aleatorios dentro de un bloque de respuesta y el modelo aprende a restaurarlos. Están previstas dos variantes en cola: un LoRA sobre las capas de atención entrenado en un PC con NVIDIA (rama `v0.2-lora`) y un fine-tune completo entrenado en un Mac con Metal (rama `v0.2-full`), en el que se congelan las partes de visión y audio. No se indica número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO. Tampoco hay detalles sobre decodificación especulativa u otras optimizaciones en la información disponible.

## Capacidades
- Generación de texto mediante difusión por bloques (256 tokens por bloque, refinados en varias pasadas).
- Razonamiento y generación de respuestas a partir de un modelo base conversacional (`-it`) de Google.
- No soporta tool calling ni function calling: según la model card, como el resto de modelos v0.2, no llama a herramientas; el sistema que lo ejecuta hace la búsqueda en los knowledge packs (`delphyn-rag`) e inyecta los pasajes relevantes en un bloque de referencia dentro del mensaje.
- Capacidad multilingüe: no disponible (no se documentan idiomas soportados).
- Capacidades especiales: experimentación con aceleración por NPU/GPU para difusión por bloques en dispositivos pequeños.
- Partes de visión y audio presentes en el modelo base, congeladas durante el fine-tune completo.

## Casos de uso
- Evaluación de inferencia en dispositivos con NPU: el objetivo declarado del experimento es medir si la difusión por bloques, que se beneficia del procesamiento por lotes, resulta lo bastante rápida en NPU o GPU para dispositivos pequeños. Se usaría ejecutando el modelo en un SoC con acelerador y midiendo el tiempo por pasada frente a la CPU.
- Asistente local con recuperación aumentada (RAG): el sistema anfitrión ejecuta la búsqueda sobre `delphyn-rag` e inyecta los pasajes como bloque de referencia; el modelo genera la respuesta refinando bloques de 256 tokens, lo que encaja con respuestas largas y bien estructuradas en local.
- Generación de texto en streaming no autorregresiva: para aplicaciones que aceptan latencia inicial mayor pero luego entregan bloques completos de texto, el modelo puede generar párrafos de 256 tokens de una vez en lugar de token a token.
- Investigación sobre modelos de difusión para texto: sirve como banco de pruebas para comparar calidad y velocidad de difusión por bloques frente a transformers autorregresivos en tareas de generación y restauración de texto enmascarado.
- Prototipado de la tier Mini (16 GB) de Flipper One: al estar pensado para esa restricción de memoria, se usaría para validar cuantizaciones y flujos de despliegue en un presupuesto de 16 GB antes de integrarlo en el producto.
- Fine-tuning adicional sobre datos propios: al ser Apache-2.0 y estar previstas ramas LoRA y full fine-tune, podría servir de base para adaptar el modelo a dominios concretos con hardware modesto (LoRA) o con GPU/Mac con Metal.
- Benchmarking de decodificación por bloques en CPU: aunque lenta (en un RK3588, unas 90 s por pasada con el modelo base), la ejecución en CPU permite generar referencias de calidad y medir el impacto de reducir pasadas o bloques.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El modelo no está entrenado aún; los datos de memoria se refieren al modelo base DiffusionGemma 26B A4B.
- VRAM estimada en cuantización Q4_K_M: fichero de 16,8 GB, ligeramente por encima del objetivo de 16 GB de la tier Mini de Flipper One.
- Para el fine-tune completo se menciona ejecución en un Mac con Metal; para el LoRA, un PC con GPU NVIDIA.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPUs de consumo.
- Latencia observada: en CPU sobre un RK3588, alrededor de 90 s por pasada de refinamiento con el modelo base. No hay datos de throughput en GPU o NPU.
- Opciones de despliegue: no se documentan (no hay referencia a vLLM, llama.cpp, Ollama, TGI ni similares en la información disponible, aunque la referencia a Q4_K_M sugiere el ecosistema GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Delphyn Mini Diffusion (espressocheese) | 25,8B totales / 3,8B activos (base) | Hasta 256K (base) | Difusión por bloques + MoE | Apache-2.0 | Experimental, sin entrenar |
| DiffusionGemma 26B A4B (Google) | 25,8B totales / 3,8B activos | Hasta 256K | Difusión por bloques + MoE | Apache-2.0 | Publicado (modelo base) |
| Otros modelos Delphyn v0.2 de espressocheese | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay más modelos comparables identificables en la información proporcionada. Frente a su propio modelo base, la diferencia de Delphyn Mini Diffusion es únicamente el fine-tune planificado sobre `delphyn-v0.2-data`; no hay datos de rendimiento comparado.

## Limitaciones y advertencias
- El modelo no ha sido entrenado: la model card indica explícitamente "Experimental. Not trained yet". No debe usarse en producción ni evaluarse por calidad.
- El peso cuantizado Q4_K_M del modelo base ocupa 16,8 GB, por encima de los 16 GB del objetivo de la tier Mini, por lo que puede no caber en el presupuesto de memoria previsto.
- En CPU el coste es alto: unas 90 s por pasada de refinamiento en un RK3588 con el modelo base; el número de pasadas por bloque multiplica esa latencia.
- No hay soporte de tool calling ni function calling: las herramientas y el RAG los gestiona el entorno de ejecución.
- No se documentan idiomas soportados, sesgos ni evaluación de alucinación del fine-tune.
- Las partes de visión y audio del modelo base no se entrenan en la versión full fine-tune (quedan congeladas).
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de entrenamiento y de benchmarks impide hablar de fiabilidad o de idoneidad para producción.
- No se especifican formatos de pesos ni herramientas de despliegue, lo que complica la reproducibilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/espressocheese/delphyn-mini-diffusion
- Modelo base DiffusionGemma 26B A4B: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Dataset de entrenamiento Delphyn v0.2: https://huggingface.co/datasets/espressocheese/delphyn-v0.2-data
- Dataset de knowledge packs Delphyn RAG: https://huggingface.co/datasets/espressocheese/delphyn-rag
