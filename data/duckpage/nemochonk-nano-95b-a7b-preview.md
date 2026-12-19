# duckpage/nemochonk-nano-95b-a7b-preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.200 millones de parametros totales y aproximadamente 6.700 millones activos por token. Esta ficha corresponde a la conversion publicada por el usuario duckpage para Malleus, un motor de inferencia orientado a APUs AMD RDNA 3.5 (gfx1150 y gfx1151), en formato propietario MLS4/MLS8 con expertos enrutados en MXFP4 nativo.

El modelo destaca por su ventana de contexto nativa de 1.048.576 posiciones, su arquitectura hibrida con bloques Gated DeltaProduct y atencion MQA dispersa, y un vocabulario de 262.144 tokens (Tekken v15). La conversion preserva los pesos originales de Mistral bajo la licencia Mistral 5 Ecosystem Open-Weight License y anade un head MTP verificado bit a bit, asi como una copia MLS8 de las lineales densas que mejora la fidelidad del prompt.

Es relevante ahora porque demuestra que un modelo de casi 100.000 millones de parametros puede ejecutarse en hardware de consumo AMD (Radeon 890M con 96 GB) con velocidades de decodificacion de 13,7 a 16,4 tokens por segundo y una calidad de agente equivalente a la del modelo servido por Mistral en OpenRouter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloques Gated DeltaProduct (3 pasos por token) y atencion MQA dispersa (8 capas), cada uno con MoE latente o FFN denso |
| Parametros totales | 95.200 millones |
| Parametros activos | Aproximadamente 6.700 millones por token |
| Longitud de contexto | 1.048.576 posiciones (nativa) |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; MLS4 con calibracion GPTQ en lineales densas (328 de ellas); MLS8 en head y copia de lineales densas |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.malleus` (MLS4/MLS8), 59.909.989.728 bytes |

## Arquitectura y entrenamiento

El modelo emplea 40 bloques con dos tipos de capa de atencion: Gated DeltaProduct con 3 pasos por token y atencion MQA dispersa en 8 capas. Cada bloque combina un MoE latente o un FFN denso. La atencion usa 16 cabezas Q y 1 cabeza KV de 256 dimensiones, sin codificacion posicional, con un indexador de 4 x 128 y seleccion de las 2048 claves mas relevantes. El MoE tiene 512 expertos con top-10, dimension latente 768, dimension oculta de experto 4096 y 1 experto compartido. La red incluye 3 flujos residuales anchos y un vocabulario de 262.144 tokens (Tekken v15). El hidden size es 3072.

La conversion para Malleus mantiene los expertos enrutados en MXFP4 byte a byte tal como los almacena Mistral, para no anadir un segundo error de cuantizacion de 4 bits. Las lineales densas se convierten a MLS4 con calibracion GPTQ (328 de ellas; el resto round-to-nearest) y se incluye una copia MLS8 que lee el prompt, con una mejora de 660 frente a 606 de 741 posiciones en el golden a nivel de token, a cambio de unos 3,5 GB adicionales en dispositivo. El head esta en MLS8 y el head MTP (una capa) esta verificado bit a bit frente al paso serial. El modelo siempre razona: `reasoning_effort` admite `low`, `high` (por defecto) o `max`, y `enable_thinking: false` no lo desactiva. Mistral recomienda temperatura 1,0, top_p 1,0 y min_p 0,005.

## Capacidades

- Generacion de texto con razonamiento siempre activo y niveles de esfuerzo configurables (`low`, `high`, `max`).
- Razonamiento multi-paso y tareas de agente: puntuacion de 98,6 en la tarea `bench/agent/famulus-reminders` con razonamiento `high`, identica a la del modelo servido por Mistral en OpenRouter.
- Recuperacion de informacion en contexto largo: 3/3 en la prueba de aguja a 9K, 35K y 135K tokens.
- Ventana de contexto nativa de 1.048.576 posiciones, adecuada para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: la torre de vision esta presente en el archivo, pero Malleus no sirve imagenes para este modelo todavia; solo texto por ahora.
- Head MTP (multi-token prediction) incluido y verificado bit a bit, orientado a decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 posiciones, manteniendo el hilo de la conversacion sin truncar historial.
- Analisis de documentos extensos: con recuperacion verificada a 135K tokens (3/3 en needle), es adecuado para resumir, extraer y responder preguntas sobre contratos, informes o codigo de gran tamano.
- Agentes autonomos y flujos multi-paso: su puntuacion de 98,6 en la tarea de agente famulus-reminders, equivalente a la del modelo servido por Mistral, lo hace apto para tareas de planificacion y uso de herramientas en entornos de produccion.
- Generacion de codigo asistida: el razonamiento siempre activo y el head MTP permiten integrarlo en pipelines de autocompletado y revision de codigo, con decodificacion especulativa para reducir latencia.
- Despliegue en hardware AMD de consumo: al ejecutarse en Radeon 890M (gfx1150) con 96 GB a 13,7-16,4 tok/s de decodificacion, es una opcion para prototipado local y desarrollo en equipos con APUs RDNA 3.5.
- Investigacion en modelos MoE de gran escala: la conversion permite estudiar el comportamiento de un MoE de 95B con 6,7B activos en un solo dispositivo, incluyendo comparativas de cuantizacion MLS4 frente a MLS8.

## Benchmarks y rendimiento

Rendimiento medido en gfx1150 (Radeon 890M, 96 GB) con Malleus `feat/nemochonk` y `malleus bench --chunk 2048`:

| Profundidad | Prefill | Decode |
|---|---|---|
| 8K | 330 tok/s | 16,4 tok/s |
| 32K | 270 tok/s | 16,1 tok/s |
| 128K | 178 tok/s | 13,7 tok/s |

Otras metricas publicadas:

| Metrica | Resultado |
|---|---|
| Tarea de agente (`bench/agent/famulus-reminders`, reasoning `high`) | 98,6 (mismo score que el modelo servido por Mistral en OpenRouter, con el mismo caso fallido) |
| Recall at depth (`bench/needle.py --neutral`) | 3/3 a 9K, 35K y 135K tokens |
| Memoria en dispositivo a 409.600 tokens de contexto | 59,7 GiB |
| Token level frente al release (`malleus golden`, 20 prompts) | Top-1 en ultimo token 20/20; argmax en todas las posiciones 89,07 % en prompt y 81,24 % en decode |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 59,9 GB; en dispositivo se miden 59,7 GiB en uso a 409.600 tokens de contexto.
- GPU recomendadas: APUs AMD RDNA 3.5 (gfx1150 y gfx1151). En gfx1150 (Radeon 890M con 96 GB) funciona con los numeros de rendimiento anteriores.
- gfx1151: no medido.
- gfx90c: no cabe; aproximadamente 57 GB de pesos frente a los 61 GB de memoria de la maquina gfx90c.
- Cabe en hardware de consumo AMD con al menos 96 GB de memoria unificada; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: Malleus (rama `feat/nemochonk`, aun no publicada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 330 tok/s a 8K, 270 tok/s a 32K y 178 tok/s a 128K; decode de 16,4 tok/s a 8K, 16,1 tok/s a 32K y 13,7 tok/s a 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (esta conversion) | 95,2B totales / ~6,7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Formato `.malleus` para Malleus en AMD RDNA 3.5 |
| Mistral 5 Nano (release original, `mistralai/NemoChonk-Nano-95B-A7B-Preview`) | 95,2B totales / ~6,7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Servido por Mistral en OpenRouter; precision MXFP4 en expertos y FP8 en lineales |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al release original de Mistral: esta conversion obtiene el mismo score de agente (98,6) y top-1 20/20 en ultimo token, con un 89,07 % de argmax en prompt y un 81,24 % en decode respecto al release.

## Limitaciones y advertencias

- La torre de vision esta en el archivo, pero Malleus no sirve imagenes para este modelo; solo texto por ahora.
- Requiere una build de Malleus con soporte NemoChonk (rama `feat/nemochonk`), no publicada todavia.
- No hay datos de rendimiento en gfx1151 ni en GPUs NVIDIA.
- En gfx90c no cabe (aproximadamente 57 GB de pesos frente a 61 GB de memoria).
- El modelo siempre razona; `enable_thinking: false` no lo desactiva, lo que implica un coste de tokens de razonamiento en cada peticion.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Servir el modelo a terceros como servicio, o usarlo en una organizacion por encima del umbral de ingresos de la licencia, puede requerir una licencia comercial separada de Mistral AI. Hay que conservar la licencia y la atribucion en cada copia.
- El formato `.malleus` es propietario de Malleus, lo que limita la portabilidad a otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/nemochonk-nano-95b-a7b-preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de Malleus: https://github.com/duckpage/malleus
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
