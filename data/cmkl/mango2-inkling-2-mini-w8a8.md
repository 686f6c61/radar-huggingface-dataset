# CMKL/MANGO2-Inkling-2-Mini-W8A8

## Resumen

MANGO2-Inkling-2-Mini-W8A8 es una cuantización INT8 del modelo CMKL/MANGO2-Inkling-2-Mini, un ajuste fino en tailandés desarrollado por la Universidad CMKL sobre el modelo MoE de arquitectura looped-transformer thinkingmachines/Inkling-2-Mini. El modelo base cuenta con 26.400 millones de parámetros totales y 3.400 millones de parámetros activos por token, y está orientado a tareas multimodales de imagen-texto a texto en tailandés e inglés.

La relevancia de esta variante concreta es de infraestructura: el release original almacena sus expertos enrutados en NVFP4 y MXFP8, formatos que las GPU NVIDIA A100 (SM80) no pueden acelerar por hardware, por lo que se ejecutan como emulación weight-only. Esta versión re-cuantiza esos expertos a W8A8 INT8 para aprovechar los tensor cores INT8 de Ampere, lo que se traduce en una mejora del 26 % en throughput de prefill y una reducción del 20 % en tiempo hasta el primer token sobre prompts largos en una única A100-40GB.

El precio de esa mejora es un mayor tamaño de pesos (26,44 GiB frente a 18,18 GiB del padre), una decodificación entre un 8 % y un 21 % más lenta y aproximadamente la mitad de capacidad de caché KV. Es, por tanto, una elección condicionada al hardware: óptima en A100, pero inferior al padre o a la variante W4A16+W8A8 en otros entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer MoE (capas 6-17 ejecutadas tres veces con pesos compartidos) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 12.288 tokens configurados con `--max-model-len`; capacidad de caché KV de 24.556 tokens (fp8) o 18.686 tokens (bf16) en A100-40GB |
| Tipos de cuantizacion | W8A8 INT8 en expertos enrutados de las 24 capas (pesos INT8 simétricos por canal, activaciones INT8 dinámicas por token); resto en BF16 |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (GPTQ); borrador DSpark en `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de tipo looped-transformer: las capas 6 a 17 se ejecutan tres veces compartiendo pesos, lo que reduce el número de parámetros únicos sin reducir la profundidad efectiva. Los expertos enrutados se distribuyen en las 24 capas y el router (`mlp.gate`) permanece en BF16. La atención (todas sus proyecciones), las convoluciones cortas, las puertas de mensaje, los controladores de bucle, los embeddings, el `lm_head`, la torre de visión y el borrador de decodificación especulativa DSpark se mantienen también en BF16.

Esta variante se obtiene mediante GPTQ (`GPTQModifier` de llm-compressor 0.15.0) con dampening 0,01, tamaño de bloque 128 y `actorder=static`, sin suavizado SmoothQuant ni AWQ. Los pesos de origen son el checkpoint NVFP4/MXFP8 del padre, de-cuantizado a BF16 y re-cuantizado, de modo que el redondeo INT8 se acumula sobre el redondeo FP4/FP8 previo. Las matrices Hessianas de las capas con bucle se acumularon sobre las tres pasadas y se resolvieron una sola vez. La calibración empleó 512 secuencias de hasta 2.048 tokens (534.678 tokens en total) generadas por el propio MANGO2, con una mezcla del 55 % tailandés, 20 % tailandés con razonamiento largo a esfuerzo 0,9, 20 % inglés y 5 % uso de herramientas; cada experto recibió al menos 394 tokens de calibración. El proceso completo consumió unas 2 horas y 10 minutos en una A100-40GB.

## Capacidades

- Generación de texto conversacional multi-turno en tailandés e inglés.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), incluyendo la torre de visión en BF16.
- Razonamiento multi-paso con modo de razonamiento configurable por nivel de esfuerzo (los benchmarks usan esfuerzo 0,9).
- Razonamiento matemático, evaluación de conocimiento y escritura creativa, con benchmarks propios en tailandés e inglés.
- Uso de herramientas y function calling (el conjunto de calibración incluye un 5 % de datos de tool use).
- Decodificación especulativa mediante el borrador DSpark incluido en `mtp.safetensors`.
- Capacidades bilingües limitadas a tailandés e inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Atención al cliente en tailandés: el modelo gestiona conversaciones multi-turno con hasta 12.288 tokens de contexto configurado, suficiente para historiales de sesión e instrucciones de negocio, y su licencia Apache 2.0 permite despliegue comercial sin restricciones adicionales.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede extraer y resumir información de capturas, formularios escaneados o documentos médicos y legales en tailandés, ámbitos presentes en la mezcla de calibración.
- Asistentes con uso de herramientas: el soporte de function calling y el borrador DSpark permiten integrarlo en agentes que consultan APIs o bases de datos, con latencias de 177-217 tokens/s en un solo stream en A100.
- Razonamiento matemático y resumen legal en tailandés: el modelo base se evaluó en MGSM-th y tareas de sumarización, y esta cuantización conserva la mejor estimación puntual de precisión entre las variantes probadas.
- Despliegue en infraestructura A100 existente: organizaciones con A100-40GB que no pueden usar FP4/FP8 obtienen un 26 % más de throughput de prefill agregado (12.822 frente a 10.143 tokens/s con 16 peticiones concurrentes) sin cambiar de hardware.
- Servicio de inferencia con vLLM: compatible con el formato compressed-tensors y con decodificación especulativa, se integra en despliegues vLLM estándar con caché KV en fp8 o bf16.
- Traducción y generación bilingüe th-en: la mezcla de calibración incluye tareas de traducción, por lo que el modelo mantiene calidad en ambos idiomas del par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite a la del modelo padre para los resultados completos en tailandés e inglés. Los datos de rendimiento medidos en 1× A100-40GB con tensor parallelism 1 son los siguientes:

| Metrica | Padre (NVFP4 + MXFP8) | Esta version (W8A8) | Hermano W4A16 + W8A8 |
|---|---:|---:|---:|
| Pesos de expertos (GiB) | 14,59 | 22,81 | 13,66 |
| Pesos totales sin borrador (GiB) | 18,18 | 26,44 | 17,30 |
| Tamano de descarga (GB) | 20,2 | 29,1 | 19,2 |
| Memoria GPU tras carga (GiB) | 18,99 | 27,18 | 18,04 |
| Tokens de cache KV, fp8 / bf16 | 50.422 / 39.473 | 24.556 / 18.686 | 55.059 / 41.977 |
| TTFT mediano, prompt de 4.096 tokens (s) | 0,411 | 0,328 | 0,388 |
| Prefill agregado, 16 peticiones (tokens/s) | 10.143 | 12.822 | 10.802 |
| 16 streams, tailandes, T=0, DSpark (tokens/s) | 1.338 | 1.064 | 1.350 |
| 16 streams, ingles, T=0, DSpark (tokens/s) | 924 | 743 | 1.001 |
| Un stream, tailandes, T=0, DSpark (tokens/s) | 252 | 217 | 262 |
| Un stream, ingles, T=0, DSpark (tokens/s) | 198 | 177 | 221 |

El ruido entre ejecuciones es de aproximadamente ±10 % en tokens/s. Las mediciones de velocidad usaron `--max-model-len 8192`, caché KV fp8, 175 prompts retenidos, esfuerzo de razonamiento 0,9 y `max_tokens` 1.536.

## Requisitos de hardware

- VRAM estimada: 27,18 GiB tras la carga incluyendo el borrador DSpark; encaja en una A100-40GB con margen para 2,0 peticiones de longitud completa con KV fp8 o 1,5 con KV bf16 a `--max-model-len 12288`.
- GPU recomendadas: NVIDIA A100-40GB (objetivo principal, tensor cores INT8 SM80); H100 y otras GPU con soporte INT8 también pueden ejecutarlo, aunque la ventaja frente al padre depende de si aceleran FP4/FP8 por hardware.
- GPU de consumo: no se documenta su funcionamiento en GPU de consumo; 27,18 GiB de pesos más caché KV exceden la VRAM de las RTX 4090 (24 GB) en la configuración medida.
- Despliegue: vLLM con soporte de compressed-tensors y decodificación especulativa DSpark; formato compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediano de 0,328 s con prompts de 4.096 tokens; 12.822 tokens/s de prefill agregado con 16 peticiones; 217 tokens/s en un stream en tailandés y 177 en inglés con DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MANGO2-Inkling-2-Mini-W8A8 (este) | 26,4B totales / 3,4B activos | 12.288 configurado | Apache 2.0 | Mejor prefill y TTFT en A100; decode 8-21 % más lento; ~la mitad de caché KV |
| MANGO2-Inkling-2-Mini (padre) | 26,4B totales / 3,4B activos | 12.288 configurado | Apache 2.0 | Expertos NVFP4/MXFP8; menor huella (18,99 GiB) y mayor caché KV; emulación en A100 |
| MANGO2-Inkling-2-Mini-W4A16-W8A8 | 26,4B totales / 3,4B activos | 12.288 configurado | Apache 2.0 | INT4 en capas 0-19; 18,04 GiB, decodifica como el padre y maximiza caché KV en 40 GB |

No se dispone de datos de benchmarks de precisión que permitan comparar con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La decodificación es entre un 8 % y un 21 % más lenta que el modelo padre en todos los ajustes medidos, por el mayor tamaño de los expertos (22,81 GiB frente a 14,59 GiB), que satura el ancho de banda de memoria.
- La capacidad de caché KV se reduce aproximadamente a la mitad: 24.556 tokens con fp8 y 18.686 con bf16 frente a 50.422 y 39.473 del padre, lo que limita el número de peticiones concurrentes de longitud completa.
- El redondeo INT8 se aplica sobre un checkpoint ya cuantizado en NVFP4/MXFP8, sin una fusión BF16 del ajuste fino disponible; se acumula así una doble pérdida de precisión cuya magnitud no se cuantifica en la model card.
- El modelo solo cubre tailandés e inglés; no se documenta comportamiento en otros idiomas.
- No se han publicado resultados de benchmarks de precisión para esta variante; las afirmaciones sobre calidad se limitan a que obtiene "la mejor estimación puntual de precisión" entre las variantes probadas, sin cifras.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de uso en producción, especialmente en dominios médico y legal presentes en la calibración.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de un despliegue comercial.
- Las cifras de rendimiento corresponden a una única A100-40GB con tensor parallelism 1 y pueden no extrapolarse a otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini-W8A8
- Modelo base (ajuste fino tailandés): https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini
- Variante hermana W4A16 + W8A8: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini-W4A16-W8A8
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
