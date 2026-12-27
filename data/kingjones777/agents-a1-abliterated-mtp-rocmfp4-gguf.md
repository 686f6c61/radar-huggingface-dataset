# kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

Agents-A1-Abliterated-MTP-ROCmFP4-GGUF es una familia de cuantizaciones GGUF del modelo Agents-A1 (35.505.251.456 parámetros de pesos completos según los metadatos del Hub) en su variante abliterated y sin censura, empaquetada por kingjones777 para GPUs AMD, con especial énfasis en Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151). No es un modelo nuevo: es un derivado del checkpoint base InternScience/Agents-A1, al que se le aplicó una abliteration (huihui-ai) y del que se extrajo un bloque MTP (multi-token prediction) del repositorio de SC117.

El aporte propio del repositorio es triple: el injerto del bloque MTP en BF16 antes de cuantizar (el checkpoint original de InternScience no incluía capa MTP, por lo que ninguna build abliterated podía hacer decodificación especulativa), una escalera de cuantizaciones ROCmFP4/ROCmFPX diseñada para AMD, y un binario dual que ejecuta los mismos ficheros sobre los backends HIP (ROCm) y Vulkan cambiando un flag en tiempo de ejecución.

Su relevancia ahora es práctica: demuestra que un MoE de 35B totales con unos 3B activos (etiqueta "35B-A3B" en la model card) puede correr con decodificación especulativa integrada en hardware AMD de memoria unificada, con 131.072 tokens de contexto configurados en el ejemplo de servido y un salto medido del 20,0 % en generación sobre ROCm y del 19,0 % sobre Vulkan gracias al bloque MTP injertado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con bloque MTP (multi-token prediction) injertado para decodificación especulativa; capas recurrentes presentes según la tabla de precisión |
| Parametros totales | 35.505.251.456 (metadatos del Hub) |
| Parametros activos | No disponible (la model card usa la etiqueta "35B-A3B", ~3B activos, sin desglose oficial) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 4-bit (4,25 y 4,5 bits/peso), ROCmFPX 6-bit y 8-bit, Q6_K, Q8_0; routers en FP32; proyección multimodal mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (5 variantes de 4 a 8-bit), más mmproj en BF16 |

Variantes publicadas:

| Fichero | Bits/peso medio | Tamano |
|---|---:|---:|
| Agents-A1-Uncensored-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 4,32 | 19,19 GB |
| Agents-A1-Uncensored-MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 4,42 | 19,63 GB |
| Agents-A1-Uncensored-MTP-Q4_0_ROCMFP4_COHERENT.gguf | 4,58 | 20,32 GB |
| Agents-A1-Uncensored-MTP-Q6_0_ROCMFPX_LEAN.gguf | 6,52 | 28,92 GB |
| Agents-A1-Uncensored-MTP-Q6_0_ROCMFPX_AGENT.gguf | 7,47 | 33,16 GB |
| mmproj-Agents-A1-Abliterated-BF16.gguf | BF16 | 0,9 GB |

El tamaño total del repositorio es de 122,2 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) y capas recurrentes, con routers mantenidos en FP32. El checkpoint de InternScience se distribuye sin capa MTP; este repositorio toma la abliteration de huihui-ai y el bloque MTP de SC117, injerta el bloque en BF16 sobre el modelo abliterado y después cuantiza. El bloque MTP actúa como draft head incorporado: en la build MTPq8 se almacena en Q8_0 (8,5 bits), mientras que en las builds STRIX_LEAN de 4-bit va en ROCmFP4 y en las ROCmFPX va en 6 u 8 bits según la variante. El output head se mantiene en Q6_K (6,56 bits) en las builds de 4-bit y en Q8_0 en la variante AGENT.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. El único proceso de ajuste documentado es la abliteration (eliminación de la dirección de rechazo en los pesos), realizada por huihui-ai sobre el checkpoint original, y el injerto del bloque MTP realizado por kingjones777. La innovación técnica destacable es la combinación de MTP con cuantización ROCmFP4: el drafter acepta a una tasa de 0,963 con una longitud media aceptada de 3,44 de 4 tokens, lo que se traduce en una mejora medida de +19,0 % en Vulkan y +20,0 % en ROCm. ROCmFP4 usa 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits con dos escalas por cada 32 pesos; Hugging Face aún no reconoce estos tipos de tensor, por lo que su etiqueta automática puede mostrar cifras distintas a las declaradas por el autor.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta "conversational" en el Hub y pipeline text-generation).
- Razonamiento y generación de código: las mediciones de código del autor (123,5 tok/s de media en 6 prompts de hasta 256 tokens) implican uso de prompts de programación, aunque no hay benchmarks de calidad publicados.
- Decodificación especulativa integrada mediante bloque MTP, con tasa de aceptación 0,963 y longitud media aceptada 3,44 de 4.
- Capacidad multimodal de entrada de imagen: la model card indica que la entrada de imagen funciona con `--mmproj mmproj-Agents-A1-Abliterated-BF16.gguf` y que la comprobación de imagen pasó en la release 0.22.8 con el drafter cargado.
- Modo de razonamiento configurable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think del template), desactivado por defecto en el ejemplo de servido por el problema descrito en limitaciones.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de contexto largo: 131.072 tokens en el ejemplo de servido.
- Ejecución dual HIP (ROCm) y Vulkan desde un único binario, seleccionable con un flag en tiempo de ejecución.
- No hay información sobre soporte de tool calling, function calling, agentes o capacidades multilingües en la información disponible.

## Casos de uso

- Inferencia local en Strix Halo: despliegue de un MoE de 35B en un Ryzen AI Max+ 395 con 128 GB de memoria unificada usando la variante de 19,19 GB y el drafter MTPq8, obteniendo 86,7 tok/s de generación y 1703,8 tok/s de prompt processing. Es el escenario para el que el repositorio está optimizado y medido.
- Asistencia de programación en local: con 123,5 tok/s de media en generación de código y hasta 131.072 tokens de contexto, el modelo sirve para autocompletado y edición de código sobre repositorios grandes sin salir de la máquina.
- Servidor de chat compatible con API de endpoints: la etiqueta `endpoints_compatible` y el comando `superroc serve --served-model-name agents-a1` permiten exponerlo en `127.0.0.1:8080` y conectarlo a clientes tipo OpenAI.
- Procesamiento de documentos con imagen: usando `--mmproj mmproj-Agents-A1-Abliterated-BF16.gguf` se puede enviar input de imagen junto con texto, útil para extracción de información de capturas o documentos escaneados (no hay métricas de calidad publicadas para esta ruta).
- Investigación sobre decodificación especulativa: el modelo sirve como banco de pruebas reproducible para estudiar tasas de aceptación de bloques MTP cuantizados a 4, 6 y 8 bits comparando la variante MTPq8 con la build sin drafter.
- Evaluación de cuantizaciones ROCmFP4/ROCmFPX en AMD: las cinco variantes permiten medir el compromiso tamaño-calidad-coherencia (19,19 GB vs 33,16 GB, de 4,32 a 7,47 bits/peso) sobre la misma base abliterada.
- Despliegue en otras GPUs AMD en preview: existen builds para RDNA 3 (gfx1100-gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) en el tag amd-preview-1, con la advertencia de que puede haber offload de capas a memoria de sistema si la VRAM es insuficiente y de que no hay velocidades publicadas para esas chips.
- Uso como base sin censura: la abliteration elimina los mecanismos de rechazo del checkpoint original, lo que puede interesar en aplicaciones de red teaming, fuzzing de prompts o evaluación de sesgos, con las advertencias señaladas más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de Super Roc 0.22.8 (2026-12-13) sobre Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4:

| Medición | Fichero MTPq8, drafter activado | Fichero anterior, sin drafter |
|---|---:|---:|
| Prompt processing, prompt de 1566 tokens | 1703,8 tok/s | 1808,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 86,7 tok/s | 75,9 tok/s |
| Generación de código, 6 prompts hasta 256 tokens, media (rango) | 123,5 tok/s | No disponible |

El impacto del bloque MTP se declara como +19,0 % en Vulkan y +20,0 % en ROCm, con tasa de aceptación 0,963 y longitud media aceptada de 3,44 tokens de 4. Los routers permanecen en FP32 en todas las variantes.

## Requisitos de hardware

- Inferencia local: entre 19,19 GB (STRIX_LEAN 4-bit, 4,32 bits/peso) y 33,16 GB (AGENT, 7,47 bits/peso) de pesos; a eso hay que sumar la caché KV para 131.072 tokens de contexto y, en su caso, 0,9 GB del mmproj BF16.
- GPU recomendada: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) con 128 GB de memoria unificada, plataforma para la que están tomadas todas las mediciones.
- Otras GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el tag amd-preview-1; sin velocidades publicadas.
- Si la VRAM de la GPU es inferior al tamaño del modelo, el motor puede mantener algunas capas en memoria de sistema a menor velocidad, según la model card.
- No hay información sobre ejecución en GPUs NVIDIA (A100, H100, RTX 4090), CUDA ni en consumer GPU de ese fabricante.
- Opciones de despliegue: Super Roc (motor local para Strix Halo, release 0.22.8). Comando de servido con drafter MTP y contexto de 131.072:
  `superroc serve --host 127.0.0.1 --port 8080 llm -m Agents-A1-Uncensored-MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf --served-model-name agents-a1 --context 131072 --think off --speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup`
- El fichero STRIX_LEAN original (bloque MTP a 4 bits) se ejecuta con el mismo comando eliminando los cuatro últimos flags y sin drafter.
- No hay información sobre vLLM, llama.cpp, Ollama o TGI: ROCmFP4/ROCmFPX son tipos de tensor no reconocidos por Hugging Face, por lo que la compatibilidad con esos motores no está documentada.
- Throughput medido: 1703,8 tok/s de prompt processing y 86,7 tok/s de generación con drafter; 1808,1 y 75,9 tok/s sin drafter; 123,5 tok/s en generación de código con drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTP / spec decoding | Licencia | Formato | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---:|---|
| Este repositorio (Agents-A1-Abliterated-MTP-ROCmFP4-GGUF) | 35,5B totales (~3B activos según etiqueta) | 131.072 (en ejemplo de servido) | Sí, injertado, aceptación 0,963 | apache-2.0 | GGUF (4 a 8-bit) | 86,7 tok/s gen. y 1703,8 tok/s prompt en gfx1151 | Pública en Hugging Face, 12.205 descargas |
| InternScience/Agents-A1 | 35,5B (base) | No disponible | No (el checkpoint no incluye capa MTP) | apache-2.0 | No disponible | No aplica | Público en Hugging Face |
| huihui-ai/Huihui-Agents-A1-abliterated-GGUF | 35,5B (derivado abliterated) | No disponible | No documentado | apache-2.0 | GGUF | No disponible | Público en Hugging Face |
| SC117/Agents-A1-Uncensored-MTP-APEX-GGUF | 35,5B (derivado sin censura) | No disponible | Sí (origen del bloque MTP usado aquí) | No disponible | GGUF | No disponible | Público en Hugging Face |

## Limitaciones y advertencias

- Fallo de salida en modo razonamiento: con thinking activado el modelo devuelve un campo `content` vacío en la mayoría de prompts que no son de código, porque no deja de razonar dentro de un presupuesto de tokens razonable. El autor indica que el checkpoint inconsistente upstream sin abliterar hace exactamente lo mismo. La solución documentada es fijar `enable_thinking: false` a nivel de petición; en el comando de ejemplo se usa `--think off`.
- Sesgos conocidos: no hay información sobre sesgos medidos; al haberse eliminado la dirección de rechazo (abliteration) se espera menor resistencia a contenidos sensibles, aunque no hay evaluación publicada.
- Riesgo de alucinación: no se han publicado benchmarks de calidad ni de fidelidad factual, por lo que no hay medida del riesgo de alucinación.
- Idiomas: no hay lista de idiomas disponibles en el Hub ni en la model card; la etiqueta "conversational" no implica multilingualidad verificada.
- Licencia: apache-2.0 en este repositorio, pero conviene verificar la licencia de los tres repositorios base encadenados, en particular SC117/Agents-A1-Uncensored-MTP-APEX-GGUF, cuya licencia no está disponible en la información proporcionada.
- Compatibilidad limitada de motores: ROCmFP4 y ROCmFPX son tipos de tensor que Hugging Face no reconoce todavía; su soporte fuera de Super Roc no está documentado, y el tamaño etiquetado por el Hub puede no coincidir con el real (la tabla de precisión está leída de las cabeceras de los ficheros).
- Plataforma restringida: todas las mediciones corresponden a Strix Halo (gfx1151) con ROCm 7.2.4 y Super Roc 0.22.8; el soporte en RDNA 3, 3.5 y 4 es preview sin velocidades publicadas.
- Memoria: las builds de 6 y 8-bit (28,92 GB y 33,16 GB) más la caché KV de 131.072 tokens pueden no caber en GPUs con menos memoria y provocar offload a memoria de sistema con menor velocidad.
- Mnproj: la ruta multimodal solo está comprobada en la release 0.22.8 con el drafter cargado, sin métricas de calidad publicadas.
- El repositorio pesa 122,2 GB en total; descargar la escalera completa de cuantizaciones exige espacio equivalente y hay que elegir una sola variante para inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Abliteration de origen: https://huggingface.co/huihui-ai/Huihui-Agents-A1-abliterated-GGUF
- Origen del bloque MTP: https://huggingface.co/SC117/Agents-A1-Uncensored-MTP-APEX-GGUF
- Autores de la abliteration: https://huggingface.co/huihui-ai
- Autores del MTP: https://huggingface.co/SC117
- Autores del modelo base: https://huggingface.co/InternScience
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Build preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
