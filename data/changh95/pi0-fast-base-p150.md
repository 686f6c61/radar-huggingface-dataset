# changh95/pi0-fast-base-p150

## Resumen

pi0-fast-base-p150 es un paquete de despliegue del modelo Pi-0-FAST (una política de visión-lenguaje-acción para robótica) portado a hardware Tenstorrent Blackhole mediante megakernels persistentes escritos con `ttnn.generic_op` y trazas de Metal. Lo publica el usuario changh95 dentro de su proyecto de port tt-lerobot, y no contiene pesos propios: en tiempo de ejecución descarga los pesos de `lerobot/pi0fast-base` desde Hugging Face Hub.

El modelo subyacente combina un codificador visual SigLIP-SO400M de 27 capas con un backbone de lenguaje PaliGemma-2B de 18 capas y un decodificador autorregresivo Gemma-2B con tokenizador FAST, orientado a generar acciones robóticas discretizadas a partir de imágenes de cámara, estado propioceptivo y un prompt textual. El paquete está optimizado para ejecutar el ciclo completo (visión, prefill y decodificación) en un único chip Blackhole con una rejilla escalable de 11×10 workers.

Su relevancia actual reside en que demuestra inferencia de políticas VLA de 2B de parámetros en silicio Tenstorrent con latencias de extremo a extremo de ~190 ms en bucle cerrado y una tasa de éxito del 95% (19/20) en el benchmark LIBERO-Spatial simulado en MuJoCo. El repositorio ocupa 1,0 GB y se publica bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: codificador visual SigLIP-SO400M (27 capas, ancho 1152) + proyector multimodal + PaliGemma-2B (18 capas) + decodificador autorregresivo Gemma-2B con tokenizador FAST |
| Parametros totales | No disponible de forma explícita; el componente de lenguaje es Gemma-2B (2B) y el visual SigLIP-SO400M (400M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Prefill por buckets de prompt de 32, 64, 128 o 224 tokens; hasta 256 tokens de decodificación (8 tiles de 32); `cur_pos` hasta 1279 |
| Tipos de cuantizacion | Intermedios `bfp8` en visión, cachés K/V en `bfp8`; fidelidad matemática configurable HiFi2/HiFi3; salida LM head en `bf16` HiFi4 |
| Idiomas soportados | No disponible (el modelo está orientado a instrucciones robóticas en inglés, no se declara soporte multilingüe) |
| Licencia | Gemma |
| Formato de pesos | No se incluyen pesos en el repo; se descargan de `lerobot/pi0fast-base` en tiempo de ejecución. El paquete distribuye kernels compilados (trazas Metal/ttnn) y una imagen OCI |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema Pi-0-FAST: un codificador visual SigLIP-SO400M de 27 capas con anchura 1152 procesa hasta tres cámaras de 224×224 RGB, cuyas características se proyectan al espacio del modelo de lenguaje PaliGemma-2B (18 capas, D_T=64, H_Q=8, H_KV=1, DH_T=8, MLP_T=512). El prompt (texto más estado propioceptivo discretizado) se procesa en prefill junto con la visión, y un decodificador Gemma-2B autorregresivo genera tokens FAST que representan la acción robótica, terminando al emitir el token EOS `|`.

El port a Blackhole introduce innovaciones de despliegue más que de entrenamiento: megakernels persistentes sin barreras globales, capturados en una única traza de Metal que incluye VISION, PREFIX y FAST_DECODE; topología dinámica de una columna por banco de DRAM con 428,7 GB/s sostenidos; streaming continuo de pesos `bfp8` con profundidad 8 mediante `trid`; solapamiento de RMSNorm y prefetch `pre_kv` en L1; y un LM head `FastVocabLMHead` en `bf16` HiFi4 con argmax greedy IEEE-754 en dispositivo. Las cachés K/V de las 18 capas (unos 78 KB por core) se escriben directamente en L1 permanente. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF/DPO del modelo base.

## Capacidades

- Generación de acciones robóticas discretizadas a partir de observaciones visuales (hasta 3 cámaras de 224×224) y estado propioceptivo.
- Codificación visual con SigLIP-SO400M y proyección multimodal a un backbone de lenguaje de 2B parámetros.
- Decodificación autorregresiva con tokenizador FAST, con salida temprana al detectar el token EOS `|`.
- Prefill de prompts de texto en buckets de 32, 64, 128 y 224 tokens, con selección automática del bucket más pequeño que encaje.
- Inferencia greedy determinista (temperatura 0.0) o muestreo con temperatura > 0.0.
- Servicio HTTP (`POST /predict`) con parámetros en tiempo de ejecución: imágenes, prompt, tokens, state, prompt_bucket, max_decoding_steps y temperature.
- Ejecución en un único chip Tenstorrent Blackhole (p150 / QuietBox 2 p300c) con rejilla escalable de 11×10 workers.

## Casos de uso

- Evaluación de políticas VLA en simulación robótica: el paquete está preparado para ejecutar bucle cerrado sobre MuJoCo LIBERO-Spatial con latencia mediana de 188,50 ms por llamada, lo que permite replicar experimentos de robótica de manipulación sin GPU convencional.
- Despliegue de control robótico en el borde sobre hardware Tenstorrent: la inferencia completa (visión, prefill y 35 tokens de acción) cabe en un chip Blackhole, útil para robots de manipulación con requisitos de consumo y espacio reducidos.
- Integración en pipelines de investigación en robótica: el servicio HTTP `POST /predict` con parámetros de runtime permite conectar políticas Pi-0-FAST a entornos de simulación o a un bucle de control real sin recompilar kernels.
- Prototipado de políticas multimodales cámara-estado-acción: la entrada de hasta 3 cámaras más un vector propioceptivo discretizado cubre configuraciones típicas de brazos robóticos con varias vistas.
- Benchmarking de compiladores y megakernels en Tenstorrent: las trazas Metal persistentes y las métricas de latencia por preset (`c2_l32` a `c2_l224`) sirven para comparar estrategias de partición tensix frente a ethernet.
- Inferencia determinista reproducible: la decodificación greedy con argmax IEEE-754 y salida temprana facilita la evaluación repetible de políticas en entornos de test.
- Servicio contenedorizado en infraestructura de laboratorio: la imagen OCI `tt-model/pi0-fast-base-p150:d074ebdbe12c` con smoke test en silicio (arranque en frío + captura de traza en 71,12 s) simplifica el despliegue reproducible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LIBERO-Spatial (MuJoCo, bucle cerrado) | 19/20 (95,0%), IC Wilson 95% [76,4%, 99,1%] |
| Latencia política mediana | 188,50 ms (p10 149,04 ms, p90 227,43 ms; 245 llamadas) |
| Latencia E2E mediana | 190,26 ms (p10 151,14 ms, p90 229,59 ms) |
| VISION+PREFIX prefill (prompt 32) | 20,50 ms (mediana; p10 20,43 / p90 20,59) |
| VISION+PREFIX prefill (prompt 224) | 22,06 ms (mediana; p10 21,96 / p90 22,18) |
| FAST_DECODE por token | 4,93–4,94 ms |
| Chunk completo de 35 tokens | 188,47 ms (prompt 32) a 189,39 ms (prompt 224) |
| Ancho de banda de DRAM sostenido | 428,7 GB/s |
| Smoke test OCI en silicio | 71,12 s arranque en frío + captura; 489,29 ms en dispositivo (496,98 ms HTTP RTT) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo está orientado a robótica. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el destino es memoria DRAM y L1 de Tenstorrent Blackhole.
- Hardware objetivo: chip Tenstorrent Blackhole p150 / QuietBox 2 p300c, con rejilla escalable 11×10 (perfil `tensix`) o 12×10 (perfil `eth`, no escalable).
- No está destinado a GPU convencional (A100, H100, RTX 4090); no se reporta soporte para CUDA en este paquete.
- Memoria en dispositivo: cachés K/V de 18 capas en L1 a ~78 KB por core.
- Opciones de despliegue: contenedor OCI (`tt-model/pi0-fast-base-p150:d074ebdbe12c`), gestionado vía tt-model-manager, con API HTTP `/predict`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 20,50–22,06 ms según bucket; decodificación de 4,93–4,94 ms por token; chunk de 35 tokens en 188,47–189,39 ms; DRAM sostenido a 428,7 GB/s.
- Almacenamiento: repositorio de 1,0 GB; los pesos se descargan aparte desde `lerobot/pi0fast-base`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0-fast-base-p150 (este) | SigLIP-SO400M + Gemma-2B | Prefill 32–224 tokens; 256 tokens de decodificación | LIBERO-Spatial 95,0%; 188,5 ms por chunk de 35 tokens en Blackhole | Gemma | Hugging Face (repo del port) + imagen OCI |
| lerobot/pi0fast-base | No disponible | No disponible | No disponible en esta ficha | Gemma (según el port) | Hugging Face |
| lerobot/pi0fast-libero | No disponible | No disponible | Pesos usados en la demo de 19/20 en LIBERO-Spatial | No disponible | Hugging Face |
| Pi-0-FAST (arXiv:2501.09747) | No disponible | No disponible | No disponible en esta ficha | No disponible | Paper |
| Alternativas VLA (OpenVLA, Octo, etc.) | No disponible | No disponible | No disponible en esta ficha | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica fiable con otros modelos VLA.

## Limitaciones y advertencias

- Los pesos no están incluidos en el repositorio: es imprescindible descargarlos de `lerobot/pi0fast-base` en tiempo de ejecución, con acceso a Hugging Face Hub.
- El paquete está compilado para hardware Tenstorrent Blackhole específico (p150 / p300c); los parámetros marcados como compilados (número de cámaras, perfil de dispatch, geometría del modelo, número máximo de tiles de decodificación, fidelidad matemática) exigen recompilar la traza para cambiarlos.
- La longitud de prompt está acotada a 1–223 tokens reales más BOS, con buckets fijos de 32/64/128/224; prompts más largos no son soportados.
- La decodificación está limitada a 256 tokens (`MAX_DECODE_TILES=8`), con 96 pasos por defecto y parada temprana en `|`.
- El perfil `eth` (12×10) no es escalable; el escalado requiere el perfil `tensix` (11×10).
- Licencia Gemma: su uso comercial está sujeto a los términos de la licencia Gemma, que imponen restricciones y obligaciones de uso aceptable; conviene revisarlos antes de desplegar en producción.
- No se declara soporte multilingüe ni idiomas soportados; las instrucciones en lenguaje natural están pensadas para inglés.
- Al ser una política entrenada para robótica, no debe usarse como modelo de lenguaje general; el riesgo de alucinación en texto libre no está evaluado.
- Los resultados reportados (95% en LIBERO-Spatial) corresponden a simulación MuJoCo, no a robots físicos; la transferencia a hardware real no está demostrada.
- El número de descargas y likes es 0 en el momento de la consulta y el repositorio es de un autor individual; no hay evidencia de mantenimiento a largo plazo ni de soporte comunitario.
- Las pruebas de silicio se limitan a un smoke test (71,12 s de arranque en frío, 489,29 ms en dispositivo); no se reportan pruebas de estrés prolongadas ni de estabilidad térmica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/pi0-fast-base-p150
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Pesos de la demo LIBERO: https://huggingface.co/lerobot/pi0fast-libero
- Paper Pi-0-FAST: https://arxiv.org/abs/2501.09747
- Port tt-lerobot: https://github.com/changh95/tt-lerobot
- Vídeo de la demo LIBERO-Spatial: https://huggingface.co/changh95/pi0-fast-base-p150/resolve/main/demo/pi0_fast_libero_spatial.mp4
- Manifiesto de la demo: https://huggingface.co/changh95/pi0-fast-base-p150/blob/main/demo/manifest.json
- README de la demo: https://huggingface.co/changh95/pi0-fast-base-p150/blob/main/demo/README.md
- Resultado del smoke test: https://huggingface.co/changh95/pi0-fast-base-p150/blob/main/smoke_result.json
- Manifiesto de kernels: https://huggingface.co/changh95/pi0-fast-base-p150/blob/main/tt_kernel_manifest.json
