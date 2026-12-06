# Firworks/Ergo-IQ2_S-GGUF

## Resumen

Ergo-IQ2_S-GGUF es una cuantización GGUF de tipo IQ2_S calibrada con importance matrix (imatrix) del modelo Amazon Ergo, un transformer de mezcla de expertos (MoE) desarrollado por Amazon FMR. El modelo base cuenta con 1,1 billones de parámetros totales, 55.000 millones de parámetros activos, 64 capas, 256 expertos enrutados más un experto compartido y una ventana de contexto de 1 millón de tokens. Esta versión cuantizada reduce el checkpoint original en mxfp8 a aproximadamente 361 GB distribuidos en 9 fragmentos GGUF, pensada para ejecutarse en hosts con menos de 512 GB de RAM de sistema.

El problema que resuelve esta ficha es concreto: hacer viable la inferencia de un modelo de escala billón de parámetros en hardware sin GPUs de gran capacidad, mediante cuantización agresiva a 2,5625 bits por peso en los expertos enrutados (que concentran el 98,3% de los parámetros) manteniendo en mayor precisión las capas críticas para la estabilidad de logits (cabeza de salida en Q6_K, atenciones y expertos compartidos en Q4_K, routers y normas en F32).

La relevancia actual radica en que es una de las primeras cuantizaciones verificadas end-to-end en llama.cpp de un modelo MoE de esta magnitud, con perplejidad medida (3,2706 ± 0,27149 sobre calibration_datav3.txt con caché KV FP16) y con soporte de decodificación especulativa mediante el modelo borrador Ergo-dspark, que eleva el throughput en CPU de 2,0 a 3,2 tokens por segundo. Está orientada a generación de texto y código en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida de ventana deslizante (3:1 SWA de 512 tokens + 16 capas globales) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens (ventana nativa del modelo base); verificado en esta cuantización a 65.536 tokens |
| Tipos de cuantizacion | IQ2_S (expertos enrutados, imatrix), Q6_K (cabeza de salida, imatrix), Q4_K (embeddings, atenciones, expertos compartidos, capa densa 0), F32 (routers, biases, normas, escalas residuales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open Weight License (amazon-ergo-open-weight-license) |
| Formato de pesos | GGUF (9 fragmentos split, 1.149 tensores, ~361 GB / 336,41 GiB) |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados más un experto compartido y 55.000 millones de parámetros activos sobre un total de 1,1 billones. Emplea una atención híbrida con proporción 3:1 entre ventana deslizante de 512 tokens y capas globales (16 capas globales), lo que reduce drásticamente el coste de la caché KV: a 65.536 tokens de contexto con caché FP16 ocupa solo unos 4,3 GiB. El RoPE theta configurado es 1.000.000,0, coherente con el uso de SWA.

Esta cuantización concreta se generó a partir del checkpoint Amazon-FMR/Ergo-mxfp8 (no desde MXFP4, para evitar la doble cuantización) y se calibró con una importance matrix de 764 MiB y 383 entradas de tensor, obtenida de un forward pass completo de 64 capas sobre 65.536 tokens (128 × 512) de calibration_datav3.txt, con perplejidad de calibración de 5,0981 en el modelo fuente. La receta de precisión mixta mantiene los expertos enrutados en IQ2_S (2,5625 bpw, ~346,7 GB), la cabeza de salida en Q6_K (~1,76 GB), embeddings en Q4_K (~1,21 GB), atenciones y expertos compartidos en Q4_K (~10,5 GB) y routers, biases y normas en F32 (~1,1 GB). Incluye metadatos compatibles con upstream (nombre de tensor `ffn_post_shexp_norm.weight`) y requiere un build de llama.cpp con el PR #33485 fusionado en master.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con cadena de pensamiento verificada en vivo.
- Generación de código Python exacta, verificada durante la validación de la cuantización.
- Modelo especializado en coding según los tags del repositorio, con soporte de plantilla de chat Jinja nativa (`--jinja`).
- Capacidad multilingüe limitada al inglés según la model card.
- Ventana de contexto de hasta 1 millón de tokens en el modelo base, con caché KV muy eficiente gracias a la atención híbrida SWA.
- Decodificación especulativa compatible mediante el modelo borrador Ergo-dspark (3,24B parámetros), con tasas de aceptación del 86,7%–90,5% en código.
- Soporte de inferencia en llama.cpp vía llama-cli y llama-server, incluyendo despliegue en CPU multi-socket con numactl.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni function calling.

## Casos de uso

- Generación de código en pipelines de CI/CD: el modelo produce código Python verificado y puede integrarse en flujos de revisión automática o generación de parches, aprovechando su especialización en coding y la plantilla Jinja nativa para formatear prompts de sistema.
- Asistencia a desarrolladores en entornos con RAM abundante y sin GPU: un host con menos de 512 GB de RAM puede servir el modelo con llama-server, ofreciendo un asistente de código local sin dependencia de la nube.
- Procesamiento de repositorios completos: con contexto de hasta 1 millón de tokens en el modelo base y caché KV de solo ~4,3 GiB a 65.536 tokens, es adecuado para tareas de análisis de codebases extensas, resumen de documentación o respuesta a preguntas sobre múltiples ficheros.
- Razonamiento multi-paso con cadena de pensamiento: útil para depuración guiada, explicación de trazas de error o planificación de refactorizaciones, gracias a la coherencia de razonamiento verificada en la release.
- Despliegue en clústeres CPU de bajo coste: con 2,07 t/s en generación y 8,74 t/s en prefill sobre 2× Intel Xeon E5-2690 v3, encaja en entornos batch donde el throughput no es crítico pero sí el coste por token.
- Aceleración con decodificación especulativa: combinando con Ergo-dspark-Q4_K_M se alcanza un +60% de velocidad sin pérdida, adecuado para servir código en producción sobre CPU con latencia aceptable.
- Investigación y evaluación de modelos MoE a gran escala: permite estudiar el comportamiento de un MoE de 1,1T en hardware asequible, con perplejidad reproducible y calibración imatrix documentada.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad (FP16 KV cache) | 3,2706 ± 0,27149 | calibration_datav3.txt, 1.024 tokens, `-c 512 -b 512 -fa on` |
| Perplejidad (q8_0 KV cache) | 4,3449 ± 0,59503 | chunk 1 |
| Perplejidad de calibración (modelo fuente) | 5,0981 | Amazon-FMR/Ergo-mxfp8, 65.536 tokens |
| Prefill (pp512) | 8,74 t/s | 2× Intel Xeon E5-2690 v3, DDR4, dual-NUMA interleaved, `-t 32 --poll 50 -fa on` |
| Generación (tg32) | 2,07 t/s | mismas condiciones |
| Generación con Ergo-dspark-Q4_K_M | 3,2 t/s (+60%) | aceptación 86,7%–90,5% en código, CPU-only |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~361 GB (336,41 GiB) de pesos en RAM de sistema; diseñado para hosts con menos de 512 GB de RAM.
- Caché KV: ~4,3 GiB a 65.536 tokens con FP16, gracias a la atención híbrida SWA; el modelo base soporta hasta 1M de contexto.
- GPU recomendadas: no se documentan en la información disponible; la verificación se realizó íntegramente en CPU.
- Cabe en GPU consumer: no de forma práctica, dado el tamaño de 361 GB; requiere múltiples GPUs de gran capacidad o CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con PR #33485 fusionado; soporta `--jinja`, `-fa on` y decodificación especulativa con `--spec-type draft-dspark`.
- Latencia y throughput estimados: 8,74 t/s en prefill y 2,07 t/s en generación sobre 2× Xeon E5-2690 v3; 3,2 t/s con decodificación especulativa.
- En hosts dual-socket se recomienda `numactl --interleave=all` para repartir los 336 GiB entre ambos controladores de memoria.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de billón de parámetros con cuantización GGUF) con datos de parámetros, contexto, rendimiento y licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Licencia: Amazon Ergo Open Weight License, con posibles restricciones para uso comercial; es necesario revisar el texto completo en el enlace de licencia antes de desplegar en producción.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización IQ2_S a 2,5625 bpw puede degradar la fidelidad en comparación con el checkpoint original en mxfp8, aunque la perplejidad medida (3,2706) es baja.
- Requisito de build específico: necesita llama.cpp con el PR #33485 fusionado en master; builds anteriores no cargarán el modelo.
- Caché KV del modelo borrador: al usar Ergo-dspark es obligatorio pasar `-ctkd bf16 -ctvd bf16`, ya que las proyecciones V de la capa 4 desbordan la caché FP16 por defecto (>65.504).
- Rendimiento en CPU: 2,07 t/s en generación es bajo para aplicaciones interactivas; el uso en producción requiere decodificación especulativa o aceptar latencias altas.
- Hardware: 361 GB de pesos exigen hosts con gran cantidad de RAM; no es viable en estaciones de trabajo convencionales.
- Contexto verificado: aunque el modelo base soporta 1M de tokens, la verificación de esta cuantización se realizó a 65.536 tokens; no se documenta el comportamiento a contextos mayores.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Firworks/Ergo-IQ2_S-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint fuente de la cuantización: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo borrador para decodificación especulativa: https://huggingface.co/Firworks/Ergo-dspark-GGUF
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- PR de llama.cpp con soporte de Ergo: https://github.com/ggml-org/llama.cpp/pull/33485
