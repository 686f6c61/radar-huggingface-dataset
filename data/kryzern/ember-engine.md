# Kryzern/ember-engine

## Resumen

Ember Engine es un motor de inferencia CUDA independiente para Windows, desarrollado por el usuario Kryzern, diseñado para ejecutar modelos locales grandes en GPUs de consumo con 16 GB de VRAM. No es un modelo de lenguaje en sí, sino un runtime que acompaña a pesos publicados por el mismo autor, principalmente `Ember-4-35B-A3B` (basado en `Qwen4-35B-A3B` en formato EXL3) y `Ember-2-Mini` (basado en `Inkling-2-Mini` en GGUF). El repositorio `Kryzern/ember-engine` contiene los binarios, scripts de servicio y utilidades de descarga.

La propuesta central es técnica: kernels MoE personalizados con cuantización por proyección entre 2.0 y 6.0 bits por peso, un anillo de KV cache en VRAM (64K) más un archivo KV mapeado en RAM (128K) con indexador disperso QSA, decodificación especulativa MTP con `M_VER=3`, y visión perezosa con cero VRAM permanente. El objetivo declarado es mantener contexto largo (hasta 131.072 tokens) sin spill WDDM en una RTX 5070 Ti de 16 GB.

El repositorio pesa 0,4 GB y registra 259 descargas y 2 likes en el momento de la consulta. La licencia figura como "other", sin aclaración adicional en la información disponible, lo que exige verificación manual antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA para modelos transformer MoE; soporta pesos EXL3 (Ember-4) y GGUF (Ember-2) |
| Parametros totales | 494.983.424 en el artefacto safetensors del repo; los modelos referenciados (Ember-4-35B-A3B, Ember-2-Mini) tienen tamanos propios no detallados |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos en el MoE, sin confirmacion en la informacion) |
| Longitud de contexto | Hasta 131.072 tokens en Ember-4 (64K KV en VRAM + 128K KV en RAM); 128K estatico en Ember-2 |
| Tipos de cuantizacion | EXL3 half-bit por proyeccion (2.0 / 2.5 / 3.0 / 3.5 / 4.0 / 5.0 / 6.0 bpw); GGUF IQ4_NL; KV cache Q4 |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle adicional) |
| Formato de pesos | EXL3, GGUF, safetensors, mmproj (vision) |

## Arquitectura y entrenamiento

Ember Engine no entrena modelos: es un runtime de inferencia. Su arquitectura interna combina kernels CUDA personalizados para capas MoE con cuantizacion fraccional por proyeccion (desde 2.0 bpw hasta 6.0 bpw), un esquema de KV cache en dos niveles (anillo caliente de 64K en VRAM y archivo de 128K mapeado en RAM con indexador disperso QSA), y decodificacion especulativa MTP (`M_VER=3`) con soporte de override `mtp6` para Qwen `1207`. La vision se resuelve de forma perezosa con cache LRU de 128 imagenes y sin VRAM permanente.

Para Ember-2-Mini el motor usa decodificacion especulativa DFlash2 sobre pesos GGUF `IQ4_NL`, con contexto estatico de 128K y vision nativa mediante `mmproj` en `Q8_0`. El binario se compila con MSVC y CUDA 13 (`sm_120a`), y expone una API compatible con OpenAI en `http://127.0.0.1:19124/v1`. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en los modelos base.

## Capacidades

- Servidor compatible con OpenAI Chat Completions, consumible desde Pi, Open WebUI, Continue, Cline o curl.
- Ejecucion de modelos MoE cuantizados a precisiones muy bajas (desde 2.0 bpw) con calidad medida frente a un teacher de 6.05 bpw.
- Contexto largo sostenido: 131.072 tokens en Ember-4 y 128K estaticos en Ember-2 sobre 16 GB de VRAM.
- Decodificacion especulativa MTP (`M_VER=3`) y DFlash2, con tasas de aceptacion medias de 2.27 a 2.67 tokens por paso.
- Vision nativa en Ember-2 (0,31 s por imagen 800x450) y vision perezosa con cache LRU de 128 imagenes en Ember-4.
- Soporte de tool calling y razonamiento multi-paso heredado del modelo base (Qwen4 / Inkling), no documentado de forma explicita en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de codigo en estaciones de trabajo con una sola RTX 5070 Ti: el motor mantiene 131K de contexto sin spill WDDM, lo que permite cargar repositorios medianos y mantener conversaciones largas con el modelo activo.
- Agentes autonomos con tool calling en local: al exponer una API compatible con OpenAI, se integra con frameworks como Continue o Cline para tareas de edicion multi-archivo sin enviar datos a la nube.
- Analisis de documentos extensos: el KV en RAM (128K) permite procesar informes o contratos largos manteniendo el anillo caliente en VRAM para las partes activas.
- Procesamiento de imagenes en pipelines de vision: la vision perezosa con LRU de 128 imagenes y 0 MiB de VRAM permanente encaja en flujos de captura de pantalla o inspeccion visual repetida.
- Sustitucion de llama.cpp en Windows con GPU Blackwell: el motor declara 2,9x de velocidad de decodificacion en codigo estructurado (197 tok/s frente a 68 tok/s) y prefill de 2.100 tok/s a 3K tokens.
- Prototipado de investigacion sobre cuantizacion extrema: los kernels half-bit por proyeccion y las metricas KL frente a teacher permiten estudiar el compromiso calidad/memoria en MoE.
- Despliegue de un servidor de inferencia personal en Windows 10/11 sin contenedores ni dependencias Python externas (solo stdlib, `pillow` opcional).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 5070 Ti, 16 GB, Windows, single-stream):

| Escenario | Prefill | Decode (MTP) | Decode plano | Aceptacion media |
|---|---:|---:|---:|---:|
| Ember-4, contexto ~1K | — | 321,7 tok/s | 117,7 tok/s | 2,60 |
| Ember-4, 16K | 1.867 tok/s | 281,4 tok/s | 117,7 tok/s | 2,67 |
| Ember-4, 48K | 1.898 tok/s | 269,1 tok/s | 117,7 tok/s | 2,59 |
| Ember-4, 96K | 1.884 tok/s | 209,6 tok/s | 117,7 tok/s | 2,27 |

Calidad de Ember-4 (24.675 tokens held-out, 6 dominios, frente a teacher 6.05 bpw):

| Modelo | KL | Top-1 | PPL | VRAM |
|---|---:|---:|---:|---:|
| Ember-4-35B-A3B | 0,02332 | 96,24 % | 1,9894 | 13,00 GiB |
| ProCreations 3.05bpw | 0,02345 | no disponible | no disponible | 13,91 GiB |
| turboderp 3.17bpw | 0,03133 | no disponible | no disponible | 13,28 GiB |
| Mia-AiLab 16GB | 0,05578 | no disponible | no disponible | 11,79 GiB |

Ember-2-Mini frente a llama.cpp (b12681):

| Metrica | Ember | llama.cpp |
|---|---:|---:|
| Decode codigo estructurado | 197 tok/s | 68 tok/s |
| Decode escena creativa 3D | 113 tok/s | 68 tok/s |
| Prefill frio 3K / 12K / 50K | 2.100 / 1.980 / 1.480 tok/s | no disponible |
| Contexto en 16 GB Windows | 128K estatico | offload parcial |
| Vision nativa (800x450) | 0,31 s, 0 MiB VRAM | 3,57 s (BF16 CPU) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12,997 GiB cargados en Ember-4 a 131.072 de contexto; 14,0 GB de GGUF en Ember-2; se recomienda 16 GB o mas.
- GPU: exclusivamente NVIDIA RTX 50 series (`sm_120a`) con driver CUDA 13 en la version actual; no hay soporte declarado para Ampere, Ada ni GPUs de consumo anteriores.
- RAM del sistema: 32 GB o mas (la tabla n-gram de 6 bits ocupa 14,60 GiB).
- Sistema operativo: Windows 10/11; compilacion con Visual Studio 2022+ (MSVC) y CUDA 13 toolkit.
- Python 3.10+ solo para los scripts de servicio (stdlib; `pillow` opcional para vision).
- Despliegue: binarios precompilados (`qwen4_worker.exe`, `ember-serve.exe`) o compilacion desde fuente; no se mencionan integraciones con vLLM, TGI, Ollama ni llama.cpp.
- Throughput y latencia: ver tabla de benchmarks (hasta 321,7 tok/s en decode especulativo y 1.898 tok/s en prefill a 48K).

## Comparativa con modelos similares

| Runtime / modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ember Engine (Ember-4-35B-A3B) | MoE ~35B (A3B) | 131.072 | 321,7 tok/s decode, KL 0,02332 | other | Windows, RTX 50 |
| llama.cpp (b12681) | segun modelo | parcial en 16 GB | 68 tok/s decode en Ember-2 | MIT | Multiplataforma |
| turboderp EXL3 3.17bpw | ~35B MoE | no disponible | KL 0,03133 @ 13,28 GiB | segun modelo base | Linux/Windows |
| ProCreations 3.05bpw | ~35B MoE | no disponible | KL 0,02345 @ 13,91 GiB | segun modelo base | no disponible |

## Limitaciones y advertencias

- Dependencia dura de GPU NVIDIA RTX 50 series (`sm_120a`) y CUDA 13: no funciona en Ampere, Ada ni GPUs AMD/Intel.
- Solo Windows 10/11; no hay builds para Linux ni macOS en la informacion disponible.
- Licencia "other" sin texto aclaratorio: es imprescindible revisar los terminos antes de uso comercial o redistribucion.
- Los benchmarks son telemetria del propio autor en un unico hardware (RTX 5070 Ti); no hay validacion independiente.
- Los modelos base (Qwen4, Inkling) no documentan en esta ficha datos de entrenamiento, sesgos, idiomas ni riesgos de alucinacion.
- El artefacto safetensors del repo (494.983.424 parametros) no coincide con el tamano de los modelos referenciados; conviene verificar que se descarga el binario correcto.
- El requisito de 32 GB de RAM por la tabla n-gram de 6 bits limita su uso en equipos con menos memoria.
- La cuantizacion a 2.0-3.0 bpw puede degradar tareas distintas a las seis evaluadas por el autor; el KL medido no garantiza comportamiento en dominios no cubiertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kryzern/ember-engine
- Modelo Ember-4-35B-A3B: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo Ember-2-Mini-GGUF: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Releases (binarios): https://github.com/Kryzern/ember-engine/releases/latest
- Repositorio GitHub: https://github.com/Kryzern/ember-engine
