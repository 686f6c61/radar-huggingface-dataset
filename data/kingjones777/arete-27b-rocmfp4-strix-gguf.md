# kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF

## Resumen

Arete-27B-ROCmFP4-STRIX-GGUF es una cuantización en formato GGUF de 4 bits del modelo NousResearch/Arete-27B, un fine-tune de Qwen3.8-27B con 26.895.998.464 parámetros. La publica el usuario kingjones777 y está específicamente optimizada para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, Radeon 8060S, Strix Halo), mediante el formato de cuantización ROCmFP4.

El paquete incluye el GGUF principal (4,50 bits por peso, 15,12 GB), dos ficheros de rutas de prefill de 4 bits (`.a4w` y `.a4r`) generados a partir de los pesos BF16 del propio modelo, y una matriz de importancia calibrada con 531 fragmentos de 512 tokens de texto agentivo. El objetivo es servir el modelo con el motor Super Roc a velocidades superiores a las de una cuantización 4-bit convencional en hardware AMD.

Es relevante porque demuestra la viabilidad de ejecutar modelos de ~27B con contexto de 131.072 tokens en GPUs integradas de AMD con memoria unificada de 128 GB, alcanzando 35,0 tok/s de generación y 457,0 tok/s de procesamiento de prompt. El modelo está pensado para despliegues locales en hardware AMD, no para ejecución con llama.cpp estándar, que rechaza los tipos de tensor ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5/qwen35 con capas recurrentes; 64 bloques, vocabulario de 248.320 tokens; sin tensores nextn/MTP |
| Parametros totales | 26.895.998.464 (851 tensores) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de servicio) |
| Tipos de cuantizacion | ROCmFP4 (ggml types 100-106): 4,25 BPW con una escala por 32 pesos, 4,5 BPW con dos escalas por 32 pesos; salida y embeddings en Q6_K (6,56 BPW); capas recurrentes, normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más dos ficheros auxiliares de ruta `.a4w` y `.a4r` para el motor Super Roc) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un fine-tune de Qwen3.8-27B. La arquitectura corresponde a la familia Qwen3.5 con 64 bloques, vocabulario de 248.320 tokens e incorporación de capas recurrentes; no contiene tensores nextn/MTP en el fichero, por lo que la decodificación especulativa debe servirse con el drafter de la familia base (Qwen3.8-27B-DFlash2-Q4_K_M.gguf).

La cuantización se construyó a partir de los safetensors BF16 de NousResearch/Arete-27B, convertidos a un GGUF BF16 único (851 tensores). La matriz de importancia se calculó sobre un Q8_0 del propio Arete con 531 fragmentos de 512 tokens del mismo corpus agentivo usado para otros modelos Qwen3.8-27B (497 entradas). La cuantización se ejecutó con `llama-quantize` usando `Q4_0_ROCMFP4_STRIX`, forzando `output.weight` y `token_embd.weight` a Q6_K, reduciendo el modelo de 51.305,09 MiB (16,00 BPW) a 14.416,30 MiB (4,50 BPW) en 191,9 segundos. Las rutas de prefill `.a4w` (cinco tensores: `ffn_gate`, `ffn_up`, `attn_gate`, `attn_q`, `attn_qkv`) y `.a4r` (rotación de `ffn_down` con bloque 256) se obtuvieron de los pesos BF16 del propio modelo. No se documenta el entrenamiento del fine-tune original.

## Capacidades

- Generación de texto conversacional; la prueba de humo a temperatura 0 responde "Canberra" a la pregunta por la capital de Australia.
- Soporte de tool calling / function calling: la petición de herramienta meteorológica devolvió `get_weather({"city":"Paris"})` con `finish_reason=tool_calls`.
- Reutilización de prefijo en caché: se reutilizaron 1.513 de 1.513 tokens en el segundo turno y 1.572 de 1.592 en el turno siguiente.
- Capacidad de contexto largo: 131.072 tokens según el comando de servicio publicado.
- Modo de razonamiento controlable: el comando de despliegue desactiva la generación de etiquetas think (`--think off`).
- Decodificación especulativa mediante un drafter DFlash2 separado (`--speculative dflash2`).
- No se documentan capacidades de visión, audio ni generación de código específica más allá de la benchmark de 56,87 tok/s de código.

## Casos de uso

- Asistente local de herramientas en memoria unificada: el modelo cabe en los 128 GB de un Ryzen AI Max+ 395 y soporta tool calling; el refinamiento `get_weather` demuestra el uso de llamadas a herramientas con `finish_reason=tool_calls`.
- Conversación multi-turno larga: con 131.072 tokens de contexto y reutilización de caché de prefijo (1.513 de 1.513 tokens repetidos), es adecuado para sesiones largas de asistencia mediante reutilización estrecha.
- Despliegue de código en pipelines: la benchmark de 56,87 tok/s en código y la compatibilidad con `--prompt-lookup` permiten inserirlo en tareas de generación de código sobre hardware AMD local.
- Servidor de chat con OpenAI-compatible endpoints: la etiqueta `endpoints_compatible` permite exponer el modelo como API compatible.
- Prototipado y evaluación de cuantización en GPU AMD: el paquete incluye dos rutas de prefill y un comando reproducible, útil para experimentar con cuantización 4-bit en gfx1151 o en las GPUs AMD en preview (RDNA 3, RDNA 3.5 y RDNA 4).
- Inferencia sin GPU NVIDIA: alternativa real en ordenadores con Ryzen AI Max+ 395 y memoria unificada, sin necesidad de una gráfica dedicada de gran VRAM.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---:|---|
| Perplexity Q8_0 de referencia | 4,79726 | no enviado, contexto 4096, 5 fragmentos, 10.235 tokens puntuados |
| Perplexity STRIX, ruta desactivada | 4,87744 | 1,0167 × Q8_0 |
| Perplexity STRIX, ruta de cinco tensores | 4,88189 | 1,0176 × Q8_0 |
| Perplexity STRIX, ruta completa (5 tensores + down rotado + VW plegado) | 4,90393 | 1,0222 × Q8_0 |
| Procesamiento de prompt | 457,0 tok/s | Ryzen AI Max+ 395, 128 GB unificada, ROCm 7.2.4 |
| Generación | 35,0 tok/s | mismas condiciones |
| Código | 56,87 tok/s | mismas condiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la evaluación se limita a perplexity y a pruebas de humo de chat y tool calling.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada.
- Huella en memoria: ~15,12 GB para el GGUF principal, más ~8,64 GB del fichero `.a4w` y ~2,88 GB del `.a4r` si se usan las rutas de prefill; el modelo puede ejecutarse sin las rutas.
- GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1 de Super Roc; no hay velocidades publicadas para estas arquitecturas.
- Si la GPU tiene menos memoria que el modelo, puede mantener capas en memoria del sistema a menor velocidad.
- Despliegue: requiere un runtime que cargue ROCmFP4 (tipos ggml 100-106); llama.cpp estándar rechaza estos tipos. El autor publica el motor Super Roc y el comando `superroc serve llm`.
- Decodificación especulativa: drafter DFlash2 separado (`Qwen3.8-27B-DFlash2-Q4_K_M.gguf` de z-lab), no incluido en el repositorio.
- Latencia y throughput: 457,0 tok/s de prompt processing, 35,0 tok/s de generación y 56,87 tok/s en código, medidos con ROCm 7.2.4 y `--think off`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Arete-27B-ROCmFP4-STRIX (este) | 26,9B | 131.072 | Apache 2.0 | GGUF ROCmFP4 + rutas | 4,50 BPW, PPL 4,88 vs 4,80 de Q8_0; requiere Super Roc |
| NousResearch/Arete-27B (base) | 26,9B | no disponible | Apache 2.0 | safetensors BF16 | Modelo de origen, 16,00 BPW; sin cuantizar |
| Qwen3.8-27B (modelo padre) | no disponible | no disponible | no disponible | safetensors | Familia de la que deriva Arete; drafter DFlash2 compartido |
| Cuantización Q8_0 de referencia (no publicada) | 26,9B | no disponible | Apache 2.0 | GGUF | PPL 4,79726; base de comparación del autor |

El autor no publica comparativas contra otros modelos de la misma categoría ni con cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M), por lo que no hay datos de rendimiento comparativo frente a terceros.

## Limitaciones y advertencias

- Solo funciona con runtime que cargue ROCmFP4 (ggml types 100-106); llama.cpp estándar no es compatible.
- Las rutas `.a4w` y `.a4r` están ligadas a este GGUF concreto: si se usan con otro fichero de 27B, el motor comprueba el ancho de capa y carga, pero produce respuestas incorrectas.
- Los resultados de velocidad solo están medidos en Ryzen AI Max+ 395 (gfx1151); el soporte para otras GPUs AMD está en preview sin velocidades publicadas.
- La decodificación especulativa depende de un drafter externo DFlash2 no incluido en el repositorio.
- La perplexity aumenta un 1,7% respecto a Q8_0 con la ruta de cinco tensores y un 2,2% con la configuración completa.
- La cuantización a 4 bits introduce pérdida de calidad respecto al BF16 original; no hay evaluación de sesgo ni de alucinación.
- No se documenta la composición del corpus de entrenamiento ni los idiomas soportados, por lo que no se puede garantizar rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.8-27B) y el drafter tienen sus propias licencias que deben verificarse por separado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues del motor (informe de GPUs compatibles): https://github.com/kingjones30/superroc/issues/4
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
