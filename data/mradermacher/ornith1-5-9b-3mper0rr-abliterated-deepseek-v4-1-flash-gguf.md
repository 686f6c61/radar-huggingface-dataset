# mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-GGUF

## Resumen

Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-GGUF es una coleccion de cuantizaciones GGUF estaticas publicada por mradermacher a partir del modelo base 3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash. El modelo tiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y su nombre y etiquetas lo vinculan a la familia Qwen3.5, a DeepSeek-V4 y a DeepSeek-V4.1-Flash, con entrenamiento de razonamiento, chain-of-thought y ajuste supervisado. La variante "abliterated" indica que se ha aplicado una tecnica de ablation sobre las direcciones de rechazo, lo que modifica el comportamiento de seguridad respecto al modelo original.

Esta ficha cubre la publicacion GGUF de mradermacher, no el modelo original no cuantizado. Incluye 14 variantes de cuantizacion (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) y dos suplementos multimodales mmproj (Q8_0 y f16), lo que permite desplegar el modelo en GPU de consumo, en CPU o en entornos con memoria limitada mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. La relevancia actual radica en que ofrece un modelo de razonamiento y programacion de ~9B con licencia Apache 2.0 en formatos listos para ejecucion local, con un foco declarado en programacion competitiva y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiquetas: qwen3.5, ornith, deepseek-v4); no disponible el detalle de atencion ni de capas |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw); mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles); el resto, no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el repo base incluye safetensors |
| Tamano del repo | 83,5 GB (incluye todas las variantes) |
| Libreria | transformers (metadatos del Hub) |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-30 |
| Descargas / likes | 2.132 / 1 |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer decoder-only de ~8,95B parametros, identificado en las etiquetas con Qwen3.5 y Ornith1.5, y derivado de una destilacion de DeepSeek-V4.1-Flash. El entrenamiento declarado combina razonamiento con chain-of-thought y ajuste supervisado (SFT), segun las etiquetas "reasoning", "chain-of-thought" y "supervised-fine-tuning". Los datasets citados en la model card son Jackrong/DeepSeek-V4-Distill-8000x y Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill, orientados a la destilacion de capacidades de razonamiento y de programacion competitiva. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplico RLHF o DPO.

La variante "abliterated" proviene de un proceso de ablation de las direcciones de rechazo del modelo ajustado; este proceso suele reducir las negativas de seguridad, pero no se documenta en la informacion disponible la metodologia exacta, el dataset empleado ni el impacto cuantificado en benchmarks. El modelo es de tipo "merged", lo que indica una fusion de pesos de modelos derivados antes de las cuantizaciones. mradermacher publica cuantizaciones estaticas generadas a partir del modelo base BF16, y ofrece ademas cuantizaciones ponderadas/imatrix en un repositorio hermano (i1-GGUF). No se disponen datos sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo chain-of-thought (etiquetas think) segun las etiquetas "reasoning" y "chain-of-thought".
- Programacion y programacion competitiva, con datasets de destilacion especificos para competitive coding.
- Conversacion multi-turno y formato instructivo (etiquetas "conversational", "endpoints_compatible").
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16) que indican soporte de entrada de imagenes en los runtimes que permitan audio/vision; no se detalla el alcance.
- Generacion de codigo y asistencia en tareas de desarrollo derivadas del entrenamiento de programacion competitiva.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo en ingles segun la model card.
- Otras capacidades especiales: no disponibles.

## Casos de uso

- Asistencia en programacion competitiva: el modelo se entreno con datasets de competitive coding y razonamiento; puede resolver problemas de algoritmos, explicar soluciones y sugerir optimizaciones en contextos de preparacion de concursos o entrevistas tecnicas.
- Generacion de codigo en desarrollo local: con cuantizaciones Q4_K_M o Q8_0 de 5,8-9,6 GB, se despliega en portatiles o estaciones con GPU de consumo para autocompletado, generacion de tests y refactorizacion sin depender de la nube.
- Chat con razonamiento explicito: el modo chain-of-thought permite depurar cadenas de pensamiento en tareas de matematicas y logica, util para revisar por que el modelo llego a una conclusion.
- Prototipado rapido de agentes conversacionales: el formato conversacional y la compatibilidad con endpoints permiten integrarlo en backends tipo OpenAI para pruebas de asistentes multi-turno.
- Evaluacion de entornos de cuantizacion: la disponibilidad de 14 variantes (Q2_K a f16) y de dos mmproj permite medir el compromiso entre calidad y memoria para un caso de uso concreto antes de fijar una configuracion de produccion.
- Investigacion sobre ablation: al tratarse de una variante abliterated, es util para estudiar como la ablation de direcciones de rechazo afecta a la calidad del razonamiento y del codigo en un modelo de ~9B.
- Inferencia en CPU sin GPU: las variantes Q2_K y Q3_K_S (4,0-4,4 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, aunque con menor calidad.
- Agente de revision de codigo en entornos aislados: combinado con llama.cpp u Ollama en una maquina local, puede funcionar como revisor de parches sin enviar codigo fuera de la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, con margen para KV cache): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q4_K_M ~5,8 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. El contexto y el batch anaden memoria adicional no cuantificada.
- GPU recomendadas: los formatos de 4-6 GB caben en RTX 3060 de 12 GB, RTX 4070, RTX 4090 y similares; Q8_0 cabe en RTX 3080 10 GB, RTX 4070 Ti o superiores; f16 requiere GPU de 24 GB (RTX 3090/4090) o A100/H100.
- Cabe en GPU de consumo: si, en RTX 3060/4070/4090 para cuantizaciones Q2_K a Q8_0; f16 requiere GPUs de gama alta.
- Opciones de despliegue: llama.cpp, Ollama (soporta GGUF), ejecucion en CPU con llama.cpp; vLLM, TGI y otros motores compatibles con GGUF de forma parcial. Los suplementos mmproj se usan en llama.cpp y deriva multimodales.
- Latencia y throughput: no disponibles.
- Notas: el repositorio con cuantizaciones ponderadas/imatrix esta en repositorio hermano, y la model card recomienda Q4_K_S y Q4_K_M por ser "fast, recommended".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash (GGUF) | ~8,95B | no disponible | apache-2.0 | GGUF y safetensors, 14 cuantizaciones | Variante abliterated de un modelo destilado de DeepSeek-V4.1-Flash |
| Modelo base 3MPER0RR/Ornith1.5-9B (BF16) | ~8,95B | no disponible | apache-2.0 | BF16 y GGUF en el repo base | Referencia no cuantizada de este mismo modelo |
| Repo i1-GGUF de mradermacher | ~8,95B | no disponible | apache-2.0 | Cuantizaciones imatrix | Variante alternativa de cuantizacion del mismo base |
| Otros modelos de ~9B comparables | no disponible | no disponible | no disponible | no disponible | No se aportan modelos comparables en la informacion |

## Limitaciones y advertencias

- La variante abliterated elimina direcciones de rechazo: puede producir contenido que el modelo original rechazaria y no ofrece garantias de seguridad; se debe aplicar moderacion externa en produccion.
- Idiomas: entrenado y declarado en ingles; el comportamiento en castellano no esta documentado y puede ser deficiente.
- Contexto maximo no disponible: no se puede planificar un uso de ventana larga sin verificar experimentalmente la longitud real.
- Alucinacion: al ser un modelo destilado y de razonamiento con chain-of-thought, puede generar justificaciones plausibles pero incorrectas; se recomienda verificacion en tareas de codigo y matematicas.
- Sesgos: no se documentan sesgos conocidos; el filtrado del modelo base y del proceso de ablation no esta detallado, lo que impide evaluar su comportamiento en dominios sensibles.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones, pero el autor no ofrece garantia de idoneidad para un uso concreto.
- Origen: la cadena de modelos y datasets (Ornith1.5 -> DeepSeek-V4.1-Flash -> destilacion) no esta verificada de forma independiente en la informacion disponible; conviene validar el comportamiento real antes de produccion.
- El tamano del repo (83,5 GB) obliga a descargar solo las variantes necesarias; no descargar el repo completo en entornos con disco limitado.
- Rendimiento: no hay benchmarks publicados, por lo que las decisiones deben basarse en pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-i1-GGUF
- Pagina de vista general de cuantizaciones: https://hf.tst.eu/model#Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
