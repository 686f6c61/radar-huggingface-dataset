# mradermacher/KangalKhan-SharpEmerald-7B-GGUF

## Resumen

KangalKhan-SharpEmerald-7B-GGUF es la version cuantizada en formato GGUF del modelo Yuma42/KangalKhan-SharpEmerald-7B, un merge de modelos de 7B parametros construido con mergekit (lazymergekit) a partir de dos derivados de Mistral-7B: argilla/CapybaraHermes-2.5-Mistral-7B y argilla/distilabeled-OpenHermes-2.5-Mistral-7B. El autor de las cuantizaciones es mradermacher, que publica versiones estaticas en varios niveles de compresion (de Q2_K a f16) para facilitar la inferencia en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de ejecutar localmente un modelo conversacional afinado en ingles con un equilibrio razonable entre calidad y requisitos de memoria. Al estar construido sobre Mistral-7B, hereda su arquitectura transformer decoder-only con atencion por ventanas deslizantes y una ventana de contexto de 32.768 tokens, aunque la model card no detalla explicitamente estos parametros.

Es relevante ahora porque permite desplegar un modelo conversacional en ingles en GPUs de consumo (incluso en configuraciones de 8-12 GB de VRAM con cuantizaciones Q4 o Q5) sin depender de APIs externas, bajo licencia Apache 2.0. La ficha se centra en la version GGUF publicada por mradermacher, que es la que el usuario puede descargar directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Mistral-7B, segun los modelos base del merge) |
| Parametros totales | 7.241.748.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los modelos base Mistral-7B soportan 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo lazymergekit que combina dos modelos afinados sobre Mistral-7B: argilla/CapybaraHermes-2.5-Mistral-7B y argilla/distilabeled-OpenHermes-2.5-Mistral-7B. Ambos son derivados de Mistral-7B, por lo que la arquitectura subyacente es un transformer decoder-only con atencion por ventanas deslizantes y RoPE, aunque la model card no aporta detalles sobre la configuracion exacta de capas, dimensiones ocultas o cabezas de atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el merge. El proceso de merge con lazymergekit combina los pesos de los modelos padres sin entrenamiento adicional, por lo que las capacidades reflejan la mezcla de los datasets de los modelos originales (CapybaraHermes y OpenHermes 2.5, ambos orientados a conversacion e instrucciones en ingles). La version GGUF ha sido cuantizada por mradermacher con cuantizaciones estaticas; no hay cuantizaciones ponderadas o imatrix disponibles segun la model card.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones y dialogos multi-turno.
- Razonamiento basico y respuesta a preguntas derivado de los datasets de CapybaraHermes y OpenHermes 2.5.
- Generacion de codigo y tareas de programacion de nivel basico-intermedio, heredadas de OpenHermes 2.5.
- Capacidades matematicas limitadas, propias de un modelo de 7B sin entrenamiento especifico reforzado.
- Soporte de tool calling / function calling: no confirmado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en una maquina de consumo usando la cuantizacion Q4_K_M (4,5 GB), adecuada para prototipos y uso personal sin conexion.
- Generacion de texto y redaccion asistida: util para borradores, resumenes y reescritura en ingles, con latencia baja en GPUs de gama media gracias al tamano de 7B.
- Chatbot de soporte en ingles para entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Educacion y tutoria en ingles: puede explicar conceptos y responder preguntas de nivel general, aunque requiere supervision por el riesgo de alucinacion.
- Generacion de codigo en entornos de desarrollo local: integrable en editores o scripts via llama.cpp, adecuado para autocompletado y explicaciones de codigo de complejidad baja-media.
- Experimentacion e investigacion en merges: sirve como caso de estudio de mergekit y de cuantizacion GGUF para comparar calidad entre niveles de cuantizacion (Q2_K frente a Q8_0) en tareas conversacionales.
- Despliegue en dispositivos con poca VRAM: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecucion en GPUs de 4-6 GB, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas usando Q4_K_M o inferiores; en 4 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato (requeririan el modelo base en safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KangalKhan-SharpEmerald-7B-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Merge conversacional en ingles, cuantizaciones estaticas |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo base de referencia, ampliamente soportado |
| OpenHermes-2.5-Mistral-7B | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo padre del merge, afinado en instrucciones |
| CapybaraHermes-2.5-Mistral-7B | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo padre del merge, orientado a conversacion |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de 7B sin entrenamiento reforzado especifico; no apto para produccion sin validacion humana.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como equilibrio rapido y Q6_K o Q8_0 para maxima calidad.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que limita la calidad en tamanos pequenos frente a alternativas con imatrix.
- La model card no documenta sesgos especificos, pero al derivar de datasets en ingles puede heredar sesgos culturales y linguisticos de los mismos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene revisar las licencias de los modelos padres (ambos Apache 2.0).
- No se confirma soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/KangalKhan-SharpEmerald-7B-GGUF
- Modelo base: https://huggingface.co/Yuma42/KangalKhan-SharpEmerald-7B
- Modelo padre 1: https://huggingface.co/argilla/CapybaraHermes-2.5-Mistral-7B
- Modelo padre 2: https://huggingface.co/argilla/distilabeled-OpenHermes-2.5-Mistral-7B
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#KangalKhan-SharpEmerald-7B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
