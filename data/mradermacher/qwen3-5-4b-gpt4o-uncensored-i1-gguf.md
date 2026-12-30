# mradermacher/Qwen3.5-4B-gpt4o-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen3.5-4B-gpt4o-Uncensored-i1-GGUF` es un repositorio de cuantizaciones GGUF con fichero imatrix del modelo `wesjos/Qwen3.5-4B-gpt4o-Uncensored`, una variante de Qwen3.5 de 4.000 millones de parametros nominales (1.550.888 parametros de pesos completos segun los metadatos del Hub) afinada mediante DPO/distilacion desde GPT-4o y sometida a un proceso de "decensoring" o abliteration (etiquetado en el repo como "heretic"). El autor del empaquetado es mradermacher, conocido por distribuir cuantizaciones GGUF listas para usar con llama.cpp y derivados.

El modelo resuelve el problema de disponer de un LLM pequeno, sin filtros de contenido restrictivos, ejecutable en hardware consumer, con un conjunto amplio de niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por IQ1 e IQ2). Es relevante ahora porque Qwen3.5 es la generacion mas reciente de la familia Qwen y porque el autor ofrece versiones imatrix ("i1") de alta fidelidad, utiles cuando se quiere comprimir un modelo de 4B para portatiles o GPUs de gama media.

El repositorio se publico el 30 de diciembre de 2026 y tiene, en la fecha de consulta, 0 descargas y 0 likes. La licencia declarada es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5; tipo transformer segun la libreria `transformers`) |
| Parametros totales | 4B nominales (1.550.888 parametros de pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (imatrix, formato i1) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix i1); modelo base disponible como safetensors en `wesjos/Qwen3.5-4B-gpt4o-Uncensored` |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura en la model card del repo de cuantizacion. Los metadatos indican que el modelo base pertenece a la familia Qwen3.5 y que esta destinado a `transformers`, lo que sugiere una arquitectura transformer estandar; la etiqueta `qwen3.5` aparece en el repositorio, pero no se documenta si emplea atencion lineal, decodificacion especulativa u otra innovacion tecnica de la serie.

El proceso de entrenamiento descrito en las etiquetas incluye `dpo` (Direct Preference Optimization), `preference-optimization`, `distillation` desde `gpt-4o` y una fase de `decensored`/`abliterated`/`heretic` orientada a eliminar las restricciones de rechazo. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni detalles del pipeline RLHF. La cuantizacion i1 se ha generado a partir de ficheros `weighted`/`imatrix` del modelo base, con el proposito de conservar mayor calidad que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y respuesta a instrucciones genericos (inferido del modelo base Qwen3.5 y del ajuste DPO).
- Codigo y matematicas: no disponible informacion especifica del modelo; depende de las capacidades heredadas del base Qwen3.5.
- Tool calling / function calling: no disponible informacion explicita en la model card.
- Agentes y multi-step reasoning: no disponible informacion explicita.
- Multilingue: no; el idioma declarado es unicamente ingles.
- Modo de razonamiento explicito (thinking mode): no disponible informacion; si existe en la version original, no se documenta aqui.
- Vision, audio: no disponible informacion; el repositorio es solo de texto GGUF segun los tags (`skip_mmproj` aparece como comentario vacio).
- Comportamiento "uncensored": el modelo ha sido abliterado para reducir rechazos, segun los tags.

## Casos de uso

- Experimentacion local con cuantizaciones GGUF: descargar los pesos e integrarlos en llama.cpp, Ollama o LM Studio para pruebas de generacion en ingles sin necesidad de GPU profesional.
- Despliegue en portatil o mini-PC con cuantizaciones Q4_K_M o IQ4_XS: el modelo de 4B cabe en CPU con unos 2-3 GB de memoria, adecuado para generar textos y prototipar asistentes personales.
- Investigacion sobre tecnicas de abliteration y decensoring: el repo permite estudiar el efecto de DPO/distilacion con GPT-4o y posterior abliteration sobre un modelo 4B, comparando con la version original de Qwen3.5.
- Integracion en pipelines de generacion creativa sin filtros: escritura de ficcion, guiones o dialogos en ingles con menores tasas de rechazo que el modelo base.
- Benchmarking comparativo de cuantizaciones imatrix frente a estaticas: el repositorio ofrece el fichero `imatrix.gguf` y los pesos i1 para medir perplejidad y calidad frente a la version estatica del mismo autor.
- Evaluacion de modelos pequenos para fine-tuning posterior: el modelo LLM de 4B con licencia Apache 2.0 sirve como base para LoRA adapters en dominios especificos.
- Pruebas de robustez frente a prompts adversarios: al ser un modelo sin filtros, es util para analisis de seguridad y para comprobar la eficacia de capas de moderacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - IQ1_S / IQ1_M / Q2_K_S: aproximadamente 1-1,5 GB.
  - Q3_K_M / IQ3_M: aproximadamente 1,8-2,3 GB.
  - Q4_K_S / Q4_K_M: aproximadamente 2,4-2,8 GB.
  - Q5_K_M: aproximadamente 2,9-3,3 GB.
  - Q6_K: aproximadamente 3,4-3,8 GB.
- GPU recomendadas:
  - RTX 3060 12 GB / RTX 4060 Ti 16 GB / RTX 4090: todos los niveles caben con amplio margen.
  - RTX 3050 8 GB / RTX 4060 8 GB: caben las cuantizaciones medias hasta Q5_K_M.
  - A100 / H100: sobredimensionadas para un modelo 4B; solo utiles para proceso por lotes de alta concurrencia.
- Compatibilidad con GPU consumer: si, todas las RTX modernas y cualquier GPU con al menos 4 GB de VRAM para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llamafile, KoboldCpp y cualquier runtime compatible con GGUF. El campo `endpoints_compatible` en los tags sugiere compatibilidad con endpoints gestionados tipo OpenAI.
- Latencia y throughput estimados: no disponibles; para un modelo 4B en Q4_K_M con una GPU consumer se puede esperar (no documentado en la informacion disponible) un rango de decenas de tokens por segundo, pero no hay mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache 2.0 (segun permisividad de la familia Qwen, no verificado en la info) | Hugging Face |
| `wesjos/Qwen3.5-4B-gpt4o-Uncensored` (modelo base del repo) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| `mradermacher/Qwen3.5-4B-gpt4o-Uncensored-GGUF` (cuantizaciones estaticas del mismo autor) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `mradermacher/Qwen3.5-4B-gpt4o-Uncensored-i1-GGUF` (este repo) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |

Comparaciones con otros modelos de 4B de codigo abierto (Llama 3.2 3B, Gemma 2 2B, Phi-3 mini): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; los modelos abliterados tienden a mostrar menor filtrado de contenido sensible y pueden generar contenido no apto para produccion sin una capa adicional de moderacion.
- Riesgo de alucinacion: inherente a los LLM de 4B; no hay datos de benchmarks que permitan cuantificarlo.
- Limitaciones de idioma: el modelo esta declarado solo para ingles (`en`); el rendimiento en castellano no esta documentado y cabe esperar peor calidad.
- Restricciones de licencia: la licencia Apache 2.0 del repositorio permite uso comercial, pero el modelo derivado de GPT-4o via distillation puede estar sujeto a condiciones adicionales del proveedor original; conviene revisar las politicas de OpenAI antes de uso comercial. La licencia del modelo base `wesjos/Qwen3.5-4B-gpt4o-Uncensored` no se verifica en los datos disponibles.
- El modelo está marcado como `decensored` y `abliterated`; existe riesgo de producir contenido ofensivo, ilegal o peligroso. No es adecuado para aplicaciones publicas sin moderacion.
- La model card del repo de cuantizacion no describe el contexto maximo, la arquitectura detallada ni el tokenizador; para uso en produccion es necesario consultar la model card del modelo base.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta; no existe evidencia empirica publica de calidad ni comunidad de uso.
- El fichero repo pesa 0.0 GB segun metadatos, lo que sugiere que los quants se publican en ficheros individuales enlazados pero no se agregan en la suma del repo.
- La cuantizacion IQ1_M y similares de un bit pueden degradar notablemente el razonamiento; se recomienda Q4_K_M o superior para uso serio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-gpt4o-Uncensored-i1-GGUF
- Modelo base original: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3.5-4B-gpt4o-Uncensored-GGUF
- Pagina de descarga convenient: https://hf.tst.eu/model#Qwen3.5-4B-gpt4o-Uncensored-i1-GGUF
- README de referencia de TheBloke para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
