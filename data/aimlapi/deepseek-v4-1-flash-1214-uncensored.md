# aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es una reedición cuantizada en GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por aimlapi y cuantizada por AtomicChat. Se trata de una variante "abliterated" (se ha editado la dirección de rechazo de los pesos) del modelo original, distribuida en seis builds GGUF con cuantizaciones de 1 a 2 bits y tablas Engram en Q2_K, Q3_K o IQ4_NL. El repositorio incluye también un proyector multimodal BF16 opcional, aunque la entrada de imagen no está verificada en estas builds editadas.

El modelo base es un MoE de aproximadamente 748.500 millones de parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos frontera de gran escala. El repo pesa 1223,7 GB y cada build se reparte en siete shards de entre 222,88 GB y 303,70 GB. La licencia declarada es MIT y el idioma soportado en la model card es únicamente inglés.

Su relevancia radica en que ofrece una versión sin filtros de rechazo para inferencia local con llama.cpp, además de un endpoint hospedado OpenAI-compatible en aimlapi. Conviene señalar que el merge de la edición es parcial (82 de 122 pares de tensores del adaptador), por lo que el comportamiento puede diferir del adaptador completo y no hay tasas de rechazo ni equivalencia con la API hospedada establecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XS-Engram-Q2_K, IQ2_XXS, IQ2_XS, Q2_K-Fast (todos GGUF, 7 shards) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal BF16 GGUF opcional |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala (748,5 mil millones de parámetros totales según el Hub), pero la model card no documenta el número de parámetros activos, el número de capas, la dimensión de atención ni la composición del dataset de entrenamiento. Tampoco se indica si hubo RLHF, DPO u otras etapas de alineamiento en el modelo original.

La edición "Uncensored" consiste en un adaptador LoRA de dirección de rechazo que AtomicChat fusionó parcialmente: 82 de 122 pares de tensores del adaptador a escala 2.0 en los 40 bloques, dejando los 40 tensores de expertos enrutados con sus pesos originales. La model card advierte explícitamente de que no se vuelva a aplicar el LoRA y de que este merge parcial puede comportarse de forma distinta a cargar el adaptador completo. Las cuantizaciones emplean tablas Engram (Q2_K, Q3_K o IQ4_NL según build) y cuantización imatrix. No se documentan innovaciones técnicas adicionales del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas think según la model card del ecosistema DeepSeek.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` y por el proyector BF16 opcional, pero la entrada de imagen no está verificada en estas builds editadas.
- Edición "abliterated" orientada a reducir rechazos; las tasas de rechazo no están establecidas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language`; en la comprobación de generación de AtomicChat, una pregunta en ruso provocó cambio a inglés y repetición.
- Capacidades especiales (vision, audio, thinking mode): solo vision declarada, sin verificar.

## Casos de uso

- Inferencia local de un MoE de gran escala en hardware de servidor: las builds IQ2_XXS e IQ1_M (222,88 GB y 231,47 GB) permiten cargar el modelo en nodos con varios aceleradores mediante llama.cpp con offload de GPU, algo inviable con pesos BF16.
- Servicio de chat sin filtros de rechazo para investigación sobre seguridad y alineamiento: la edición abliterated permite estudiar respuestas ante prompts que el modelo base rechazaría, siempre que se asuma que el merge es parcial y el comportamiento no está caracterizado.
- Endpoint gestionado sin GPU propia: la API hospedada de aimlapi es OpenAI-compatible con el ID `aimlapi/deepseek-v4.1-flash-uncensored`, útil para prototipado rápido de aplicaciones conversacionales.
- Evaluación de cuantizaciones extremas (1-2 bits): los seis builds permiten comparar calidad y tamaño entre IQ1_M, IQ2_XXS, IQ2_XS y Q2_K-Fast sobre el mismo modelo base.
- Integración en pipelines con llama-server: el ejemplo de la model card usa `--jinja`, `-fa on` y `-ngl 99`, lo que facilita exponer el modelo como servidor HTTP local compatible con clientes OpenAI.
- Despliegue con proyector multimodal: añadiendo `--mmproj` con el proyector BF16 se puede experimentar con entrada de imagen, aunque la model card advierte de que no está verificada en estas builds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única comprobación de generación reportada es la de AtomicChat sobre `IQ2_XXS` en Atomic Engine r7 con una A100 y offload de CPU: respondió correctamente a una pregunta, pero cambió a inglés y se repitió ante un prompt en ruso. Las otras cinco builds no tienen comprobación de generación reportada en esta revisión.

## Requisitos de hardware

- VRAM estimada: entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast) solo para los pesos; hay que sumar KV cache y overhead, por lo que se necesitan varios aceleradores o offload a CPU/RAM.
- GPU recomendadas: la única configuración verificada es una A100 con offload de CPU en Atomic Engine r7 para IQ2_XXS. No hay datos de rendimiento en H100, RTX 4090 ni otras GPU.
- GPU de consumo: no cabe en ninguna GPU consumer actual; el build más pequeño supera los 220 GB.
- Opciones de despliegue: llama.cpp (llama-server) para todos los builds; Atomic Engine r7 y Maya DS4 r7 para IQ2_XXS e IQ4_NL respectivamente. Las builds compactas con tablas Engram Q2_K o Q3_K requieren llama.cpp. No hay referencias a vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `-c 8192 -np 1` con `-ngl 99` y `-fa on`, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | 748,5 B totales (activos no disponibles) | no disponible | MIT | GGUF (6 builds, 1-2 bits) | Edición abliterated con merge parcial; solo inglés |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 748,5 B totales | no disponible | no disponible | no disponible | Modelo original sin edición de rechazo |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | 748,5 B totales | no disponible | no disponible | GGUF | Repositorio origen de las builds cuantizadas |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición "Uncensored" elimina parcialmente la dirección de rechazo; no hay tasas de rechazo medidas ni equivalencia establecida con la API hospedada.
- El merge es parcial (82 de 122 pares de tensores del adaptador); el comportamiento puede diferir del adaptador completo y no está caracterizado.
- La entrada de imagen no está verificada en estas builds editadas, pese a declararse el pipeline `image-text-to-text`.
- El modelo solo declara inglés; en la prueba con ruso cambió de idioma y se repitió.
- Solo `IQ2_XXS` tiene comprobación de generación reportada; las otras cinco builds no están verificadas.
- Las builds con tablas Engram Q2_K o Q3_K requieren llama.cpp; Maya DS4 r7 exige IQ4_NL.
- Si se actualiza una descarga anterior de `IQ2_XXS` o `Q2_K-Fast`, hay que reemplazar los shards 4-7 y verificar los siete con `SHA256SUMS` antes de arrancar el servidor.
- No se documentan sesgos, riesgo de alucinación ni restricciones de uso comercial más allá de la licencia MIT declarada.
- El tamaño del repo (1223,7 GB) y de cada build (más de 220 GB) hace inviable el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio de builds GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/tree/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3
- Detalle de merge: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3/cards/merge.json
- Comprobación de generación de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3/README.md
- Proyector multimodal BF16: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf?download=true
- API hospedada: https://aimlapi.com/models/aimlapi-deepseek-v4-1-flash-uncensored?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_deepseek_v4_1_flash_1214_uncensored
- Documentación de aimlapi: https://docs.aimlapi.com
- Discord de aimlapi: https://discord.gg/pnv9K7D3Dg
