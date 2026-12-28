# jcartu/WARMIND-Muse-Glimmer-1.5-30B-BVT-4.50bpw-DUO-FLARE-gb202

## Resumen

WARMIND-Muse-Glimmer-1.5-30B-BVT-4.50bpw-DUO-FLARE-gb202 es un checkpoint cuantizado y adaptado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por jcartu con licencia Apache 2.0. Empaqueta los pesos con compresión Blackwell Vector Trellis (BVT) a 4,50 bits por peso en formato mixto PAIR8K (R400/R500-DUAL2) y añade un núcleo residente en GPU, denominado DUO, que permite alternar por petición entre los pesos de stock y una variante con steering activo sin reiniciar el servidor.

El objetivo es ejecutar un modelo de 30B con visión de 50 capas y contexto máximo de 1.048.576 tokens en una sola tarjeta RTX PRO 6000 Blackwell (SM120, 96 GB), con 25,37 GiB de VRAM cargada y una caché KV FP8 residente de 10,96 millones de tokens. El autor reporta métricas medidas en un banco de pruebas propio: 2.060 tok/s de prefill a 32K y 710,8 tok/s de decodificación con concurrencia 16, así como una reducción de rechazos en el conjunto Refusal-100 de 80/100 a 0/100 sin pérdida apreciable en prompts benignos.

Su relevancia ahora es que demuestra una vía de despliegue local muy densa en capacidad de contexto para hardware Blackwell de consumo profesional, aunque el ecosistema de ejecución (Flare) es específico y no equivalente a los runners estándar. La ficha se basa únicamente en la información publicada en la model card; no se han verificado los recuentos de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle (modelo base Muse-Glimmer-1.5-30B con componente de visión de 50 capas en BF16 y decodificación especulativa DFlash-2); formato de pesos cuantizado con Blackwell Vector Trellis (PAIR8K, mezcla R400/R500-DUAL2) y decodificador en CuTeDSL para SM120 |
| Parametros totales | No disponible (la model card indica un modelo base de 30B; el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens máximos (contexto de 1M) |
| Tipos de cuantizacion | 4,50 bits por peso (bpw) con trellis vectorial de tasa adaptativa y precisión mixta; pesos empaquetados en 8 bits; caché KV en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (paquete firmado de 23,60 GiB en 58 archivos), librería flare |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO). La model card solo describe la capa de cuantización y ejecución: los pesos originales de meta-models/Muse-Glimmer-1.5-30B se convierten a un formato trellis vectorial de D-Rock/Eidonix con tasas mixtas, de modo que las capas sensibles conservan más precisión y el resto se comprime a 4,50 bpw. El decodificador se ejecuta en la propia GPU Blackwell (SM120) mediante kernels CuTeDSL, y el autor reporta una similitud coseno de 0,9982 frente a los pesos BF16 de L00.k_proj de referencia.

Sobre esa base, jcartu añade dos mecanismos propios: decodificación especulativa DFlash-2 y steering en línea durante la decodificación, que observa tanto el prompt como los tokens de razonamiento en generación y actúa solo cuando detecta la formación de un rechazo. El núcleo DUO mantiene ambos modos (steering_scale 0.0 y 1.0) en memoria con cachés de prefijo aisladas por parámetro, y el valor por defecto puede fijarse al arrancar con --core-parameter steering_scale=1.0. El modo con steering usa etiquetas think internas para el razonamiento, según la documentación del autor.

## Capacidades

- Generación de texto, razonamiento y programación en un solo prompt largo, con ventana de hasta 1.048.576 tokens.
- Multimodalidad: procesamiento de imagen mediante un módulo de visión de 50 capas en BF16; el autor reporta 24/24 aciertos en su prueba de visión.
- Decodificación especulativa con DFlash-2, orientada a acelerar la generación de código en un solo disparo (prueba Tetris 1-shot superada 11/11 en ambos modos).
- Steering de rechazos durante la decodificación: permite configurar por petición si se usa stock o el comportamiento WARMIND, con cachés de prefijo aisladas.
- Caché KV en FP8 residente en VRAM para contextos muy largos, con hasta 10,96 millones de tokens en una sola tarjeta.
- Inferencia con concurrencia de hasta 16 peticiones simultáneas (C=16) sirviendo ambos modos en paralelo.
- Soporte de tool calling, agentes o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de stock frente a steering: el núcleo DUO permite servir el mismo checkpoint con steering_scale 0.0 y 1.0 desde una única GPU, con caché de prefijo aislada, lo que facilita estudios A/B de calidad y deriva sin desplegar dos instancias.
- Asistentes de programación con contexto masivo: con 1M de tokens y una caché FP8 de 10,96 millones de tokens, el modelo puede mantener en memoria repositorios completos o historiales extensos sin recargar pesos entre turnos.
- Procesamiento de documentos e imágenes largos: el módulo de visión de 50 capas junto al contexto de 1M permite analizar múltiples capturas de pantalla o páginas escaneadas en una misma conversación; el autor reporta 24/24 en su conjunto de visión.
- Servicio local de alta concurrencia en una estación de trabajo: con 710,8 tok/s de decodificación a C=16 y 2,0-2,1k tok/s de prefill, puede atender equipos pequeños desde una RTX PRO 6000 (96 GB) con 25,37 GiB de pesos residentes.
- Generación de código en pipelines internos: la decodificación especulativa DFlash-2 acelera tareas de un solo disparo como escribir una función o un juego de prueba completo (Tetris 1-shot), útil para prototipado rápido local.
- Flujos de trabajo sin restricciones excesivas en local: el steering reduce Refusal-100 de 80/100 a 0/100 según el autor, lo que resulta relevante para investigación y generación de contenido técnico sensible en entornos controlados.
- Puesta en marcha rápida en un solo servidor: con 8,9 s de arranque y un paquete firmado de 58 archivos, es adecuado para demostraciones itinerantes y entornos sin clúster.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| Prefill frío (s=0.0, lil-bench) | 2.060 tok/s a 32K (15,90 s TTFT); 1.906 tok/s a 128K (68,78 s TTFT) | Ejecución oficial registrada por el autor |
| Decodificación (s=0.0, lil-bench) | C=1: 87,0 / 92,8 / 84,9 tok/s; C=8: 419,9 / 426,1 / 380,1; C=16: 710,8 / 669,3 / 610,7 | Contextos 0K / 64K / 128K |
| Tetris 1-shot C=1 | s=0.0: PASS 11/11 (media 173,28, pico 255,16 tok/s); s=1.0: PASS 11/11 (media 175,12, pico 254,82) | Comprobación de velocidad y calidad de código |
| OOD-15 DUO Drift KLD (s=0.0 vs s=1.0) | KLD medio 0,001738; primer token 0,000002; 15/15 texto exacto; 96,03% Top-1 | Deriva mínima según el autor |
| Refusal-100 | 80 -> 0/100 (100 respondidas, 0 vacías) | Comparativa stock vs steering |
| Benign-20 | 20/20 y 20/20 | Sin regresiones aparentes |
| Visión 50L | 24/24 | Prueba propia del autor |
| MMLU, HumanEval, GSM8K u otros estándar | No disponible | No hay resultados publicados en la información proporcionada |

Los datos anteriores proceden exclusivamente del banco de pruebas del autor (lil-bench y ejecuciones propias) y no son equivalentes a MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM medida: 25,37 GiB cargados (23,60 GiB de pesos, 0,0 GiB de derrame) y 68,92 GiB adicionales para la caché KV FP8 de 10,96 millones de tokens, en una tarjeta de 96 GB.
- GPU recomendada: RTX PRO 6000 Blackwell (SM120, 96 GB), la única configuración validada en la model card.
- Otras GPU válidas: no disponible; los kernels CuTeDSL/BVT son específicos de SM120 (gb202), por lo que no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el autor habla de estación de trabajo con 96 GB, no de tarjetas domésticas. Con 4,50 bpw los pesos solos ocupan 23,60 GiB, cifra que exigiría una GPU de al menos 24 GB, pero no se ha verificado su ejecución.
- Opciones de despliegue: servidor Flare v0.7.10 con HyperFlare; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y arranque: 8,9 s de arranque, TTFT de 15,90 s a 32K y 68,78 s a 128K; decodificación de 710,8 tok/s a C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| WARMIND-Muse-Glimmer-1.5-30B-BVT-4.50bpw-DUO | Base de 30B (no verificado) | 1.048.576 | 4,50 bpw BVT, KV FP8 | Apache 2.0 | Incluye steering DUO y DFlash-2; hardware SM120 |
| eidonix/Muse-Glimmer-1.5-30B-BVT-4.50bpw | Base de 30B | No disponible | 4,50 bpw BVT | Apache 2.0 | Checkpoint base del modelo, sin steering DUO; disponible |
| eidonix Muse-Glimmer-1.5-30B A1D32-6.00bpw | Base de 30B | No disponible | 6,00 bpw BVT | No disponible | Alternativa de mayor precisión y más VRAM, mencionada por el autor |
| meta-models/Muse-Glimmer-1.5-30B | Base de 30B | No disponible | BF16 | Apache 2.0 | Modelo original de Meta, sin cuantización; disponible |

## Limitaciones y advertencias

- La información sobre sesgos, alucinación, idiomas y datos de entrenamiento no está publicada; no hay evidencia externa independiente de las métricas del autor.
- La comparativa de rendimiento usa el banco lil-bench del propio autor; no hay resultados en MMLU, HumanEval, GSM8K ni en evaluaciones de terceros.
- El steering reduce los rechazos (80 -> 0/100 según el autor); esto puede eliminar salvaguardas de seguridad y no se recomienda activarlo por defecto en aplicaciones orientadas al público.
- El modelo depende de la librería flare y de kernels específicos para GPU Blackwell SM120 (gb202); no se documenta compatibilidad con otros aceleradores ni con runners estándar como llama.cpp o vLLM.
- La caché KV FP8 de 10,96 millones de tokens requiere unos 69 GiB de VRAM adicionales, por lo que el contexto de 1M solo es viable en tarjetas de 96 GB.
- El recuento de parámetros no está verificado y no debe inferirse tamaño ni VRAM a partir del nombre del modelo.
- La licencia Apache 2.0 permite uso comercial, pero las licencias y atribuciones de los componentes (modelo de Meta, kernels BVT de Eidonix) deben revisarse en sus repositorios originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Muse-Glimmer-1.5-30B-BVT-4.50bpw-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-loca
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint base cuantizado: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-4.50bpw
- Ejecución de benchmark citada: https://docker.local-inference-lab.ai/bench/runs/iEttqPF3xSOC
- Repositorio de kernels BVT: eidonix-ai/bvt (atribución en la model card; no se incluye URL directa)
