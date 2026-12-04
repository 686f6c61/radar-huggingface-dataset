# mradermacher/Qwen3.8-27B-hermes-adapted-bf16-i1-GGUF

## Resumen

Qwen3.8-27B-hermes-adapted-bf16-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix, del modelo prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF en Hugging Face. El modelo subyacente es un Qwen3.8 de 27B parametros (27.320.697.856 exactos segun safetensors) afinado con tecnicas de RL (GRPO y async-GRPO) y LoRA sobre datasets orientados a agentes y entornos de evaluacion tipo Harbor y OpenEnv.

La relevancia de esta publicacion es doble. Por un lado, ofrece el modelo en una amplia gama de cuantizaciones (desde i1-Q2_K de 11,3 GB hasta i1-Q6_K de 22,5 GB) que permiten ejecutarlo en hardware de consumo. Por otro, la model card menciona soporte de decodificacion especulativa (MTP) y un adaptador orientado a "hermes", lo que sugiere un enfoque hacia agentes conversacionales y uso de herramientas.

No se dispone de informacion detallada sobre la arquitectura interna, la longitud de contexto ni los datos exactos de entrenamiento en la informacion proporcionada. La ficha se limita a lo que la model card y los metadatos de Hugging Face permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien versiones estaticas en repo hermano |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); BF16 en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags de la model card apuntan a un transformer de la familia Qwen3.8 con 27B parametros, afinado mediante GRPO y async-GRPO (variantes de aprendizaje por refuerzo) y LoRA. Los datasets citados (harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments) sugieren un entrenamiento orientado a entornos de agentes y evaluacion de tareas.

El tag "mtp" y "speculative-decoding" indican soporte de decodificacion especulativa mediante multi-token prediction, una tecnica que acelera la inferencia. El tag "hermes" y "harness-adapter" sugieren un adaptador orientado a conversacion con herramientas. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso orientado a agentes (tags "agents", "harbor", "openenv").
- Soporte de function calling y uso de herramientas (tag "hermes", "harness-adapter").
- Decodificacion especulativa para acelerar inferencia (tags "mtp", "speculative-decoding").
- Capacidad de vision segun la model card ("This is a vision model"), aunque los ficheros mmproj se alojan en el repositorio estatico, no en este.
- Compatible con endpoints (tag "endpoints_compatible").
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Agentes conversacionales con uso de herramientas: el modelo esta afinado con datasets de tipo Harbor y harness-adapters, lo que lo hace adecuado para orquestar llamadas a APIs y ejecutar tareas multi-paso.
- Evaluacion de agentes en entornos simulados: los datasets termgrade-environments apuntan a su uso en benchmarks de agentes, por lo que sirve como modelo de referencia en pipelines de evaluacion.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (17,1 GB) y i1-Q4_K_S (15,9 GB) permiten ejecucion en GPUs con 24 GB de VRAM.
- Prototipado rapido con llama.cpp u Ollama: al estar en GGUF, se integra directamente en herramientas de inferencia local.
- Generacion de codigo asistida por herramientas: el soporte de function calling permite integrarlo en asistentes de IDE que consultan documentacion o ejecutan tests.
- Investigacion sobre decodificacion especulativa: el soporte MTP permite experimentar con tecnicas de aceleracion de inferencia en modelos de 27B.
- Fine-tuning posterior sobre el modelo base BF16: la version BF16 en el repo original sirve como punto de partida para adaptaciones con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 11,3 GB (i1-Q2_K) y 22,5 GB (i1-Q6_K); el BF16 completo requiere aproximadamente 55 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16; RTX 4090 (24 GB) para cuantizaciones Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (tag "text-generation-inference"), vLLM (previa conversion), y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-bf16-i1-GGUF (este) | 27,3B | no disponible | apache-2.0 | GGUF | Cuantizacion imatrix de un fine-tune con GRPO |
| Qwen3.8-27B-hermes-adapted-bf16 (base) | 27,3B | no disponible | apache-2.0 | safetensors (BF16) | Modelo original sin cuantizar |
| Qwen3.8-27B-hermes-adapted-bf16-GGUF (estatico) | 27,3B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas del mismo modelo |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Al ser una cuantizacion, las versiones de baja calidad (Q2, Q3) degradan notablemente la calidad respecto al BF16.
- No se dispone de datos de benchmarks, por lo que el rendimiento real no esta cuantificado.
- La model card indica que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio; hay que acudir al repositorio estatico.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original.
- El tag "hermes" sugiere un formato de prompt especifico; usar el formato incorrecto puede degradar las respuestas.
- No se especifica la longitud de contexto, lo que impide garantizar conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-hermes-adapted-bf16-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-hermes-adapted-bf16-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-hermes-adapted-bf16-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
