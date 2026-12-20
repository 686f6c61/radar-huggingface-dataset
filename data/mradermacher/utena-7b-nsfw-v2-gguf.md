# mradermacher/UTENA-7B-NSFW-V2-GGUF

## Resumen

UTENA-7B-NSFW-V2-GGUF es la version cuantizada en formato GGUF del modelo UTENA-7B-NSFW-V2, un modelo de lenguaje de 7.241.732.096 parametros (~7,24 B) desarrollado por AI-B y cuantizado por mradermacher. Se trata de un merge generado con mergekit, orientado a generacion de texto en ingles y con contenido para adultos (etiqueta `not-for-all-audiences`). El repositorio ofrece unicamente pesos cuantizados estaticos en GGUF, no los pesos originales en safetensors.

La relevancia practica de esta ficha es acotada: el modelo base tiene escasa documentacion tecnica publica (no se detalla arquitectura interna, dataset de entrenamiento ni longitud de contexto), y la model card de la version GGUF se limita a listar los ficheros de cuantizacion disponibles. Su interes principal reside en que permite ejecutar un modelo de 7 B en hardware de consumo mediante llama.cpp u Ollama, y en que la licencia es `unlicense` (dominio publico declarado).

El modelo esta pensado para despliegues locales de generacion de texto creativo y roleplay en ingles, no para tareas de codigo, razonamiento matematico o agentes. No hay datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de mergekit; no se especifica si es transformer denso o MoE) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | unlicense |
| Formato de pesos | GGUF (cuantizaciones estaticas); no se distribuyen safetensors en este repo |
| Tamano del repositorio | 63,9 GB |
| Modelo base | AI-B/UTENA-7B-NSFW-V2 |
| Libreria declarada | transformers |
| Etiquetas | transformers, gguf, mergekit, merge, not-for-all-audiences |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. Los metadatos indican que el modelo base fue creado mediante mergekit (etiquetas `mergekit` y `merge`), lo que sugiere una fusion de pesos de modelos preexistentes, pero no se especifica que modelos se combinaron, con que metodo de merge ni que hiperparametros se emplearon.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. La model card de la version GGUF es puramente operativa: documenta la lista de cuantizaciones disponibles, enlaza a la guia de TheBloke para el uso de ficheros GGUF y menciona que existe una variante con cuantizaciones ponderadas/imatrix en `mradermacher/UTENA-7B-NSFW-V2-i1-GGUF`. No se documenta ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, thinking mode, etc.).

## Capacidades

- Generacion de texto en ingles, orientada a contenido para adultos y ficcion creativa (etiqueta `not-for-all-audiences`).
- Conversacion multi-turno: capacidad esperable en un modelo de 7 B de la familia transformers, aunque no documentada explicitamente.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Roleplay y ficcion interactiva local: el modelo esta etiquetado como NSFW y puede ejecutarse en local con llama.cpp u Ollama, lo que permite generar narrativa y dialogos de ficcion para adultos sin depender de APIs externas y sin restricciones de contenido de proveedor.
- Prototipado de chatbots de personaje: al ser un modelo de 7 B cuantizado a Q4_K_M (4,5 GB), cabe en GPU de consumo y permite iterar rapidamente sobre prompts de personaje y system prompts en ingles.
- Evaluacion de tecnicas de merge de modelos: al tratarse de un mergekit cuantizado, sirve como caso de estudio para medir el efecto de las cuantizaciones GGUF sobre un modelo fusionado, comparando Q4_K_M frente a Q8_0 o f16.
- Experimentos de investigacion sobre contenido sensible: util para estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados y aislados, con fines de analisis de sesgos y riesgos.
- Generacion de texto creativo en ingles en entornos sin conexion: despliegue en portatiles o estaciones de trabajo sin GPU dedicada usando cuantizaciones Q3_K_S (3,3 GB) o Q4_K_S (4,2 GB).
- Base para fine-tuning ligero (LoRA): al estar bajo `unlicense`, se puede adaptar sin restricciones legales declaradas, siempre que se disponga de los pesos en un formato entrenable (este repo solo ofrece GGUF, por lo que habria que partir del modelo base AI-B/UTENA-7B-NSFW-V2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. A estos valores hay que sumar la memoria de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M, una GPU de 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070) es suficiente; para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4070); para f16, 16 GB o mas (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 8 GB o mas con cuantizaciones Q4 o inferiores; tambien es viable en CPU con llama.cpp usando Q3_K_S o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se recomienda vLLM ni TGI para este repo, ya que no se distribuyen pesos en safetensors.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. Los modelos comparables de 7 B en GGUF con licencia permisiva son:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|
| UTENA-7B-NSFW-V2-GGUF | ~7,24 B | no disponible | unlicense | Si (Q2_K a f16) | Merge NSFW, solo ingles |
| Mistral-7B-Instruct-v0.3 (GGUF) | ~7,24 B | 32 K | Apache 2.0 | Si | Modelo generalista, multilingue |
| Llama-3.1-8B-Instruct (GGUF) | ~8,03 B | 128 K | Llama 3.1 Community | Si | Modelo generalista, multilingue |
| Qwen2.5-7B-Instruct (GGUF) | ~7,62 B | 128 K | Apache 2.0 | Si | Modelo generalista, multilingue |

La diferencia principal frente a estas alternativas es el proposito (contenido NSFW sin filtros) y la licencia `unlicense`, que elimina restricciones de uso comercial declaradas, a costa de una documentacion tecnica muy inferior y de la ausencia de benchmarks.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como `not-for-all-audiences` y su proposito declarado es NSFW; no es adecuado para aplicaciones de cara al publico general ni para entornos regulados.
- Sesgos conocidos: no documentados, pero al ser un merge sin informacion sobre datos de entrenamiento, el riesgo de sesgos no evaluados es alto.
- Riesgo de alucinacion: no evaluado; en modelos de 7 B sin benchmarks publicados, la fiabilidad factual es incierta.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Restricciones de licencia: `unlicense` implica dominio publico declarado, pero conviene revisar la legislacion aplicable en la jurisdiccion de uso, especialmente para contenido para adultos.
- Solo se distribuyen pesos GGUF: no hay safetensors en este repo, lo que impide el fine-tuning directo desde aqui; habria que acudir al modelo base AI-B/UTENA-7B-NSFW-V2.
- Adopcion muy baja: 75 descargas y 1 like en el momento de la consulta, sin comunidad ni soporte documentado.
- Fecha de actualizacion futura (2026-12-19) en los metadatos: conviene verificar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/UTENA-7B-NSFW-V2-GGUF
- Modelo base: https://huggingface.co/AI-B/UTENA-7B-NSFW-V2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/UTENA-7B-NSFW-V2-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#UTENA-7B-NSFW-V2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
