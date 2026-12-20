# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw es una cuantizacion en formato GGUF de 4,125 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664. Su proposito principal es permitir la ejecucion completa de un modelo de vision-lenguaje de 30.000 millones de parametros, junto con un cabezal de vision de 50 capas y una cache KV INT8 de 32.000 tokens, dentro de los 16 GB de VRAM de una unica Tesla V100, algo que con cuantizaciones convencionales como Q4_K o FITQ-128 no es viable.

La cuantizacion emplea un esquema propietario denominado VTQ (Volta Tensor Quantization), disenado especificamente para los Tensor Cores FP16 m8n8k4 de la arquitectura Volta (sm_70), y se distribuye junto con un motor de inferencia propio llamado VoltaXceed-Dense (vxd v0.1.1). El paquete incluye el backbone de texto, un borrador de decodificacion especulativa DFlash-2 de 5 capas y dos variantes del proyector multimodal (mmproj).

La relevancia de esta ficha radica en que documenta una alternativa practica para desplegar modelos multimodales de gran tamano en hardware Volta de segunda mano, con metricas de rendimiento verificadas por el autor y una licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto + vision tower de 50 capas) con decodificacion especulativa DFlash-2 |
| Parametros totales | 2.772.159.744 segun metadatos del Hub; el autor denomina al modelo "30B" |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (cache KV INT8) |
| Tipos de cuantizacion | VTQ_T3P5 (3,625 bpw), VTQ_T4 (4,125 bpw), VTQ_T5 (5,125 bpw); mmproj en VTQ_T4 y VTQ_T5 |
| Idiomas soportados | No disponible (los benchmarks del autor cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 18,1 GB |
| Backbone principal | 13,39 GiB (All-VTQ_T4, SQNR medio 22,33 dB) |
| Borrador DFlash-2 | 1,39 GiB (VTQ_T4 + Q8_0) |
| Proyector de vision | 1,15 GiB (VTQ_T5, 28,36 dB SQNR) o 954 MiB (VTQ_T4, 22,30 dB SQNR) |
| Motor de inferencia | VoltaXceed-Dense v0.1.1 (binarios Linux x86_64 sm_70) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un vision-language model de arquitectura transformer densa que combina un backbone de texto con una torre de vision de 50 capas. Esta publicacion no entrena el modelo, sino que aplica una cuantizacion post-entrenamiento propietaria (VTQ) disenada para mapear directamente sobre las instrucciones m8n8k4 de los Tensor Cores FP16 de Volta. Segun el autor, VTQ ofrece entre un 27 % y un 55 % mas de velocidad en prefill y entre un 25 % y un 35 % mas en decode frente a FITQ-128, con mayor SQNR.

El paquete incorpora ademas DFlash-2, un borrador de decodificacion especulativa de 5 capas que acelera la generacion autoregresiva manteniendo salida sin perdida a temperatura 0. El motor VoltaXceed-Dense gestiona la inferencia con soporte para modo vision, cache KV INT8, razonamiento configurable (`--reasoning-effort`) y relajacion adaptativa de la decodificacion especulativa (`--relax`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 32.000 tokens.
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector multimodal de 50 capas.
- Razonamiento configurable mediante el parametro `--reasoning-effort` del motor vxd.
- Decodificacion especulativa sin perdida con el borrador DFlash-2, con modos de relajacion adaptativa para prosa y JSON.
- Generacion estructurada: los benchmarks del autor incluyen tareas de JSON libre y JSON guiado.
- Generacion de codigo, con rendimiento medido en tareas de codigo en ingles y coreano.
- Servidor HTTP/SSE compatible con la API de OpenAI y interfaz web integrada (`vxd serve`).
- Capacidades multilingues: el autor reporta resultados en ingles y coreano; no se detalla la lista completa de idiomas.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar imagenes adjuntas por el usuario (capturas, fotos de productos, documentos) y responder en texto con hasta 32.000 tokens de contexto, lo que permite mantener conversaciones largas con historial e imagenes intercaladas.
- Descripcion y analisis de imagenes en servidores con GPU Volta: con el proyector de vision VTQ_T5 y el backbone VTQ_T4, todo el pipeline cabe en una V100 de 16 GB, lo que resulta adecuado para granjas de inferencia con hardware de segunda mano.
- Generacion de codigo asistida en entornos con restricciones de VRAM: el modelo alcanza 260 tok/s en tareas de codigo en ingles con DFlash-2, por lo que puede servir como backend de autocompletado o generacion de fragmentos en un servidor OpenAI-compatible.
- Extraccion de datos estructurados (JSON): los benchmarks de JSON libre y guiado (156 y 149 tok/s en ingles) indican que el modelo es util para pipelines de extraccion de informacion desde texto o imagenes hacia esquemas JSON.
- Procesamiento de documentos escaneados: combinando la torre de vision con el contexto de 32.000 tokens, el modelo puede recibir una o varias imagenes de paginas y generar resumenes o respuestas sobre su contenido.
- Despliegue de un asistente interno con API OpenAI-compatible: el comando `vxd serve` expone un endpoint HTTP/SSE con interfaz web, lo que permite integrar el modelo en aplicaciones existentes sin adaptar el cliente.
- Prototipado de investigacion en cuantizacion: el repositorio incluye tres niveles de precision VTQ (3,6, 4,1 y 5,1 bpw) con SQNR medido, lo que facilita experimentos de compromiso entre calidad y memoria en hardware Volta.

## Benchmarks y rendimiento

El autor publica mediciones en una Tesla V100-SXM2-16GB (sm_70, 300 W TDP, VTQ_T4, contexto de 32K, 100 % en VRAM, temperatura <= 58 C, mejor de 3 ejecuciones, T=0,0):

| Metrica | Resultado |
|---|---|
| Prefill puro 4K | 1.462,8 tok/s (2,80 s) |
| Prefill puro 16K | 1.327,7 tok/s (12,34 s) |
| Prefill puro 32K | 1.168,2 tok/s (28,05 s) |
| Decode autoregresivo (M=1, sin borrador) | 39,54 - 39,83 tok/s |
| DFlash-2 EN Structured | 362,92 tok/s (E[tau]=15,94) |
| DFlash-2 EN Code | 260,21 tok/s (E[tau]=11,09) |
| DFlash-2 EN JSON Free | 156,39 tok/s (E[tau]=6,54) |
| DFlash-2 EN JSON Guided | 149,36 tok/s (E[tau]=6,71) |
| DFlash-2 EN Prose | 96,94 tok/s (E[tau]=3,75) |
| DFlash-2 KO Structured | 359,35 tok/s (E[tau]=15,94) |
| DFlash-2 KO Code | 247,76 tok/s (E[tau]=10,62) |
| DFlash-2 KO JSON Free | 182,70 tok/s (E[tau]=7,73) |
| DFlash-2 KO JSON Guided | 179,79 tok/s (E[tau]=8,23) |
| DFlash-2 KO Prose | 63,53 tok/s (E[tau]=2,43) |
| DFlash-2 relajado KO JSON Free | 195,65 tok/s |
| DFlash-2 relajado EN JSON Free | 173,59 tok/s |
| DFlash-2 relajado EN Prose | 103,86 tok/s |
| DFlash-2 relajado KO Prose | 78,26 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,87 GiB de 15,21 GiB disponibles en una V100 de 16 GB con VTQ_T4, DFlash-2, proyector de vision VTQ_T5 y contexto de 32K (0 % de offload de texto).
- GPU recomendadas: Tesla V100 de 16 GB (configuracion objetivo), V100 de 32 GB o GPUs de 24 GB o mas para la variante VTQ_T5 (16,64 GiB de backbone).
- La variante VTQ_T3P5 (11,77 GiB) permite ejecutar el backbone completo mas el proyector VTQ_T5 en una V100 de 16 GB con 651 MiB libres.
- Compatibilidad con GPU consumer: no se menciona soporte para RTX 4090 ni otras arquitecturas; el motor vxd se distribuye en binarios sm_70 (Volta) y la cuantizacion VTQ esta disenada para Tensor Cores m8n8k4 de Volta.
- Opciones de despliegue: motor propietario VoltaXceed-Dense v0.1.1 con CLI (`vxd run`) y servidor HTTP/SSE compatible con OpenAI (`vxd serve`) con interfaz web en el puerto 8080. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 28,05 s para 32K tokens; decode de 39,5-39,8 tok/s sin borrador y hasta 362,9 tok/s con DFlash-2 en tareas estructuradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw | 30B (denominacion del autor) | 32K | VTQ_T4, 4,125 bpw | Apache 2.0 | GGUF + motor vxd (sm_70) |
| VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw | 30B | 32K | VTQ_T3P5, 3,625 bpw | Apache 2.0 | GGUF + motor vxd (sm_70) |
| VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw | 30B | 32K | VTQ_T5, 5,125 bpw | Apache 2.0 | GGUF + motor vxd (sm_70) |
| Muse-Glimmer-1.5-30B (modelo base) | 30B | No disponible | Pesos originales | No disponible | Hugging Face (meta-models) |

No se dispone de datos de rendimiento de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion VTQ solo esta soportada por el motor VoltaXceed-Dense y por la arquitectura Volta (sm_70); no es compatible con llama.cpp, vLLM ni GPUs Ampere, Ada o Hopper segun la informacion disponible.
- La ficha del Hub declara 2.772.159.744 parametros en los metadatos, mientras que el autor denomina al modelo "30B"; esta discrepancia no se explica en la model card y debe verificarse antes de dimensionar infraestructura.
- Los benchmarks publicados son mediciones de velocidad del autor, no evaluaciones academicas de calidad; no hay datos de MMLU, HumanEval, GSM8K ni similares.
- El rendimiento en prosa es notablemente inferior al de tareas estructuradas (96,9 tok/s en ingles y 63,5 tok/s en coreano frente a 362,9 tok/s en structured).
- La lista completa de idiomas soportados no esta disponible; solo se reportan resultados en ingles y coreano.
- El modelo base es de terceros (meta-models/Muse-Glimmer-1.5-30B) y no se detalla su dataset de entrenamiento ni si se aplicaron tecnicas de alineacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad ni de sesgos.
- El repositorio tiene 0 likes y 1.683 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- La licencia Apache 2.0 permite uso comercial, pero el motor VoltaXceed-Dense se distribuye desde un repositorio de GitHub independiente cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw
- Version en coreano de la model card: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw/blob/main/README.ko.md
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Binarios v0.1.1 para Linux x86_64 sm_70: https://github.com/wjsghk7664/VoltaXceed-Dense/releases/download/v0.1.1/voltaxceed-dense-v0.1.1-linux-x86_64-sm70.tar.gz
- Variante VTQ_T3P5 (3,6 bpw): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw
- Variante VTQ_T5 (5,1 bpw): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
