# Grawnch/nemochonk-nano-95b-wv82-351-slipknot-nvfp4-wip

## Resumen

NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave (identificador de repo `Grawnch/nemochonk-nano-95b-wv82-351-slipknot-nvfp4-wip`) es una cuantizacion derivada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura Mixture of Experts con 95.000 millones de parametros totales y 7.000 millones activos, orientado a tareas de texto e imagen (`image-text-to-text`). El autor, Grawnch, publica esta variante optimizada para velocidad y VRAM de consumo, con un diseno de cuantizacion mixta que combina NVFP4 en las proyecciones principales y un esquema QTIP-V3 Dual-Slab en los expertos enrutados.

La relevancia tecnica del checkpoint radica en permitir ejecutar un modelo de 95.000 millones de parametros en GPU de consumo relativamente modestas: el autor reporta 65,4 tok/s en una unica RTX 5060 Ti de 16 GB y 15,4-16,7 tok/s en una Quadro T1000 de 4 GB mediante offload hibrido. El repo pesa 48,6 GB y se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face). El modelo soporta 12 idiomas segun la model card y esta etiquetado para CUDA, especificamente arquitectura Blackwell (sm120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con torre de vision; cuantizacion Weave `WV-v8.2` Dual-Slab Slip-Knot |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | No disponible de forma explicita; el autor reporta resultados de decodificacion a 256K de contexto en configuracion TP=4 |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas UE4M3) en spine; QTIP-V3 Dual-Slab (1b50 Slab A + 2b00 Slab B) en expertos enrutados; SWZ8_G32 en `lm_head` y torre de vision; 3,51 bpw promedio |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Pesos cuantizados propietarios del runtime `wv-serve` (libreria `custom`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B totales y 7B activos, complementado con una torre de vision que lo habilita para entradas `image-text-to-text`. Segun la model card, esta cuantizacion aplica NVFP4 a las proyecciones de GDP, Sparse MQA, densas y expertos compartidos, mientras que los expertos enrutados usan el esquema QTIP-V3 Dual-Slab con dos slabs a distinta precision (1b50 y 2b00) y sin escalas. Ademas incluye una compuerta cinetica aprendida de 168 KB (`168 KB Learned Cinch Gate v2`) y tres borradores de decodificacion especulativa: un MTP nativo de 1 capa, un `IsoWreath-Parallel v2` de 5 capas con `LiteTree-6`, y un `DFlash2 SWZ4`.

No se documentan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, ni si hubo RLHF o DPO). Tampoco se describen metodos de alineacion. La innovacion tecnica destacada es exclusivamente la del pipeline de cuantizacion y runtime: decodificacion especulativa multiple, offload elastico con compuerta aprendida y un modo de velocidad basado en umbral escalar (`tau`).

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: el autor reporta evaluaciones especificas de codigo en su tabla de throughput (`code` throughput superior al decode general).
- Decodificacion especulativa nativa mediante MTP de 1 capa y borradores adicionales (`IsoWreath-Parallel v2` y `DFlash2 SWZ4`).
- Soporte multilingue en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Ejecucion en GPU Blackwell (sm120) con NVFP4 y en GPUs no Blackwell via offload hibrido y modos Slip-Knot.
- Modos de calidad/velocidad configurables: `--slipknot-elastic on` (compuerta aprendida), `--slipknot-tau 1.01` (modo Slab-A rapido) y `--turbo-offload`.
- Soporte de despliegue multi-GPU con tensor parallel (TP), pipeline parallel (PP) y Peer-SLRU.

No se menciona en la informacion disponible soporte explicito de tool calling o function calling, ni capacidades de audio o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia local de un modelo de 95B en una unica GPU de consumo: con una RTX 5060 Ti de 16 GB y `--slipknot-elastic on` se obtienen 65,4 tok/s con 13,83 GiB de VRAM, lo que permite desplegar un MoE de 95B en equipos de escritorio.
- Procesamiento de documentos con imagenes: la torre de vision y el pipeline `image-text-to-text` permiten extraer informacion de capturas, PDFs escaneados o fotografias en un flujo local sin depender de APIs externas.
- Servicio de chat multilingue: los 12 idiomas declarados cubren la mayoria de mercados europeos y asiaticos, con contexto extensible hasta 256K segun las pruebas del autor.
- Generacion de codigo asistida en local: el autor reporta throughput especifico de codigo (hasta 94,8 tok/s en una RTX 5060 Ti con `--slipknot-tau 1.01`), adecuado para autocompletado en IDE o generacion de fragmentos en pipelines de desarrollo.
- Despliegue en cluster de GPUs modestas: con 4x RTX 5060 Ti en TP=4 se alcanzan 288,1-394,3 tok/s segun configuracion, util para servir a varios usuarios concurrentes con hardware economico.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint expone metricas KLD sobre 40.920 posiciones y 10 dominios (`ALL-10`), lo que lo convierte en una referencia reproducible para estudiar el impacto de NVFP4 y QTIP-V3 en calidad.
- Prototipado en entornos con VRAM muy limitada: con una Quadro T1000 de 4 GB y offload hibrido WDDM se obtienen 15,4-16,7 tok/s, suficiente para pruebas de concepto.

## Benchmarks y rendimiento

El autor publica metricas de calidad basadas en divergencia KL (KLD) sobre 40.920 posiciones en 10 dominios, no benchmarks academicos estandar:

| Configuracion | ALL-10 KLD | OOD-6 KLD | Notas |
|---|---|---|---|
| Full 3,51 bpw (`tau = 0.0`) | 0,05488 | 0,06285 | `0,07940` full-wire |
| Learned Cinch Gate v2 (`--slipknot-elastic on`) | 0,09501 | No disponible | -7,07% KLD frente a `tau` escalar estatico a igual ancho de banda |
| Turbo Offload (`tau = 0,7383`, 20,7% Slab B) | 0,12314 | No disponible | |

Rendimiento medido con `wv-serve` v2.0.5:

| Hardware | Configuracion | Decode (tok/s) | Prefill (tok/s) | VRAM |
|---|---|---|---|---|
| 1x RTX PRO 6000 Blackwell 96 GB | G4 | 355,0-392,3 | 19.600 (4K) | 23,79-31,84 GiB |
| 4x RTX 5060 Ti 16 GB | TP=4, zero-flag | 288,1 (335,2 en codigo) | 7.697 (4,4K) | 13,39 GiB/GPU |
| 4x RTX 5060 Ti 16 GB | TP=4, IsoWreath | 374,8-394,3 (codigo) | No disponible | 13,2-13,8 GiB/GPU |
| 4x RTX 5060 Ti 16 GB | PP=4 | 153,6-161,9 | No disponible | 11,6-12,6 GiB/GPU |
| 2x RTX 5060 Ti 16 GB | TP=2, turbo-offload | 127,8 (140,3 codigo) | No disponible | No disponible |
| 1x RTX 5060 Ti 16 GB | slipknot-elastic | 65,4 (80,6 codigo) | No disponible | 13,83 GiB |
| 1x RTX 5060 Ti 16 GB | slipknot-tau 1.01 | 81,2 (94,8 codigo) | No disponible | No disponible |
| 1x Quadro T1000 4 GB | Offload hibrido WDDM | 15,4-16,7 | No disponible | No disponible |

En TP=4 con 256K de contexto la decodificacion baja a 102,4 tok/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en una unica GPU: 13,2-13,8 GiB por GPU en configuraciones TP/PP; 13,83 GiB en una RTX 5060 Ti de 16 GB con Slip-Knot elastico; 23,79-31,84 GiB en una RTX PRO 6000 de 96 GB segun limite de cache (`cap24`/`cap32`).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (mejor rendimiento, 355-392 tok/s), 4x RTX 5060 Ti 16 GB en TP=4 o PP=4, 2x RTX 5060 Ti 16 GB en TP=2, 1x RTX 5060 Ti 16 GB en modo Slip-Knot.
- GPU de consumo: si cabe en RTX 5060 Ti de 16 GB (65,4-81,2 tok/s) y en Quadro T1000 de 4 GB mediante offload hibrido (15,4-16,7 tok/s).
- Opciones de despliegue: el unico runtime documentado es `wv-serve` v2.0.5+ (libreria `custom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19.600 tok/s de prefill a 4K en RTX PRO 6000; 7.697 tok/s a 4,4K en TP=4; 102,4 tok/s de decode a 256K en TP=4.
- Requiere CUDA y, para NVFP4 nativo, arquitectura Blackwell (sm120).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grawnch NemoChonk Nano 95B NVFP4 (este) | 95B totales / 7B activos | Hasta 256K en pruebas | 355-392 tok/s (1x RTX PRO 6000); 65,4 tok/s (RTX 5060 Ti) | mistral-5-ecosystem-open-weight-license | Hugging Face, 51 descargas |
| Grawnch NemoChonk Nano 95B 3.51bpw-Weave | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |
| mistralai NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

Los dos unicos comparables identificados son el checkpoint base y la variante Weave sin NVFP4 del mismo autor; no se dispone de datos de rendimiento ni de contexto del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta marcado como trabajo en curso (`-wip`) y lleva publicado desde el 27 de diciembre de 2026, con 51 descargas y sin likes; no hay evidencia de validacion comunitaria.
- Solo funciona con el runtime propietario `wv-serve`; no hay conversiones a formatos estandar (safetensors, GGUF) documentadas, lo que limita la portabilidad.
- La cuantizacion NVFP4 requiere GPUs Blackwell (sm120) para ejecucion nativa; en otras arquitecturas se depende de modos de offload con perdida de rendimiento.
- El modelo tiene un KLD de 0,05488 en el mejor caso y 0,12314 en modo Turbo Offload, lo que implica degradacion medible frente al modelo base sin cuantizar; se debe evaluar el impacto en tareas sensibles.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones especificas de uso comercial que deben revisarse en el archivo `LICENSE.md` del repositorio; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad.
- Las metricas de rendimiento provienen del propio autor y no han sido replicadas de forma independiente.
- El soporte de tool calling y agentes no esta confirmado en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Grawnch/nemochonk-nano-95b-wv82-351-slipknot-nvfp4-wip
- Variante Weave sin NVFP4: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
