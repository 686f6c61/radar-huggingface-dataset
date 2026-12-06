# mradermacher/Scrivener-Base-V6-LLaMA-70B-GGUF

## Resumen

Scrivener-Base-V6-LLaMA-70B-GGUF es la distribucion en formato GGUF del modelo Scrivener-Base-V6-LLaMA-70B, un merge de modelos LLaMA de 70.000 millones de parametros creado por el usuario TareksGraveyard mediante mergekit. Esta version concreta la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face que genera versiones GGUF estaticas para su uso con llama.cpp y herramientas compatibles.

El modelo se presenta como un modelo base conversacional en ingles, derivado de la familia LLaMA (arquitectura transformer densa de 70B). No se dispone de informacion publica sobre la composicion exacta del merge, los modelos de origen, el dataset de entrenamiento ni el proceso de alineacion, ya que la model card original solo indica la etiqueta mergekit y el modelo base del que deriva.

La relevancia de esta ficha es practica: ofrece un conjunto de cuantizaciones estaticas listas para descargar (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB) que permiten ejecutar un modelo de 70B en hardware de consumo o en servidores con GPU de gama alta, sin necesidad de convertir los pesos manualmente. Es un modelo de nicho, con muy pocas descargas (55) y sin likes, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia LLaMA), segun la denominacion del modelo |
| Parametros totales | 70.553.706.560 (70,55B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 481,3 GB |
| Modelo base | TareksGraveyard/Scrivener-Base-V6-LLaMA-70B |
| Herramienta de creacion | mergekit (merge de modelos) |
| Compatibilidad | endpoints_compatible, transformers, llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la denominacion LLaMA-70B, que corresponde a un transformer denso con atencion multi-cabeza estandar. El modelo es un merge generado con mergekit, una herramienta que combina pesos de varios modelos mediante tecnicas como SLERP, TIES o DARE. No se especifican los modelos de origen del merge, los coeficientes utilizados ni la receta exacta.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, o innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador se limita a listar los ficheros GGUF generados y a remitir a la pagina del modelo base para mas detalles. Todo lo relativo a entrenamiento y alineacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base LLaMA-70B del que deriva el merge.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles declarado; no se confirma soporte de otros idiomas.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Experimentacion con merges de modelos: investigadores que quieran evaluar el comportamiento de un merge de 70B en tareas conversacionales pueden descargar la cuantizacion Q4_K_M (42,6 GB) y probarlo con llama.cpp sin convertir pesos.
- Despliegue en servidores con una sola GPU de 80 GB: la cuantizacion Q8_0 (75,1 GB) o Q6_K (58,0 GB) cabe en una A100 80GB o H100 80GB y permite servir el modelo con calidad cercana al original.
- Ejecucion en hardware de consumo de gama alta: la cuantizacion Q2_K (26,5 GB) o Q3_K_S (31,0 GB) puede cargarse en configuraciones con 32 GB de VRAM o en modo CPU+GPU con llama.cpp, util para pruebas locales.
- Generacion de texto en ingles para prototipos: al ser un modelo base conversacional, sirve para validar pipelines de generacion antes de invertir en modelos con licencia clara.
- Investigacion sobre calidad de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite comparar perplejidad y calidad entre Q2_K y Q8_0 en un mismo modelo de 70B.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF no es ideal para entrenamiento, las cuantizaciones Q8_0 pueden usarse como referencia para comparar con el modelo base en safetensors durante procesos de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB, Q3_K_S ~31,0 GB, Q3_K_M ~34,4 GB, Q3_K_L ~37,2 GB, IQ4_XS ~38,4 GB, Q4_K_S ~40,4 GB, Q4_K_M ~42,6 GB, Q5_K_S ~48,8 GB, Q5_K_M ~50,0 GB, Q6_K ~58,0 GB, Q8_0 ~75,1 GB.
- GPU recomendadas: A100 80GB o H100 80GB para Q6_K y Q8_0; A100 40GB o RTX 6000 Ada para Q4_K_M con margen ajustado; RTX 4090 (24 GB) no permite cargar el modelo completo en VRAM, solo mediante offload parcial a CPU.
- Cabe en GPU de consumo: no de forma completa. Las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse en configuraciones multi-GPU de consumo (por ejemplo, 2x RTX 3090/4090 con 24 GB cada una) o con offload CPU+GPU en llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles; dependen en gran medida del hardware y del grado de offload a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Scrivener-Base-V6-LLaMA-70B-GGUF | 70,55B | No disponible | No disponible | GGUF en HF | Merge de nicho, 55 descargas |
| Llama 3.1 70B Instruct (Meta) | 70B | 128K | Llama 3.1 Community License | Safetensors, GGUF, amplio ecosistema | Modelo oficial con benchmarks publicos |
| Qwen2.5 72B Instruct | 72B | 128K | Apache 2.0 (segun version) | Safetensors, GGUF | Alternativa open source con licencia permisiva |
| Mistral Large 2 | 123B | 128K | Mistral Research License | API y pesos | Mayor tamano, no comparable directamente |

La comparativa se ofrece como referencia de categoria (modelos densos de ~70B); no se dispone de datos de rendimiento del modelo Scrivener que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor del modelo base antes de usarlo en produccion.
- Modelo de nicho con muy poca traccion (55 descargas, 0 likes): no hay evidencia de calidad ni de estabilidad en uso real.
- Sin benchmarks publicados: no se puede verificar su rendimiento frente a modelos establecidos de 70B.
- Solo ingles declarado: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un merge sin documentacion de origen, existe riesgo de sesgos heredados de los modelos combinados, no identificables.
- Riesgo de alucinacion propio de los modelos de lenguaje de 70B sin alineacion documentada; no se confirma si el modelo base recibio RLHF o DPO.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificar en el modelo base.
- El formato GGUF esta pensado para inferencia, no para entrenamiento; para fine-tuning habria que usar el modelo base en safetensors.
- El repositorio ocupa 481,3 GB, lo que requiere espacio en disco considerable si se descargan varias cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Scrivener-Base-V6-LLaMA-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Scrivener-Base-V6-LLaMA-70B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Scrivener-Base-V6-LLaMA-70B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Scrivener-Base-V6-LLaMA-70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
