# Arashmax32/FreeAI-v1.7-GPTQ-Int4

## Resumen

FreeAI v1.7 GPTQ Int4 es un checkpoint cuantizado en 4 bits (GPTQ) de FreeAI v1.7, un modelo multimodal de tipo Qwen3.6-MoE con cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Lo publica el usuario Arashmax32 en Hugging Face y, segun la model card, se utiliza en NoTrack.ai, Semalt.com y otros sitios web. El modelo se presenta como un build interno cuyos pesos son privados para uso interno.

Arquitecturalmente se basa en `Qwen3_5MoeForConditionalGeneration` (`model_type: qwen3_5_moe`), con un backbone de texto de 40 capas, tamano oculto 2048 y atencion GQA (16 cabezas de atencion y 2 cabezas KV). La capa MoE cuenta con 256 expertos, 8 activos por token y tamano intermedio de experto 512, lo que lo situa en la clase de parametros activos A3B. La longitud de contexto declarada alcanza 262 144 tokens y el vocabulario es de 248 320 entradas.

Su relevancia practica radica en que combina tres elementos poco frecuentes en un mismo checkpoint abierto: cuantizacion GPTQ de 4 bits con `group_size` 128, soporte multimodal (imagen y video) y una cabeza MTP que se mantiene sin cuantizar para preservar la tasa de aceptacion de la decodificacion especulativa. El repositorio ocupa 22,4 GB repartidos en 6 shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + video) con backbone de texto de 40 capas, hidden size 2048, GQA 16/2, y 1 cabeza MTP |
| Parametros totales | no disponible (la model card no declara el recuento total; el repo pesa 22,4 GB en 6 shards) |
| Parametros activos | clase A3B segun la model card (256 expertos, 8 activos por token, intermediate size 512) |
| Longitud de contexto | 262 144 tokens (256k) |
| Tipos de cuantizacion | GPTQ 4-bit, `group_size` 128, `desc_act: false`; tensores MTP excluidos de la cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (6 shards, ~20 GB en disco), libreria `transformers` |
| Vocabulario | 248 320 tokens |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text) |
| Herramienta de cuantizacion | gptqmodel 7.12.0 |

## Arquitectura y entrenamiento

El modelo es una variante MoE multimodal de la familia Qwen3.5, con `model_type: qwen3_5_moe`. El backbone de texto tiene 40 capas con tamano oculto 2048 y atencion con consultas agrupadas (GQA) de 16 cabezas de atencion frente a 2 cabezas KV, lo que reduce el coste de memoria de la cache KV en contextos largos. La capa de mezcla de expertos usa 256 expertos con 8 activos por token y un tamano intermedio de 512, lo que da lugar a la clase de parametros activos A3B que menciona la model card. El modelo acepta entradas de imagen y video ademas de texto.

La innovacion tecnica destacada es la cabeza MTP (Multi-Token-Prediction), pensada para decodificacion especulativa. En este checkpoint GPTQ la cabeza MTP se excluye explicitamente de la cuantizacion (`dynamic: {"-:.*mtp.*": {}}`), de modo que sus tensores permanecen en la precision original y la tasa de aceptacion de la decodificacion especulativa no se degrada. La cuantizacion se realizo con gptqmodel 7.12.0 en 4 bits con `group_size` 128 y `desc_act: false`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Razonamiento y generacion de codigo: el pipeline declarado es `text-generation` y la model card menciona uso como API en produccion.
- Capacidades multimodales: entrada de imagen y video, con preprocesadores de vision y video incluidos en el repo. El pipeline tambien aparece etiquetado como `image-text-to-text`.
- Decodificacion especulativa mediante cabeza MTP, con soporte en vLLM a traves de `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'`.
- Contexto largo de hasta 262 144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con 262 144 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentacion de producto adjunta, sin truncar el contexto en sesiones prolongadas.
- Analisis de documentos con imagenes: al aceptar entradas de imagen y texto, sirve para extraer informacion de capturas, formularios o graficos junto con texto de acompanamiento en un mismo prompt.
- Procesamiento de video para resumenes: la model card declara soporte de video con preprocesador incluido, lo que permite generar descripciones o resumenes de clips en pipelines de analisis de contenido.
- Servicio de inferencia de alto rendimiento con vLLM: la combinacion de GPTQ Int4 con kernels Marlin y decodificacion especulativa MTP reduce el coste por token y permite servir el modelo con `--enable-prefix-caching` para cargas con prefijos repetidos.
- Generacion asistida de codigo en entornos internos: el modelo se distribuye como pesos privados para uso interno, encajando en despliegues on-premise donde no se quiere enviar codigo a APIs externas.
- Chatbot integrado en sitios web: la model card indica que el modelo se usa en NoTrack.ai y Semalt.com, por lo que es directamente aplicable a asistentes embebidos en web con contexto largo.
- Evaluacion de modelos multimodales en investigacion: al ser un checkpoint MoE cuantizado con cabeza MTP sin cuantizar, es util para medir el impacto de la cuantizacion GPTQ en la tasa de aceptacion de la decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 22,4 GB en 6 shards de safetensors (~20 GB en disco segun la model card), por lo que la VRAM minima para cargar los pesos ronda los 20-22 GB en funcion del overhead del runtime.
- Los kernels Marlin usados para GPTQ Int4 requieren GPU Ampere o superior (compute capability >= 8.0), segun la model card.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para cargar los pesos completos en una sola tarjeta; para el contexto maximo de 262 144 tokens sera necesario repartir en varias GPU o reducir `--max-model-len` y `--max-num-seqs`.
- Cabe en GPU de consumo como la RTX 4090 (24 GB) con contexto reducido; en tarjetas de 16 GB no cabe la carga completa de los pesos.
- Despliegue: vLLM es la opcion documentada, con `--max-model-len`, `--max-num-seqs` y `--gpu-memory-utilization` ajustables, y soporte de `--enable-prefix-caching` y `--speculative-config` con `method: qwen3_5_mtp`.
- Latencia y throughput: no disponibles. La decodificacion especulativa con `num_speculative_tokens: 2` esta pensada para mejorar el throughput frente a la decodificacion plana, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeAI v1.7 GPTQ Int4 | no disponible (clase A3B activos) | 262 144 | Si (imagen y video) | no disponible | Hugging Face, pesos privados para uso interno |
| Qwen3.5-MoE (base declarada) | no disponible | no disponible | Si (segun model card) | no disponible | Referencia arquitectonica, no se aportan datos del checkpoint original |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- La model card indica que los pesos son privados y para uso interno, por lo que el uso comercial o la redistribucion pueden estar restringidos aunque no se declare una licencia explicita.
- La licencia no esta disponible en el repositorio, lo que impide verificar condiciones de uso comercial.
- No se declaran los idiomas soportados; el comportamiento multilingue no esta garantizado.
- No hay benchmarks publicados, por lo que el rendimiento real frente a otros modelos de la misma clase no es verificable.
- El modelo es un checkpoint cuantizado en 4 bits: cabe esperar perdida de calidad frente a los pesos originales en tareas sensibles a la precision, aunque la cabeza MTP se mantenga sin cuantizar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.
- El contexto maximo de 262 144 tokens requiere memoria muy elevada; en configuraciones de una sola GPU habra que reducir `--max-model-len`.
- Los kernels Marlin exigen Ampere o superior; no funciona en GPU anteriores (Turing o previas) con esa ruta de inferencia.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni de tasas de error.

## Enlaces

- Hugging Face: https://huggingface.co/Arashmax32/FreeAI-v1.7-GPTQ-Int4
- NoTrack.ai: https://notrack.ai
- NoTrack API: https://notrack.ai/api
- Semalt.com: https://semalt.com
- API gratuita limitada: https://apisfreellm.com/
- gptqmodel: https://github.com/modelcloud/gptqmodel
