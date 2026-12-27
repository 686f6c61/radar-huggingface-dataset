# Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom

## Resumen
`Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom` es un paquete de inferencia nativo del runtime HRX Loom (`v0.3.0`) para el modelo MoE open source `openbmb/MiniCPM5-15B-A2.5B`, cuantizado en formato Q4_K_M. Lo publica el usuario Kawlyn como parte de su bateria de benchmarks de runtime en GPU AMD, con builds especificos para RDNA 4 (gfx1201) y RDNA 3 (gfx1103).

El modelo base es un transformer Mixture-of-Experts de 15.002.556.640 parametros totales con 2,5B de parametros activos, 160 expertos de los cuales se activan 16 por token, y una ventana de contexto de 32.768 tokens. El paquete ocupa 9,1 GB en el Hub (menciona 8,5 GiB de pesos y 2,1 GiB de pool KV para el contexto completo).

Su relevancia radica en que no es un GGUF generico para llama.cpp, sino un bundle precompilado con IREE/HRX Loom para acelerar MoE sobre GPU integrada y dedicada de AMD, con servidor OpenAI-compatible y resultados medidos en RX 9070 XT, Radeon 780M y Ryzen Z1 Extreme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 160 expertos con 16 activos por token |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (con matriz de importancia, imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle HRX Loom (libreria `hrx-loom`) con compilacion IREE por target (`@rdna4`, `@rdna3`) |

## Arquitectura y entrenamiento
El modelo base `openbmb/MiniCPM5-15B-A2.5B` es una red MoE de 160 expertos con enrutamiento que activa 16 expertos por token, lo que da un cociente de 15B parametros totales frente a 2,5B activos. Esta relacion reduce el coste de inferencia frente a un modelo denso de 15B a cambio de mayor huella de memoria. El paquete Q4_K_M aplica cuantizacion de 4 bits con importancia de matriz (imatrix) y se compila con IREE sobre HRX Loom v0.3.0 para los perfiles `gfx1201` (RX 9070 XT) y `gfx1103` (Radeon 780M, Ryzen Z1 Extreme).

No se dispone de informacion sobre composicion del dataset de entrenamiento, numero de tokens, fases de RLHF/DPO ni innovaciones de attention. El bundle expone el conmutador de razonamiento (`enable_thinking`) heredado del modelo base mediante `chat_template_kwargs` en el endpoint OpenAI-compatible; las instrucciones sobre etiquetas think se delegan a la model card del modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno, segun el tag `conversational` y el endpoint `/v1/chat/completions`.
- Modo de razonamiento conmutable: `enable_thinking` puede activarse o desactivarse por peticion mediante `chat_template_kwargs`.
- Atencion a contexto largo de hasta 32.768 tokens, validada con una prueba Mini-NIAH (3/3).
- Servidor OpenAI-compatible: el paquete arranca con `loom-serve` y expone `/v1/chat/completions`.
- Inferencia sobre GPU AMD RDNA 4 y RDNA 3 mediante IREE-AMDGCN, sin capa de traduccion a otra libreria.
- Capacidades de codigo: el autor reporta throughput de decodificacion en tarea de codigo (160,2 tok/s en RX 9070 XT).
- No disponible: vision, audio, tool calling, function calling, agentes y multi-step reasoning no aparecen documentados en la informacion disponible.
- Idiomas: no disponible (no se enumeran lenguas soportadas).

## Casos de uso
- Servidor local de chat en escritorio con GPU AMD: arrancar `loom-serve --device=amdgpu://0 --model=./model.json` y consumir `/v1/chat/completions` desde cualquier cliente compatible con la API de OpenAI. Adecuado porque el bundle evita compilar IREE y ya trae kernels para RDNA 4 y RDNA 3.
- Asistente de codigo en tiempo real sobre una RX 9070 XT: con 160,2 tok/s de decodificacion en tarea de codigo y 10.291,5 tok/s de prefill a 1K, el modelo permite completado y refactorizacion interactivos en IDE local sin salir del equipo.
- Procesado de documentos y resumen con ventana larga: los 32.768 tokens de contexto, validados con Mini-NIAH, permiten ingerir informes o log completos en una sola pasada y generar resumenes o extracciones.
- Despliegue en portatil de memoria unificada (Legion Go, Ryzen Z1 Extreme): con `@rdna3` se logran alrededor de 44,3 tok/s de decodificacion, suficiente para asistencia offline en movilidad.
- Automatizacion batch en iGPU Radeon 780M: con 20,1 tok/s de decodificacion y 666,9 tok/s de prefill a 1K sobre DDR5, sirve para clasificacion, extraccion de datos estructurados o generacion de borradores sin GPU dedicada.
- Evaluacion comparativa de runtimes en AMD: integrar los numeros publicados de Loom frente a Lemonade y otros entornos en el dashboard del proyecto para decidir que runtime usar en produccion.

## Benchmarks y rendimiento
Datos medidos por el autor con HRX Loom 0.3.0 y `enable_thinking: false`:

| GPU | Target | Carga | TTFT | Decodificacion (ensayo) | Decodificacion (codigo) | Prefill 1K | Prefill 8K | Mini-NIAH |
|---|---|---|---|---|---|---|---|---|
| Radeon RX 9070 XT (16 GB) | `@rdna4` | 2,02 s | 26,4 ms | 180,1 tok/s | 160,2 tok/s | 10.291,5 tok/s | 9.694,7 tok/s | 3/3 |
| Legion Go Z1 Extreme (12 GB GTT) | `@rdna3` | 67,7 s | 1.968 ms | 44,3 tok/s | no disponible | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | `@rdna3` | 2,02 s | 315,0 ms | 20,1 tok/s | 17,6 tok/s | 666,9 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Pesos: 8,5 GiB con Q4_K_M.
- Pool KV: 2,1 GiB para los 32.768 tokens de contexto; el repo en el Hub ocupa 9,1 GB.
- En 16 GB de memoria unificada el bundle queda cerca del techo de 12 GB GTT de dispositivos como Legion Go / Z1 Extreme.
- Caben en GPU de consumo de 12 GB o mas (Radeon 780M con DDR5, Ryzen Z1 Extreme) y con holgura en 16 GB (RX 9070 XT).
- GPU recomendadas por el autor: AMD RX 9070 XT (gfx1201) y AMD Radeon 780M / Ryzen Z1 Extreme (gfx1103). No se documentan targets NVIDIA ni CUDA.
- Despliegue: HRX Loom (`l真想`loom-serve`), sin dependencia de vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Latencia y throughput medidos: TTFT de 26,4 ms en RX 9070 XT, 315 ms en 780M y 1.968 ms en Z1 Extreme; throughput de decodificacion entre 20,1 y 180,1 tok/s segun hardware.

## Comparativa con modelos similares

| Aspecto | Este bundle (MiniCPM5-15B-A2.5B Q4_K_M, Loom) | MiniCPM5-15B-A2.5B (safetensors, base) | GGUF generico para llama.cpp |
|---|---|---|---|
| Parametros totales | 15B | 15B | 15B |
| Parametros activos | 2,5B | 2,5B | 2,5B |
| Contexto | 32.768 | 32.768 | 32.768 |
| Cuantizacion | Q4_K_M con imatrix | BF16/FP16 original | Q4_K_M y otras |
| Runtime objetivo | HRX Loom con IREE | Transformers / vLLM / TGI | llama.cpp, Ollama, LM Studio |
| Aceleracion GPU AMD | Si, precompilada para gfx1201 y gfx1103 | Segun runtime | Si, compilada en el cliente |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Rendimiento publicado | 180,1 tok/s en RX 9070 XT | no disponible | no disponible |

No hay comparativas con modelos de otro autor en la informacion disponible.

## Limitaciones y advertencias
- Paquete especifico de runtime: solo funciona con HRX Loom v0.3.0, no es un GGUF portable para llama.cpp pese a la etiqueta `gguf`.
- Targets de GPU limitados a AMD RDNA 4 y RDNA 3; no hay builds para NVIDIA ni CUDA.
- En dispositivos de 16 GB de memoria unificada el bundle se acerca al limite de 12 GB GTT con contexto maximo.
- Descargas en el Hub: 0; no hay evidencia de uso comunitario ni validacion independiente.
- Mini-NIAH 3/3 indica retencion basica, no garantia de calidad en todas las tareas de contexto largo.
- No hay datos de idiomas soportados; no asumir calidad multilingue sin evaluarla.
- Riesgo de alucinacion no cuantificado; no se publican resultados de MMLU u otros benchmarks generales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (OpenBMB): verificar los terminos del modelo base.
- El conmutador `enable_thinking` se maneja con `chat_template_kwargs`; errores en la plantilla pueden degradar la salida.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Repositorio de benchmarks y scripts de build: https://github.com/kawlyn/rx9070xt-loom-models
- Dashboard interactivo de benchmarks: https://kawlyn.github.io/rx9070xt-loom-models/
