# mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM

## Resumen

Mistral-5-Nano-Intel-XPU-vLLM es un repositorio de despliegue que empaqueta el checkpoint completo de Mistral AI NemoChonk-Nano-95B-A7B-Preview (un modelo de lenguaje multimodal de tipo mixture-of-experts con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token) junto con un lanzador y parches de compatibilidad para ejecutarlo en vLLM sobre cuatro GPU Intel Arc Pro B60. El autor es mdavidson83, y la relevancia del paquete radica en que demuestra cómo servir un modelo MoE multimodal de contexto extremadamente largo (hasta 524.288 tokens por petición) en hardware Intel de 24 GB por tarjeta, con una API compatible con OpenAI.

El modelo base incorpora 512 expertos enrutados con top-10 por token, cuantización nativa MXFP4 para los expertos y MXFP8 para las proyecciones, una ventana máxima de 1.048.576 posiciones en el checkpoint y soporte de entrada de texto e imagen. En el perfil medido, la tasa de decodificación alcanza 57,06 tokens/s agrupados en tres ejecuciones de nueve prompts con cuatro B60, lo que supone una mejora del 13,83 % frente a la línea base de 50,13 tokens/s.

La licencia no es abierta estándar: se distribuye bajo la mistral-5-ecosystem-open-weight-license, por lo que el uso comercial requiere revisión de sus términos. El repositorio tiene 63,3 GB y no declara la lista de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal (transformers con estado recurrente; el paquete cita Gated DeltaProduct en el perfil de decodificación) |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones por token (512 expertos enrutados, top-10 por token) |
| Longitud de contexto | 1.048.576 posiciones en el checkpoint; 524.288 tokens por petición en el perfil probado |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en proyecciones, cómputo BF16, estado recurrente FP32, caché KV dispersa FP8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (cuatro shards originales, 63,33 GB) con consolidated.safetensors.index.json, params.json y tekken.json |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal: de los 95,2 mil millones de parámetros, solo 6,7 mil millones se activan por token mediante el enrutamiento top-10 sobre 512 expertos. El checkpoint almacena los expertos enrutados en MXFP4 y las proyecciones en MXFP8, mientras que el cómputo se realiza en BF16 y el estado recurrente se mantiene en FP32. La caché KV es dispersa y se guarda en FP8, lo que permite una capacidad compartida de 556.441 tokens notificada por vLLM en modo grafo con dos slots de petición.

El perfil de inferencia descrito en el paquete utiliza decodificación especulativa con predicción multi-token (MTP) de tres tokens, decodificación nativa de Gated DeltaProduct (GDP), activación fusionada de expertos MXFP4 y «local argmax» para los borradores codiciosos. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La prefill se ejecuta en modo eager (sin grafo), según la model card.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (los recuentos de tokens incluyen los tokens de razonamiento).
- Procesamiento de imagen: entrada de texto y hasta una imagen por petición, con salida de texto o tool calls.
- Function calling y tool calling con salida estructurada.
- Contexto largo de hasta 524.288 tokens por petición en el perfil probado.
- Predicción multi-token (MTP) con tres tokens especulativos.
- Servidor con API compatible con OpenAI y streaming.
- Capacidad de caché de prefijo (prefix caching) para reutilizar prefijos entre peticiones.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 524.288 tokens de ventana por petición, el modelo puede mantener conversaciones multi-turno con historiales muy extensos y documentos adjuntos sin truncar el contexto.
- Análisis de imágenes en soporte técnico: el modelo acepta una imagen por petición y puede describir capturas de error o diagramas y generar respuestas o llamadas a herramientas en la misma interacción.
- Generación de código en producción: la combinación de salida estructurada y tool calling permite integrarlo en pipelines que invoquen herramientas externas, aunque las tasas medidas (56-59 tokens/s) limitan su uso a flujos asíncronos.
- Procesamiento de documentos largos: la ventana de 524.288 tokens y la caché dispersa FP8 son adecuadas para resumir o extraer información de informes extensos por lotes.
- Agentes multi-paso: la API compatible con OpenAI y el tool calling permiten construir bucles de razonamiento con acciones sobre herramientas; la MTP reduce la latencia de decodificación.
- Investigación de inferencia en hardware Intel: el repositorio sirve como plantilla reproducible para evaluar MoE multimodales sobre cuatro Arc Pro B60 y validar kernels XPU.
- Despliegue con economización de memoria: la cuantización MXFP4/MXFP8 permite servir un modelo de 95,2 mil millones de parámetros en 96 GB nominales agregados de VRAM.

## Benchmarks y rendimiento

La model card incluye mediciones de decodificación en cuatro Arc Pro B60 (96 GB nominales agregados), en tres ejecuciones de nueve prompts (codificación, análisis y prosa) con los mismos IDs de entrada, pesos, host, paralelismo tensorial de cuatro vías y tres tokens MTP. Todas las tasas son de un solo request, incluyen tokens de razonamiento y excluyen el tiempo al primer token; los prompts cronometrados no tuvieron aciertos de caché de prefijo.

Comparativa de perfil de control (B60-01) frente al perfil optimizado (B60-07):

| Tokens de entrada | Control (tok/s) | B60-07 (tok/s) | Primer token mediana control | Primer token mediana B60-07 |
| ---: | ---: | ---: | ---: | ---: |
| 512 | 47,76 | 54,09 | 0,263 s | 0,376 s |
| 8.192 | 52,14 | 59,24 | 4,775 s | 4,587 s |
| 32.768 | 50,69 | 58,12 | 21,100 s | 20,085 s |
| **Agregado** | **50,13** | **57,06** | **4,775 s** | **4,587 s** |

Ejecuciones de despliegue (una ejecución de nueve prompts por perfil):

| Tokens de entrada | Eager | Grafo original | 24 dic | 25 dic | 26 dic | Primer token mediana 26 dic |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 14,58 | 52,17 | 54,60 | 55,95 | 58,75 | 0,378 s |
| 8.192 | 13,73 | 53,51 | 60,39 | 60,37 | 59,41 | 4,594 s |
| 32.768 | 13,35 | 53,93 | 57,03 | 56,39 | 55,37 | 20,089 s |
| **Los nueve** | **13,87** | **53,19** | **57,24** | **57,50** | **57,79** | **4,594 s** |

Optimizaciones individuales medidas con tres pares de ejecuciones de nueve prompts y caché de prefijo activada en todos los casos:

| Optimizacion | Efecto medido |
|---|---|
| GDP nativo | Decodificación agregada de 50,90 a 54,26 tok/s (+6,60 %); los tres pares favorecen el kernel nativo |
| Activación fusionada con GDP nativo | Primer token mediano de 5,045 a 4,814 s con 8.192 tokens y de 21,880 a 20,930 s con 32.768; de 55,69 a 56,28 tok/s (+1,07 %), dentro de la variación observada |
| Local argmax con ambos kernels | Tiempo de verificación de 36,665 a 36,442 ms por ronda; throughput de 56,44 a 57,20 tok/s (+1,34 %), dentro del rango histórico del 4,73 % |

Otros datos reportados: el tiempo de verificación bajó de 40,975 a 36,454 ms por ronda; la aceptación de borradores subió del 35,35 % al 36,27 %; el despliegue actual promedió 36,40 ms por ronda de decodificación y aceptó 1.212 de 3.273 tokens de borrador (37,03 %). Seis de las 27 finalizaciones de B60-07 superaron 60 tok/s, con un máximo de 77,30 tok/s en un prompt de análisis de 32.768 tokens. El perfil de grafo por defecto con B60-07 programa hasta 1.152 tokens por lote desde el 26 de diciembre de 2026, lo que redujo el primer token mediano un 4,58 % con 8.192 tokens y un 4,02 % con 32.768. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Hardware probado: cuatro Intel Arc Pro B60 de 24 GB (96 GB nominales agregados), un único host Linux.
- Capacidad de servicio: 556.441 tokens KV compartidos notificados por vLLM en modo grafo, con dos slots de petición; dos peticiones simultáneas de 524.288 tokens exceden esa capacidad.
- VRAM estimada: el repositorio ocupa 63,3 GB de pesos; no se indica un desglose adicional de memoria para activaciones, estado recurrente o caché KV.
- GPU recomendadas: el perfil documentado usa Intel Arc Pro B60 con paralelismo tensorial de cuatro vías; no se especifican opciones en GPUs NVIDIA.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo.
- Despliegue: vLLM con contenedor XPU fijado y parches de compatibilidad, a través del lanzador incluido; se indica `inference: false` en la model card del repositorio, por lo que la inferencia requiere el procedimiento de lanzamiento descrito.
- Latencia y throughput: 57,06 tok/s agregados en decodificación (57,79 tok/s en la ejecución de despliegue del 26 de diciembre); primer token mediano de 0,378 s a 512 tokens, 4,594 s a 8.192 y 20,089 s a 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Intel-XPU-vLLM (este repositorio) | 95,2 B totales / 6,7 B activos | 524.288 tokens por petición (1.048.576 en checkpoint) | 57,06-57,79 tok/s en 4 Arc Pro B60 | mistral-5-ecosystem-open-weight-license | Hugging Face, 104 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / 6,7 B activos (según la model card de este repositorio) | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face (modelo base referenciado) |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de 95 B MoE multimodal desplegados en Intel XPU.

## Limitaciones y advertencias

- Licencia no estándar: mistral-5-ecosystem-open-weight-license con etiqueta `license: other`; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- Tasa de aceptación de borradores moderada (37,03 % en el despliegue), lo que limita las ganancias de la decodificación especulativa.
- El perfil usa prefill en modo eager; las tasas de decodificación medidas son de un solo request y no garantizan rendimiento agregado con concurrencia.
- Dos peticiones simultáneas de 524.288 tokens exceden la caché KV compartida medida (556.441 tokens); el presupuesto de contexto incluye prompt, razonamiento y respuesta.
- El paquete avisa de que en prompts fríos de 512 tokens el primer token tarda 112 ms más que en la línea base.
- El repositorio depende de un contenedor vLLM XPU fijado y de parches de compatibilidad aplicados en tiempo de ejecución; los pesos son idénticos a los de Mistral y los cambios XPU son externos al checkpoint.
- Los benchmarks medidos corresponden únicamente a hardware Intel B60 y a prompts propios; no hay evaluación pública de calidad (MMLU, HumanEval, GSM8K) en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Al ser un checkpoint en versión preview (NemoChonk-Nano-95B-A7B-Preview), pueden existir cambios de arquitectura o pesos en versiones futuras.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones al respecto en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ficheros de benchmarks citados en la model card: benchmark_control.csv, benchmark_combined.csv, benchmark_deployment.csv, benchmark_argmax.csv, benchmark_optimized.csv, benchmark_results.csv (incluidos en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)
