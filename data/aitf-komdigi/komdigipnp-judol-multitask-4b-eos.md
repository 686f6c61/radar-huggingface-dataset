# aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos

## Resumen

KomdigiPNP-judol-multitask-4b-eos es un modelo de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Base mediante fine-tuning supervisado (SFT) con QLoRA de 4 bits y posterior merge de pesos. Lo desarrolla el usuario aitf-komdigi y esta especializado en una tarea muy concreta: clasificar comentarios en indonesio como apuestas online ilegales (`JUDOL`) o no (`BUKAN_JUDOL`) y extraer entidades (palabras clave y observaciones) de esos comentarios. El modelo es multilingue solo en la practica para indonesio, con licencia Apache 2.0 y publicado en Hugging Face con 13 descargas y 0 likes en el momento de la consulta.

Su relevancia radica en que resuelve un problema de moderacion de contenido en un idioma y dominio especificos con un modelo pequeno (4B) que cabe en GPU de consumo y se puede servir con vLLM o llama.cpp. El checkpoint `main` contiene pesos FP16 fusionados para vLLM y la rama `gguf` ofrece una unica cuantizacion Q4_K_M. El modelo usa la etiqueta EOS nativa `<|endoftext|>` (ID 151643) y requiere desactivar el modo thinking durante la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, derivado de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 2048` |
| Tipos de cuantizacion | FP16 (rama `main`), GGUF Q4_K_M (rama `gguf`) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rama `main`), GGUF (rama `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3 con 4.022 millones de parametros. Sobre esa base se aplico un fine-tuning supervisado (SFT) con QLoRA de 4 bits sobre un dataset gabinete combinado denominado v12, correspondiente al run `20261213_144317`. Los pesos resultantes se fusionaron (merge) y se publicaron en FP16 en la rama `main`.

El entrenamiento cubre dos tareas diferenciadas: clasificacion de comentarios con un encabezado `[Platform: <platform>]` y extraccion de entidades sobre comentarios crudos sin encabezado. La model card indica que, en un flujo combinado, la extraccion debe invocarse solo tras una clasificacion `JUDOL`, aunque la evaluacion presentada mide ambas tareas por separado. No se detalla la composicion del dataset ni el numero de tokens de entrenamiento. El modelo emplea la etiqueta EOS nativa `<|endoftext|>` (151643) y requiere `enable_thinking=False`; no debe sobrescribirse el EOS a 151645 ni usarse la plantilla de chat de otro checkpoint.

## Capacidades

- Clasificacion binaria de comentarios en indonesio en las etiquetas `JUDOL` y `BUKAN_JUDOL`, con un campo `reasoning` y un `confidence_score` entero de 0 a 100.
- Extraccion de entidades de comentarios crudos: devuelve cuatro listas (`remarks_raw`, `remarks_clean`, `keywords_raw`, `keywords_clean`) con pares de cita y forma limpia.
- Salida estructurada en JSON validable mediante JSON Schema, con `additionalProperties: false`.
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI de vLLM (el ejemplo usa el cliente `openai`).
- Capacidad de razonamiento opcional via modo thinking de Qwen3, aunque la model card recomienda desactivarlo (`enable_thinking=False`) para estas tareas.
- Capacidades multilingues limitadas al indonesio; no se documenta soporte para otros idiomas.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Moderacion de comentarios en redes sociales: el modelo clasifica comentarios en indonesio con un encabezado de plataforma (por ejemplo `[Platform: instagram]`) y devuelve `JUDOL` o `BUKAN_JUDOL` con un `confidence_score` que permite priorizar revisiones humanas.
- Filtrado previo en pipelines de contenido generado por usuarios: se integra en un servicio vLLM y se invoca con `temperature=0` y `max_tokens=288` para clasificar cada comentario antes de publicarlo.
- Extraccion de indicios de apuestas ilegales: sobre comentarios marcados como `JUDOL`, el modelo devuelve `keywords_raw`/`keywords_clean` y `remarks_raw`/`remarks_clean`, que se validan contra el comentario original para alimentar bases de datos de senales.
- Analisis forense de conversaciones: el par de listas `_raw` y `_clean` permite reconstruir citas exactas y su forma normalizada, util para informes de moderacion auditables.
- Despliegue en GPU de consumo: al ser un modelo de 4B con cuantizacion Q4_K_M, puede ejecutarse con llama.cpp u Ollama en equipos con 8-12 GB de VRAM para clasificacion en lote.
- Servicio de inferencia con vLLM: la rama `main` en FP16 esta pensada para `vllm serve` con `--dtype half --max-model-len 2048`, permitiendo atender peticiones concurrentes con la API compatible con OpenAI.
- Deteccion de spam y fraude en comentarios de plataformas de pago: el campo `reasoning` y el `confidence_score` sirven como senal adicional para sistemas de riesgo.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen del run fuente y se midieron sobre 1.666 comentarios de clasificacion y 977 de extraccion con EOS nativo. La propia model card advierte de que no son resultados de re-test de los pesos FP16 ni GGUF.

| Metrica de test | Score |
|---|---:|
| Macro F1 clasificacion | 99,70% |
| F1 `JUDOL` | 99,70% |
| F1 `BUKAN_JUDOL` | 99,70% |
| F1 confidence >= 85 | 96,33% |
| Strict F1 `keywords_clean` | 94,74% |
| Strict F1 `remarks_clean` | 75,75% |
| Coincidencia completa de extraccion | 63,77% |
| EOS nativo clasificacion | 100,00% |
| EOS nativo extraccion | 99,90% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GB en FP16 para los pesos de 4.022 millones de parametros, mas overhead de cache KV; en Q4_K_M se reduce a aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en produccion; RTX 4090 o RTX 3090 para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando la cuantizacion Q4_K_M (rama `gguf`), y en tarjetas con 12-16 GB en FP16.
- Opciones de despliegue: vLLM (rama `main`, FP16), llama.cpp u Ollama (rama `gguf` Q4_K_M), y TGI por la etiqueta `text-generation-inference` del repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-judol-multitask-4b-eos | 4.022 M | no disponible (ejemplo con 2048) | Macro F1 99,70% en clasificacion JUDOL; extraccion con F1 estricto 75,75%-94,74% | Apache 2.0 | Hugging Face, ramas `main` y `gguf` |
| Qwen/Qwen3-4B-Base | 4.000 M aprox. | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| aitf-komdigi/KomdigiPNP-judol-multitask-4b | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint distinto, no solo cambio de formato) |

La model card indica que el checkpoint `KomdigiPNP-judol-multitask-4b` es un checkpoint diferente y no una mera conversion de formato del mismo peso, por lo que no debe tratarse como equivalente. No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para indonesio (`id`); su uso en otros idiomas no esta documentado ni validado.
- El `confidence_score` no es una probabilidad calibrada; la model card advierte explicitamente de que no debe usarse como unico criterio de moderacion.
- La validacion con JSON Schema restringe la forma de la respuesta pero no garantiza que el contenido sea correcto.
- El F1 estricto de `remarks_clean` es 75,75% y la coincidencia completa de extraccion es 63,77%, lo que implica una tasa significativa de errores en la extraccion de entidades.
- Los resultados de benchmarks proceden del run fuente y no de un re-test de los pesos FP16 o GGUF publicados; no deben compararse entre runs como si usaran decodificacion identica.
- Es obligatorio usar EOS nativo `<|endoftext|>` (151643) y desactivar thinking (`enable_thinking=False`); sobrescribir el EOS a 151645 o usar la plantilla de chat de otro checkpoint puede degradar la salida.
- En el flujo combinado, la extraccion solo debe invocarse tras una clasificacion `JUDOL`; la evaluacion mide ambas tareas por separado.
- No se incluyen en el repo el dataset crudo, las predicciones por comentario ni los logs de entrenamiento, lo que limita la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia upstream del modelo base.
- El modelo tiene 13 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos
- Rama GGUF: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos/tree/gguf
- Varian distinta: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Licencia upstream: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos/blob/main/LICENSE
