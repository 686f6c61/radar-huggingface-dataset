# duycaoxyz/Muse-Glimmer-1.5-30B-p150a

## Resumen

Muse-Glimmer-1.5-30B-p150a es un port específico para hardware Tenstorrent que empaqueta el modelo base `meta-models/Muse-Glimmer-1.5-30B` (30 000 millones de parámetros) junto con un borrador especulativo DFlash2 de 5 capas y kernels personalizados en TTNN para ejecutarse íntegramente en una sola tarjeta Tenstorrent Blackhole p150a de 32 GB GDDR6. Lo publica el usuario `duycaoxyz` y se instala sobre el wheel `ttnn==0.84.0` sin necesidad de compilar `tt-metal` desde fuentes.

El paquete incorpora kernels propios de decodificación con streaming de DRAM, atención fusionada multi-core (`FastAttnPrepOp`, `FastConcatGateOp`), una convolución causal dinámica DFlash2 de 104 núcleos en L1 (`FastDynamicConvOp`), cuantización secuencial BFP4-GPTQ en 52 capas, cachés KV con ventana deslizante y ventana global asimétrica k8v4 que permiten alcanzar 512K de contexto en una sola tarjeta, carga de adaptadores LoRA en GGUF, servidor HTTP compatible con OpenAI y cliente CLI interactivo.

Resulta relevante porque demuestra decodificación especulativa nativa (target + drafter) funcionando en aceleradores Tenstorrent con cifras medidas de rendimiento (hasta 57,97 tok/s en INT4 a 16K, 48,12 tok/s en BFP4-GPTQ a 16K y un pico de 156,47 tok/s en salida repetitiva). No obstante, el propio autor marca este checkpoint como **deprecado**: el desarrollo activo se ha trasladado a la variante sin censura `duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a` y al repositorio GitHub `duycaoxyz/muse-glimmer-1.5-p150a`, por lo que este paquete solo debe usarse para reproducir despliegues fijados a la versión v7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con atención de ventana deslizante y atención global, más drafter especulativo DFlash2 de 5 capas |
| Parametros totales | 30 000 millones (modelo base Muse-Glimmer-1.5-30B); tamaño de repo 24,8 GB en cuantización |
| Parametros activos | No procede (modelo denso; el drafter DFlash2 tiene 5 capas) |
| Longitud de contexto | Hasta 512K con DFlash2 en una tarjeta p150a de 32 GB (caché KV global asimétrica k8v4 + SWA en anillo) |
| Tipos de cuantizacion | BFP4-GPTQ (MLP del target en LoFi), BFP8 y BFP4 para la cabeza del drafter, INT4, BF16/k8v4 para caché KV |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada del autor; el modelo base procede de meta-models) |
| Formato de pesos | safetensors + artefactos TTNN propietarios (`.tensorbin`), cargador LoRA GGUF v2/v3 |
| Hardware objetivo | Tenstorrent Blackhole p150a (32 GB GDDR6) |
| Libreria / runtime | ttnn 0.84.0, transformers 5.27.1 (según pruebas del autor) |
| Estado | Deprecado (v7 congelada; desarrollo activo en la variante Uncensored) |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer denso de 52 capas sobre el que se ha construido un pipeline de inferencia específico para TTNN. El port sustituye operaciones genéricas de la librería por kernels fusionados: `FastAttnPrepOp` (36 núcleos, HiFi4 + FP32) realiza en una sola pasada la separación QKV, el RMSNorm sin pesos por cabeza de Q y K, el RoPE con división opcional y la permutación de Q; `FastConcatGateOp` (64 núcleos, lecturas alineadas a 64 B) recoge la salida de SDPA y aplica la puerta sigmoide. Juntos reducen unas 806 operaciones TTNN por paso de verificación repartidas entre las 52 capas, con un coste medido de 0,74 ms y 1,07 ms respectivamente.

El drafter especulativo DFlash2 de 5 capas utiliza `FastDynamicConvOp`, una convolución causal dinámica de 104 núcleos residente en L1 (22,3 µs por llamada, 0,45 ms en total), con una cabeza BFP8 o BFP4 y un escritor de K/V por lotes en caché fija. El pipeline combina además un kernel fusionado Residual+RMSNorm de 8 núcleos, prefill 2D con `StreamUnstreamer`, caché de prefijos LCP alineada a página con instantáneas en RAM del host y recuantización secuencial BFP4-GPTQ en las 52 capas. La carga de LoRA en GGUF se aplica en trozos de fila con menos de 100 MB de RAM extra y etiquetado selectivo de caché `.lora_<sha8>_s<scale>` para reutilizar íntegros los `.tensorbin` no afectados.

No se dispone de información en la documentación proporcionada sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con decodificación voraz y decodificación especulativa con el drafter DFlash2 (ventana de 16 tokens).
- Razonamiento con control de esfuerzo mediante el parámetro `reasoning_effort` expuesto por el servidor HTTP.
- Soporte de tool calling y function calling con el formato ATEM.
- Servidor HTTP compatible con OpenAI, con streaming SSE y no streaming, además de cliente CLI interactivo.
- Caché de prefijos LCP alineada a página con instantáneas en RAM del host (hasta 28,8x de mejora en TTFT a 16K según el autor).
- Contexto largo efectivo de hasta 512K tokens mediante caché KV SWA en anillo y global asimétrica k8v4.
- Carga de adaptadores LoRA en GGUF v2/v3 (probado con el LoRA de abliteración de AtomicChat, 8,3 MB y rango 1) con cero sobrecoste medido en tiempo de ejecución.
- Re-puntuación de la cabeza LM en BFP4 sobre CPU, cacheada en RAM.
- No se documentan capacidades multimodales (visión o audio) en la información disponible.

## Casos de uso

- Decodificación long-context en hardware Tenstorrent: permite servir cargas de 512K tokens en una sola Blackhole p150a de 32 GB gracias a la caché K/V asimétrica k8v4, algo que en servidores GPU x86 típicos requiere particionado o hardware de mayor memoria.
- Investigación sobre decodificación especulativa en aceleradores no-GPU: el paquete expone un drafter DFlash2 integrado y benchmarks reproducibles para medir el impacto de kernels fusionados (de 64,2 ms por ciclo especulativo de 16 tokens, un 49,6% menos que la versión 1).
- Servicio de chat con API compatible con OpenAI: el servidor HTTP del paquete expone streaming SSE y `reasoning_effort`, permitiendo integrar el modelo en clientes existentes sin adaptar el código del frontend.
- Pipelines de generación de código asistida: el modelo base tiene capacidad de código y el port mantiene tool calling ATEM, lo que habilita asistentes que invocan funciones del IDE sobre hardware local Tenstorrent.
- Ajuste selectivo con LoRA en producción: la carga de LoRA en GGUF en menos de 100 MB de RAM adicional permite especializar el modelo por dominio sin duplicar el repositorio de pesos completo.
- Experimentación con modelos sin censura derivados: la versión Uncensored accesible desde este paquete aplica una abliteración de rango 1 con proyección reducida un 105-156% sobre la dirección de rechazo, útil para estudios de alineamiento y seguridad.
- Benchmark y perfilado de kernels TTNN: el paquete incluye tests de paridad frente a referencias PyTorch en CPU y una suite de benchmark reproducible, siendo un caso claro para equipos que validen cambios en `ttnn`.
- Despliegue de bajo coste para prototipos: al ejecutarse sobre una única tarjeta Blackhole de 32 GB con BFP4-GPTQ, ofrece un punto intermedio de VRAM entre estaciones de trabajo de 24 GB y nodos H100.

## Benchmarks y rendimiento

Cifras medidas por el autor en una sola Blackhole p150a (32 GB), firmware 19.17.1.0, `ttnn 0.84.0`, `transformers 5.27.1`, decodificación voraz, `reasoning_effort="low"`, `--trace-mode all`, `stream_decode=True`, `--kv-cache-dtype auto`, `PREFILL_CHUNK_SIZE=2048`, MLP del target en LoFi BFP4 y atención en HiFi4 + FP32.

| Metrica | Resultado |
|---|---|
| Decodificación solo-target (Path A), contexto corto | 21,84-21,98 tok/s (2,05x frente a v1) |
| Latencia de `verify` en el target | 47,2 ms |
| Decodificación INT4 a 16K | 57,97 tok/s |
| Decodificación BFP4-GPTQ a 16K | 48,12 tok/s |
| Decodificación BFP4-GPTQ a 64K | 39,69 tok/s |
| Latencia del `draft` DFlash2 (cabeza BFP8) | 14,8 ms |
| Latencia del `draft` DFlash2 (cabeza BFP4) | 13,36 ms |
| Ciclo especulativo de 16 tokens (estable) | 64,2 ms (-49,6% frente a v1) |
| Pico en salida repetitiva (INT4 + BFP4 rescore) | 156,47 tok/s |
| Prefill 2D (`StreamUnstreamer`, en caliente) | 2 480-2 854 tok/s |
| `short_code_256` con LoRA de abliteración | 44,41 tok/s (0,0 ms de sobrecoste) |
| Mejora de TTFT a 16K con caché LCP y snapshots | 28,8x |
| Paridad de decodificación voraz Path A vs Path B | 96/96 |
| Reducción de proyección en dirección de rechazo con el LoRA | 0,105x-0,156x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está pensado para una única Tenstorrent Blackhole p150a con 32 GB GDDR6, suficiente para contexto de 512K con DFlash2 activado y MLP en BFP4-GPTQ. No se documentan cifras para otras capacidades.
- GPU o aceleradores recomendados: Tenstorrent Blackhole p150a (32 GB). No se informa compatibilidad con A100, H100 ni RTX 4090; los kernels (TTNN, L1, `.tensorbin`) están escritos específicamente para Tenstorrent.
- Cabe en consumer GPU: no disponible; el paquete no está diseñado para ejecutarse en GPUs de consumo.
- Opciones de despliegue: wheel `ttnn==0.84.0` de PyPI, servidor HTTP compatible con OpenAI del propio paquete y cliente CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,2 ms de verificación en el target a contexto corto, 13,36-14,8 ms de draft DFlash2, 2 480-2 854 tok/s de prefill 2D en caliente y 39,69-57,97 tok/s de decodificación según cuantización y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-p150a (este) | 30B | 512K (con DFlash2 en 32 GB) | Blackhole p150a | other | Deprecado (v7) |
| Muse-Glimmer-1.5-30B-Uncensored-p150a | 30B | No disponible | Blackhole p150a | No disponible | Activo (v8+) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | No disponible | GPU genérica | No disponible | Base de referencia |

El modelo base `meta-models/Muse-Glimmer-1.5-30B` es la referencia de la que derivan ambos paquetes específicos para Tenstorrent. No se dispone de datos comparativos adicionales sobre modelos de la misma categoría y tamaño.

## Limitaciones y advertencias

- Paquete deprecado: el autor indica explícitamente que este checkpoint censurado no recibe actualizaciones y que todo el desarrollo activo (v8 en adelante) se hace sobre `duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a`. Los despliegues nuevos deberían evitar este repositorio.
- Licencia `other` sin texto explícito en la información proporcionada: es imprescindible revisar los términos completos antes de un uso comercial o de redistribución.
- Restricción de hardware severa: los kernels TTNN, `.tensorbin` y la gestión L1 están específicos para Blackhole p150a; no hay soporte documentado para GPUs NVIDIA u otros aceleradores.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- Riesgo de alucinación: no se reportan evaluaciones de alucinación en la información disponible.
- Sesgos conocidos: no se documentan; el LoRA de abliteración referenciado prueba solo una reducción cuantitativa de la proyección en la dirección de rechazo, no una evaluación de sesgos.
- Cifras de rendimiento del autor: las métricas están medidas por el propio autor con configuración específica (`--trace-mode all`, `reasoning_effort="low"`, `PREFILL_CHUNK_SIZE=2048`); no hay una validación independiente disponible.
- Algunas optimizaciones dependen de cuantizaciones concretas (BFP4-GPTQ, INT4, cabezas BFP4/BFP8 del drafter); el rendimiento variará fuera de esas configuraciones.
- El paquete se ha probado con versiones concretas (`ttnn 0.84.0`, `transformers 5.27.1`, firmware 19.17.1.0); conviene fijar versiones en producción.
- El tamaño del repositorio (24,8 GB) y los `.tensorbin` generados ocupan caché en disco que debe dimensionarse aparte de la memoria de la tarjeta.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-p150a
- Hugging Face (variante Uncensored activa): https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a
- Repositorio runtime en GitHub: https://github.com/duycaoxyz/muse-glimmer-1.5-p150a
- Modelo base referenciado: `meta-models/Muse-Glimmer-1.5-30B` (no se facilita URL en la información disponible)
- LoRA de abliteración usado en pruebas: `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf` (no se facilita URL directa)
- Wheel de TTNN: `ttnn==0.84.0` en PyPI (no se facilita URL directa)
