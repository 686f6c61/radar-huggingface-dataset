# mradermacher/affiliation-extraction-inkling-2-mini-pedagogical-rl-GGUF

## Resumen

`mradermacher/affiliation-extraction-inkling-2-mini-pedagogical-rl-GGUF` es la version cuantizada en formato GGUF del modelo `cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl`, un modelo especializado en extraccion de afiliaciones institucionales a partir de metadatos academicos. El modelo base fue desarrollado por cometadata y afinado mediante un proceso de RL pedagogico ("pedagogical-rl") sobre el benchmark `cometadata/openalex-affiliations-benchmark`, orientado a la extraccion de informacion estructurada de publicaciones cientificas.

Con 26.070.385.152 parametros (aproximadamente 26.000 millones), el modelo esta disenado para tareas de information extraction en el dominio de metadatos academicos (OpenAlex), con soporte multilingue en 45 idiomas. La version GGUF, producida por mradermacher, facilita su despliegue en entornos locales mediante llama.cpp y otras herramientas compatibles, ofreciendo cuantizaciones desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB).

La relevancia actual radica en la creciente necesidad de procesar y normalizar grandes volumenes de metadatos cientificos de forma automatizada, y en la disponibilidad de una version cuantizada que reduce los requisitos de hardware frente al modelo original en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; se infiere transformer, sin confirmar) |
| Parametros totales | 26.070.385.152 (~26,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | 45 idiomas: af, ar, az, bg, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, hi, hr, hu, id, it, ja, kk, ko, lt, mk, ms, nl, no, pl, pt, ro, ru, sh, sk, sl, sr, sv, th, tr, uk, uz, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. Los metadatos del Hub indican la etiqueta `transformers` y un total de 26.070.385.152 parametros de pesos completos. El modelo base es `cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl`, y la version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (convert_type: hf, output_tensor_quantised: 1).

El entrenamiento del modelo base se asocia a un proceso de RL pedagogico (etiqueta `pedagogical-rl`) y al dataset `cometadata/openalex-affiliations-benchmark`, orientado a la extraccion de afiliaciones en metadatos academicos de OpenAlex. Los tags incluyen `vllm`, `mxfp8`, `tinker`, `information-extraction` y `scholarly-metadata`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO mas alla de la mencion al RL pedagogico.

La cuantizacion incluye archivos `mmproj` (multi-modal supplement), lo que sugiere soporte de componentes multimodales en el modelo base, aunque no se detalla su naturaleza.

## Capacidades

- Extraccion de afiliaciones institucionales a partir de metadatos academicos (dominio OpenAlex).
- Extraccion de informacion estructurada (information extraction) en el ambito de metadatos cientificos.
- Soporte multilingue en 45 idiomas, incluyendo espanol, ingles, aleman, frances, chino, arabe, hindi y otros.
- Conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatible con `endpoints_compatible` y con despliegue mediante vLLM (etiqueta `vllm`).
- Soporte de componentes multimodales mediante archivos mmproj (Q8_0 y f16), aunque la naturaleza exacta de la modalidad no se detalla.
- No se dispone de informacion sobre tool calling, function calling, agentes o modos de razonamiento explicito (thinking mode).

## Casos de uso

- Normalizacion de afiliaciones en bases de datos academicas: el modelo puede procesar registros de autores y sus afiliaciones tal como aparecen en publicaciones para extraer y normalizar la institucion, pais y departamento, aprovechando su entrenamiento especifico sobre el benchmark de OpenAlex.
- Enriquecimiento de repositorios bibliograficos: integrado en pipelines de ingestion de articulos cientificos, permite poblar campos estructurados de afiliacion a partir de texto libre, reduciendo el trabajo manual de curaduria.
- Analisis bibliometrico a gran escala: al soportar 45 idiomas, puede procesar publicaciones de distintas regiones linguisticas y extraer afiliaciones homogeneas para estudios de colaboracion internacional.
- Limpieza de metadatos en plataformas de publicacion: util para editoriales y repositorios que necesitan detectar y corregir afiliaciones mal formateadas o incompletas en articulos enviados.
- Integracion en pipelines de CI/CD de datos cientificos: la version GGUF permite desplegar el modelo en infraestructura local con llama.cpp, adecuado para procesos batch de extraccion sobre grandes volumenes de registros sin depender de APIs externas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB), marcadas como "fast, recommended", permiten ejecutar el modelo en GPUs de consumo de gama alta o en servidores con VRAM moderada.
- Extraccion multilingue en servicios de gestion de investigacion: instituciones que gestionan CVs y publicaciones en varios idiomas pueden usar el modelo para extraer afiliaciones de forma consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia aproximada, mas overhead de contexto y KV cache):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB (recomendada, rapida)
  - Q4_K_M: ~17,6 GB (recomendada, rapida)
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB (muy buena calidad)
  - Q8_0: ~27,9 GB (mejor calidad, rapida)
  - mmproj-Q8_0: ~0,4 GB; mmproj-f16: ~0,7 GB (suplementos multimodales)
- GPU recomendadas: no disponibles de forma explicita en la informacion. Por tamano, las cuantizaciones Q4_K_M y superiores requieren GPUs con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A10G, L4 de 24 GB) para caber con margen; Q8_0 requiere ~28 GB o mas (A100 40 GB, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: las cuantizaciones Q2_K a Q4_K_M pueden caber en GPUs de consumo de gama alta (RTX 3090/4090 de 24 GB) con margen limitado; las cuantizaciones superiores no caben en GPUs de consumo tipicas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), vLLM (etiqueta `vllm` en metadatos), y herramientas compatibles con GGUF como Ollama o LM Studio (no confirmadas explicitamente en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo es especializado en extraccion de afiliaciones academicas, una tarea de nicho sin alternativas directamente comparables documentadas en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| affiliation-extraction-inkling-2-mini-pedagogical-rl (GGUF) | ~26,1 B | no disponible | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado sobre metadatos de OpenAlex, puede heredar sesgos de cobertura geografica e institucional de esa fuente.
- Riesgo de alucinacion: no se documenta; en tareas de extraccion de informacion estructurada, el modelo podria generar afiliaciones inexistentes o mal atribuidas, por lo que se recomienda validacion en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; aunque se declaran 45 idiomas, no se especifica el rendimiento por idioma ni la calidad en idiomas de bajos recursos.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: la version GGUF es una cuantizacion estatica del modelo base; las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad de extraccion. No hay quants ponderados/imatrix disponibles segun la model card. El modelo no ha sido evaluado con benchmarks publicados en la informacion disponible, por lo que su rendimiento real en produccion debe validarse. El repositorio ocupa 190,5 GB en total (suma de todas las cuantizaciones), lo que requiere planificar la descarga del archivo concreto necesario.

## Enlaces

- [Hugging Face: mradermacher/affiliation-extraction-inkling-2-mini-pedagogical-rl-GGUF](https://huggingface.co/mradermacher/affiliation-extraction-inkling-2-mini-pedagogical-rl-GGUF)
- [Modelo base: cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl](https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl)
- [Pagina de resumen y descargas (hf.tst.eu)](https://hf.tst.eu/model#affiliation-extraction-inkling-2-mini-pedagogical-rl-GGUF)
- [Dataset: cometadata/openalex-affiliations-benchmark](https://huggingface.co/datasets/cometadata/openalex-affiliations-benchmark)
- [Solicitudes de cuantizacion de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Grafica de calidad de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas sobre cuantizaciones de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Ejemplo de uso de GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
