# graysurf/Qwen4-35B-A3B-Sushi-STQ-6bpw

## Resumen

`graysurf/Qwen4-35B-A3B-Sushi-STQ-6bpw` es una cuantizacion comunitaria no oficial del modelo base `Qwen/Qwen4-35B-A3B`, empaquetada en el formato Sushi STQ a aproximadamente 6 bits por peso (6 bpw). El pack esta pensado para el runtime Sushi sobre Apple silicon (Mac con chip M-series) y reduce el peso residente en memoria en unos 7,21 GiB respecto al pack de referencia de 8 bpw, manteniendo una calidad y velocidad muy cercanas segun las mediciones del autor. El modelo base es un MoE multimodal (image-text-to-text) de la familia Qwen4, con 35B de parametros totales y 3B activos.

La relevancia de este pack es practica: permite ejecutar un modelo MoE de 35B en memoria unificada de un Mac de gama alta (el autor lo construyo en un Mac Studio M5 Ultra con 96 GiB) con un peso residente de 26,78 GiB, lo que deja margen para contexto largo, vision y slots concurrentes. No esta afiliado ni respaldado por el equipo de Qwen ni por los autores de Sushi, y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal, transformer con mezcla de expertos; el modelo base incluye MTP (multi-token prediction) segun la receta de build |
| Parametros totales | 35B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible (el autor evaluo hasta 16k en velocidad; no se declara ventana maxima) |
| Tipos de cuantizacion | STQ K6 para expertos enrutados (codebook SPEC1, tabla spec1-w16, escalas de salida svh); tronco y lm_head en GPTQ afin de 8 bits con group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Sushi STQ (safetensors), libreria `sushi` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con capacidad multimodal de entrada de imagen y texto (`image-text-to-text`) y soporte de MTP (multi-token prediction) en la revision `c93e56b8` (actualizacion MTP del 2026-12-07). Este pack concreto no se ha entrenado: es una cuantizacion post-entrenamiento del modelo base.

La receta de cuantizacion se construyo con `bento` 1.10.0 (Sushi release 1.10.0) usando calibracion con la mezcla integrada de 65.536 tokens. Los expertos enrutados se cuantizan a STQ K6 con codebook SPEC1 y tabla `spec1-w16`, mientras que el tronco y el `lm_head` se cuantizan a GPTQ afin de 8 bits con grupo de 64. No se aplicaron escalas de Fisher ni alineacion KL extremo a extremo porque el codificador publico no puede generarlas, por lo que el resultado puede diferir ligeramente de un pack oficial de 6 bpw si llegara a publicarse. El empaquetado se realizo en un Mac Studio (M5 Ultra, 96 GiB) en unos 77 minutos.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Entrada multimodal de imagen y texto (`image-text-to-text`), heredada del modelo base.
- Razonamiento y generacion de codigo: el autor evaluo con fixtures de codigo y prosa (`code8-prose8`).
- Soporte de tool calling / function calling: 30/30 llamadas validas en prompts fijos a temperatura 0 mediante endpoint de chat estilo OpenAI, sin argumentos malformados.
- Decodificacion especulativa mediante MTP del modelo base (activo en las pruebas de velocidad).
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con memoria unificada: el pack cabe con 26,78 GiB de pesos residentes (kv8, MTP y vision activos, 1 slot), lo que permite ejecutar un MoE de 35B en un Mac Studio sin GPU dedicada.
- Generacion de codigo asistida en local: el modelo mantiene top-1 de 95,89% en la fixture `code8-prose8` frente al 8 bpw, adecuado para autocompletado y chat de programacion en entornos sin conexion.
- Automatizacion con tool calling: las 30 llamadas de prueba resultaron validas, por lo que puede integrarse en agentes que invocan funciones via API de chat compatible con OpenAI.
- Procesamiento de documentos con imagenes: la pipeline `image-text-to-text` permite extraer y razonar sobre contenido de capturas o documentos escaneados.
- Prototipado de agentes multi-paso: el MTP y la ventana de contexto (probada hasta 16k) permiten sesiones de razonamiento encadenado, aunque el autor no evaluo sesiones agenticas largas.
- Evaluacion comparativa de cuantizaciones: util como referencia de 6 bpw frente al pack de 8 bpw para medir el compromiso calidad/memoria en KLD y top-1.
- Despliegue en portatiles Apple de gama alta: con 26,78 GiB de pesos, un Mac con 48-64 GiB de memoria unificada puede alojar el modelo con margen para contexto.

## Benchmarks y rendimiento

Calidad medida con `sushi kld compare` (profesor = BF16, `--kv-quant 16 --qwen-gdn 32 --no-mtp --tokens 512 --ctx-size 8192`, fixtures propias de 16x512):

| Fixture | 8 bpw KLD / top-1 | 6 bpw KLD / top-1 | Diferencia |
|---|---:|---:|---:|
| 8cat | 0,03248 / 95,33% | 0,03279 / 95,31% | +0,0003 / -0,01 pt |
| code8-prose8 | 0,03241 / 95,94% | 0,03320 / 95,89% | +0,0008 / -0,05 pt |

Memoria (`sushi memory-bill`, kv8, MTP activo, vision activo, 1 slot):

| Metrica | 8 bpw | 6 bpw |
|---|---:|---:|
| Pesos residentes | 33,99 GiB | 26,78 GiB |

El ahorro es de 7,21 GiB (7,7 GB). El tamano en disco es de 65,06 GiB, de los cuales 38,15 GiB corresponden a la tabla de n-gramas.

Velocidad de decodificacion (`sushi bench`, kv8, MTP, host inactivo): el 6 bpw alcanza entre el 98% y el 116% de los tok/s del 8 bpw en contextos de 4k, 8k y 16k sobre prompts de codigo y prosa (ejecuciones unicas; la aceptacion del borrador MTP hace variar cada escalon).

Tool calls: 30/30 llamadas validas tanto en 6 bpw como en 8 bpw a temperatura 0, sin argumentos malformados.

## Requisitos de hardware

- Pesos residentes: 26,78 GiB con kv8, MTP y vision activos y 1 slot (medido con `sushi memory-bill`).
- Tamano en disco: 65,06 GiB, de los cuales 38,15 GiB son la tabla de n-gramas.
- GPU recomendadas: el runtime Sushi esta orientado a Apple silicon; el pack se construyo en un Mac Studio M5 Ultra con 96 GiB. No se proporcionan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato STQ y la libreria `sushi` son especificos del runtime Sushi en Apple silicon.
- Opciones de despliegue: Sushi 1.10.0 (`sushi serve`, `sushi memory-bill`, `sushi bench`, `sushi kld compare`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: el 6 bpw rinde entre el 98% y el 116% de los tok/s del 8 bpw en contextos de 4k, 8k y 16k; no se publican valores absolutos de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD 8cat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graysurf/Qwen4-35B-A3B-Sushi-STQ-6bpw | 35B totales / 3B activos | No disponible (probado hasta 16k) | 0,03279 | Apache-2.0 | Hugging Face, formato Sushi STQ |
| beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw | 35B totales / 3B activos | No disponible | 0,03248 | Apache-2.0 | Hugging Face, formato Sushi STQ |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Referencia (profesor) | Apache-2.0 | Hugging Face, safetensors |

El pack de 6 bpw ocupa 7,21 GiB menos de pesos residentes que el de 8 bpw con una diferencia de KLD de +0,0003 en `8cat` y +0,0008 en `code8-prose8`, y top-1 practicamente identico (-0,01 y -0,05 puntos).

## Limitaciones y advertencias

- Es un build comunitario no oficial, sin afiliacion ni respaldo del equipo de Qwen ni de los autores de Sushi.
- Sin escalas de Fisher ni alineacion KL extremo a extremo, por lo que puede diferir de un hipotetico pack oficial de 6 bpw.
- Las mediciones son ejecuciones unicas en una sola maquina, con fixtures propias; no se midio ruido entre ejecuciones.
- No se evaluaron contexto largo, vision ni sesiones agenticas largas.
- No se probo con contextos muy grandes ni con muchos slots concurrentes.
- El conjunto de tool calls es facil y ambos packs lo saturan, por lo que solo demuestra que las llamadas simples no regresionaron.
- La tabla de n-gramas ocupa 38,15 GiB de los 65,06 GiB en disco, un coste de almacenamiento considerable.
- Idioma y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/graysurf/Qwen4-35B-A3B-Sushi-STQ-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia 8 bpw: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw
