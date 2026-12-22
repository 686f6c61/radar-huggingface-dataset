# karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win12G-DFlash-VTQ es un paquete GGUF cuantizado de forma agresiva del modelo Gemma 4 31B IT, derivado de `nvidia/Gemma-4-31B-IT-NVFP4` y combinado con un drafter de decodificacion especulativa (`z-lab/gemma-4-31B-it-DFlash`). Lo publica el usuario karwin7664 (repo `karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ`) y esta pensado para ejecutarse en GPUs Blackwell de consumo (RTX 5070 12 GB, RTX 5060 Ti 16 GB, RTX 5080) mediante el runtime propio BlackwellXceed-Dense (`bxd` v0.3.0+).

El paquete aplica una receta de cuantizacion mixta VTQ (VTQ_T3 en atencion y FFN global, VTQ_T2P5 en FFN local, VTQ_T3P5 en la cabeza de salida, NVFP4 en embeddings) que comprime el modelo principal a 2.87 bpw (10.26 GiB en disco, SQNR de 14.95 dB). Incluye ademas un drafter DFlash de 5 capas en dos variantes (VTQ_T3 y NVFP4) y la torre de vision de 27 capas en F16 como `mmproj`. El objetivo declarado es habilitar contexto de 64K sin offload en 16 GB (Linux) o 48K en Windows WDDM, y mantener entre el 86 % y el 96 % de las capas FFN en VRAM en 12 GB mediante streaming hibrido PCIe/AVX2.

Su relevancia radica en que demuestra tecnicas de compresion extrema (sub-3 bpw) combinadas con decodificacion especulativa y cuantizacion NVFP4 nativa de Blackwell para llevar un modelo de 31B a GPUs de consumo, algo que con cuantizaciones convencionales de 4 bits no cabe en 12 GB con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B) con torre de vision de 27 capas y drafter DFlash de 5 capas para decodificacion especulativa |
| Parametros totales | 575.743.536 segun metadatos del Hub (el nombre del modelo indica 31B; el dato de metadatos no es coherente con la nomenclatura) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 64K sin offload en 16 GB (Linux); 48K en Windows WDDM; 64K en modo autorregresivo en Windows |
| Tipos de cuantizacion | VTQ_T3, VTQ_T2P5, VTQ_T3P5, NVFP4, F16 (torre de vision) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT en su variante NVFP4 publicada por NVIDIA, un transformer denso con capacidades multimodales (torre de vision de 27 capas). Sobre ese base, el autor aplica una receta de cuantizacion post-entrenamiento denominada VTQ con precisiones diferenciadas por bloque: VTQ_T3 para atencion y FFN global, VTQ_T2P5 para FFN local, VTQ_T3P5 para la cabeza de salida y NVFP4 para los embeddings, logrando un promedio de 2.87 bpw con un SQNR medido de 14.95 dB.

La innovacion principal es la combinacion de tres piezas: (1) cuantizacion sub-3 bpw especifica para el target `sm_120a` de Blackwell; (2) un drafter DFlash de 5 capas y batch 16 (`B=16`) que acelera la generacion mediante decodificacion especulativa, disponible en VTQ_T3 (572.4 MiB) y NVFP4 (824.2 MiB); y (3) un esquema de streaming hibrido PCIe/AVX2 en 3 vias que permite mantener en VRAM entre el 86 % y el 96 % de las capas FFN en GPUs de 12 GB sin agotar memoria. No se dispone de informacion sobre el dataset de entrenamiento, tokens vistos ni procesos de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles, coreano y otros idiomas multilingues.
- Capacidades de vision mediante la torre de vision de 27 capas incluida como `mmproj` en F16 (modo `--vision-mode stream`, 153 MiB de VRAM).
- Decodificacion especulativa con drafter DFlash de 5 capas, con metricas de aceptacion reportadas (E[τ] de 3.54 a 11.59 segun tarea).
- Contexto largo de hasta 64K tokens sin offload en GPUs de 16 GB (Linux).
- Ejecucion en GPUs Blackwell de consumo mediante el runtime `bxd` (BlackwellXceed-Dense v0.3.0+).
- No se menciona soporte explicito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente local en GPU de 12 GB: el modelo permite ejecutar un 31B cuantizado a 2.87 bpw en una RTX 5070 12 GB manteniendo el 86-96 % de las capas FFN en VRAM, adecuado para asistentes personales con privacidad total y sin dependencia de la nube.
- Analisis de documentos largos en 16 GB: con 64K de contexto sin offload en Linux, se pueden procesar contratos, informes o codebases completos en una RTX 5060 Ti o 5080 sin fragmentar la entrada.
- Procesamiento multimodal de imagenes: la torre de vision en F16 permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados con calidad sin perdida en el encoder visual.
- Generacion de codigo asistida de baja latencia: las metricas medidas en RTX 5060 Ti (168 tok/s en `code_c1`, 228 tok/s en `structured_c1`) lo hacen viable para autocompletado y generacion de codigo estructurado en local.
- Despliegue en entornos Windows con WDDM: el paquete incluye configuracion especifica para 48K de contexto en Windows, util para estaciones de trabajo con GPU de consumo sin entorno Linux.
- Prototipado e investigacion de tecnicas de cuantizacion: sirve como referencia reproducible de recetas VTQ + NVFP4 + decodificacion especulativa para investigadores que estudien compresion extrema de LLMs.
- Servidor local de inferencia via `bxd serve`: expone una API HTTP en el puerto 8080, integrable en pipelines internos de generacion de texto o analisis de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de velocidad en hardware real (RTX 5060 Ti 16 GB, Windows, `Win12G-DFlash + DF VTQ_T3`, temperatura 0.0, `--no-relax`):

| Tarea | Throughput | E[τ] | Lossless |
|---|---|---|---|
| EN `structured_c1` | 228.37 tok/s | 11.59 | si |
| EN `code_c1` | 168.08 tok/s | 8.23 | si |
| EN `prose_c1` | 78.75 tok/s | 3.54 | si |

## Requisitos de hardware

- VRAM estimada: el modelo principal ocupa 10.26 GiB en disco a 2.87 bpw; con el drafter VTQ_T3 (572.4 MiB) y la torre de vision (153 MiB en modo stream) el total ronda los 11-12 GB, lo que permite ejecucion completa en 16 GB y ejecucion con streaming en 12 GB.
- GPU recomendadas: RTX 5070 12 GB (streaming hibrido PCIe/AVX2), RTX 5060 Ti 16 GB y RTX 5080 16 GB (contexto 64K sin offload en Linux). Requiere arquitectura Blackwell (`sm_120a`).
- Cabe en GPU de consumo: si, en RTX 5070, RTX 5060 Ti y RTX 5080. No es compatible con GPUs anteriores a Blackwell segun los tags del modelo.
- Opciones de despliegue: runtime propietario `bxd` (BlackwellXceed-Dense v0.3.0+) mediante `bxd serve`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 228.37 tok/s en tareas estructuradas, 168.08 tok/s en codigo y 78.75 tok/s en prosa, medidos en RTX 5060 Ti 16 GB con decodificacion especulativa activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-Win12G-DFlash-VTQ | 31B (nombre) | 64K (Linux 16 GB) / 48K (Win) | 2.87 bpw VTQ + NVFP4 | other | Blackwell 12-16 GB |
| BX-Gemma-4-31B-Win16G-DFlash-VTQ | 31B (nombre) | 16K-32K | 3.34 bpw VTQ | other | Blackwell 16 GB |
| nvidia/Gemma-4-31B-IT-NVFP4 | 31B (nombre) | no disponible | NVFP4 | other | Blackwell (mayor VRAM) |

El modelo comparado de la misma familia (Win16G) prioriza fidelidad de pesos (3.34 bpw) a costa de menor contexto (16K-32K), mientras que Win12G sacrifica precision para habilitar 48K-64K en GPUs de 12-16 GB. Respecto al base NVFP4 de NVIDIA, esta variante reduce el footprint en disco a 10.26 GiB y anade decodificacion especulativa y streaming hibrido.

## Limitaciones y advertencias

- La cuantizacion a 2.87 bpw con SQNR de 14.95 dB implica perdida de fidelidad considerable frente al modelo original; el autor recomienda la variante Win16G (3.34 bpw) si se necesita mayor precision.
- Requiere hardware Blackwell (`sm_120a`) y el runtime `bxd`, lo que limita la portabilidad y la integracion con stacks estandar (vLLM, llama.cpp, Ollama).
- La licencia es "other" heredada del modelo base Gemma 4; es necesario revisar los terminos de uso comercial del modelo original antes de desplegarlo en produccion.
- Los metadatos del Hub indican 575.743.536 parametros, incoherente con la nomenclatura de 31B; conviene verificar el modelo base antes de asumir el tamano real.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay evaluaciones de seguridad ni de sesgos publicadas.
- El soporte de idiomas se limita a ingles, coreano y multilingue generico; el rendimiento en castellano no esta verificado.
- En Windows WDDM el contexto maximo se reduce a 48K (64K solo en modo autorregresivo o en Linux).
- El rendimiento en 12 GB depende de streaming PCIe/AVX2, lo que puede introducir latencia adicional no cuantificada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- Variante de mayor fidelidad: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- README en coreano: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ/blob/main/README.ko.md
