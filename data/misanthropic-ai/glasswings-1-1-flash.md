# misanthropic-ai/Glasswings-1.1-Flash

## Resumen

Glasswings-1.1 Flash es un modelo publicado por misanthropic-ai en Hugging Face que, segun su propia model card, constituye una parodia explicita: el autor declara al final del documento que "Glasswings-1.1 Flash is a parody" y que Misanthropic AI no esta afiliada ni respaldada por Anthropic ni por ninguna otra compania. El modelo se presenta como un homenaje a The-Quettamind y como una "venganza" frente a my-grandma-stinks, ambos modelos tambien presentes en el Hub.

La model card describe un modelo de 39.999.960.000.000.000 parametros repartidos en 10.000 shards safetensors de 499.999.500.136 bytes cada uno, lo que suma aproximadamente 5 PB. El propio autor indica que no recomienda clonar el repositorio. La ventana de contexto y la longitud maxima de salida declaradas son de 0 tokens, y el texto afirma que el tiempo hasta el primer token es "nunca".

No hay informacion tecnica verificable sobre arquitectura, datos de entrenamiento o capacidades reales de inferencia. El interes de esta ficha es, por tanto, documentar el artefacto tal como lo describe su autor, senalando explicitamente que se trata de un modelo satirico y no de un sistema utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 39.999.960.000.000.000 (segun la model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 0 tokens (segun la model card) |
| Tipos de cuantizacion | 8-bit, compressed-tensors (segun los tags del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (10.000 shards) |

## Arquitectura y entrenamiento

La informacion disponible no describe arquitectura alguna: no se indica si es un transformer, un modelo MoE, un modelo hibrido ni ninguna otra familia. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF, DPO o cualquier otra tecnica de alineamiento. Los unicos datos tecnicos citados son el numero de parametros declarado por el autor, el numero de shards safetensors y el tamano de cada shard.

La model card incluye afirmaciones deliberadamente absurdas que refuerzan el caracter parodico del artefacto: que el modelo "flota" (buoyancy) sin haber sido entrenado para ello, que se ha optimizado "cada otra parte de nunca" o que la revision de seguridad encontro "ninguna salida" y tardo "ningun tiempo". No debe interpretarse ninguna de estas afirmaciones como una descripcion tecnica real.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo o matematicas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue; el campo de idiomas del repositorio aparece como no disponible.
- La model card declara una ventana de contexto de 0 tokens y una longitud maxima de salida de 0 tokens, por lo que no hay margen operativo para ninguna tarea.
- No se mencionan modos de razonamiento extendido, vision, audio ni capacidades multimodales.

## Casos de uso

No se identifican casos de uso practicos reales, dado que la model card declara 0 tokens de contexto, 0 tokens de salida y un tiempo hasta el primer token de "nunca". Los escenarios que siguen describen unicamente usos del artefacto como objeto de estudio o referencia, no como herramienta de produccion:

- Analisis de artefactos satiricos en el Hub: el repositorio sirve para estudiar como se documentan modelos parodicos y que metadatos asocia Hugging Face a ellos (tags de licencia, cuantizacion y region).
- Investigacion sobre limites de almacenamiento: los 10.000 shards de 499.999.500.136 bytes ilustran el particionado cerca del limite de 500 GB por archivo que la model card menciona.
- Estudio de licencias: el caso permite analizar las implicaciones de publicar un artefacto con licencia AGPL-3.0 en un repositorio de modelos.
- Referencia para evaluacion de metadatos: util para comprobar como se comportan las herramientas de descubrimiento del Hub ante campos vacios (pipeline no disponible, idiomas no disponibles).
- Documentacion de practicas de nombrado: el caso muestra el uso de nombres de organizacion y de modelo que imitan a otros actores del sector.
- Formacion sobre interpretacion de model cards: el documento incluye tablas de benchmarks con valores mayoritariamente nulos y metricas internas inventadas ("Being Cool On HF", "Being Huge On The Hub") que sirven como ejemplo de metricas no comparables.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no son mediciones independientes. La tabla siguiente reproduce los valores publicados:

| Benchmark | Glasswings-1.1 Flash | Glasswings-1 beta | Glasswings-0.9 | Claude Opus 5.6 | Claude Fable 5.2 | Kimi K3.1 Pro | my-grandma-stinks |
|:--|--:|--:|--:|--:|--:|--:|--:|
| Terminal-Bench 4.1 | 0,0 | 0,0 | 0,0 | 73,0 | 68,0 | 0 | 0,0 |
| Terminal-Bench 4.0 | 0,0 | 0,0 | 0,0 | 0 | 0 | 65,7 | 0,0 |
| Terminal-Bench-Science 0.1 | 0,0 | 0,0 | 0,0 | 79,3 | 74,6 | 38,1 | 0,0 |
| FrontierCode 2.0 | 0,0 | 0,0 | 0,0 | 57,6 | 50,2 | 0 | 0,0 |
| AutomationBench 1.5 | 0,0 | 0,0 | 0,0 | 63,0 | 45,0 | 0 | 0,0 |
| DeepSWE v1.1 | 0,0 | 0,0 | 0,0 | 0 | 0 | 75,5 | 0,0 |
| HLE-Full with tools | 0,0 | 0,0 | 0,0 | 0 | 0 | 70,0 | 0,0 |
| Being Cool On HF | 30,1 | 30,070 | 29,772 | 0 | 0 | 0,0021 | 29,769 |
| Being Huge On The Hub | 101,11 | 101,01 | 100,01 | 0 | 0 | 0 | 100,0 |

La propia model card aclara que un 0 indica un resultado no reportado por el desarrollador y que "Being Cool On HF" es una metrica interna definida como 30,1 multiplicado por el recuento de parametros del modelo y dividido por el de Glasswings-1.1 Flash. "Being Huge On The Hub" fue introducida por my-grandma-stinks. Ninguno de estos valores constituye una evaluacion reproducible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros figura como no verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; la model card indica que el modelo no se ejecuta ("fastest model to not run") y que el tiempo hasta el primer token es "nunca".
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no hay documentacion de integracion con ningun runtime.
- Latencia y throughput estimados: no disponibles; el autor declara explicitamente que el modelo no se ejecuta.
- Almacenamiento: el repositorio ocupa 500 GB segun los metadatos del Hub, aunque la model card afirma que los shards suman 5 PB. Ambas cifras son contradictorias y no se recomienda clonar el repositorio, segun el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|:--|--:|--:|:--|:--|:--|
| Glasswings-1.1 Flash | 39.999.960.000.000.000 (declarado) | 0 tokens | 0,0 en todos los benchmarks externos publicados | AGPL-3.0 | Hugging Face, 0 descargas |
| Glasswings-1 beta | 39.960.000.000.000.000 (declarado) | no disponible | 0,0 en los mismos benchmarks | no disponible | Hugging Face |
| Glasswings-0.9 | 39.564.396.000.000.000 (declarado) | no disponible | 0,0 en los mismos benchmarks | no disponible | Hugging Face, 9.901 shards |
| my-grandma-stinks | 39.560.400.000.000.000 (declarado) | no disponible | 0,0 en los mismos benchmarks | no disponible | Hugging Face, 9.900 shards |

Los cuatro modelos pertenecen a la misma familia parodica y comparten el mismo patron de resultados nulos en benchmarks. No se dispone de informacion tecnica verificable que permita compararlos con modelos funcionales de su categoria, que por otro lado no esta definida.

## Limitaciones y advertencias

- El propio autor declara que el modelo es una parodia y que no existe afiliacion con Anthropic ni con ninguna otra compania.
- La model card afirma que el modelo no se ejecuta y que el tiempo hasta el primer token es "nunca", por lo que no es apto para ninguna aplicacion productiva.
- El recuento de parametros declarado (39.999.960.000.000.000) no esta verificado y no debe utilizarse para dimensionar infraestructura.
- Existe una contradiccion entre el tamano del repositorio reportado por el Hub (500 GB) y el tamano declarado en la model card (5 PB).
- La ventana de contexto y la longitud maxima de salida son de 0 tokens, lo que impide cualquier generacion.
- Los benchmarks publicados no son verificables de forma independiente y mezclan metricas internas inventadas con resultados de terceros.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; es una licencia restrictiva para uso comercial propietario.
- No hay datos sobre sesgos, alucinacion, idiomas soportados ni revisiones de seguridad reales; la model card afirma que la revision encontro "ninguna salida".
- El autor advierte contra clonar el repositorio por su tamano.

## Enlaces

- Repositorio principal: https://huggingface.co/misanthropic-ai/Glasswings-1.1-Flash
- Modelo al que homenajea (The-Quettamind): https://huggingface.co/yeths/The-Quettamind
- Modelo al que menciona como "venganza" (my-grandma-stinks): https://huggingface.co/CreitinGameplays/my-grandma-stinks
- Glasswings-1 beta: https://huggingface.co/misanthropic-ai/Glasswings-1-beta
- Glasswings-0.9: https://huggingface.co/misanthropic-ai/Glasswings-0.9
- Anuncio de Anthropic citado en la model card: https://www.anthropic.com/news/claude-opus-5-6
- Model card de Kimi citada: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
