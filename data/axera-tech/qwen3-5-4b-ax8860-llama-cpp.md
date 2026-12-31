# AXERA-TECH/Qwen3.5-4B-AX8860-llama.cpp

## Resumen

Qwen3.5-4B-AX8860-llama.cpp es una distribucion cuantizada y empaquetada del modelo Qwen3.5-4B de Alibaba Qwen, publicada por AXERA-TECH para ejecutarse integramente sobre la NPU de los SoC AX8860 y AX8860P mediante el backend generico `ggml-axera` de llama.cpp. El repositorio no contiene un modelo nuevo, sino los pesos GGUF en formato mxfp4 (4 bits) con la capa de especulacion MTP ya embebida, el codificador visual en BF16 y los binarios ARM64 necesarios para lanzar `llama-server`, `llama-cli`, `llama-mtmd-cli` y `llama-bench` en la propia placa.

El modelo base es multimodal (image-text-to-text) con una arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion completa Gated Attention, mas un codificador visual nativo y una capa MTP para decodificacion especulativa sin fichero de borrador adicional. El repositorio declara alrededor de 4,33 mil millones de parametros (4.326.350.848 segun los metadatos del Hub) y ocupa 4,3 GB en disco. Su relevancia radica en que permite inferencia 100 % en NPU, sin retorno a CPU, con 8 vias concurrentes o dos instancias aisladas por afinidad fisica de nucleos.

La licencia es Apache 2.0 y los idiomas declarados en la model card son chino e ingles. El contexto de trabajo indicado en los scripts de arranque es de 32K tokens (configurable con la variable `CTX`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: atencion lineal Gated DeltaNet + atencion completa Gated Attention, con codificador visual multimodal y capa MTP de prediccion multi-token |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens en la configuracion por defecto de los scripts (`CTX=32768`); la model card recoge pruebas con KV de hasta 17,4K en configuracion 8x2048 |
| Tipos de cuantizacion | Pesos del modelo en mxfp4 de 4 bits (NVFP4, 2,48 GiB) con capa MTP embebida; codificador visual en BF16 (644 MiB); `Mean KLD = 0,0282` en WikiText-2 |
| Idiomas soportados | Chino e ingles (declarados en la model card); el resto de idiomas del modelo base no se detalla |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp): `qwen3.5-4b-mxfp4.gguf` y `mmproj-qwen3.5-4b-bf16.gguf`; binarios ELF ARM64 en `bin/` |

## Arquitectura y entrenamiento

La arquitectura del modelo base, segun describe la model card, es hibrida: capas de atencion lineal Gated DeltaNet alternadas con capas de atencion completa Gated Attention, un codificador visual nativo multimodal y una capa MTP (multi-token prediction) integrada en los propios pesos. Esta capa MTP es la que habilita la decodificacion especulativa sin necesidad de un modelo borrador separado: basta pasar `--spec-type draft-mtp` (o la variable `MTP=1` en los scripts) y se añaden unos 340 MiB de memoria CMM adicionales, con salida greedy identica a la decodificacion nativa.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base, numero de tokens, composicion del dataset ni sobre si se aplico RLHF o DPO. Lo que si documenta el repositorio es el proceso de adaptacion y cuantizacion realizado por AXERA-TECH: conversion a GGUF de 4 bits con cuantizacion hardware NVFP4, empaquetado del encoder visual en BF16 y compilacion del backend `ggml-axera` en la version `4206a7744`. La model card reporta ejecucion 100 % en NPU, sin fallback a CPU, y un `Mean KLD` de 0,0282 frente al modelo original en WikiText-2.

## Capacidades

- Generacion de texto conversacional en chino e ingles con ventana de 32K tokens por defecto.
- Comprension de imagenes: pipeline image-text-to-text con codificador visual nativo; en las pruebas de la model card identifica correctamente rotulos como `M150/SEVILLA`, `EMT MADRID` y `cero emisiones`.
- Razonamiento matematico: es el dominio con mayor velocidad con MTP activado (88,00 t/s en 4 nucleos, `mean_len` 3,20).
- Generacion de codigo: documentada como dominio de prueba con 80,83 t/s en MTP `n_max=2`.
- Decodificacion especulativa integrada (MTP) con `n_max` configurable a 2 o 3.
- Servicio compatible con la API OpenAI (`run.sh -s <puerto>`), con soporte de multiples peticiones concurrentes (hasta 8 vias en las pruebas).
- Aislamiento de instancias por afinidad fisica de nucleos NPU mediante `AXERA_CORES` y `AXERA_AFFINITY`, lo que permite dos instancias independientes en la misma placa.
- No se documenta soporte explicito de tool calling, function calling ni de modos de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Servidor de chat compatible con OpenAI en placa embebida: `run.sh -s 8080` levanta `llama-server` en 4 nucleos NPU con 32K de contexto y atiende peticiones mediante la API estandar, lo que permite integrarlo en aplicaciones existentes sin cambiar el cliente.
- Atencion al cliente multiusuario en el borde: con `NP=8` se logran 339,7 t/s agregados en decodificacion y 42,5 t/s por via en 8 conexiones simultaneas, suficiente para un servicio local de alta concurrencia sin GPU.
- Lectura de documentos e imagenes en dispositivo: `llama-mtmd-cli` con `mmproj-qwen3.5-4b-bf16.gguf` procesa la imagen en 131,2 ms y completa el primer token en 461,9 ms (4 nucleos), util para OCR y extraccion de texto en camaras o terminales industriales.
- Asistente de codigo offline: con MTP `n_max=2` genera 80,83 t/s en pruebas de codigo sobre NPU, adecuado para autocompletado o revision en entornos air-gapped.
- Despliegue multi-servicio aislado: dos instancias con `AXERA_CORES=2` y afinidades `0x0f` y `0xf0` mantienen el 98,2 % del rendimiento individual con 72,26 tok/s totales, permitiendo separar, por ejemplo, un servicio de produccion y otro de evaluacion en la misma placa.
- Razonamiento matematico y resolucion de problemas en modo 2 nucleos: con `AXERA_CORES=2 MTP=1 MTP_N_MAX=3` se alcanzan 58,43 t/s, liberando los otros dos nucleos para otra carga.
- Reproduccion de benchmarks in situ: `sh bench.sh` permite validar el rendimiento real de la placa frente a los numeros publicados (prefill 6.014-7.681 t/s, decode 68,0 t/s de pico).

## Benchmarks y rendimiento

Los datos disponibles no son de benchmarks academicos (MMLU, HumanEval, GSM8K) sino de rendimiento de inferencia medido por el autor en AX8860P con 4 nucleos NPU.

| Configuracion | Prefill 512 | Prefill 2048 | Decode total | Decode por via |
|---|---:|---:|---:|---:|
| 4 nucleos, `llama-bench` (pico) | 6.014 t/s | 7.681 t/s | 68,0 t/s | 68,0 t/s |
| 4 nucleos, B=1 | 3.668-3.729 t/s | 6.365-6.609 t/s | 57,6 t/s | 57,6 t/s |
| 4 nucleos, B=2 | 5.025-5.109 t/s | 6.847-6.919 t/s | 102,2 t/s | 51,1 t/s |
| 4 nucleos, B=4 | 5.890-6.028 t/s | 6.666-6.815 t/s | 184,5 t/s | 46,1 t/s |
| 4 nucleos, B=8 | 6.593-6.802 t/s | 6.639-6.778 t/s | 339,7 t/s (E2E 307,0) | 42,5 t/s |
| 4 nucleos, 8 vias con KV largo (8x2048) | no disponible | no disponible | 207,9-211,1 t/s | 19,4-21,7 t/s |
| 2 nucleos (`AXERA_CORES=2`) | 3.395-3.623 t/s | 4.131-4.174 t/s | 35,2-37,7 t/s | 35,2-37,7 t/s |

| Configuracion MTP | Math | Chino | Codigo | Ingles |
|---|---:|---:|---:|---:|
| 4 nucleos nativo | 66,09 t/s | 66,05 t/s | 66,20 t/s | 66,19 t/s |
| 4 nucleos MTP `n_max=2` | 84,16 t/s (1,27x) | 84,20 t/s (1,27x) | 80,83 t/s (1,22x) | 79,40 t/s (1,20x) |
| 4 nucleos MTP `n_max=3` | 88,00 t/s (1,33x) | 83,72 t/s (1,27x) | 77,84 t/s (1,18x) | 79,33 t/s (1,20x) |
| 2 nucleos nativo | 35,32 t/s | 35,05 t/s | 35,09 t/s | 35,21 t/s |
| 2 nucleos MTP `n_max=2` | 55,19 t/s (1,56x) | 53,67 t/s (1,53x) | 52,15 t/s (1,49x) | 53,29 t/s (1,51x) |
| 2 nucleos MTP `n_max=3` | 58,43 t/s (1,65x) | 55,63 t/s (1,59x) | 52,47 t/s (1,50x) | 51,41 t/s (1,46x) |

| Vision (bus.jpg, `--image-max-tokens 768`) | ViT NPU | TTFT | Decode imagen-texto |
|---|---:|---:|---:|
| 4 nucleos | 131,2 ms (E2E 142,8 ms) | 461,9 ms | 62,0-65,6 t/s |
| 2 nucleos | ~300 ms | 764,2 ms | 34,67 t/s |

| Aislamiento por nucleos (dos instancias simultaneas) | Instancia A (`0x0f`) | Instancia B (`0xf0`) | Total | Retencion |
|---|---|---|---:|---:|
| 2 x Qwen3.5-4B | pp512 2.301,0 / tg128 36,11 t/s | pp512 2.331,1 / tg128 36,15 t/s | 72,26 tok/s | 98,2 % |

No se han publicado resultados de benchmarks academicos en la informacion disponible. El unico dato de calidad de cuantizacion es `Mean KLD = 0,0282` sobre WikiText-2 frente al modelo original.

## Requisitos de hardware

- Placa objetivo: SoC AX8860 o AX8860P de AXERA, con 4 nucleos NPU; no es un modelo pensado para x86 ni para GPU de escritorio en esta distribucion.
- Memoria CMM consumida por instancia: aproximadamente 5,4-7,3 GiB segun el modo (8 vias con CMM 5,39 GiB; con codificador visual y 2 nucleos, 7,31 GiB). Una placa de 48 GiB CMM permite dos instancias en paralelo.
- MTP anade unos 340 MiB de CMM adicionales (pico 6.747-6.754 MB en 4 nucleos, 6.712-6.714 MB en 2 nucleos).
- Reparto por nucleos: 4 nucleos para maxima velocidad (68,0 t/s de pico), 2 nucleos con `AXERA_AFFINITY` para despliegues elastically o multi-instancia.
- No aplica el reparto habitual de VRAM de GPU de consumo: el binario es ARM64 y el backend es `ggml-axera`; no se documenta ejecucion en RTX 4090, A100 ni H100 con estos pesos.
- Despliegue: `llama-server` en el puerto 8080, `llama-cli`, `llama-completion`, `llama-mtmd-cli` para vision, `llama-bench` y `llama-perplexity`, todos incluidos en `bin/` (version `4206a7744`).
- Dependencias del sistema: solo bibliotecas estandar de la placa (`/opt/lib`, `/soc/lib`). Los scripts se ejecutan con `sh`.
- Latencia observada: 17,36 ms por paso en B=1, 21,68 ms en B=4; TTFT multimodal de 461,9 ms en 4 nucleos.
- Cierre: usar `Ctrl+C` (SIGINT) para liberar correctamente NPU y CMM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma de ejecucion | Estado |
|---|---|---|---|---|---|
| Qwen3.5-4B-AX8860-llama.cpp | 4,33 B | 32K por defecto | Apache 2.0 | NPU AX8860/AX8860P via `ggml-axera` | Publicado en HF (584 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | 4,33 B | no disponible en la informacion proporcionada | Apache 2.0 | No disponible | Disponible en HF |
| Alternativas de la misma categoria (GGUF de 4B en llama.cpp) | no disponible | no disponible | no disponible | CPU/GPU con mesa o CUDA | No disponible en la informacion proporcionada |

La comparativa no puede ampliarse con datos numericos porque la informacion proporcionada no incluye benchmarks del modelo base ni de alternativas. Cabe destacar que esta distribucion es la misma arquitectura que Qwen3.5-4B, por lo que no es un modelo distinto sino una compilacion especifica para NPU de AXERA; las cifras de rendimiento de la ficha corresponden exclusivamente a esa plataforma.

## Limitaciones y advertencias

- El repositorio es especifico de hardware: los binarios en `bin/` son ARM64 para AX8860/AX8860P con `ggml-axera`. No sirve como paquete genérico para GPU de escritorio ni para servidores x86.
- Los pesos estan en mxfp4 (4 bits), lo que implica una perdida de precision frente al modelo original; el autor reporta `Mean KLD = 0,0282`, pero no se publican evaluaciones de calidad por tarea.
- Riesgo de alucinacion propio de un modelo de 4 B en cuantizacion de 4 bits, especialmente en tareas de analisis de imagen y razonamiento multi-paso; en produccion conviene validar la salida con comprobaciones adicionales.
- La model card solo declara chino e ingles como idiomas; no se garantiza rendimiento para castellano u otros idiomas.
- Al arrancar en 2 nucleos el rendimiento de decodificacion cae a 35,2-37,7 t/s sin MTP; con vision, el TTFT sube a 764,2 ms y el decode a 34,67 t/s.
- La decodificacion especulativa MTP produce salida identica solo en modo greedy segun el autor; con muestreo aleatorio el comportamiento no se documenta.
- El cierre del servicio debe hacerse con SIGINT; terminaciones forzadas pueden dejar CMM o nucleos NPU sin liberar.
- La licencia Apache 2.0 permite uso comercial, pero al ser una derivacion conviene revisar tambien las condiciones del modelo base Qwen/Qwen3.5-4B.
- La model card procede de un autor de terceros (AXERA-TECH) y los datos de rendimiento son de mediciones propias en placa, no de evaluaciones independientes.
- No se documenta soporte de tool calling, function calling, audio ni modos de razonamiento extendido en el material disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio llama.cpp (backend ggml-axera): no disponible en la informacion proporcionada
- Repositorio del backend de AXERA: no disponible en la informacion proporcionada
- Documentacion de la placa AX8860/AX8860P: no disponible en la informacion proporcionada
