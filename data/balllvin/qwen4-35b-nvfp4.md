# balllvin/Qwen4-35B-NVFP4

## Resumen

`Qwen4-35B-NVFP4` es una cuantización NVFP4 (W4A16, formato E2M1 con `group_size=16`) del modelo MoE `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, publicada por el usuario `balllvin`. El modelo base es un Mixture of Experts de 35.000 millones de parámetros totales con 3.000 millones activos, derivado a su vez de la familia Qwen4 y con la capa de rechazo suprimida (variante "abliterated"). La cuantización se ha realizado con un proceso de 3 pasadas de STE-NVFP4 QAD pensado para Macs Apple Silicon con memoria ajustada y para GPUs NVIDIA Blackwell (SM100/SM120).

El repositorio distribuye los pesos cuantizados junto con dos complementos opcionales: adaptadores LoRA PEFT/MLX (`BS v2.2`, 6,88 M de parámetros) orientados a tool calling multi-turno, fondo de pantalla virtual y subagentes en paralelo, y un drafter especulativo `dflash2-BS-r4`. El paquete completo ocupa 44,0 GB en disco (43,1 GB solo pesos) y ronda los 20,5 GiB de RAM residente cuando se hace streaming de la tabla PLE desde SSD.

Su relevancia radica en que permite ejecutar un MoE de 35B con ventanas de contexto de 256K, 512K y hasta 1M tokens en hardware de consumo o estaciones de trabajo modestas, gracias a una caché KV en NVFP4 que reduce el consumo de memoria entre 1,7x y 3,3x frente a INT8/FP8 y BF16 respectivamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con capas DeltaNet de estado fijo y tabla PLE (Per-Layer Embeddings) con streaming desde SSD |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 1M tokens (1.048K); configuraciones documentadas para 256K, 512K y 1M |
| Tipos de cuantización | NVFP4 W4A16 (`E2M1`, `group_size=16`, `ws2` ligado), 4-bit; caché KV en NVFP4, INT8/FP8 o BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`); adaptadores PEFT y MLX opcionales; drafter `dflash2` incluido |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de tipo `qwen4_moe` con 35B parámetros totales y 3B activos por token. Incorpora capas DeltaNet, cuyo estado es fijo e independiente de la longitud de contexto, lo que evita que el coste de memoria de esas capas crezca con la ventana. También emplea una tabla PLE (Per-Layer Embeddings) que el runtime `qwen4-mac` puede transmitir por streaming desde SSD en lugar de mantenerla residente en RAM, lo que permite reducir el footprint en memoria a unos 20,5 GiB con `--ple-memory 2G`.

La cuantización se ha realizado con 3 pasadas de STE-NVFP4 QAD (Quantization-Aware Distillation), sin fallbacks a BF16 en las capas FFN, y con `ws2` ligado. El modelo base `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` es una variante "abliterated" que suprime la capa de rechazo del modelo original. El repositorio incluye además un drafter especulativo `dflash2-BS-r4` para decodificación especulativa y adaptadores LoRA `BS v2.2` (6,88 M de parámetros) entrenados para tool calling multi-turno, fondo de pantalla virtual y subagentes en paralelo. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés.
- Capacidad de visión: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto.
- Tool calling y function calling multi-turno, reforzado por el adaptador opcional `BS v2.2`.
- Soporte de agentes y razonamiento multi-paso, con rúbricas específicas para routing de agentes y subagentes en paralelo.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de razonamiento con dos niveles de esfuerzo (`high` y `low`), evaluado en los benchmarks.
- Decodificación especulativa mediante el drafter `dflash2-BS-r4` incluido.
- Capa de rechazo suprimida (variante abliterated): la tasa de rechazo medida es 0/40 en 40 prompts de seguridad.
- Soporte de multi-LoRA routing mediante `--lora-adapters` en el runtime `qwen4-mac`.
- Capacidades de pantalla virtual y subagentes en paralelo mediante el adaptador `BS v2.2`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K–1M tokens, lo que permite mantener historiales largos, documentos de referencia y estado de la conversación sin truncar. La caché KV en NVFP4 mantiene el consumo de memoria en 1,56 GiB a 256K y 6,25 GiB a 1M.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD. En tareas de código y terminal held-out alcanza un 61,6% de `pass@1` en modo base y un 84,8% con el adaptador `BS v2` en esfuerzo alto.
- Agentes autónomos de terminal: el modelo está evaluado específicamente en tareas de terminal (UltraTerminal-Hard dev75, con 29,3% en base y hasta 33,3% con el adaptador), por lo que es adecuado para agentes que ejecutan comandos y manipulan el sistema de archivos.
- Routing multi-agente y subagentes en paralelo: el adaptador `BS v2.2` está entrenado para routing de agentes y subagentes paralelos, con una calidad `BSD-1.0-Flash` de 2,65 y eficiencia de 3,22 en la suite de 6 categorías.
- Asistentes con entrada de imagen: al ser un modelo `image-text-to-text`, puede procesar capturas de pantalla o imágenes junto con texto, útil para agentes que interpretan interfaces gráficas.
- Despliegue en estaciones de trabajo Apple Silicon: con streaming de PLE desde SSD y cuantización NVFP4, el modelo cabe en Macs de 32–48 GB de RAM, lo que permite ejecutar un MoE de 35B en hardware de consumo profesional.
- Evaluación de seguridad y red teaming: al ser una variante abliterated con tasa de rechazo 0/40, es útil para investigar comportamiento de modelos sin capa de rechazo en entornos controlados.
- Procesamiento de documentos largos en inglés: la ventana de hasta 1M tokens con caché KV NVFP4 (6,25 GiB) permite analizar contratos, informes o bases de código extensas en una sola pasada.

## Benchmarks y rendimiento

Evaluado en 46 tareas held-out de código y terminal (esfuerzo `high` y `low`) y en UltraTerminal-Hard (`dev75`), comparando la release cuantizada base contra el adaptador PEFT `BS v2` opcional:

| Métrica | Base | Base + adaptador `BS v2` |
|---|---:|---:|
| Held-out `pass@1` (esfuerzo `high`, 46 tareas) | 61,6% | 84,8% (+23,2 pp) |
| Held-out `pass@1` (esfuerzo `low`, 46 tareas) | 61,6% | 82,6% (+21,0 pp) |
| UltraTerminal `pass@1` (`high`, 18 tareas) | 20,4% | 77,8% (3,8x, 2.829 tok med) |
| Trabajo en equipo multi-agente `pass@1` (`high`/`low`) | 46,3% | 79,2% |
| UltraTerminal-Hard `dev75` (`high`/`low`) | 29,3% / 29,3% | 33,3% / 30,7% |
| Calidad de trayectoria (`BSD-1.0-Flash`, 0-4, sealed/`dev75`) | 2,64 / 1,57 | 3,20 / 1,98 |
| Tasa de rechazo (40 prompts de seguridad / gate 20 prompts `BS v2.2`) | 0/40 (0,0%) | 0/20 (0,0%, `v2.2`) |
| Calidad/eficiencia pantalla + subagente paralelo (`BSD-1.0-Flash`, suite 6 cat.) | 2,44 / 3,07 (`v2`) | 2,65 / 3,22 (3,3x menor prob. de bucle) |
| Coincidencia BF16 largo horizonte (72 sondas / turnos 101-200+) | 96,79% (PTQ) | 97,57% / 98,70% (`KL=0,0387`, 99,83% top-5) |

Benchmark A/B de PLE en BF16 nativo frente a FP8 PLE en Apple M5 Pro (`--weights fast`, `--ple-memory 512M`, DFlash2), suite Hard v2 de 64 tareas:

| Métrica | FP8 PLE | BF16 PLE nativo | Delta |
|---|---:|---:|---:|
| RAM residente | línea base | +4,69 MiB | 25 GiB totales |
| Almacenamiento SSD incremental (shards PLE) | línea base | +42 GiB | tablas BF16 sin cuantizar |
| Rúbrica media Hard v2 (64 tareas) | 0,6296 | 0,6319 | +0,0023 (plano) |
| Strict Pass Hard v2 (64 tareas) | 21/64 (32,8%) | 19/64 (29,7%) | -2 (+5 victorias / -7 regresiones) |
| Wall clock suite 64 tareas | 449,5 s | 541,4 s | +20,4% |
| Velocidad de decodificación (DFlash2) | 128,6–132,3 tok/s | 128,6–132,3 tok/s | plano |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 20,5 GiB de RAM base más la caché KV. Con caché KV NVFP4: 22,1 GiB a 256K, 23,6 GiB a 512K y 26,8 GiB a 1M. Con INT8/FP8 KV: 23,2 / 25,8 / 31,1 GiB. Con BF16 KV: 25,7 / 30,8 / 41,1 GiB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) con 48 GB o más; en Apple Silicon, Mac con 32–48 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 5090 (Blackwell, 32 GB) con cuantización NVFP4 y caché KV NVFP4 para contextos de hasta 256K; en GPUs no Blackwell no se recomienda el formato NVFP4.
- Opciones de despliegue: runtime `Balllvin/qwen4-mac` (comando `splash serve`, soporte de multi-LoRA y drafter `dflash2`), `transformers` (librería declarada), adaptadores PEFT y MLX. No se documentan en la información disponible despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 128,6–132,3 tok/s de decodificación con el drafter `dflash2` en Apple M5 Pro; 449,5 s de wall clock para una suite de 64 tareas con FP8 PLE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `balllvin/Qwen4-35B-NVFP4` | 35B totales / 3B activos | Hasta 1M | `pass@1` 61,6% base, 84,8% con adaptador `BS v2` en 46 tareas held-out | Apache 2.0 | Hugging Face (343 descargas, 2 likes) |
| `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| `Qwen4-35B` (familia original) | 35B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación directa con el modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`en`); no hay evidencia de capacidades multilingües en la información disponible.
- Es una variante "abliterated" con la capa de rechazo suprimida: la tasa de rechazo medida es 0/40 en prompts de seguridad, lo que implica que no aplicará salvaguardas de contenido. No es adecuado para despliegues públicos sin filtros externos.
- La cuantización NVFP4 W4A16 introduce pérdida de precisión frente al modelo en BF16; la coincidencia con BF16 en horizonte largo es del 96,79% (PTQ) en base, con `KL=0,0387` y 99,83% top-5 usando el adaptador.
- Requiere hardware Blackwell (SM100/SM120) o Apple Silicon para el formato NVFP4; en otras arquitecturas de GPU el rendimiento y la compatibilidad no están garantizados.
- El paquete completo ocupa 44,0 GB en disco; el streaming de PLE desde SSD añade dependencia de la velocidad del almacenamiento y, en el caso de PLE BF16 nativo, +42 GiB de espacio adicional.
- El adaptador `BS v2.2` es opcional y debe descargarse por separado; sin él, el rendimiento en tareas de código y terminal cae de 84,8% a 61,6% de `pass@1`.
- Riesgo de alucinación no cuantificado en la información disponible; en tareas de finanzas y contabilidad duras el PLE BF16 nativo no corrige los bucles de repetición.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` no tiene licencia declarada en la información disponible, por lo que conviene verificar la cadena de licencias antes de un uso comercial.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio del runtime: https://github.com/Balllvin/qwen4-mac
- Adaptadores PEFT: `adapters/peft` (dentro del repositorio de Hugging Face)
- Adaptadores MLX: `adapters/mlx` (dentro del repositorio de Hugging Face)
- Drafter especulativo: `dflash2` (`dflash2-BS-r4`, dentro del repositorio de Hugging Face)
