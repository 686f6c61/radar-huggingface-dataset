# ljingjing/deepseek-v4-gguf

## Resumen

DeepSeek V4 Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek, distribuido originalmente bajo licencia MIT. Esta ficha corresponde concretamente a la versión cuantizada en formato GGUF publicada por el usuario ljingjing (con receta de cuantización atribuida a antirez), pensada para su uso con el motor de inferencia ds4 sobre Apple Silicon y Metal. El modelo base cuenta con 284.334.567.511 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos masivos que solo pueden ejecutarse en hardware de gama muy alta o mediante cuantizaciones agresivas.

La relevancia de esta publicación radica en que ofrece dos variantes GGUF (q2 y q4) que reducen el modelo a 80,8 GiB y 153,3 GiB respectivamente, permitiendo su ejecución en máquinas Mac con 128 GB o 256 GB de RAM unificada. La receta de cuantización es asimétrica: los expertos enrutados se cuantizan de forma agresiva (IQ2_XXS/Q2_K o Q4_K) mientras que router, proyecciones de atención, expertos compartidos y cabeza de salida se mantienen en Q8_0 o superior para preservar el comportamiento del modelo. Adicionalmente se publica un fichero MTP opcional para decodificación especulativa.

El contexto, los idiomas y los detalles de entrenamiento del modelo base no se detallan en la información disponible; la model card solo declara inglés como idioma y etiqueta el pipeline como text-generation conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención MLA y bloques auxiliares específicos de DSv4 (compressor, indexer, HC); detalles completos no disponibles |
| Parámetros totales | 284.334.567.511 (según safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el servidor ds4 se invoca con `--ctx 100000` en el ejemplo, pero no se confirma como máximo oficial) |
| Tipos de cuantización | IQ2_XXS, Q2_K, Q4_K, Q8_0, F16, F32, I32 (mezcla por clase de tensor); variantes publicadas: q2 (80,8 GiB), q4 (153,3 GiB) y MTP (3,6 GiB) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención multi-cabeza latente (MLA) y varios bloques auxiliares propios de la familia DSv4: compresor de atención, indexador, bloques HC y tablas de enrutamiento por hash (`ffn_gate_tid2eid`) en las tres primeras capas. La presencia de expertos compartidos (`ffn_*_shexp`) junto a expertos enrutados (`ffn_*_exps`) confirma un diseño MoE con expertos compartidos más ruta dispersa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable de esta publicación es la receta de cuantización asimétrica: los expertos enrutados concentran la mayor parte de los parámetros pero procesan solo una fracción de tokens por paso, por lo que se cuantizan agresivamente (IQ2_XXS en gate/up y Q2_K en down para q2; Q4_K en los tres para q4), mientras que router, sesgos, normas, proyecciones de atención, expertos compartidos y cabeza de salida se mantienen en Q8_0, F16 o F32. El fichero MTP separado habilita decodificación especulativa opcional. Los GGUF están optimizados para el motor ds4 (https://github.com/antirez/ds4), con soporte de KV cache en disco.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, presumiblemente heredados del modelo base DeepSeek V4 Flash.
- Ejecución local en Apple Silicon mediante el motor ds4 con backend Metal.
- Decodificación especulativa opcional mediante el fichero MTP.
- Servidor HTTP local con `ds4-server`, incluyendo gestión de KV cache en disco (`--kv-disk-dir`, `--kv-disk-space-mb`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Inferencia local de un modelo de 284B parámetros en Mac Studio con 128 GB de RAM unificada: usando la variante q2 (80,8 GiB) y el motor ds4, un desarrollador puede ejecutar el modelo sin GPU dedicada, algo inviable con los pesos originales en safetensors.
- Despliegue en estaciones de trabajo con 256 GB o más de RAM: la variante q4 (153,3 GiB) ofrece mayor fidelidad de los expertos enrutados manteniendo el resto de componentes en Q8_0, adecuada para tareas de generación de texto de calidad en local.
- Servicio de chat conversacional autoalojado: `ds4-server` con `--ctx 100000` permite atender conversaciones de contexto largo, con KV cache persistida en disco para reutilizar sesiones entre peticiones.
- Aceleración de generación con decodificación especulativa: emparejar q2 o q4 con el fichero MTP de 3,6 GiB reduce la latencia por token en cargas interactivas.
- Investigación y experimentación con cuantización extrema: la receta asimétrica publicada sirve como referencia para estudiar el impacto de cuantizar expertos enrutados frente a componentes de decisión (router, proyecciones, expertos compartidos).
- Prototipado de pipelines compatibles con endpoints: el tag `endpoints_compatible` sugiere integración con clientes que hablan APIs tipo OpenAI, útil para probar aplicaciones antes de migrar a infraestructura con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: variante q2 requiere aproximadamente 80,8 GiB de pesos; variante q4, aproximadamente 153,3 GiB; el fichero MTP añade 3,6 GiB.
- Recomendación del autor: q2 en máquinas Mac con 128 GB de RAM; q4 en máquinas con 256 GB o más.
- GPU: no se documentan GPU dedicadas (A100, H100, RTX 4090); la publicación está orientada a Apple Silicon con Metal.
- Consumer GPU: no cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) ni siquiera en la variante q2.
- Despliegue: motor ds4 (https://github.com/antirez/ds4) con `./download_model.sh q2|q4|mtp`, `make`, `./ds4` y `./ds4-server`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; el autor advierte que los cuants son específicos de ds4 y que el modelo MTP requiere un loader específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La cuantización agresiva de los expertos enrutados (IQ2_XXS/Q2_K en la variante q2) puede degradar la calidad media de las respuestas frente a los pesos originales; el autor asume este compromiso deliberadamente.
- Los ficheros GGUF están diseñados para el motor ds4; otros motores pueden no cargarlos correctamente, y el modelo MTP requiere un loader específico.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- Licencia MIT para los GGUF, pero el copyright del modelo base pertenece a DeepSeek y la redistribución se acoge a los términos de release del modelo base; conviene revisar dichos términos antes de uso comercial.
- El repositorio ocupa 3762 GB y tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El contexto máximo real no está confirmado; el valor `--ctx 100000` del ejemplo es una invocación del servidor, no una especificación oficial.
- El tamaño de 284B parámetros hace inviable el despliegue en hardware de consumo sin cuantización extrema y RAM unificada de gama alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ljingjing/deepseek-v4-gguf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Motor de inferencia ds4: https://github.com/antirez/ds4
