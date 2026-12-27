# AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp

## Resumen

DeepSeek-V4.1-Flash-AX8860-llama.cpp es un paquete de despliegue listo para ejecutar el modelo DeepSeek-V4.1-Flash sobre hardware NPU AX8860 de AXERA, utilizando llama.cpp con el backend ggml-axera. Lo publica AXERA-TECH y no contiene los pesos del modelo, sino los activos ligeros de ejecucion: binarios estaticos, contenedores de kernels AOT `.axmodel`, interfaz web y scripts de arranque. Los pesos oficiales (476 GB en formato ModelOpt NVFP4) se referencian desde nvidia/DeepSeek-V4.1-Flash-NVFP4 y deepseek-ai/DeepSeek-V4.1-Flash.

El modelo base es un transformer MoE con arquitectura de comparticion de KV entre capas (CED de 20 capas) y soporte de decodificacion especulativa mediante MTP DSpark de 3 capas. La configuracion objetivo son 4 NPU AX8860 conectadas por PCIe Gen4x4 con interconexion C2C NeuLink y memoria compartida AXSHMEM, sin `libaxccl`. El repositorio ocupa 2.8 GB e incluye 251 kernels `.axmodel` (327.6 MiB) que cubren contextos de 4K a 256K tokens con concurrencia de hasta 8 peticiones.

Su relevancia radica en que demuestra inferencia de un MoE de gran tamano (hasta 262.144 tokens de contexto) sobre aceleradores NPU discretos con un rendimiento medido superior a 5.000 tok/s en prefill y entre 53 y 88 tok/s en decode segun configuracion, con licencia MIT y compatibilidad con endpoints estandar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con comparticion de KV entre capas (20L CED) y MTP DSpark de 3 capas |
| Parametros totales | No disponible (pesos oficiales de 476 GB en NVFP4) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4 (oficial ModelOpt), MXFP8/BF16 para LM-Head |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | GGUF (shell de tokenizer sin tensores), kernels `.axmodel` AOT; pesos upstream en NVFP4 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash emplea una arquitectura MoE con una innovacion clave: las 20 primeras capas (CED-L20) codifican de forma completa y escriben en una KV compartida, mientras que solo el tramo final (capas L20-L39) se ejecuta durante el prefill para emitir los logits del primer token. Esto reduce el coste de prefill en contextos largos frente a un prefill completo de 40 capas. El repositorio de AXERA implementa esta estrategia como "20L CED-L20" y soporta contextos de 4K a 256K en un unico paquete de kernels.

Para decodificacion, se anade un MTP DSpark de 3 capas con decodificacion especulativa y propuesta N-gram en complejidad O(1), con salida temprana por confianza y K adaptativo. La cuantizacion NVFP4 proviene de ModelOpt (NVIDIA), y la LM-Head opera en MXFP8/BF16 en chip. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento de multiples pasos y resolucion de problemas matematicos (escenario "maths" medido en los benchmarks del autor).
- Generacion de codigo, con soporte de muestreo recomendado (`temp=0.7, top_p=0.8`).
- Traduccion chino-ingles.
- Generacion de Markdown estructurado (incluye tablas).
- Soporte de contexto largo hasta 262.144 tokens con cache de prefijo y cache LRU+TTL con vencimiento.
- Decodificacion especulativa con MTP DSpark y N-gram, activada por defecto.
- Concurrencia multiusuario (`-np 1..8`) con memoria compartida entre procesos (AXSHMEM).
- Interfaz web integrada con renderizado de formulas LaTeX, resaltado de codigo multilingue y parseo de documentos en multiples formatos.
- Compatibilidad con endpoints de llama.cpp.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto y cache de prefijo (TTFT caliente de 290,8 ms en el cuarto turno segun el autor), lo que permite reutilizar historial largo sin reprocesar.
- Generacion de codigo asistida: con aceptacion especulativa del 52,1% en codigo y 62,85 tok/s de media (86,82 tok/s de pico), es adecuado para autocompletado y generacion de fragmentos en un IDE integrado por API local.
- Traduccion chino-ingles en produccion: escenario medido con 55,92 tok/s de media y TTFT caliente de 38 ms, util para pipelines de traduccion por lotes con baja latencia.
- Extraccion y generacion de tablas Markdown: el mayor rendimiento medido (72,92 tok/s de media, 61% de aceptacion especulativa) encaja con tareas de estructuracion de datos y resumenes tabulares.
- Documentos de contexto largo (hasta 256K tokens): con 4.515 tok/s de prefill en 256K y 79,4 GiB de CMM de pico, sirve para analisis de expedientes, contratos o codigos extensos.
- Servicio multiusuario en edge/on-premise: con `-np 8` alcanza 88 tok/s agregados y 98,31 tok/s de pico, adecuado para un asistente interno desplegado sobre NPU locales sin GPUs de datacenter.
- Resolucion de problemas matematicos: escenario medido con 53,33 tok/s de media y TTFT caliente de 453 ms, util para tutores o asistentes de calculo.
- Chat conversacional con interfaz web propia: el repositorio incluye Web UI con renderizado LaTeX y selector de ventana 4K-256K, lo que permite demos o entornos de evaluacion sin desarrollo adicional.

## Benchmarks y rendimiento

Medidos por el autor sobre 4xAX8860 (NPU 1000 MHz, LPDDR5X 7496 Mbps, 239,9 GB/s por chip, 959,5 GB/s agregados, AXCL 3.1.0/3.2.0):

| Escenario | Plain (tok/s) | Con投机 spec. (tok/s) | Pico 1s (tok/s) | TTFT caliente | Aceptacion |
|---|---:|---:|---:|---:|---:|
| Codigo (greedy) | 32,62 | 62,85 | 86,82 | 280 ms | 52,1% |
| Traduccion zh->en (greedy) | 31,92 | 55,92 | 69,59 | 38 ms | 48,0% |
| Tabla Markdown (greedy) | 31,32 | 72,92 | 104,91 | 245 ms | 61,0% |
| Matematicas (greedy) | 32,52 | 53,33 | 74,08 | 453 ms | 40,8% |
| Ensayo chino (greedy) | 30,17 | 39,63 | 52,31 | 233 ms | 26,6% |
| Historia inglesa (greedy) | 31,04 | 35,48 | 44,02 | 202 ms | 24,3% |
| Codigo (temp=0,7, top_p=0,8) | 33,77 | 66,37 | 87,13 | 278 ms | 55,2% |

| Prefill (20L CED) | Tok/s |
|---|---:|
| 4K | 4.624,3 |
| 16K | 5.177,4 |
| 32K | 5.230,0 (pico) |
| 64K | 5.157,8 |
| 128K | 4.781,2 |
| 256K | 4.515,0 |

| Concurrencia (`-np 8 -c 262144`) | TTFT medio | Agregado medio/pico | E2E medio/pico |
|---|---:|---:|---:|
| N = 1 | 300,3 ms | 60,89 / 68,39 | 56,45 / 63,82 |
| N = 2 | 1.008,8 ms | 66,69 / 67,90 | 47,69 / 49,41 |
| N = 4 | 2.102,1 ms | 84,95 / 98,31 | 60,80 / 69,58 |
| N = 8 | 2.441,5 ms | 88,00 / 91,80 | 55,02 / 58,44 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones de sistema del autor, no de calidad del modelo.

## Requisitos de hardware

- Plataforma objetivo: 4xAXERA AX8860 NPU por PCIe Gen4x4, con interconexion NeuLink C2C y memoria compartida AXSHMEM entre 4 procesos.
- Memoria: LPDDR5X a 7496 Mbps; pico de CMM de 79,4 GiB con contexto de 256K y salida limpia (ΔCMM = 0 B, SHM = 0).
- Software: AXCL 3.1.0 o 3.2.0, sin `libaxccl` ni `.so` personalizados; llama.cpp con backend ggml-axera compilado de forma estatica en C++.
- Pesos: los 476 GB de pesos oficiales NVFP4 no estan incluidos en el repositorio (2,8 GB) y deben cargarse desde nvidia/DeepSeek-V4.1-Flash-NVFP4 o deepseek-ai/DeepSeek-V4.1-Flash.
- No cabe en GPU consumer; no hay datos de despliegue en RTX 4090, A100 ni H100 en la informacion disponible.
- Opciones de despliegue documentadas: llama.cpp con backend ggml-axera, scripts de arranque incluidos y Web UI integrada; no se documenta vLLM, Ollama ni TGI para esta configuracion.
- Throughput y latencia: ver la seccion de benchmarks (4.515-5.230 tok/s en prefill, 31-88 tok/s en decode segun modo y concurrencia, TTFT caliente desde 38 ms).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos competidores en la misma plataforma NPU ni de resultados de calidad del modelo base en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash (base) | No disponible (476 GB NVFP4) | No disponible | MIT | deepseek-ai/DeepSeek-V4.1-Flash |
| DeepSeek-V4.1-Flash-NVFP4 | No disponible (476 GB) | No disponible | MIT | nvidia/DeepSeek-V4.1-Flash-NVFP4 |
| AX8860-llama.cpp (este repo) | Shell sin tensores (2,8 GB) | 262.144 tokens | MIT | AXERA-TECH en Hugging Face |
| Alternativas en GPU | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos; descargar solo este repo no permite ejecutar el modelo sin los 476 GB de pesos upstream.
- El despliegue esta ligado a hardware AXERA AX8860 y a AXCL 3.1/3.2; no es portable a GPU o CPU sin cambios.
- Idiomas soportados limitados a chino e ingles; no se documenta calidad en castellano.
- Las cifras de rendimiento son del autor, en su banco de pruebas, y no equivalen a benchmarks de calidad (no hay MMLU, HumanEval ni GSM8K).
- La decodificacion especulativa depende del contenido: la aceptacion cae al 24,3% en historia inglesa y 26,6% en ensayo chino, con menor ganancia.
- Los escenarios con TTFT caliente alto (matematicas, 453 ms) y concurrencia (TTFT de 2.441 ms a N=8) pueden afectar aplicaciones interactivas.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- Aunque la licencia es MIT, la cuantizacion NVFP4 y el modelo base proceden de terceros; conviene verificar condiciones upstream antes de uso comercial.
- El paquete requiere exactamente 4 NPU y 4 procesos AXSHMEM; configuraciones con menos NPU no estan documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Pesos NVFP4: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- README en ingles: https://huggingface.co/AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp/blob/main/README_EN.md
