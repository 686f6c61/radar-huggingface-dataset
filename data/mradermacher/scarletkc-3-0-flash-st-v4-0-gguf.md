# mradermacher/ScarletKc-3.0-Flash-ST-v4.0-GGUF

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, publicada por el usuario mradermacher. El modelo base es un transformer de tipo Mixture of Experts (MoE) construido sobre la arquitectura Qwen 4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B). Los metadatos del Hub indican 56.376.690.560 parametros totales en los pesos completos, lo que sugiere una discrepancia respecto al nombre del modelo que conviene tener en cuenta.

El modelo esta orientado a generacion creativa, roleplay, conversacion multi-turno y uso en frontends tipo SillyTavern. Incluye capacidades multimodales (ficheros mmproj para vision) y ha sido afinado con DPO segun las etiquetas de la model card. Su relevancia actual radica en que ofrece una alternativa MoE de gran tamano con pesos cuantizados listos para ejecucion local en llama.cpp y derivados, con licencia Apache 2.0 y soporte para chino, ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen 4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | no disponible con precision; la nomenclatura A3B sugiere ~3B activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de la familia Qwen 4, segun las etiquetas `qwen4` y `qwen4_moe`. La nomenclatura 35B-A3B indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, un diseno que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Los metadatos del Hub reportan 56,4 mil millones de parametros en los pesos, cifra que no concuerda con el nombre del modelo y que probablemente refleje el conteo de tensores del checkpoint completo o una inconsistencia en la publicacion.

La model card indica que el modelo ha sido afinado con DPO (Direct Preference Optimization) para alinear las respuestas hacia preferencias humanas, y que esta especializado en roleplay, escritura creativa y conversacion. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de etapas adicionales de RLHF. La publicacion incluye ficheros `mmproj` (multimodal projector) que habilitan entrada de imagenes, aunque la model card no detalla la arquitectura del codificador visual ni los datos multimodales empleados.

## Capacidades

- Generacion de texto en chino, ingles y japones.
- Escritura creativa y narrativa, con enfasis en roleplay y conversacion multi-turno.
- Capacidades multimodales: los ficheros mmproj permiten procesar imagenes junto con texto.
- Afinado con DPO para alinear el tono y el estilo de las respuestas.
- Integracion con frontends de chat tipo SillyTavern.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de codigo y matematicas: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo esta explicitamente afinado para este escenario, con soporte de conversacion multi-turno y capacidades multimodales para acompanar la narrativa con imagenes de personaje o escena.
- Generacion de ficcion y escritura creativa: la combinacion de DPO y el enfasis en creative-writing lo hace adecuado para asistencia en relatos, dialogos y desarrollo de personajes en ingles, chino y japones.
- Chat conversacional multilingue: al cubrir zh, en y ja, puede desplegarse como asistente conversacional en comunidades de habla china y japonesa sin necesidad de modelos separados por idioma.
- Prototipado local de asistentes con vision: los ficheros mmproj permiten construir demos de conversacion multimodal en local con llama.cpp, util para validar ideas antes de pasar a un modelo mayor.
- Evaluacion de cuantizaciones para despliegue: al ofrecer desde Q2_K hasta Q8_0, el repositorio sirve para medir el compromiso entre calidad y VRAM en un MoE grande antes de fijar una configuracion de produccion.
- Investigacion sobre alineacion DPO en modelos MoE: el modelo base y sus cuantizaciones permiten estudiar como se comporta el afinado por preferencias en arquitecturas con parametros activos reducidos.
- Generacion de contenido para comunidades de nicho: las etiquetas `not-for-all-audiences` y `nsfw` indican que el modelo esta pensado para entornos donde se permite contenido adulto bajo control del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache):
  - Q2_K: ~25,7 GB.
  - Q3_K_S: ~27,9 GB.
  - Q3_K_M: ~29,6 GB.
  - Q3_K_L: ~31,0 GB.
  - IQ4_XS: ~31,8 GB.
  - Q4_K_S: ~35,3 GB.
  - Q4_K_M: ~36,7 GB.
  - Q5_K_S: ~40,8 GB.
  - Q5_K_M: ~41,6 GB.
  - Q6_K: ~51,8 GB.
  - Q8_0: ~60,4 GB.
  - Ficheros mmproj adicionales: 0,7 GB (Q8_0) y 1,0 GB (f16).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas (Q6_K, Q8_0); A100 40 GB o RTX 4090 24 GB no son suficientes para cargar los pesos completos en una sola GPU en ninguna cuantizacion listada.
- Cabe en consumer GPU: no en una unica RTX 4090 de 24 GB; la cuantizacion mas pequena (Q2_K, 25,7 GB) ya supera esa cifra. Requiere configuraciones multi-GPU o GPUs de 48 GB o mas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) para los GGUF; vLLM y TGI no consumen GGUF de forma nativa y requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~3B parametros activos, el throughput por token deberia ser mas alto que el de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-GGUF | 56,4B totales (metadatos), ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones de RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 | 35B (nombre) | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin cuantizar |
| Alternativas MoE de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Inconsistencia en el conteo de parametros: el nombre indica 35B-A3B pero los metadatos del Hub reportan 56,4B; conviene verificar el checkpoint base antes de dimensionar hardware.
- Modelo marcado como `not-for-all-audiences` y `nsfw`: no es apto para despliegues publicos sin filtrado y politicas de contenido.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas factuales debe tratarse con cautela.
- Cobertura linguistica limitada a zh, en y ja; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas ni el coste de KV cache.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y el entrenamiento del modelo base pueden tener restricciones adicionales no detalladas.
- Los ficheros mmproj requieren un cliente compatible con vision en llama.cpp; no todos los frontends los soportan.
- Calidad degradada en cuantizaciones bajas: Q2_K y Q3_K_M estan marcadas como de menor calidad en la propia model card.
- No hay benchmarks publicados, por lo que no es posible comparar objetivamente con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Modelo base: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-ST-v4.0-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
