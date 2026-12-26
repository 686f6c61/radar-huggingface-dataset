# kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE

## Resumen

Muse Glimmer 1.5 30B NVFP4 FLARE es un paquete de despliegue firmado en producción del checkpoint multimodal `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario kil0rk. No es un modelo nuevo: se trata de un runtime exportado y "firmado" (signed core) para ejecutarse con el motor Flare sobre GPUs Blackwell `gb203` / SM120 (RTX PRO 4500, 32 GiB), con cuantización NVFP4 y decodificación especulativa DFlash2. Incluye la torre de visión multimodal de estilo Pixtral, por lo que acepta entradas de texto e imagen y devuelve texto.

El paquete se distribuye en dos ramas de despliegue: `gb203-tp1` (una GPU) y `gb203-tp2` (dos GPUs con tensor parallelism por PCIe). Ambas sirven contexto de 1.048.576 tokens con concurrencia máxima de 8 peticiones, y emplean una ruta opt-in `--host-vision` que mantiene los pesos de visión en memoria de host en BF16 y los carga por capas de forma transitoria en VRAM para liberar memoria de dispositivo destinada a la caché KV.

Su relevancia es de índole práctica: fijar y verificar una configuración reproducible (core ID, asignaciones de memoria, número de grafos, huella de firma) para servir un modelo de 30B multimodal y cuantizado en hardware de gama profesional con 32 GiB, con métricas de prefill, decodificación y capacidad KV documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de visión Pixtral (windowed vision tower); tamaño exacto de la arquitectura no disponible |
| Parametros totales | 30B (según nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (contrato de servicio W4A16 / W4A4); pesos de visión en BF16 en memoria de host |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | Flare core firmado (`model.safetensors` dentro del payload Flare); no es un export BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (commit `10be8b0abc62ea899ac715f7d9ad29517b203604`), un modelo multimodal de 30B parámetros con torre de visión de estilo Pixtral que acepta `text+image->text`. El paquete FLARE no modifica el modelo en sí: fija el contrato de servicio, el plan de memoria, la configuración de autotuning de kernels (`b12x`, esfuerzo `default` en export), el chunk de prefill de 4.096 tokens y el vocabulario de 202.048 tokens.

Para acelerar la decodificación se emplea un asistente de borrador específico, `Muse-Glimmer-1.5-30B-NVFP4-assistant` (commit `29586efd3008f8df8f0c6fd573ec283e3cd85e43`), con decodificación especulativa DFlash2: anchos `1` y `16`, profundidad `15`, capacidad de tokens `128`, presupuesto de grafos `64` y 98 grafos por rank. La ruta de propuesta usa `shortlist_only=True`, `vocabulary_top_k=64` y `block_proposal_broadcast=True`. En TP2, las colectivas de prefill para capacidades ≥ 1024 usan all-reduce por DMA sobre PCIe (`DmaAllReduce`), mientras que prefill pequeño, visión, decodificación y especulación usan operaciones one-shot.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; pertenecen al modelo base y no se documentan en esta página.

## Capacidades

- Generación de texto e interpretación de imágenes (entrada `text+image->text`, torre de visión Pixtral con ventanas).
- Contexto muy largo: hasta 1.048.576 tokens por petición.
- Concurrencia de hasta 8 peticiones simultáneas.
- Decodificación especulativa DFlash2 con borrador dedicado, orientada a reducir latencia de decodificación.
- Ruta de visión en memoria de host (`--host-vision`) con staging transitorio por capas en VRAM (`3.58 GiB`).
- Cuantización NVFP4 con contrato W4A16/W4A4 para ahorrar VRAM y dejar espacio a la caché KV.
- Capacidad de tool calling: el autor reporta resultados de `tool-eval-bench` v3.2.0 en modo hardmode (97/100 en TP1 y 99/100 en TP2).
- Perfiles de despliegue firmados con huella de verificación del publicador (`kil0rk`).
- Idiomas soportados: no disponibles.

## Casos de uso

- Procesamiento masivo de documentos con imágenes: el contexto de 1.048.576 tokens permite introducir manuales, expedientes o informes completos junto con capturas o diagramas y hacer preguntas sobre el conjunto sin trocear.
- Análisis de capturas de interfaz y pruebas visuales: el autor valida 20 capturas de pantalla locales (Keycloak) en 19,80 s en TP1 y 21,93 s en TP2, lo que lo hace adecuado para pipelines de QA visual y revisión de UI.
- Atención al cliente multimodal: chat multi-turno con contexto largo, hasta 8 conversaciones concurrentes, con soporte de tool calling para consultar sistemas internos.
- Automatización de agentes con herramientas: los resultados de `tool-eval-bench` hardmode (97-99 sobre 100) indican buen comportamiento en selección y encadenamiento de herramientas, útil en agentes multi-paso sobre documentos.
- Extracción de información de facturas, formularios o tickets escaneados: entrada de imagen más contexto textual de normativa o histórico, con salida estructurada.
- Servicio de razonamiento sobre repositorios y documentación técnica con imágenes de diagramas: el contexto de un millón de tokens permite cargar grandes volúmenes de referencia.
- Despliegue en estaciones de trabajo con GPU profesional: el perfil TP1 cabe en una única RTX PRO 4500 de 32 GiB con `memory-limit 31G`, pensado para entornos on-premise donde no se quiere depender de la nube.

## Benchmarks y rendimiento

Métricas publicadas por el autor (medidas en caliente, tras las suites de calidad; `lil-bench` 1.7.1 y `tool-eval-bench` v3.2.0):

| Metrica | gb203-tp1 | gb203-tp2 |
|---|---|---|
| Prefill 32k (tok/s) | 4.207 | 3.493 |
| Prefill 128k (tok/s) | 2.958 | 2.942 |
| Decode C1 a 0 / 64k / 128k (tok/s) | 103,1 / 105,2 / 88,3 | 143,9 / 155,8 / 152,5 |
| Decode C8 a 0 / 64k / 128k (tok/s) | 493,1 / 386,6 / 324,4 | 600,9 / 594,2 / 500,5 |
| `tool-eval-bench` hardmode | 97 / 100 (211 / 218), aviso TC-108 | 99 / 100 (215 / 218) |
| 20 capturas de pantalla (tiempo total) | 19,80 s | 21,93 s |
| Capacidad KV a 31G | 1.589.248 tokens (12.416 páginas) | 6.029.312 tokens (47.104 páginas) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: arquitectura `gb203` / SM120 Blackwell, 32 GiB por tarjeta, 82 SMs (RTX PRO 4500). No compatible con `gb10` (DGX Spark) ni `gb202` (RTX PRO 6000 / RTX 5090).
- TP1 (una GPU): asignación fija de 20,06 GiB en GPU, 3,58 GiB en host, 0 B de peer, 98 grafos. Cabe en una única GPU de 32 GiB con `--memory-limit 31G`.
- TP2 (dos GPUs por PCIe): 11,32 / 11,27 GiB de GPU por rank, 3,58 GiB de host por rank, 0,31 GiB de vistas peer por rank, 98 grafos por rank.
- No cabe en GPUs de consumo (24 GiB o menos) según la configuración documentada; requiere al menos 32 GiB y soporte SM120.
- Motor de despliegue: Flare (`flare run ... --revision gb203-tp1|gb203-tp2`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver la tabla de rendimiento; prefill entre 2.942 y 4.207 tok/s y decodificación entre 88,3 y 600,9 tok/s según concurrencia y longitud de contexto.
- Scripts de ayuda disponibles: `try-gb203-tp1.sh` y `try-gb203-tp2.sh`.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-NVFP4-FLARE (TP1) | Muse-Glimmer-1.5-30B-NVFP4-FLARE (TP2) | Muse-Glimmer-1.5-30B-NVFP4 (base) |
|---|---|---|---|
| Parametros | 30B | 30B | 30B |
| Contexto | 1.048.576 | 1.048.576 | no disponible en esta ficha |
| Hardware | 1 GPU gb203 32 GiB | 2 GPUs gb203 32 GiB | no disponible |
| Decode C1 (0k) | 103,1 tok/s | 143,9 tok/s | no disponible |
| Capacidad KV a 31G | 1.589.248 tokens | 6.029.312 tokens | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | rama `gb203-tp1` | rama `gb203-tp2` | Hugging Face |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete es específico de hardware: solo funciona en `gb203` / SM120; no es intercambiable con cores `gb10` o `gb202`.
- No es un export BF16: mantiene el contrato W4A16/W4A4, por lo que la precisión efectiva depende de la cuantización NVFP4.
- Requiere el runtime Flare y revisar/aceptar el namespace del publicador `kil0rk` en el primer uso; conviene verificar la huella de firma (`a2eb5de80c6502ad49927544c6949c8aefa50f9dccbe87c1d93c2bf1e5d2fd72`).
- En TP2 la primera ejecución de `lil-bench` produjo una medición de 128k no válida (`invalid_exact_repetition`); las cifras publicadas provienen de la segunda ejecución en caliente.
- TP1 muestra un aviso TC-108 en `tool-eval-bench`.
- Las métricas son de ejecución en caliente (warm, post-calidad), no de arranque en frío.
- Riesgos generales del modelo base (sesgos, alucinaciones) no están documentados en la información proporcionada; la licencia Apache-2.0 permite uso comercial sujeto al `USAGE_POLICY.md` del modelo base.
- Idiomas soportados no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Model card de la rama TP1: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE/blob/gb203-tp1/README.md
- Model card de la rama TP2: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE/blob/gb203-tp2/README.md
- Perfil de verificación del publicador: `publisher.json` en el repositorio
- Licencia: `LICENSE` (Apache-2.0) en el repositorio
- Política de uso del modelo base: `USAGE_POLICY.md` en el repositorio
