# mradermacher/Lunar-Memories-V2-26B-A4B-GGUF

## Resumen

Lunar-Memories-V2-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Lunar-Memories-V2-26B-A4B, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Sorihon y obtenido mediante tecnicas de fusion de modelos con mergekit. La cuantizacion ha sido realizada por mradermacher, un conocido proveedor de cuantizaciones GGUF en Hugging Face, y esta pensada para facilitar la inferencia en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 25.970 millones de parametros totales, con un diseno MoE que activa solo una fraccion de ellos por token (el sufijo A4B indica aproximadamente 4.000 millones de parametros activos). Esta arquitectura permite obtener la calidad de un modelo de 26B con el coste computacional de uno de ~4B activos, lo que lo hace especialmente atractivo para despliegues con recursos limitados.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en multiples precisiones (desde Q2_K hasta Q8_0) de un modelo fusionado, permitiendo a desarrolladores e investigadores ejecutarlo en GPUs de consumo y estaciones de trabajo sin necesidad de infraestructura de datacenter. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de mergekit (fusion de modelos) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1 (imatrix/weighted) en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/transformers |
| Tamano del repo | 187,7 GB (incluye todas las cuantizaciones) |
| Modelo base | Sorihon/Lunar-Memories-V2-26B-A4B |

## Arquitectura y entrenamiento

El modelo base es una fusion (merge) de modelos realizada con mergekit, una herramienta de la comunidad para combinar pesos de modelos preentrenados. La nomenclatura 26B-A4B confirma una arquitectura Mixture of Experts con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que reduce significativamente el coste de inferencia respecto a un modelo denso del mismo tamano.

No se dispone de informacion detallada sobre el proceso de entrenamiento: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. Al tratarse de una fusion, las capacidades derivan de los modelos originales combinados, pero la model card no documenta cuales son ni como se realizo la mezcla (metodo de merge, pesos, capas afectadas). Tampoco se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y conversacion multi-turno (capacidad inferida por su naturaleza de LLM, no documentada explicitamente).
- Generacion de codigo (capacidad inferida, no documentada).
- Matematicas y resolucion de problemas (capacidad inferida, no documentada).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en ingles para aplicaciones de contenido: el modelo puede producir texto coherente en ingles con un coste computacional reducido gracias a su arquitectura MoE de ~4B parametros activos, adecuado para tareas de redaccion y resumen.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (17,3 GB) y Q4_K_S (16,0 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090, facilitando prototipado local sin infraestructura cloud.
- Experimentacion con modelos fusionados: investigadores interesados en estudiar el comportamiento de modelos obtenidos por mergekit pueden usar estas cuantizaciones para evaluar calidad y coherencia con menor coste que el modelo base en precision completa.
- Inferencia en entornos con VRAM limitada: las cuantizaciones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, aunque con degradacion de calidad esperada en las precisiones mas bajas.
- Integracion en pipelines de llama.cpp y servidores compatibles con GGUF: el formato GGUF es compatible con llama.cpp, Ollama y otros runners, lo que facilita su integracion en aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de precisiones que permite a desarrolladores medir el compromiso entre tamano, velocidad y calidad para su caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~10,9 GB de pesos, ~12-14 GB de VRAM total con overhead.
  - Q3_K_M: ~13,7 GB de pesos, ~15-17 GB de VRAM.
  - Q4_K_M: ~17,3 GB de pesos, ~19-21 GB de VRAM.
  - Q5_K_M: ~19,7 GB de pesos, ~22-24 GB de VRAM.
  - Q6_K: ~23,3 GB de pesos, ~25-27 GB de VRAM.
  - Q8_0: ~27,7 GB de pesos, ~30-32 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40GB/80GB o H100 para precisiones altas y contexto largo; RTX 3090 (24 GB) equivalente a la 4090 en VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 12-16 GB con Q2_K o Q3_K_S, con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) es compatible con transformers y potencialmente vLLM/TGI si la arquitectura MoE esta soportada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Lunar-Memories-V2-26B-A4B-GGUF | ~26B | ~4B | no disponible | no disponible | GGUF |
| Modelos MoE comparables de ~26B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (MoE de ~26B con ~4B activos) en la informacion proporcionada para establecer una comparativa rigurosa. Se recomienda consultar el modelo base Sorihon/Lunar-Memories-V2-26B-A4B para obtener mas contexto sobre su origen y posibles comparaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una fusion de modelos, puede heredar sesgos de los modelos originales, que no se especifican.
- Riesgo de alucinacion: presente como en cualquier LLM; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Caveats para produccion: al tratarse de una cuantizacion de un modelo fusionado sin documentacion de entrenamiento ni benchmarks, no se recomienda su uso en produccion sin una evaluacion propia exhaustiva. Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad de forma notable. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion nula y ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- Cuantizaciones i1 (imatrix/weighted): https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Lunar-Memories-V2-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
