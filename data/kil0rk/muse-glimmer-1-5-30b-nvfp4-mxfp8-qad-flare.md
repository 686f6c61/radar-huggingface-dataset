# kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE

## Resumen

Muse Glimmer 1.5 30B NVFP4/MXFP8 QAD FLARE es un paquete de despliegue firmado y listo para producción del checkpoint cuantizado QAD `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD`, orientado específicamente a GPU Blackwell de arquitectura `gb203` / SM120 (32 GiB por GPU; probado en RTX PRO 4500 Blackwell). Lo publica el usuario `kil0rk` y contiene "cores" Flare compilados con el runtime Hyperflare, junto con el drafter BF16 DFlash2 de Muse-Glimmer 1.5.

El modelo resuelve un problema muy concreto: servir un modelo multimodal (texto más visión) de alrededor de 30B parámetros con cuantización mixta agresiva (NVFP4 en MLP y embeddings, MXFP8 en atención y visión, FP8 en el LM head) sobre una o dos GPU de 32 GiB, manteniendo ventanas de contexto de hasta 1.048.576 tokens y decodificación especulativa. El repositorio ocupa 132,8 GB y se distribuye en dos revisiones: `gb203-tp1` (una GPU, tensión paralela 1) y `gb203-tp2` (dos GPU, TP2).

Es relevante ahora porque combina tres técnicas poco habituales juntas: destilación con conciencia de cuantización (QAD, 361,60 millones de tokens de destilación), cuantización Blackwell nativa (NVFP4/MXFP8) y especulación DFlash2 con profundidad de borrador 7. La licencia es Apache 2.0, pero el acceso a los pesos firmados y a los términos de uso de Muse Glimmer se gestiona mediante `publisher.json` y la verificación del namespace del publicador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal texto-visión con decodificador de texto y torre de visión; cuantización mixta NVFP4/MXFP8/FP8; decodificación especulativa DFlash2 |
| Parametros totales | 30B (según nombre del checkpoint); desglose por componente no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens de techo de contexto en servicio; capacidad KV de 1.359.872 tokens (TP1) y 5.144.576 tokens (TP2) con límite de memoria de 31 GiB |
| Tipos de cuantizacion | W4A4 NVFP4 (group_size 16) en MLP de 52 capas y token embeddings; MXFP8 (group_size 32) en atención con puerta (q, k, v, gate, o) y bloques del codificador de visión; FP8 per-tensor en lm_head; BF16 en adaptador y proyección de visión, norms y drafter; KV cache FP8 (e4m3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con términos de uso adicionales de Muse Glimmer aceptados en el primer uso) |
| Formato de pesos | `safetensors` (archivo `model.safetensors`) para el runtime Flare; librería `hyperflare` |

Detalles adicionales de despliegue:

| Aspecto | `gb203-tp1` | `gb203-tp2` |
|---|---|---|
| Despliegue | 1 rango, TP1, una GPU | 2 rangos, TP2, un host |
| Core ID | `b756c32545356011…` | `09559f33d6f4cf84…` |
| Asignación fija de dispositivo | 22,07 GiB GPU | 28,8 GiB GPU total (~14,4 GiB por rango) |
| Visión mapeada en host | 3,58 GiB | Ninguna (visión residente en GPU) |
| Techo de contexto en servicio | 1.048.576 tokens | 1.048.576 tokens |
| Capacidad KV (límite 31G) | 1.359.872 tokens (8,5 GiB) | 5.144.576 tokens (32,1 GiB) |
| Concurrencia máxima | 2 peticiones | 4 peticiones |
| Chunk de prefill | 2.048 tokens | 2.048 tokens |
| Especulación | DFlash2, asistente BF16, profundidad de borrador 7, anchos hasta 8, capacidad de 64 tokens, presupuesto de grafos 16 | Igual |
| Grafos | 34 en rango 0 | 39 por rango (78 total) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo multimodal texto-visión de 30B parámetros construido sobre Muse-Glimmer 1.5 (`meta-models/Muse-Glimmer-1.5-30B`, commit `4bc2b405…`). El paquete Flare incluye explícitamente la torre de visión (mapeada en host en TP1, residente en GPU en TP2), el decodificador de texto con 52 capas MLP y atención con puerta, un LM head en FP8, token embeddings en NVFP4 y un drafter DFlash2 en BF16 (`meta-models/Muse-Glimmer-1.5-30B-assistant`, commit `f8417c12…`).

El entrenamiento posterior corresponde a una destilación con conciencia de cuantización (QAD): el checkpoint fuente es `step-00010590`, con 361,60 millones de tokens de destilación, y ocupa 20,39 GB en el repositorio de origen. La receta Flare aplica NVFP4 con `group_size` 16 en proyecciones MLP y embeddings, MXFP8 con `group_size` 32 en las proyecciones de atención y en bloques del codificador de visión, y FP8 por tensor en el LM head. La caché KV usa el formato FP8 `e4m3`; el checkpoint QAD original trae tensores calibrados por capa `self_attn.{k_scale,v_scale}` que la receta Flare todavía no conecta, por lo que los cores usan descale unitario de KV. Esta es la diferencia principal respecto a la configuración de servicio QAD de referencia y debe tenerse en cuenta al evaluar la calidad frente al modelo original.

La innovación operativa más destacable es la integración de DFlash2 como decodificador especulativo con profundidad de borrador 7 y anchos de hasta 8, junto con grafos capturados (34–39 por rango) y chunk de prefill de 2.048 tokens. Todo ello está empaquetado en cores firmados por el publicador (`kil0rk`, huella `a2eb5de8…`) y verificados mediante `publisher.json`.

## Capacidades

- Generación de texto en inglés y otros idiomas: el idioma de los pesos es el del checkpoint base; no se publica lista de idiomas soportados.
- Comprensión de imagen: el pipeline declarado es `image-text-to-text`, con torre de visión activa (en TP1 mapeada en host, en TP2 residente en GPU). Se probó una descripción de captura de pantalla PNG.
- Llamadas a herramientas (`tool calling`): el core parsea respuestas de `tool-call` en formato OpenAI; en las pruebas de humo, `add(2, 3)` se resolvió a `{"a":2,"b":3}`.
- Salida estructurada: admite `response_format: json_schema`.
- Decodificación especulativa DFlash2 con asistente BF16, profundidad 7 y anchos hasta 8.
- Contexto muy largo: techo de 1.048.576 tokens; capacidad KV práctica de 1,36 M (TP1) o 5,14 M (TP2) tokens con 31 GiB.
- Servicio compatible con endpoints `/v1/models` y `/health`, y completado de texto.
- Soporte de `max-concurrency` de 2 (TP1) o 4 (TP2) peticiones simultáneas.
- No se documentan modo de razonamiento explícito, audio ni otras capacidades especiales.

## Casos de uso

- Servicio multimodal de análisis de documentos: el modelo acepta imágenes y texto y las describe, por lo que puede procesar capturas, formularios o páginas escaneadas en un flujo `image-text-to-text` con hasta 1.048.576 tokens de contexto, útil para expedientes largos con figuras intercaladas.
- Atención al cliente con histórico extenso: con una capacidad KV de 1,36 M tokens en TP1 o 5,14 M en TP2, es viable mantener conversaciones multi-turno muy largas con contexto de producto y documentación legal sin truncar; la concurrencia de 2–4 peticiones acota el despliegue a cargas moderadas.
- Automatización de agentes con herramientas: el modelo emite llamadas de función y respuestas JSON conformes a `json_schema`, lo que permite integrarlo en orquestadores que encadenen acciones como consultas a API, cálculo o extracción de campos.
- Generación de código en pipelines internos: el soporte de `tool calling` y salida estructurada facilita integrar el modelo en pasos de CI/CD que invoquen herramientas externas (linters, ejecutores de tests) y consuman resultados en JSON.
- Análisis visual en un servidor de 32 GiB: con `gb203-tp1`, la torre de visión se mapea en host y solo se reservan 22,07 GiB en GPU, lo que permite desplegar visión y texto en una única RTX PRO 4500 Blackwell.
- Despliegue con dos GPU para mayor contexto y concurrencia: `gb203-tp2` eleva la capacidad KV a 5,14 M tokens y la concurrencia a 4, adecuado para lotes de documentos largos o servicio de varios usuarios simultáneos en un host con dos GPU SM120.
- Decodificación de capturas de pantalla en herramientas de soporte técnico: la prueba de humo con un PNG demuestra la capacidad de describir interfaces, aprovechable en asistentes de diagnóstico de incidencias.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones de inferencia (`lil-bench 1.7.1`, perfil standard/1, ejecución en frío post-arranque sobre `pluto`, RTX PRO 4500 Blackwell con límite de 31G):

| Medición | `gb203-tp1` | `gb203-tp2` |
|---|---:|---:|
| Prefill 32k | 5.280 tok/s, TTFT 6,206 s | 3.657 tok/s, TTFT 8,959 s |
| Prefill 128k | 3.358 tok/s, TTFT 39,033 s | 3.028 tok/s, TTFT 43,292 s |
| Decode C1 a ctx 0 | 92,5 tok/s | 153,6 tok/s |
| Decode C1 a ctx 64k | 78,7 tok/s | 136,5 tok/s |
| Decode C1 a ctx 128k | 78,1 tok/s | 150,7 tok/s |
| Capacidad KV | 1.359.872 tokens | 5.144.576 tokens |
| Concurrencia máxima | 2 | 4 |

Notas de la medición: C8/C16 no se midieron porque los cores declaran concurrencia máxima 2 y 4 respectivamente. Los relojes de GPU reportaron `power_capped`; PCIe no mostró replays, errores ni retraining bajo carga.

En calidad de llamadas a herramientas, `tool-eval-bench v3.2.0` en modo hard fue **97/100 en `gb203-tp1` y 95/100 en `gb203-tp2`**, pero sobre el checkpoint anterior `03118052`, no sobre el refresco actual; esos informes de un solo intento se conservan en `reports/` solo como evidencia del checkpoint previo.

No se han publicado resultados de benchmarks de razonamiento o matemáticas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,07 GiB de GPU en `gb203-tp1` más 3,58 GiB de visión mapeada en host; 28,8 GiB totales de GPU (~14,4 GiB por rango) en `gb203-tp2`, sin memoria de host para visión. El límite de memoria efímera referenciado en los comandos de ejecución es de 31G.
- GPU recomendadas: una o dos GPU `gb203` / SM120 Blackwell de 32 GiB; el entorno probado es RTX PRO 4500 Blackwell. No hay datos de uso en A100, H100 u otras arquitecturas.
- ¿Cabe en GPU de consumo? No disponible: no se documenta compatibilidad con RTX 4090 u otras tarjetas de consumo; la compilación está atada a SM120.
- Opciones de despliegue: runtime Flare (`hyperflare`), con `flare run` sobre `model.safetensors`; scripts de ayuda `try-gb203-tp1.sh` y `try-gb203-tp2.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 5.280 tok/s a 32k (TTFT 6,206 s) y decodificación de 92,5 tok/s en TP1; prefill de 3.657 tok/s a 32k (TTFT 8,959 s) y decodificación de 153,6 tok/s en TP2, con C1 a contexto 0.
- Verificación de integridad: `publisher.json` se comprueba en el primer arranque y puede solicitar aceptar el namespace del publicador y los términos de licencia.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar con alternativas de la misma categoría (tamaño o tarea). El único punto de referencia explícito en la información disponible es el checkpoint QAD sin empaquetar y la configuración de servicio QAD de referencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4/MXFP8 QAD FLARE | 30B (según nombre) | 1.048.576 tokens de techo en servicio | Prefill 5.280 tok/s a 32k, decode 92,5 tok/s (TP1) | Apache 2.0 | Repositorio HF con dos revisiones, 27 descargas, 2 likes (2026-12-31) |
| `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD` (checkpoint base) | 30B | no disponible | no disponible | Apache 2.0 (heredada del repositorio) | Repositorio HF referenciado |
| Otras alternativas de 30B multimodal con cuantización Blackwell | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diferencia de configuración KV: los cores Flare usan descale unitario de KV y no conectan los tensores calibrados `self_attn.{k_scale,v_scale}` presentes en el checkpoint QAD. La calidad numérica del servicio puede diferir del modelo de referencia.
- Idoneidad de hardware muy estrecha: solo se ha probado en `gb203` / SM120 con 32 GiB (RTX PRO 4500 Blackwell); no consta soporte para otras arquitecturas de GPU.
- Concurrencia baja: máximo 2 peticiones en TP1 y 4 en TP2, lo que limita el uso como servicio multiusuario de alto tráfico.
- Las puntuaciones de `tool-eval-bench` (97/100 y 95/100) corresponden al checkpoint anterior `03118052` y son medidas de un único intento; el checkpoint actual no se ha vuelto a evaluar con esa prueba.
- La ventana anunciada de 1.048.576 tokens es un techo de servicio, no una garantía de calidad de razonamiento a esa longitud; la capacidad KV real depende de la configuración aplicada en el arranque.
- Idiomas soportados no documentados; el modelo se ha construido sobre un checkpoint base cuyo alcance lingüístico no se especifica.
- La licencia Apache 2.0 convive con términos de uso de Muse Glimmer que el runtime exige aceptar en el primer uso, y con la verificación del namespace del publicador `kil0rk`; conviene revisar esas condiciones antes de un despliegue comercial.
- Riesgo de alucinación inherente a la generación autoregresiva con cuantización mixta agresiva; no se publican evaluaciones de fiabilidad ni de sesgos.
- El repositorio pesa 132,8 GB por incluir ambas revisiones y los artefactos de grafos; la descarga y verificación de firma requieren planificación de almacenamiento y ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE
- Revisión TP1: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE/tree/gb203-tp1
- Revisión TP2: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE/tree/gb203-tp2
- Checkpoint QAD de origen: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Modelo base referenciado en la model card: `meta-models/Muse-Glimmer-1.5-30B` (commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- Asistente DFlash2 referenciado en la model card: `meta-models/Muse-Glimmer-1.5-30B-assistant` (commit `f8417c127ef82fd30337acd210ea2a89c9f9f65c`)
- Informes de rendimiento y calidad: carpeta `reports/` del repositorio
