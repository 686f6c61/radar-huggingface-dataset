# mradermacher/MoE-Girl-1BA-7BT-GGUF

## Resumen

MoE-Girl-1BA-7BT-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base allura-org/MoE-Girl-1BA-7BT, publicada por mradermacher. El modelo original es un transformer de arquitectura Mixture of Experts (MoE) de aproximadamente 6.919 millones de parametros totales, entrenado con Axolotl y orientado a conversacion y roleplay en ingles. El sufijo del nombre sugiere 1B de parametros activos y 7B totales, aunque es una inferencia a partir de la nomenclatura, no un dato confirmado en la model card.

La relevancia de esta ficha radica en que mradermacher ofrece el modelo en 15 variantes GGUF (desde Q2_K de 2,7 GB hasta f16 de 13,9 GB), lo que permite ejecutar un MoE de ~7B en hardware de consumo mediante llama.cpp, Ollama o LM Studio. El modelo esta etiquetado como apache-2.0, lo que facilita su uso comercial, y su enfoque en roleplay lo hace interesante para desarrolladores que necesitan un modelo conversacional ligero y desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 6.919.161.856 (~6,9B) |
| Parametros activos | no disponible (el nombre "1BA" sugiere ~1B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors en el repo original |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) dentro de un transformer, segun las etiquetas del repositorio (`moe`, `axolotl`). El entrenamiento se realizo con el framework Axolotl, orientado a fine-tuning de modelos conversacionales. El numero total de parametros en metadatos del Hub es de 6.919.161.856, lo que encaja con un MoE de ~7B totales; el nombre "1BA-7BT" sugiere 1B activos y 7B totales, pero la model card no detalla el numero de expertos, la estrategia de enrutamiento ni los parametros activos por token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT especificas. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del repositorio cuantizado es generica de mradermacher y no aporta detalles adicionales sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con enfoque declarado en roleplay (etiqueta `roleplay`).
- Conversacion multi-turno (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo TGI o vLLM.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, audio o vision: no disponibles.

## Casos de uso

- Roleplay y chatbots de personaje: el modelo esta etiquetado explicitamente como `roleplay` y `conversational`, por lo que es adecuado para entornos de chat con personalidad definida, desplegable en local con llama.cpp u Ollama usando cuantizaciones Q4_K_M (~4,3 GB).
- Prototipado de asistentes conversacionales en ingles: al ser un MoE de ~7B con cuantizaciones desde 2,7 GB, permite iterar rapidamente en portatiles o GPUs de consumo sin depender de APIs externas.
- Investigacion sobre eficiencia de MoE: el modelo sirve como banco de pruebas para estudiar el comportamiento de arquitecturas MoE pequenas frente a transformers densos de tamano similar.
- Fine-tuning ligero en dominios concretos: la licencia apache-2.0 y el formato GGUF facilitan experimentos de ajuste o destilacion en entornos academicos.
- Despliegue en entornos con recursos limitados: las variantes IQ3_S (3,1 GB) o Q3_K_S (3,1 GB) permiten ejecutar el modelo en GPUs de 4-6 GB de VRAM o incluso en CPU con llama.cpp.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 15 variantes GGUF permite medir el impacto de la cuantizacion en perplejidad y calidad conversacional, util para decidir el equilibrio tamano/calidad en produccion.
- Integracion en pipelines de generacion de texto en ingles: mediante la libreria transformers o servidores compatibles con la API de OpenAI (endpoints_compatible), el modelo puede insertarse en aplicaciones de generacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,7 GB; IQ3_S ~3,1 GB; Q4_K_M ~4,3 GB; Q5_K_M ~5,0 GB; Q6_K ~5,8 GB; Q8_0 ~7,5 GB; f16 ~13,9 GB. A estas cifras hay que sumar el overhead de contexto y el runtime (tipicamente 1-2 GB adicionales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca throughput alto o contexto muy largo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con Q4_K_M o Q5_K_M, y en GPUs de 8 GB con Q3_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI si la arquitectura MoE esta soportada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MoE-Girl-1BA-7BT-GGUF | ~6,9B totales (activos no disponibles) | no disponible | apache-2.0 | GGUF | Enfoque roleplay, ingles, 15 cuantizaciones |
| Mixtral 8x7B (referencia MoE) | ~46,7B totales, ~12,9B activos | 32K | apache-2.0 | safetensors, GGUF | Mucho mayor tamano; no comparable en VRAM |
| Qwen2-7B (denso) | ~7,6B | 32K | apache-2.0 | safetensors, GGUF | Denso, multilingue, benchmarks publicos |
| Mistral-7B-v0.3 (denso) | ~7,2B | 32K | apache-2.0 | safetensors, GGUF | Denso, ingles, ampliamente evaluado |

La comparativa con modelos densos de ~7B es la mas directa por tamano total; no se dispone de benchmarks del modelo MoE-Girl para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo de roleplay en ingles, es probable que herede sesgos de genero y estereotipos propios del genero, pero no hay evidencia publicada en la informacion disponible.
- Riesgo de alucinacion: no evaluado; los modelos de ~7B orientados a roleplay suelen tener menor fiabilidad factual que modelos instruct generalistas.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (allura-org/MoE-Girl-1BA-7BT) por si impone condiciones adicionales no reflejadas en la model card cuantizada.
- Caveats para produccion: la model card es generica de mradermacher y no documenta el entrenamiento, los datos ni el rendimiento; antes de usar en produccion conviene evaluar el modelo base en tareas reales, verificar la calidad de las cuantizaciones IQ frente a K-quants y comprobar el soporte de la arquitectura MoE en el runtime elegido (vLLM puede no soportarla).
- El nombre "1BA-7BT" sugiere 1B activos, pero no esta confirmado; el rendimiento real por token puede diferir del esperado para un MoE de 1B activos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/MoE-Girl-1BA-7BT-GGUF
- Modelo base: https://huggingface.co/allura-org/MoE-Girl-1BA-7BT
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/MoE-Girl-1BA-7BT-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#MoE-Girl-1BA-7BT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
