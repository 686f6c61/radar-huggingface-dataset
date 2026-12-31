# AlwaysFartin/DeepSeek-V4.1-Flash-1214-IQ1S-VISION

## Resumen

DeepSeek-V4.1-Flash-1214-IQ1S-VISION es un contenedor multimodal en formato Radiance (`.rad`) publicado por AlwaysFartin a partir del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Su objetivo es habilitar capacidades de visión en el linaje cuantizado IQ1_S de DeepSeek V4.1 Flash, que originalmente se distribuyó como checkpoint solo de texto y carecía por completo de tensores de la torre de visión (`v.*`).

La pieza clave es que no se trata de una recuantización: el contenedor reutiliza byte a byte los planos cuantizados del donante IQ1_S mediante `rad-convert --reuse` y añade de forma estructural la torre de visión completa (266 tensores: 259 de `vision.*`, 4 de `aligner.*` y 3 raíz `image_*`), además del "engram plane" completo, incluido el tensor `per_layer_token_embd.weight` de 103 GiB. El resultado es un contenedor de 252 GiB que declara visión de forma nativa en el plugin `deepseek41` de Radiance, sin sidecar.

Es relevante porque permite servir un modelo multimodal de gran tamaño con una GPU de consumo de 16 GiB de VRAM y una máquina con 124 GiB de RAM de sistema, manteniendo una ventana de contexto completa de 262.144 tokens con visión activada y sin coste medible en la inferencia de texto respecto a la variante solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión ViT con patch size 14, aligner y engram plane) segun el plugin `deepseek41` (`hyv4flash`) de Radiance |
| Parametros totales | no disponible (el contenedor declara 30.275 tensores de pesos; 134,92 GiB de planos cargados en el arranque) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (KV de 597,97 MiB para 262.714 tokens) |
| Tipos de cuantizacion | IQ1_S (plano de pesos principal); torre de vision en el contenedor sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Radiance `.rad` (equivalente a GGUF en el etiquetado del autor) |
| Motor requerido | Radiance >= 2.13 con el plugin stock `deepseek41` |
| Tamano del contenedor | 252 GiB (271,6 GB de repositorio) |
| Torre de vision | 266 tensores, 925,85 MiB fijados en RAM de host |
| Maximo de parches de imagen | 9.216 (`mm-max-patches`), equivalente a `max_vit_seq_len`: 1.806.336 px por pasada |

## Arquitectura y entrenamiento

El contenedor conserva la arquitectura del modelo base DeepSeek V4.1 Flash 1214 según la declara el plugin `deepseek41` (`hyv4flash`) de Radiance: un transformer con una capa de "engram" asociada a los identificadores de capa `[1,14]`, que requirió cuatro constantes derivadas (`engram.token_map`, `engram.layer_multipliers`, `engram.head_vocab_sizes`, `engram.head_offsets`) calculables desde `config.json` y `tokenizer.json`. Uno de los tensores del plano engram es `per_layer_token_embd.weight`, de 103 GiB. Sobre esa base se declara de forma nativa una torre de visión compuesta por un ViT con `vision.patch_size=14`, un embed de parche `vision.patch_embed.proj.weight` de forma `[1024, 588]` que el contenedor declara como `[1024, 592]` (las 4 últimas columnas son relleno a cero para alinear K a múltiplos de 8 en la GEMM del stem), un aligner de 4 tensores y 3 tensores raíz `image_*`.

No hay información sobre el entrenamiento original del modelo base en la model card: no se indican número de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de construcción del contenedor: (1) reutilización byte a byte de los planos cuantizados del donante IQ1_S (243 GiB, sin recuantizar, unos 6 minutos); (2) fijación de `vision_config.patch_size=14` para que el plugin declare el encoder de forma nativa y los 266 tensores de la torre entren en el contenedor como entradas `v.*` de primera clase, evitando colisiones con un sidecar; y (3) incorporación de las constantes de engram, con validación redundante contra el script `scripts/engram_tables.py` de Radiance. La etiqueta `uncensored` sugiere que el linaje procede de una destilación sin censura, pero la model card no detalla el método.

## Capacidades

- Generación de texto y razonamiento sobre la base DeepSeek V4.1 Flash 1214.
- Procesamiento de imágenes y texto-a-texto (`image-text-to-text`): la torre de visión está embebida y declarada de forma nativa, con soporte de hasta 9.216 parches de imagen (1.806.336 px) por pasada.
- Capacidad multimodal verificada: la model card documenta lectura de contenido plantado (`ABYSS-8842`) sobre una imagen renderizada.
- Ventana de contexto completa de 262.144 tokens con visión activada simultáneamente.
- Decodificación especulativa configurable (`num-speculative-tokens: 5`, `spec-ngram: 5`) en el servidor de referencia.
- Despliegue con partición de pesos en disco (`weights-disk-tier: true`) y torre de visión fijada en RAM de host.
- Linaje "uncensored": etiquetado por el autor, sin detalles en la model card sobre el procedimiento aplicado.
- Soporte de function calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en una workstation con GPU de consumo: servir el modelo con 16 GiB de VRAM y 124 GiB de RAM de sistema gracias al empaquetado del plano de pesos cuantizado y la torre de visión fijada en RAM. Adecuado porque la model card documenta el arranque completo en 33 s y la KV en 597,97 MiB incluso con la ventana de 262.144 tokens.
- Análisis de documentos extensos con imágenes: combinar la ventana de 262.144 tokens con la lectura de imagen permite procesar informes, capturas o diagramas junto a texto largo en una sola pasada, sin truncar el contexto.
- Extracción de información de imágenes en pipelines locales: lectura de valores, etiquetas o marcas concretas de una imagen (verificado con `ABYSS-8842`), útil para OCR ligero o verificación de contenido en entornos sin salida a internet.
- Prototipado de asistentes de visión sin GPU de datacenter: al cargar la torre (925,85 MiB) en RAM y escalar con la decodificación especulativa, permite iterar en investigación sobre modelos de gran tamaño con hardware AM5/RX 9070 XT.
- Evaluación y estudio de cuantizaciones extremas: IQ1_S sobre un modelo de este tamaño es un caso límite interesante para medir el impacto de la cuantización a ~1 bit en tareas de texto y visión; el contenedor permite la comparación A/B con la variante solo de texto.
- Reproducibilidad de conversiones: los scripts incluidos (`ds41-vision-fetch.sh`, `ds41-vision-build.sh`, `ds41-tower-extract.py`, `engram-const-ds41.py`) sirven para auditar y reconstruir el proceso de empaquetado de torres de visión y constantes de engram en la familia Radiance.

## Benchmarks y rendimiento

Mediciones publicadas por el autor el 2026-12-28 en una RX 9070 XT de 16 GiB, plataforma AM5 de consumo y Radiance 2.13. Decodificación: generación de 300 tokens a temperatura 0. Prefill: prompt en frío de ~9,3k tokens con nonces únicos. Dos pasadas por variante.

| Metrica | IQ1_S solo texto | Esta variante con visión |
|---|---|---|
| Decode (t/s) | 21,6 / 24,9 | 20,8 / 24,5 |
| Prefill en frio de ~9,3k tokens (t/s) | 932 / 912 | 998 / 1026 |
| KV en tarjeta | 597,97 MiB / 262.714 tokens | 597,97 MiB / 262.714 tokens |

Datos adicionales de arranque: 30.275 pesos / 134,92 GiB de planos cargados en 33 s; torre de visión de 925,85 MiB fijada en RAM de host. La conclusión del autor es que la visión no añade coste medible a la inferencia de texto. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 16 GiB es suficiente; la model card indica que arranca con `card-headroom-mib {0: 128}` y que la KV ocupa ~0,6 GiB con los ajustes recomendados (597,97 MiB para 262.714 tokens).
- RAM de sistema: el modelo fija ~101 GiB de pool de host (`host-pool-mib: 102400`), por lo que se recomienda una máquina de clase 124 GiB o reducir `host-pool-mib`.
- Disco: 252 GiB para el contenedor `.rad`, con NVMe recomendado; también funciona con pesos escalonados en disco sobre HDD (`weights-disk-tier: true`).
- GPU probada: AMD RX 9070 XT de 16 GiB en plataforma AM5 de consumo. No hay datos publicados para A100, H100, RTX 4090 u otras GPU.
- Opciones de despliegue: motor Radiance >= 2.13 con el plugin stock `deepseek41`, usando `serve/ds41-iq1s-vision.serve.yaml` y `serve/chat_template.jinja` como `override-chat-template`. Sin `weight-sidecar`, porque la torre ya está dentro del contenedor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: los valores medidos figuran en la sección de benchmarks (decodificación ~21-25 t/s, prefill ~1.000 t/s en frío sobre 9,3k tokens); no se publican mediciones de latencia por petición ni de throughput multimodal.
- Ajustes recomendados en el YAML: `mm-max-patches: 9216`, `vision-tower-placement: ram`, `host-pool-mib: 102400`, `weights-disk-tier: true`, `num-speculative-tokens: 5`, `spec-ngram: 5`.

## Comparativa con modelos similares

| Modelo | Formato | Vision | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQ1S-VISION (este) | Radiance `.rad` | Si, torre embebida (266 tensores) | 262.144 | MIT | HF (`AlwaysFartin`), 13 descargas |
| IQ1_S donante (`deepseek41-1214-ud-iq1s.rad`) | Radiance `.rad` | No (0 tensores `v.*`, `patch_size=0`) | 262.144 | No disponible | Referenciado en la model card, no enlazado |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (oficial) | Checkpoint HF (shards, 475,3 GiB) | Si (torre en los shards oficiales) | No disponible | No disponible en la ficha | Hugging Face |
| Otras conversiones de la familia `deepseek41` | Radiance `.rad` | No (la model card indica que las conversiones funcionan solo si se omiten las constantes de engram) | No disponible | No disponible | No disponible |

La diferencia diferencial del modelo es la combinación de cuantización IQ1_S, torre de visión nativa y plano de engram completo en un único contenedor; el checkpoint oficial tiene los pesos sin cuantizar y no se sirve con la misma huella de memoria. No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ1_S es extremadamente agresiva: los planos de pesos operan cerca de 1 bit, con lo que cabe esperar degradación en tareas sensibles a la precisión respecto al checkpoint oficial; la model card solo verifica la igualdad de texto con la variante solo de texto, no contra el modelo original.
- La generación de la torre de visión y del plano de engram se hizo mediante scripts del propio autor; aunque el proceso está documentado y verificado (sha256, comparación de constantes), conviene revisarlo antes de uso en producción.
- La etiqueta `uncensored` indica que el linaje procede de una destilación sin censura; no hay información sobre sesgos, seguridad ni comportamiento en dominios sensibles.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El requisito de ~101 GiB de RAM de host es alto para equipos de consumo, y el almacenamiento de 252 GiB conviene que sea NVMe para mantener el rendimiento.
- El modelo depende de un motor específico (Radiance >= 2.13) y de un plugin concreto (`deepseek41`); no hay portabilidad documentada a vLLM, llama.cpp u Ollama.
- La licencia MIT del contenedor no aclara las condiciones de redistribución del modelo base oficial ni la del linaje destilado; el autor no incluye esa información en la model card.
- El repositorio tiene 13 descargas y 1 "like"; la validación comunitaria es mínima.
- La configuración de referencia fuerza `vision-tower-placement: ram`; un cambio de placement cambia el reparto de VRAM y puede romper el arranque en tarjetas de 16 GiB.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/AlwaysFartin/DeepSeek-V4.1-Flash-1214-IQ1S-VISION
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance (referenciado por la model card): no disponible
- Paper, blog o demo oficiales: no disponible
- Scripts de construcción citados en el repositorio: `build/ds41-vision-fetch.sh`, `build/ds41-vision-build.sh`, `build/ds41-tower-extract.py`, `build/engram-const-ds41.py`, `recipe/container-tensor-names.txt`, `serve/ds41-iq1s-vision.serve.yaml`, `serve/chat_template.jinja`, `SHA256SUMS` (todos dentro del repositorio enlazado arriba)
