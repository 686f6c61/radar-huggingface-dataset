# mradermacher/Cydonia-24B-v4.3-uncensored-i1-GGUF

## Resumen

Cydonia-24B-v4.3-uncensored-i1-GGUF es la version cuantizada en formato GGUF del modelo Cydonia-24B-v4.3-uncensored de spellbreak, publicada por mradermacher. El modelo base es un modelo conversacional de 23.572.403.200 parametros (24B) orientado a generacion de texto en ingles, con ajuste "uncensored" que reduce las negativas del modelo a peticiones sensibles. La ficha cubre la version i1, generada con cuantizacion ponderada por imatrix para conservar calidad en rangos de cuantizacion bajos.

Esta distribucion es relevante porque permite ejecutar un modelo de 24B en hardware consumer: las variantes i1-Q4_K_M (14,4 GB) y i1-Q4_K_S (13,6 GB) caben en una GPU de 16 GB, y las variantes i1-IQ2_XXS (6,6 GB) permiten incluso ejecuciones en GPU de 8 GB. El repositorio, de 253,6 GB, integra 26 ficheros GGUF desde IQ1_S hasta Q6_K, ademas del fichero imatrix.

La Licencia es apache-2.0 y el modelo base esta etiquetado como "mistral", por lo que se infiere una arquitectura de tipo transformer compatible con la familia de modelos Mistral, si bien la informacion disponible no detalla el contexto nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "mistral"; arquitectura detallada no disponible) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ3_XS, i1-IQ2_S, i1-IQ2_XS, i1-IQ2_M, i1-Q2_K_S, i1-IQ1_S, i1-IQ1_M, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (26 variantes GGUF en el repo, mas el fichero imatrix) |
| Idiomas soportados | Ingles (`language: en` en la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix, i1); el modelo base original en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base spellbreak/Cydonia-24B-v4.3-uncensored es un modelo conversacional de 23.572.403.200 parametros, etiquetado con `mistral`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El ajuste "uncensored" indica que el modelo fue afinado para no rechazar peticiones que sus modelos base o de referencia rechazarian.

La contribucion tecnica de esta ficha no reside en el modelo base sino en la cuantizacion: mradermacher applica cuantizacion ponderada por imatrix (metodo i1), que asigna importancia por tensores segun las activaciones observadas, lo que permite obtener variantes de baja precision con mejor perplejidad que las cuantizaciones estaticas comparables. El autor proporciona tambien una segunda coleccion de cuantizaciones estaticas en un repositorio hermano (Cydonia-24B-v4.3-uncensored-GGUF). No se documenta la incorporacion de decodificacion especulativa, attention linear u otras innovaciones en el modelo base.

## Capacidades

- Generacion de texto en ingles, con estilo conversacional (`conversational`).
- Razonamiento y generacion de codigo: no hay documentacion detallada en la informacion disponible; el etiquetado no menciona capacidades especificas de codigo o matematicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el modelo esta etiquetado solo como ingles; no hay evidencia de soporte de otros idiomas.
- Capacidad especial: ajuste "uncensored" que reduce las negativas del modelo a peticiones sensibles.
- Compatibilidad con vLLM y endpoints (tags `vLLM`, `endpoints_compatible`).

## Casos de uso

- Despliegue en una unica GPU consumer para asistentes conversacionales en ingles: la variante i1-Q4_K_M (14,4 GB) cabe en una RTX 4090 (24 GB) o en una GPU de 16 GB, con calidad cercana a la del modelo original.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 26 variantes de 5,4 GB a 19,4 GB, lo que permite medir perplejidad y calidad en funcion del tamano sin reentrenar.
- Investigacion sobre alineacion y censura: el ajuste "uncensored" permite estudiar la distribucion de respuestas del modelo ante peticiones previamente rechazadas, util en trabajos de evaluacion de sesgos.
- Generacion de personajes y narrativa en ingles: el modelo esta marcado como `conversational` y acepta peticiones abiertas que los modelos alineados rechazan.
- Uso de bajo presupuesto en hardware con 8 GB de VRAM: la variante i1-IQ2_XXS (6,6 GB) permite ejecutar el modelo en una GPU de 8 GB o en un equipo con RAM de 8 GB, a cambio de una perdida notable de calidad.
- Integracion en pipelines de investigacion con vLLM o llama.cpp: el formato GGUF y el soporte de `endpoints_compatible` permiten servirlo como endpoint HTTP en infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni perplejidad cifrada de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los ficheros GGUF, sin incluir cache KV ni overhead):
  - i1-IQ1_S: 5,4 GB (el autor lo describe como "para el desesperado").
  - i1-IQ2_XXS: 6,6 GB; i1-Q2_K: 9,0 GB; i1-IQ3_XXS: 9,4 GB; i1-Q3_K_M: 11,6 GB.
  - i1-Q4_K_M: 14,4 GB (recomendado por el autor: "fast, recommended"); i1-Q4_K_S: 13,6 GB ("optimal size/speed/quality").
  - i1-Q5_K_M: 16,9 GB; i1-Q6_K: 19,4 GB.
- GPU recomendadas: el modelo no requiere a priori GPUs de centro de datos; una RTX 4090 (24 GB) ejecuta con comodidad las variantes Q5_K_M y Q6_K y deja margen para cache KV. Para cargas por lotes o contextos largos se recomienda A100 40/80 GB o H100.
- Cabe en consumer GPU: si, en GPUs de 16 GB con Q4_K_S o Q4_K_M; en GPUs de 8 GB con cuantizaciones de 2 a 3 bits (IQ2_XXS, IQ2_XS, IQ2_S, Q2_K); en GPUs de 12 GB con IQ3_M o Q3_K_M.
- Opciones de despliegue: llama.cpp, Ollama (a partir de los ficheros GGUF), vLLM (etiquetado por el autor), transformers con el modelo base original, y servidores compatible con la especificacion OpenAI mediante endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3-uncensored-i1-GGUF | 23,57B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (7359 descargas, 3 likes) |
| Cydonia-24B-v4.3-uncensored (original) | 23,57B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (modelo base) |
| Cydonia-24B-v4.3-uncensored-GGUF (cuantizaciones estaticas) | 23,57B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (mismo autor) |
| No disponibles otras alternativas con datos verificables en la informacion | - | - | - | - | - |

La informacion disponible no incluye datos de rendimiento de ninguno de los modelos comparados, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta tamano de contexto nativo; conviene verificarlo antes de desplegar con conversaciones largas.
- El modelo esta etiquetado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El ajuste "uncensored" reduce las negativas y aumenta el riesgo de generar contenido sensible o inapropiado sin filtros; requiere moderacion adicional en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Las cuantizaciones por debajo de 4 bits pierden calidad de forma apreciable; el autor recomienda que las QT2/3 las utilicen solo cuando la restriccion de hardware lo exija.
- El repositorio ocupa 253,6 GB en total; es necesario descargar solo la variante necesaria, no el repositorio completo.
- La licencia apache-2.0 aplica al modelo base y a los ficheros publicados; no consta un aviso adicional sobre restricciones de uso comercial.
- No se proporcionan datos sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cydonia-24B-v4.3-uncensored-i1-GGUF
- Modelo base: https://huggingface.co/spellbreak/Cydonia-24B-v4.3-uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cydonia-24B-v4.3-uncensored-GGUF
- Listado de descargas: https://hf.tst.eu/model#Cydonia-24B-v4.3-uncensored-i1-GGUF
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
