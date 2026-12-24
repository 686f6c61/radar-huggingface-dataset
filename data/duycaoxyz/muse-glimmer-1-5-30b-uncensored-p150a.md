# duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-p150a es un port standalone para un único dispositivo Tenstorrent Blackhole p150a (32 GB de GDDR6) del modelo Muse-Glimmer-1.5-30B, en su variante v10 Uncensored construida sobre el checkpoint `dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16`. Lo publica el usuario `duycaoxyz` en Hugging Face y no es un entrenamiento desde cero, sino un empaquetado de pesos cuantizados (GPTQ con formato BFP4/BFP8) junto con cachés `.tensorbin` y kernels TTNN personalizados para acelerar la inferencia sobre hardware Tenstorrent.

El interés del artefacto es fundamentalmente de despliegue: instala sobre la rueda de PyPI `ttnn==0.84.0` sin necesidad de compilar `tt-metal`, incluye un decodificador especulativo DFlash2 de 5 capas emparejado con el modelo objetivo, soporta contexto nativo de 1.048.576 tokens mediante KV cache global en BFP4, y expone un servidor HTTP compatible con la API de OpenAI además de una CLI interactiva. El autor reporta mejoras notables de rendimiento frente a versiones previas (por ejemplo, 52,27 tok/s a 64K de contexto y 57,66 tok/s en generación de código corto sobre una única p150a).

La ficha se centra en lo que publica el autor; muchos datos habituales de ficha (idiomas, tamaño exacto de parámetros, benchmarks académicos estándar) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas según la calibración GPTQ secuencial descrita), con decodificador especulativo DFlash2 de 5 capas; inferencia mediante kernels TTNN personalizados |
| Parametros totales | 30B nominales (según el nombre del modelo); cifra exacta no disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con KV cache global en BFP4; SWA ring en BFP8 |
| Tipos de cuantizacion | BFP4 y BFP8 (combinación All-BFP4 GPTQ + BFP4-GPTQ en LM head); también BF16 en el checkpoint base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors más cachés `.tensorbin` propietarias de TTNN; soporte de carga de LoRA en GGUF (`--lora-gguf`) |

## Arquitectura y entrenamiento
El autor describe un transformer de 52 capas cuantizado en All-BFP4 mediante GPTQ secuencial, con la LM head también en BFP4-GPTQ y calibración específica con bloques enmascarados para el drafter DFlash2. El modelo objetivo y el drafter especulativo se ejecutan conjuntamente en un único Blackhole p150a, usando kernels propios para atención (3-way Split-KV sobre 96 núcleos con reducción FP32 en L1), RMSNorm fusionado sobre 48 núcleos, top-16 en la LM head en el propio kernel y preparación de atención DFlash2 con FlashAttention no causal `KC=4`. La decodificación usa `StreamDecodeMatmul` con gather cooperativo de activaciones en L1 (`x_coop`) y acumuladores BF16 en `prefill_glu_mlp`.

No hay información en la documentación proporcionada sobre el proceso de entrenamiento del modelo base Muse-Glimmer-1.5-30B (tokens, composición del dataset, RLHF/DPO). Se menciona únicamente que la versión v10 pasa del checkpoint `OBLITERATUS` al checkpoint `dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16`, lo que según el autor corrige un defecto de tool calling (0/16 marcadores sueltos frente a 16/16 antes) y mejora la aceptación del drafter DFlash2.

## Capacidades
- Generación de texto en modo decodificación autoregresiva y prefill por chunks (2048 tokens).
- Tool calling y function calling: el autor reporta 16/16 en la suite ATEM (12/12 en llamadas simples y 4/4 en paralelas) con el checkpoint `dealignai`.
- Verificación especulativa con DFlash2 en modos `Linear16`, `Tree32` y `tree_mode=3`, y con temperatura configurable (`--tree-temp`).
- Batching multi-slot con `tree_mode=3` (B de 1 a 32) con paridad exacta 48/48 según el autor.
- Contexto de hasta 1M de tokens en un solo dispositivo p150a usando KV cache BFP4.
- Servidor HTTP compatible con OpenAI y cliente CLI interactivo incluidos en el paquete.
- Carga de LoRA en GGUF en Python puro (`--lora-gguf`).
- Modo de razonamiento configurable (`reasoning_effort="low"` en los benchmarks).
- Capacidad de "uncensored": la variante base está orientada a reducir rechazos en generación de contenido.

## Casos de uso
- Atención al cliente automatizada: el servidor HTTP compatible con OpenAI permite integrar el modelo como backend de conversaciones multi-turno; el contexto de 1M evita truncar hilos largos sin estrategia de resumen.
- Generación de código en producción con tool calling: el autor reporta 16/16 en la suite ATEM y 57,66 tok/s en código corto, adecuado para asistentes de IDE o pipelines que emiten llamadas a funciones.
- Procesamiento de documentos extensos en una única máquina: la ventana de 1.048.576 tokens con KV cache BFP4 permite ingerir informes o contratos completos sin trocear, con latencias de prefill del orden de 2,8-3,0K tok/s en 64K según el autor.
- Prototipado de IA en hardware Tenstorrent: es un artefacto listo para instalar sobre `ttnn==0.84.0` sin compilación C++, útil para evaluar el rendimiento de Blackhole p150a en tareas de decodificación especulativa.
- Investigación sobre cuantización BFP4: el paquete incluye tests de paridad y una suite de benchmarks reproducible para medir aceptación del drafter y throughput bajo distintas configuraciones de KV cache.
- Servicio de inferencia para un solo usuario o baja concurrencia: con 45-58 tok/s en texto técnico y 119 tok/s en texto repetitivo, el dispositivo rinde bien con B=1 a 4 sin infraestructura adicional.
- Aplicaciones con requisitos de contenido permisivo: la naturaleza "uncensored" del checkpoint base orienta el uso a entornos donde el filtrado agresivo es indeseado, aunque esto requiere revisión de cumplimiento.

## Benchmarks y rendimiento
Los datos publicados son de rendimiento en hardware (no benchmarks académicos tipo MMLU o HumanEval). Medidos en una única Blackhole p150a con 32 GB, `ttnn 0.84.0`, decodificación greedy y KV cache `auto`:

| Carga de trabajo | Prompt / Salida | v9 (OBLITERATUS) | v10 (dealignai) | Mejora vs v9 |
|---|---:|---:|---:|---:|
| Solo objetivo (`--no-dflash`) | 168 / 256 | 25,16 tok/s | 24,75 tok/s | -1,6% |
| Código corto | 168 / 256 | 45,66 tok/s (acept. 1,55/15) | 57,66 tok/s (acept. 2,11/15) | +26,3% |
| Prosa técnica | 171 / 256 | 41,59 tok/s (acept. 1,34/15) | 45,13 tok/s (acept. 1,93/15) | +8,5% |
| Texto repetitivo | 159 / 168 | 182,08 tok/s (acept. 8,92/15) | 119,46 tok/s (acept. 7,79/15) | -34,4% |
| Decodificación 16K | 15.461 / 108 | 55,21 tok/s | 58,84 tok/s | +6,6% |
| Decodificación 64K (`Tree32`) | 64.759 / 64 | 29,67 tok/s | 52,27 tok/s | +76,2% |
| Prefill 16K | 15.461 | 3.334,0 tok/s | 2.689,4 tok/s | -19,3% |
| Prefill 64K | 64.759 | 2.871,0 tok/s | 2.842,2 tok/s | -1,0% |

Otros datos publicados: decodificación en 1M de contexto a 47,72 tok/s con carga en 36,05 s y aceptación 2,15/15; batching a B=32 con contexto 256 a 743,7 tok/s; B=32 con contexto 4K a 616,6 tok/s; B=16 con contexto 16K a 269,4 tok/s. También se reporta que la atención de verificación a 16K baja de 25,2 ms a 5,36 ms y a 64K de 63,6 ms a 19,56 ms, y que `mlp_gate_up` alcanza 461,6 GB/s.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/dispositivo: el bundle ocupa aproximadamente 22 GiB (pesos más cachés `.tensorbin`) y se ha diseñado para encajar en un único Blackhole p150a con 32 GB de GDDR6.
- Hardware objetivo: Tenstorrent Blackhole p150a conectado por TB5/USB4; firmware 19.17.1.0 y `tt-kmd` 2.13.1 en las pruebas del autor.
- GPU de consumo: no aplica; el paquete TTNN está limitado a hardware Tenstorrent. No se documenta despliegue en A100, H100 ni RTX 4090.
- Software: rueda `ttnn==0.84.0` de PyPI, sin compilación de `tt-metal`. Incluye servidor compatible con OpenAI y CLI.
- Configuración recomendada por el autor: `--trace-mode all`, `stream_decode=True`, `--kv-cache-dtype auto`, `--tree-verify --tree-temp 0.7 --tree-max-context 0`, `PREFILL_CHUNK_SIZE=2048`.
- Rendimiento medido: 24,75 tok/s con solo el objetivo, 45-58 tok/s con DFlash2 en texto corto y contexto largo, hasta 743,7 tok/s con B=32 y contexto corto. El repo ocupa 81,9 GB por incluir otras variantes y cachés.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la misma categoría (30B cuantizados para Tenstorrent o modelos de 30B con contexto 1M). La única referencia interna es la versión previa censurada `duycaoxyz/Muse-Glimmer-1.5-30B-p150a`, descrita como deprecada y superada por esta release.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-p150a (v10) | 30B nominales | 1.048.576 | Hasta 57,66 tok/s corto, 52,27 tok/s 64K | Apache 2.0 | HF, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B-p150a (v9, deprecada) | 30B nominales | No detallado | Hasta 45,66 tok/s corto, 29,67 tok/s 64K | Apache 2.0 | Referenciada por el autor |
| dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16 | 30B nominales | No disponible | No disponible | No disponible en la información | Modelo base en HF |

## Limitaciones y advertencias
- Sesgos conocidos: no hay documentación sobre sesgos del modelo base; la variante "uncensored" reduce rechazos, lo que aumenta el riesgo de salidas inapropiadas o no alineadas con políticas.
- Alucinación: no se han publicado evaluaciones de fidelidad; contexto de 1M no garantiza precisión en el recuperado, y la cuantización BFP4 puede degradar la calidad frente a BF16.
- Cifras exactas de parámetros no verificadas: el nombre indica 30B, pero no hay confirmación en la model card.
- Idiomas soportados no documentados, por lo que no se recomienda asumir cobertura multilingüe sin pruebas.
- Restricción de licencia: Apache 2.0 cubre el artefacto publicado, pero el modelo base `dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16` tiene licencia no especificada en esta información; conviene comprobarla antes de uso comercial.
- El paquete es específico para un único p150a con `ttnn==0.84.0`; no hay ruta oficial para otros dispositivos.
- Trazas metálicas: los benchmarks se midieron con `--trace-mode all`; el rendimiento sin trazas puede ser distinto.
- Reputación del repositorio: 0 descargas y 0 likes al momento de la ficha, autor no contrastado; se recomienda validar los resultados y la integridad de los pesos antes de desplegar.
- Los resultados publicados los genera el propio autor; no hay verificación independiente.
- El formato `.tensorbin` y los kernels personalizados limitan la portabilidad; no hay pesos GGUF estándar publicados para este artefacto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a
- Versión previa censurada (deprecada): https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-p150a
- Modelo base: dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16 (referenciado en la model card; enlace directo no proporcionado)
- Paper, blog o demo: no disponibles en la información proporcionada.
