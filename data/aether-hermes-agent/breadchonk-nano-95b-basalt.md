# Aether-Hermes-Agent/breadchonk-nano-95b-basalt

## Resumen

`breadchonk-nano-95b-basalt` es un pack de pesos en formato nativo de Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. Lo publica el usuario Aether-Hermes-Agent y no es una release oficial ni de chleba ni de Mistral: es una conversion de formato de los pesos `chleba/breadchonk-nano-95b` (v5.0, revision `bbe7bc50d6e9aac240df4ea5ff87ad73dd676598`), a su vez derivados del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

El modelo subyacente es un transformer MoE de 95 000 millones de parametros totales con aproximadamente 7 000 millones activos por token, 512 expertos MXFP4 y arquitectura Mistral 5 (`mistral_large5`). El pack ocupa 55,147 GiB (59 214 119 819 bytes) y permite ejecutar los mismos pesos sin pasar por GGUF ni safetensors.

Su relevancia es practica: ofrece una ruta de despliegue directa en Basalt con API compatible con los clientes habituales, aunque con un ecosistema de herramientas muy restringido y sin claims de calidad propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer, Mistral 5 (`mistral_large5`), post-entrenamiento MoJEPA v5 |
| Parametros totales | 95B |
| Parametros activos | ~7B por token (variante A7B) |
| Longitud de contexto | Hasta 524288 tokens segun el ejemplo de configuracion de Basalt (valor de despliegue, no requisito) |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (bit-exact respecto al release), proyecciones densas en MXFP8; KV cache configurable en int8 en el ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada, con atribucion y condiciones de Model-as-a-Service e ingresos en la seccion 2) |
| Formato de pesos | `.basalt` (pack nativo de Basalt, 8 secciones), 59 214 119 819 bytes |

## Arquitectura y entrenamiento

El modelo es un MoE con 512 expertos enrutados y ~7B de parametros activos sobre 95B totales, arquitectura Mistral 5 (`mistral_large5`). Los pesos proceden de un post-entrenamiento denominado MoJEPA v5 sobre el checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF, DPO u otro metodo de alineamiento.

La conversion a Basalt se realizo desde el checkpoint consolidado (`consolidated-*.safetensors` + `params.json` + `tekken.json`) con el conversor `tools/convert/convert.py` y `checkpoint_mistral5.py`: los expertos enrutados se reempaquetaron de forma bit-exact a ggml MXFP4 y las proyecciones densas se redondearon una sola vez a MXFP8. Se verifico el SHA-256 de las 8 secciones del pack y se reprodujeron los pesos frente a los shards originales, con una prueba de carga en Basalt por parte del uploader. El conversor no incrusta el `chat_template.jinja` del release: el formateo de chat proviene de los metadatos del tokenizador tekken incluidos en el pack.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 95B con ~7B activos por token.
- Capacidad multimodal de vision: la configuracion de ejemplo de Basalt incluye la opcion `"vision": "dynamic"`.
- Soporte de contextos largos: el ejemplo de despliegue fija `max-context` en 524288 tokens.
- Inferencia mediante API compatible con OpenAI y Anthropic a traves del servidor de Basalt.
- Soporte de multi-GPU en modo pool (ejemplo con `"gpu-mode": "pool"`, `"pool-weights": "9,9"`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue local en estaciones con GPU NVIDIA Blackwell: cargar el `.basalt` directamente en Basalt evita la conversion a GGUF o safetensors y permite servir el modelo con la API compatible de OpenAI/Anthropic que ya consumen los clientes existentes.
- Sustitucion de backend compatible con OpenAI: al exponer la API, se puede colocar detras de codigo que ya usa `/v1/chat/completions` sin cambiar el cliente, con el modelo MoE de 95B ejecutado en local.
- Procesamiento de documentos muy largos: con `max-context` configurable hasta 524288 tokens segun el ejemplo, permite tareas de resumen, busqueda y analisis sobre corpus extensos en una sola pasada.
- Analisis de imagenes: la opcion de vision dinamica permite pasar imagenes al modelo junto con el prompt de texto.
- Experimentacion en el ecosistema Basalt: el pack sirve como referencia para validar el conversor, el estado del runtime en sm_120 y la gestion de pools de VRAM, ya que el uploader verifico la carga.
- Investigacion sobre cuantizacion MXFP4/MXFP8: al mantener los expertos en MXFP4 bit-exact y las densas en MXFP8, el pack es util para medir el impacto de esa combinacion frente al checkpoint de safetensors.
- Entornos con requisito de inferencia totalmente local: el formato nativo y el motor Basalt permiten ejecutar sin dependencias de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las afirmaciones de calidad y benchmarks pertenecen al modelo upstream `chleba/breadchonk-nano-95b` y que este repositorio no hace claims de calidad propios.

## Requisitos de hardware

- VRAM estimada: el pack en disco pesa 55,147 GiB; en ejecucion hay que sumar la KV cache. Con 524288 tokens de contexto y KV en int8 la memoria adicional es significativa, por lo que el ejemplo de despliegue usa dos GPU en modo pool con `pool-weights: "9,9"`.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor Basalt; no se indica la generacion exacta de GPU permitida en la informacion disponible.
- GPU de consumo: no disponible. El requisito de arquitectura Blackwell y el tamano del pack no permiten asumir compatibilidad con GPU de consumo sin confirmacion del motor.
- Opciones de despliegue: Basalt (unico formato y motor soportado por este repo), en modo tensor o pool, con KV cache configurable (int8 en el ejemplo). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion de ejemplo conocida: dos GPU en pool, `"kv": "int8"`, `"max-context": 524288`, `"vision": "dynamic"`, que el uploader describe como una configuracion valida para su hardware, no un requisito.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| `Aether-Hermes-Agent/breadchonk-nano-95b-basalt` | 95B | ~7B | Hasta 524288 segun config de ejemplo | `.basalt` | Mistral 5 Ecosystem Open-Weight License | Conversion de formato, solo motor Basalt |
| `chleba/breadchonk-nano-95b` | 95B | ~7B | No disponible | Safetensors consolidados | no disponible en la informacion | Modelo upstream, hace y respalda los claims de calidad |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B | ~7B | No disponible | No disponible | no disponible en la informacion | Base sobre la que se post-entreno breadchonk |

## Limitaciones y advertencias

- No es una release oficial ni de chleba ni de Mistral; es una conversion de formato realizada por un tercero (Aether-Hermes-Agent).
- Sin claims de calidad propios: los benchmarks y la evaluacion del modelo hay que consultarla en la model card del upstream.
- Restriccion de ecosistema: solo funciona con Basalt, un motor para GPU NVIDIA Blackwell; no hay versiones GGUF ni safetensors en este repo, ni integraciones conocidas con vLLM, llama.cpp, Ollama o TGI.
- Contexto de 524288 tokens: es un valor de configuracion de despliegue; su usabilidad real depende de la VRAM disponible para la KV cache.
- El conversor no incrusta el `chat_template.jinja` del release; el formateo de chat depende de los metadatos del tokenizador tekken del pack, lo que puede provocar diferencias de formato frente al modelo original.
- Licencia: Mistral 5 Ecosystem Open-Weight License es una MIT modificada con requisito de atribucion y condiciones en la seccion 2 sobre Model-as-a-Service y umbrales de ingresos; hay que revisar esos terminos antes de ofrecer el modelo como servicio.
- Idiomas soportados no disponibles: no se puede garantizar cobertura linguistica.
- Repositorio sin traccion verificable en la fecha de la ficha (0 descargas y 0 likes), por lo que no hay evidencia comunitaria de estabilidad en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al no haber evaluaciones publicadas en este repo no se pueden acotar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aether-Hermes-Agent/breadchonk-nano-95b-basalt
- Modelo upstream: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia (archivo en el repo): LICENSE.md
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
