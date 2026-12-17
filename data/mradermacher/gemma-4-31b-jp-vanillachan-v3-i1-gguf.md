# mradermacher/Gemma-4-31B-JP-VanillaChan-v3-i1-GGUF

## Resumen

Gemma-4-31B-JP-VanillaChan-v3-i1-GGUF es la distribucion en formato GGUF con cuantizacion i1 (imatrix) del modelo musashi2026/Gemma-4-31B-JP-VanillaChan-v3, un fine-tuning de la familia Gemma 4 orientado a japones, escritura creativa y roleplay. El modelo base tiene 30.044.828.220 parametros (aproximadamente 31B) y esta derivado de Gemma 4-31B, la familia abierta de Google. La version de musashi2026 incorpora tecnicas de abliteration (eliminacion de direcciones de rechazo), pruning de vocabulario y ajuste conversacional en japones e ingles.

Esta ficha corresponde a la cuantizacion realizada por mradermacher, un autor habitual de versiones GGUF de modelos open source. El repositorio ofrece un amplio rango de cuantizaciones (desde i1-IQ1_S de 6,8 GB hasta i1-Q6_K de 24,8 GB) generadas con imatrix, lo que permite ejecutar un modelo de 31B en GPUs de consumo mediante llama.cpp u Ollama. Segun la model card, el modelo base es multimodal (vision), y los ficheros mmproj, si existen, se distribuyen en el repositorio estatico hermano.

La relevancia actual de esta ficha radica en que permite desplegar localmente un modelo de 31B especializado en japones y escritura creativa sin censura, con licencia Apache 2.0, en hardware relativamente asequible. Es un ejemplo claro del ecosistema de cuantizacion comunitaria que hace accesibles modelos grandes en entornos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4; detalles internos no disponibles) |
| Parametros totales | 30.044.828.220 (aprox. 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-Q2_K_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas imatrix |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en bf16 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, una arquitectura transformer decoder-only. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento del modelo original. Tampoco se especifica el numero de tokens usados en el fine-tuning de musashi2026 ni si hubo etapas de RLHF o DPO.

Las innovaciones tecnicas documentadas en la metadata son: abliteration (eliminacion de direcciones de rechazo para reducir la censura del modelo), pruning de vocabulario, ajuste para japones y escritura creativa/roleplay, y cuantizacion con imatrix (matriz de importancia) realizada por mradermacher. El modelo base es multimodal segun la model card ("This is a vision model"), con ficheros mmproj distribuidos en el repositorio estatico hermano. La cuantizacion i1 emplea pesos de importancia para preservar mejor la calidad en cuantizaciones agresivas.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Escritura creativa y roleplay, segun los tags de la model card.
- Capacidad multimodal de vision heredada del modelo base (requiere ficheros mmproj del repositorio estatico).
- Modelo "abliterated" / "uncensored": reduccion de rechazos en contenido sensible.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento o etiquetas think: no disponible en la informacion.

## Casos de uso

- Roleplay y ficcion interactiva en japones: el modelo esta ajustado especificamente para escritura creativa y roleplay, con abliteration que reduce rechazos en narrativas sensibles; las cuantizaciones Q4_K_M o Q5_K_M ofrecen un equilibrio calidad/tamano adecuado para sesiones conversacionales largas.
- Generacion de dialogos para novelas ligeras o guiones en japones: el fine-tuning en japones y el vocabulario adaptado permiten producir texto natural en registro conversacional y creativo.
- Despliegue local en estaciones de trabajo con GPU de consumo: con cuantizaciones de 17-21 GB (Q4_K_S a Q5_K_M) se puede ejecutar en GPUs de 24 GB como la RTX 4090 mediante llama.cpp u Ollama.
- Experimentacion con modelos sin censura: util para investigadores que estudian el efecto de la abliteration en la calidad y seguridad de las respuestas.
- Procesamiento de imagenes con el modelo base multimodal: si se descargan los ficheros mmproj del repositorio estatico, puede usarse para tareas de vision junto con texto en japones.
- Servicio de chat en japones con requisitos de privacidad: al ejecutarse localmente con GGUF, los datos no salen del entorno, lo que resulta adecuado para aplicaciones que manejan contenido sensible.
- Benchmarking de cuantizaciones: el rango de 23 cuantizaciones permite comparar calidad frente a tamano en un mismo modelo de 31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto): i1-IQ1_S 6,8 GB; i1-IQ2_M 10,6 GB; i1-IQ3_S 13,3 GB; i1-IQ4_XS 16,3 GB; i1-Q4_K_M 18,2 GB; i1-Q5_K_M 21,4 GB; i1-Q6_K 24,8 GB. Anadir aproximadamente 1-3 GB adicionales para la ventana de contexto y el runtime.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4-Q5; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para cuantizaciones IQ3 o Q3; GPUs de 8-12 GB solo con cuantizaciones IQ1/IQ2 de baja calidad.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en RTX 3090 (24 GB) de forma equivalente; en GPUs de 16 GB con cuantizaciones Q3/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en bf16 puede servirse con vLLM o TGI si se dispone de VRAM suficiente (mas de 60 GB).
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3-i1-GGUF (este) | 31B (30.044.828.220) | no disponible | Apache 2.0 | GGUF (i1/imatrix) | Fine-tuning japones, roleplay, abliterated, vision |
| Gemma-4-31B-JP-VanillaChan-v3 (base) | 31B | no disponible | Apache 2.0 | bf16 (safetensors) | Modelo base sin cuantizar, mismo fine-tuning |
| Gemma-4-31B-JP-VanillaChan-v3-GGUF (estatico) | 31B | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo; incluye mmproj |
| Otros fine-tunings de Gemma 4-31B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier LLM de 31B, puede inventar hechos; no se han publicado benchmarks que cuantifiquen su fiabilidad.
- Limitaciones de idioma: solo japones e ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada; no se debe asumir una ventana concreta sin verificarla en el modelo base.
- Las cuantizaciones IQ1/IQ2 y Q2_K tienen calidad muy reducida segun las notas del autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar que el fine-tuning de musashi2026 respeta las condiciones de uso de Gemma 4.
- El modelo base es multimodal, pero los ficheros mmproj no estan en este repositorio i1; hay que descargarlos del repositorio estatico para usar vision.
- El tamano total del repositorio (323 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Gemma-4-31B-JP-VanillaChan-v3-i1-GGUF
- Modelo base: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Gemma-4-31B-JP-VanillaChan-v3-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
