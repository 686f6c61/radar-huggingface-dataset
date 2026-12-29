# kerakin64/Qwen4-35B-A3B-zh-TW-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-zh-TW-abliterated-GGUF es una compilación en un único archivo GGUF de un ajuste fino de Qwen4-35B-A3B en chino tradicional (variante de Taiwán) al que se ha fusionado un LoRA de "abliteration" para reducir la tendencia del modelo a rechazar peticiones. El modelo base sobre el que se construye es `ezoushen/Qwen4-35B-A3B-zh-TW-GGUF` (revisión `541c154e`), que a su vez deriva del Qwen4-35B-A3B de Alibaba Cloud/Qwen Team; el LoRA fusionado es `Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf` (rank 2, alpha 2), obra de SC117.

El resultado es un archivo de 35,2 GB (cuantización UD-Q4_K_M) listo para `llama.cpp`, orientado a generación de texto conversacional con soporte de chino tradicional e inglés. Su relevancia radica en dos factores: por un lado, adapta un modelo MoE de ~35B parámetros totales al chino tradicional de Taiwán; por otro, elimina parcialmente las capas de rechazo, lo que lo hace interesante para investigaciones sobre seguridad y alineamiento, y problemático para despliegues en producción sin filtros adicionales.

La fusión modifica únicamente 78 tensores de los 912 totales (capas 8 a 33: `ffn_down_exps`, `ffn_down_shexp`, y `ssm_out` o `attn_output`), dejando el resto del modelo sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (MoE con componentes SSM y atención; el autor menciona tensores `ffn_down_exps`, `ffn_down_shexp`, `ssm_out` y `attn_output`) |
| Parametros totales | ~35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | UD-Q4_K_M (única incluida en este repositorio) |
| Idiomas soportados | Chino (tradicional, variante de Taiwán) e inglés |
| Licencia | CC BY-SA 4.0 (con componentes bajo Apache 2.0) |
| Formato de pesos | GGUF (un único archivo de 35,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token. La model card menciona explícitamente tensores de tipo `ssm_out` junto con tensores de atención estándar, lo que sugiere una arquitectura híbrida con componentes de espacio de estados (SSM) y de atención clásica, aunque la card no detalla la proporción ni la disposición exacta de estas capas.

El proceso de construcción consta de dos etapas: primero, un ajuste fino del Qwen4-35B-A3B para chino tradicional de Taiwán (realizado por ezoushen, con datos y metodología detallados en el repositorio base); segundo, la fusión en GGUF de un LoRA de abliteration (rank 2, alpha 2) de SC117 sobre las capas 8 a 33. El archivo se cuantizó con el método UD-Q4_K_M de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en chino tradicional (variante de Taiwán) e inglés.
- Capacidad de razonamiento indicada por la existencia de un "modo de pensamiento" (thinking mode) cuyos parámetros de muestreo se recomiendan en la model card del modelo base.
- Reducción de la tendencia a rechazar peticiones mediante abliteration (abliteración), lo que amplía el rango de contenidos que el modelo está dispuesto a generar.
- Compatible con `llama.cpp` (requiere una versión que incluya la PR #33626) y con `llama-server`.
- Formato de un solo archivo GGUF, pensado para despliegues con parámetros de cuantización UD-Q4_K_M.
- No se documentan capacidades de tool calling, visión, audio ni uso de agentes, aunque pueden existir en el modelo base sin que esta model card las mencione.

## Casos de uso

- Generación de texto en chino tradicional para productos dirigidos a Taiwán: el modelo está específicamente ajustado a la variante taiwanesa, lo que lo hace adecuado para aplicaciones de escritura, resumen y conversación en ese mercado.
- Investigación sobre alineamiento y seguridad: la versión abliterated permite estudiar el comportamiento de un modelo cuando se le reduce la tasa de rechazo, comparándolo con el modelo base original.
- Chat conversacional local en máquinas con GPU de consumo: con cuantización Q4_K_M y ~3B parámetros activos, el modelo puede ejecutarse con `llama.cpp` en configuraciones de VRAM moderada.
- Evaluación de la calidad de la fusión de LoRA: el repo identifica exactamente qué 78 tensores fueron modificados, lo que facilita auditar el efecto de la abliteration en un trabajo de investigación.
- Prototipado de sistemas bilingües chino tradicional/inglés: el modelo cubre ambos idiomas y puede usarse en pruebas de código abierto antes de pasar a un modelo más grande.
- Base para ajustes finos posteriores: al ser un GGUF Q4_K_M, sirve como referencia de cuantización; para nuevas fusiones de LoRA se requeriría el modelo sin cuantizar o reconstruir el proceso sobre el original.
- No es adecuado como modelo de producción sin un filtro de contenido, dado que la abliteration elimina parte de las barreras de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que las métricas del modelo base (tasa de mezcla de caracteres simplificados y puntuaciones de benchmark) no se midieron sobre este archivo, por lo que no deben extrapolarse.

## Requisitos de hardware

- El archivo Q4_K_M ocupa 35,2 GB en disco.
- Para inferencia completa en GPU se necesita VRAM equivalente al tamaño de los pesos más el overhead de contexto; con 32K de contexto los requisitos son elevados (por encima de 40 GB de VRAM, estimación no confirmada).
- En GPUs de consumo: el modelo completo (35B) no cabe en una GPU de 24 GB con Q4_K_M; sí puede ejecutarse con descarga parcial de capas a RAM (offloading), con la consiguiente penalización de velocidad.
- GPU recomendadas (no documentadas en la card): configuraciones con 48 GB o más de VRAM para inferencia holgada en Q4_K_M.
- El bajo número de parámetros activos (~3B) favorece la velocidad de generación (tokens por segundo) frente a modelos densos de tamaño similar, aunque no se han publicado cifras de throughput ni latencia.
- Despliegue: `llama.cpp` y `llama-server` (versión con PR #33626); el ejemplo de la card usa `llama-server -m Qwen4-35B-A3B-zh-TW-abliterated-UD-Q4_K_M.gguf -c 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-zh-TW-abliterated-GGUF | ~35B totales / ~3B activos | No especificada (ejemplo 32K) | CC BY-SA 4.0 | Hugging Face (este repo) |
| ezoushen/Qwen4-35B-A3B-zh-TW-GGUF | ~35B totales / ~3B activos | No especificada | CC BY-SA 4.0 (probable) | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | ~35B totales / ~3B activos | No especificada | No indicada | Hugging Face |
| Qwen4-35B-A3B original (Alibaba Cloud) | ~35B totales / ~3B activos | No disponible en esta info | Apache 2.0 | No indicada en esta ficha |

Los benchmarks comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce el rechazo del modelo, por lo que puede generar contenido dañino, ilegal o inapropiado; el usuario debe añadir sus propias salvaguardas y asumir la responsabilidad del uso de las salidas.
- Las métricas publicadas en el modelo base no fueron recalculadas para este archivo, por lo que no pueden aplicarse directamente.
- El archivo GGUF conserva los metadatos del modelo base: los campos `general.name` y `general.description` no mencionan la fusión del LoRA de abliteration, lo que dificulta su identificación automática.
- Licencia CC BY-SA 4.0: cualquier obra derivada debe compartirse bajo la misma licencia o una compatible, y es obligatorio mantener la atribución y el archivo `NOTICE`.
- Incluye componentes bajo Apache 2.0 (Qwen4-35B-A3B de Alibaba Cloud/Qwen Team, cuantización GGUF de Unsloth, LoRA de LPFchan y de SC117), cuyos términos completos figuran en `LICENSE-APACHE-2.0`.
- El modelo es una publicación independiente sin aval de Qwen Team, Unsloth, ezoushen, LPFchan, SC117 ni los autores de los datasets.
- Solo se ha cuantizado en UD-Q4_K_M; no se ofrecen otros niveles de cuantización en este repositorio.
- El repositorio tiene 0 descargas y 0 "likes": no hay evidencia de uso ni validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kerakin64/Qwen4-35B-A3B-zh-TW-abliterated-GGUF
- Modelo base: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-GGUF
- LoRA de abliteration de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
