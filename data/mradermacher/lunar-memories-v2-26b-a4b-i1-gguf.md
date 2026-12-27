# mradermacher/Lunar-Memories-V2-26B-A4B-i1-GGUF

## Resumen
Lunar-Memories-V2-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Lunar-Memories-V2-26B-A4B, publicada por mradermacher el 24 de diciembre de 2026. El modelo original es un merge creado con mergekit (linea base `Sorihon/Lunar-Memories-V2-26B-A4B`) y ha sido empaquetado en cuantizaciones estáticas e imatrix/weighted (etiquetas "i1") para facilitar su despliegue en herramientas locales como llama.cpp, Ollama o LM Studio.

El nombre indica una arquitectura Mixture of Experts (MoE) con 26B de parámetros totales y 4B activos, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento del merge. El repositorio de cuantizaciones i1 incluye 25 ficheros GGUF desde 8,6 GB (i1-IQ1_S) hasta 23,3 GB (i1-Q6_K), además de un fichero imatrix de 0,2 GB para generar cuantizaciones propias.

Es relevante para desarrolladores que quieran ejecutar un MoE de ~26B con activaciones de ~4B en hardware consumer, aprovechando que las cuantizaciones i1 (imatrix) preservan mejor la perplejidad en bits bajos que las cuantizaciones estáticas equivalentes. La disponibilidad de licencia y de datos de evaluación no está declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferida del sufijo A4B; no detallada en la model card |
| Parametros totales | 25.971.339.550 (~26B, segun metadatos del Hub) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; estaticas en repositorio separado |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el repositorio base usa safetensors/transformers) |
| Tamano del repositorio | 309,0 GB (incluye todos los ficheros GGUF) |
| Descargas / likes | 3.328 descargas / 1 like |
| Creado / actualizado | 2026-12-24 08:02 UTC / 2026-12-24 09:14 UTC |

## Arquitectura y entrenamiento
El modelo original es un merge construido con mergekit, segun las etiquetas `mergekit` y `merge` del repositorio. El sufijo A4B sugiere una arquitectura MoE con unos 26B de parámetros totales y aproximadamente 4B activos por token, aunque la model card del repositorio cuantizado no confirma la arquitectura interna ni el número exacto de expertos activos. Al ser un merge, no consta un entrenamiento adicional con datos nuevos: el conocimiento proviene de los modelos fuente combinados, que no se listan.

La cuantizacion i1 se ha realizado con el esquema imatrix de mradermacher, con receta `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. La model card indica que es un modelo de visión y que los ficheros `mmproj` (si existen) están en el repositorio estático `mradermacher/Lunar-Memories-V2-26B-A4B-GGUF`, no en este repositorio i1. No se disponen datos sobre dataset de entrenamiento, tokens vistos, RLHF, DPO ni innovaciones técnicas del merge.

## Capacidades
- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y conversacion por herencia de los modelos base del merge; capacidades concretas no verificadas.
- Soporte de vision indicado por la model card ("This is a vision model"), con ficheros `mmproj` en el repositorio estatico hermano.
- Se infiere soporte MoE con activacion parcial (~4B), aunque no esta confirmado.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`.
- Capacidades de tool calling, agentes, matematicas, codigo o modo pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso
- Ejecucion local en equipos consumer: con cuantizaciones i1 de Q4_K_M (17,3 GB) o IQ4_XS (14,4 GB) es viable desplegar un MoE de ~26B en GPU con 16–24 GB de VRAM o en CPU con RAM suficiente, algo util para prototipar sin acceso a la nube.
- Edicion y revision de texto en ingles: gracias a ~26B de capacidad total con ~4B activos, el modelo puede generar y revisar documentos largos en inglés manteniendo velocidad de inferencia tipo modelo de 4B.
- Chat y asistencia en lote (batch offline): para pipelines de extraccion y resumen de correos, tickets o informes en ingles, porque el MoE reduce el coste computacional por token frente a un modelo denso de 26B.
- Experimentos de investigacion con merges: como referencia para comparar cuantizaciones i1 frente a Q_K e IQ sin imatrix en el mismo modelo base, evaluando perplejidad y calidad con el imatrix incluido en el repo.
- Despliegue en entornos air-gapped: el formato GGUF es autocontenido y no requiere Pytorch en inferencia, lo que facilita servidores sin internet que usen llama.cpp u Ollama.
- Evaluacion de casos multimodales basicos: si se descarga el `mmproj` del repositorio estatico, puede usarse para tareas de vision-lenguaje (descripcion de imagenes, VQA) en ingles; sin datos de benchmarks que validen su calidad.
- Ajuste y generacion de cuantizaciones propias: el fichero `imatrix.gguf` de 0,2 GB permite a otros autores crear sus propias cuantizaciones con calidad preservada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (solo pesos, sin KV cache ni overhead del runtime):
  - i1-IQ1_S / IQ1_M: 8,6–9,0 GB.
  - i1-IQ2_S / IQ2_M: 10,3–10,8 GB.
  - i1-IQ3_S / Q3_K_M: 12,6–13,7 GB.
  - i1-Q4_K_S / Q4_K_M: 16,0–17,3 GB (recomendadas).
  - i1-Q5_K_M: 19,7 GB.
  - i1-Q6_K: 23,3 GB.
- Sumar overhead de contexto y runtime (entre 1 y 4 GB adicionales dependiendo de la ventana de contexto, no disponible).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; A6000/RTX A5000 o A100/H100 para Q6_K en produccion; GPU consumer con 12–16 GB pueden usar IQ3_XXS a Q4_K_S con contexto reducido.
- Cabe en GPU consumer: si, en tarjetas con 12–24 GB segun cuantizacion; tambien en Mac con memoria unificada >= 16 GB y en CPU+RAM con 16–32 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, KoboldCpp, text-generation-webui, y servidores compatibles con endpoints GGUF. vLLM y TGI no soportan GGUF directamente sin conversión previa.
- Latencia y throughput: no disponibles (dependen de cuantizacion, hardware y numero de expertos activos; al ser MoE A4B el rendimiento será mas cercano a un modelo de 4B que a uno de 26B denso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lunar-Memories-V2-26B-A4B-i1-GGUF (este) | ~26B totales / ~4B activos | no disponible | no disponible | GGUF i1 | Merge conmergekit, cuantizaciones imatrix, vision segun model card |
| Lunar-Memories-V2-26B-A4B-GGUF (static) | ~26B totales / ~4B activos | no disponible | no disponible | GGUF estatico + mmproj | Mismo modelo, cuantizaciones sin imatrix |
| Sorihon/Lunar-Memories-V2-26B-A4B (base) | ~26B totales / ~4B activos | no disponible | no disponible | safetensors/transformers | Modelo original sin cuantizar |
| Otros MoE 26B/4B (p. ej. Qwen3-MoE o Mixtral-style) | no disponible en la busqueda | no disponible | no disponible | no disponible | No se han encontrado modelos comparables en la informacion proporcionada |

La comparativa con alternativas externas no se puede cerrar con datos porque no se ha proporcionado informacion de otros modelos; se omite inventar cifras.

## Limitaciones y advertencias
- Idioma: el modelo declara únicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no declarada: no se puede asumir uso comercial sin consultar la licencia del modelo base `Sorihon/Lunar-Memories-V2-26B-A4B` y de los modelos del merge.
- Calidad del merge no verificada: al ser un merge sin benchmarks publicados, la calidad real en tareas especificas (codigo, matematicas, tool calling) es incierta.
- Riesgo de alucinacion estandar en LLM sin RLHF/DPO confirmado; no hay datos para acotarlo.
- Cuantizaciones IQ1 e IQ2 se anotan en la propia model card como "for the desperate"/"very low quality": degradan notablemente el modelo.
- Los `mmproj` (visión) estan en el repositorio estatico, por lo que el uso multimodal requiere descargar ficheros adicionales.
- Sin longitud de contexto declarada: hay que verificar experimentalmente el limite soportado en llama.cpp antes de usar en tareas de contexto largo.
- Ficheros multi-parte: algunas cuantizaciones se distribuyen en varios GGUF; hay que concatenarlas o apuntar el runtime al primer vector antes de usar.
- El repositorio ocupa 309 GB; descargar por error el repositorio completo es un riesgo operativo.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-i1-GGUF
- Repositorio estatico (incluye mmproj): https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- Vista de resumen de cuantizaciones: https://hf.tst.eu/model#Lunar-Memories-V2-26B-A4B-i1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
