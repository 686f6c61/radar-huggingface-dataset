# Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom

## Resumen

Mellum2.1 12B-A2.5B Instruct es un modelo de generacion de codigo y texto desarrollado por JetBrains, articulado como un Mixture of Experts (MoE) de 12.000 millones de parametros totales con 2.500 millones activos por token. El paquete aqui documentado, publicado por Kawlyn bajo el identificador `mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom`, no es un modelo nuevo sino un empaquetado optimizado para AMD Loom (`hrx-loom v0.3.0`), orientado a ejecutar los pesos cuantizados en MXFP4 sobre una AMD Radeon RX 9070 XT (gfx1201, 16 GB de VRAM).

El modelo combina 64 expertos (8 activos), decodificacion especulativa NextN MTP con profundidad `d=3`, atencion de ventana deslizante en proporcion 3:1 y escalado de contexto global YaRN. Los pesos provienen del GGUF oficial `Mellum2.1-12B-A2.5B-Instruct-MTP-MXFP4_MOE.gguf` (7,27 GB) publicado por JetBrains y se ejecuta con la libreria `hrx-loom` o via Lemonade Server.

Su relevancia actual reside en el soporte nativo de kernels AMD RDNA4 para MXFP4/MoE/MTP, con mejoras medidas en consolidacion y prefill frente a `llama.cpp` ROCm sin MTP sobre el mismo hardware. Es un artefacto especifico de despliegue, no una liberacion de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificacion especulativa NextN MTP, atencion de ventana deslizante 3:1 y escalado de contexto global YaRN |
| Parametros totales | 12B |
| Parametros activos | 2.5B (MoE, 64 expertos, 8 activos) |
| Longitud de contexto | 65.536 tokens (preset `chat-16gb`) |
| Tipos de cuantizacion | MXFP4 (pesos MoE); el repositorio base contiene variantes GGUF |
| Idiomas soportados | no disponible (no declarados en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete `hrx-loom` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 64 expertos donde 8 se activan por token, de ahi los 12B totales y 2,5B activos. La innovacion principal es la decodificacion especulativa MTP (NextN, con `d=3`), que permite predecir multiples tokens por paso para amortizar latencia en hardware con cuello de banda de memoria como la RX 9070 XT. La atencion usa ventana deslizante en proporcion 3:1 (tres capas de atencion completa o parcial por cada ventana local) y el contexto global se extiende mediante YaRN hasta 65.536 tokens en el preset por defecto.

Los pesos fueron cuantizados a MXFP4 con el formato GGUF original de JetBrains y el empaquetado solo reorganiza y configura su ejecucion en Loom. No se ha publicado informacion sobre el dataset de entrenamiento, numero de tokens, composicion o procesos de alineacion (RLHF/DPO). La etiqueta `coding` indica que el ajuste instructivo esta orientado a generacion de codigo. Se verifico tool calling estilo Hermes E2E dentro de Lemonade Server y el modo `thinking=never` esta activado por defecto en la configuracion del paquete.

## Capacidades

- Generacion de codigo y texto en modo instructivo.
- Decodificacion especulativa integrada (MTP `d=3`) que acelera la generacion token a token.
- Contexto largo de 65.536 tokens con escalado YaRN.
- Tool calling mediante plantilla Hermes, verificado extremo a extremo.
- Ejecucion en GPU AMD RDNA4 con kernels nativos MXFP4/MoE/MTP (90/90 tests de kernel superados, 57/59 kernels lanzados cubiertos).
- Compatible con Lemonade Server y `loom-serve` como backend de inferencia.
- Pensamiento explicito desactivable (`thinking=never`), controlado por configuracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: la ventana de 65.536 tokens permite suministrar repositorios completos o ficheros largos como contexto, y los 2,5B activos lo hacen viable en una GPU de 16 GB.
- Asistente de programacion en local: despliegue en escritorio con RX 9070 XT mediante Lemonade Server, sin depender de APIs en la nube, preservando privacidad del codigo fuente.
- Pipelines de revision de codigo en CI/CD: el tool calling permite al modelo consultar linters, ejecutar tests o recuperar archivos del repositorio en varios pasos.
- Generacion aumentada por recuperacion (RAG) sobre documentacion tecnica interna: los 65.536 tokens de contexto aceptan multiples fragmentos y la cuantizacion MXFP4 reduce la huella a 7,27 GB.
- Servidores de inferencia para equipos pequenos: su licencia Apache 2.0 y su bajo requisito de VRAM permiten montar nodos de generacion economicos en hardware AMD RDNA4.
- Evaluacion de kernel y rendimiento en GPU AMD: el paquete incluye configuraciones, tests y scripts para reproducir medidas sobre gfx1201.
- Prototipado de agentes multi-paso con tool calling sobre hardware consumer, gracias a la latencia mejorada por MTP (hasta 258 tok/s en decodificacion de codigo).

## Benchmarks y rendimiento

Resultados publicados en RX 9070 XT (preset `chat-16gb`, `ctx=65536, rows=4, prefill=1024, depth=3`) comparando Loom MTP `d=3` frente a `llama.cpp` ROCm b12973 sin MTP:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 48,9 | 218,1 | 90,3 | 81,2 | 408,7 | 91,7 |
| `essay` | 51,1 | 47,2 | 218,2 | 124,8 | 548,3 | 593,2 |
| `code` | 24,6 | 47,6 | 258,0 | 138,8 | 1384,8 | 714,6 |
| `1k_pp` | 106,5 | 211,8 | 192,6 | 130,2 | 9588,7 | 4820,3 |
| `2k_dec` | 203,1 | 369,5 | 180,5 | 134,5 | 10018,2 | 5507,3 |
| `8k_pp` | 783,1 | 1124,5 | 174,6 | 125,1 | 10243,0 | 7132,9 |
| `8k_dec` | 688,7 | 1061,1 | 181,9 | 130,2 | 11665,4 | 7571,7 |

Metricas adicionales: tiempo de carga 2,67 s frente a 4,12 s (1,54 veces mas rapido), decodificacion de codigo +85,9 %, decodificacion de ensayo +74,8 %, prefill de 9,6K a 11,7K tok/s (1,54x a 1,99x). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 7,27 GB para los pesos MXFP4; el preset `chat-16gb` reserva `memory_bytes=15000000000` (15 GB) para KV cache y buffers, encajando en una GPU de 16 GB.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4). No se han publicado pruebas en otras GPU.
- Compatibilidad consumer: si, cabe en RX 9070 XT; no hay datos sobre modelos NVIDIA consumer.
- Despliegue: `loom-serve` (standalone) o Lemonade Server (`lemonade pull Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom`). No se menciona soporte en vLLM, Ollama o TGI.
- Parametros de ejecucion: `workers=8`, `--device='amdgpu://?completion_spin_ns=4294967295'`, `state_slab_bytes=4mib`, `weight_slab_bytes=64mib`, escucha en `127.0.0.1:8080`.
- Latencia y throughput: TTFT entre 24,6 ms y 783,1 ms segun caso; decodificacion entre 90,3 y 258,0 tok/s; prefill entre 408,7 y 11665,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1 12B-A2.5B Instruct (paquete Loom, este) | 12B (2,5B activos) | 65.536 | Hasta 258 tok/s dec, 11,7K tok/s prefill en RX 9070 XT | Apache 2.0 | HF (Kawlyn) + Lemonade |
| Mellum2.1 12B-A2.5B Instruct GGUF (`JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF`) | 12B (2,5B activos) | no disponible | No publicado en la info | Apache 2.0 | HF (JetBrains) |
| Mixtral 8x7B Instruct | 46,7B (12,9B activos) | 32K | No comparable en la info | Apache 2.0 | HF |
| Qwen2.5-Coder 14B Instruct | 14B densos | 32K | No comparable en la info | Apache 2.0 | HF |

Esta comparativa es referencial: los dos ultimos modelos no aparecen en la informacion proporcionada, por lo que no se dispone de sus cifras de rendimiento ni de comparaciones publicadas en este paquete.

## Limitaciones y advertencias

- Paquete de despliegue especifico: no es un modelo nuevo, sino una configuracion Loom para RX 9070 XT; el soporte fuera de gfx1201 no esta documentado.
- Cero descargas y cero likes en el momento de la ficha: sin validacion comunitaria publica.
- Los idiomas soportados no estan declarados en la informacion disponible.
- No hay datos de sesgos ni de alucinacion publicados.
- La cuantizacion MXFP4 introduce perdida numerica frente a precisiones superiores; no se ha cuantificado su impacto en calidad.
- `thinking=never` viene fijado por defecto en el preset; quien desee pensamiento explicito debe cambiar la configuracion.
- El README indica que el GGUF vive en `mtp/` dentro del repositorio de JetBrains y hay que moverlo a `./parameter/` para `loom-serve`; un error de rutas impide arrancar.
- Licencia Apache 2.0 permisiva para uso comercial, siempre que se cumpla la atribucion requerida por la licencia.
- El preset `chat-16gb` exige al menos 15 GB de memoria de dispositivo; por debajo habria que ajustar contexto (`ctx`) y buffers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom
- Modelo base GGUF: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF
- Repositorio con scripts e informes: https://github.com/kawlyn/rx9070xt-loom-models
- Libreria `hrx-loom` / `loom-serve`: no disponible
- Documentacion de Lemonade Server: no disponible
