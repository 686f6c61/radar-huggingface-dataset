# AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp

## Resumen

DeepSeek-V4.1-Flash-AX8860-llama.cpp es un paquete de ejecución ligero publicado por AXERA-TECH para desplegar el modelo DeepSeek-V4.1-Flash en cuatro tarjetas NPU Axera AX8860 mediante llama.cpp con el backend ggml-axera. El repositorio no contiene los pesos (476 GB en NVFP4 oficial de NVIDIA), sino los activos necesarios para ejecutarlo: binarios estáticos x86-64 de llama-server y llama-cli, un GGUF "shell" de tokenizador sin tensores válido para 4K a 256K de contexto, un paquete de kernels Strict-AOT en formato .axmodel y una interfaz web de chat.

El modelo base es un MoE de DeepSeek con pesos cuantizados en NVFP4 generados con ModelOpt, y esta integración aplica paralelismo experto puro (Pure-EP4 SP4) en prefill y decodificación especulativa MTP de tres capas (DSpark) combinada con N-gram, alcanzando hasta 5.111 tok/s de prefill a 32K y 62,5 tok/s de decode con verificación K=5. Es relevante ahora porque demuestra que un modelo de clase frontier puede servirse fuera de GPUs NVIDIA sobre hardware NPU propio, con ventanas de hasta 256K y una latencia por token inferior a 40 ms en el peor caso medido.

La ficha se publica bajo licencia MIT, con 1.211 descargas y un tamaño de repositorio de 2,5 GB, y está orientada a text-generation conversacional en chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base DeepSeek-V4.1-Flash); backend de inferencia llama.cpp con ggml-axera y decodificación especulativa MTP |
| Parámetros totales | No disponible en la información proporcionada (los pesos NVFP4 oficiales ocupan 476 GB) |
| Parámetros activos | No disponible (arquitectura MoE confirmada; no se detalla el número de expertos activos) |
| Longitud de contexto | Hasta 256.000 tokens (perfiles 64K, 128K y 256K mediante manifiestos de kernels separados) |
| Tipos de cuantización | NVFP4 (pesos oficiales ModelOpt); intermedios en BF16 para verificación de índice y expertos; implementación MXFP8 en chip para top-1 y LM-Head |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (shell de tokenizador sin tensores) + pesos externos NVFP4 del repositorio nvidia/DeepSeek-V4.1-Flash-NVFP4; kernels en .axmodel |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base (número de tokens, composición del dataset ni fases de RLHF o DPO); esa información corresponde a deepseek-ai/DeepSeek-V4.1-Flash y no se incluye aquí. Lo que sí detalla es la pila de ejecución: `ggml-axera` sobre llama.cpp con Pure-EP4 SP4 en prefill, repartiendo expertos entre las cuatro AX8860 mediante un anillo NeuLink C2C gestionado con AXSHMEM y sin `libaxccl`, lo que reduce las sincronizaciones entre tarjetas.

En decodificación se usa decodificación especulativa MTP de tres capas (DSpark) más N-gram, con verificación colaborativa en cuatro núcleos BF16 del Indexer, prefetch de expertos compartidos y verificación en dos pasadas (`5+2`) para K≤7. Los kernels son Strict-AOT y se distribuyen en tres manifiestos (64K con 298 entradas; 128K y 256K con 218 entradas más 170 ficheros compartidos en `ctx_256k`). El paquete completo son 388 ficheros .axmodel (675,3 MiB).

## Capacidades

- Generación de texto conversacional multilingüe en chino e inglés.
- Razonamiento y matemáticas: la interfaz web incorpora renderizado de LaTeX, orientado a respuestas con fórmulas.
- Generación de código con resaltado multilingüe en la interfaz integrada.
- Lectura de documentos: subida y análisis de ficheros en varios formatos desde la Web UI.
- Contexto largo real de hasta 256K tokens con recall del 100 % en las pruebas del autor.
- Decodificación especulativa configurable para reducir TPOT en latencias interactivas.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Análisis de documentación técnica extensa: con 256K de contexto y recall del 100 % medido, se puede cargar un repositorio completo o un manual regulatorio en una sola petición (TTFT de 55,5 s para 256K, 12,9 s para 64K).
- Asistencia a la programación sobre base de código local: la Web UI parsea y sube ficheros de código y produce respuestas con resaltado, útil en entornos con NPU y sin acceso a GPU NVIDIA.
- Atención al cliente en chino e inglés: el perfil de 64K con decodificación especulativa K=5 ofrece 56,5–62,5 tok/s y 17,5 ms por token, suficiente para conversación multi-turno fluida.
- Resumen y extracción de contratos o informes largos: combinación de prefill de 4.963 tok/s a 64K con TPOT bajo permite procesar lotes documentales en un nodo único de cuatro NPU.
- Despliegue on-premise en ámbitos con restricciones de suministro de GPU: el stack funciona sobre AX8860 PCIe Gen4×4 con memoria LPDDR5X de 239,9 GB/s por chip (959,5 GB/s agregados) y licencia MIT.
- Reproducción y benchmarking de infraestructura: el repositorio incluye `bench.sh`, manifiestos y sumas de verificación, de modo que se puede validar el rendimiento de un clúster NPU antes de llevarlo a producción.
- Chat con fórmulas y matemáticas: pensado para entornos educativos o de ingeniería donde las respuestas incluyen ecuaciones renderizadas.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 4×AX8860 PCIe Gen4×4, NPU a 1000 MHz, C2C/SHARE_OCM a 1000 MHz y LPDDR5X a 7496 Mbps, con AXCL 3.1.0/3.2.0 y sin `libaxccl`:

| Escenario | Prefill (tok/s) | TTFT | Decode (tok/s) | TPOT (ms/tok) | Observaciones |
|---|---:|---:|---:|---:|---|
| 64K, 4K E2E / 20L estable | 4.621 / 5.251 | 0,88 s | OFF 34,83 · V4 58,28 · V8 50,82 | 17,16 (V4) | bad_utf8=0, 5/5 determinista |
| 64K, 32K / 64K E2E | 5.111 / 4.963 | 6,40 / 12,90 s | OFF 34,48 · V4 57,07 · V6 56,50 | 17,52 (V4) | recall 100 %, ΔCMM=0 B |
| 128K E2E | 4.811 | 26,11 s | OFF 28,2–30,1 | 33,3 | recall 100 % |
| 256K E2E | 4.515 | 55,53 s | OFF 25,8–26,1 | 38,3 | recall 100 %, pico CMM 79,4 GiB, ΔCMM=0 B |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son de rendimiento de inferencia.

## Requisitos de hardware

- Hardware objetivo: cuatro tarjetas Axera AX8860 conectadas por PCIe Gen4×4 con enlace C2C/NeuLink, con 4 procesos AXSHMEM y AXCL 3.1.0 o 3.2.0.
- VRAM/NPU: no se indica un requisito de memoria exacto más allá del pico de CMM medido de 79,4 GiB a 256K; los pesos NVFP4 oficiales ocupan 476 GB y no están incluidos en el repositorio.
- No cabe en GPU de consumo: el stack depende de kernels .axmodel y del backend ggml-axera, no de CUDA.
- Despliegue: binarios estáticos x86-64 `llama-server` y `llama-cli` (23 MB), scripts `run.sh` y `bench.sh`, y Web UI embebida; no se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp estándar sobre otros aceleradores.
- Almacenamiento adicional: 2,5 GB para el repositorio más los pesos NVFP4 descargados por separado.
- Rendimiento esperado: según los datos del autor, entre 25,8 y 34,8 tok/s en decodificación sin especulación y hasta 62,5 tok/s con verificación K=5; la latencia empeora al subir el perfil de contexto (de 17,5 ms a 38,3 ms por token).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría. Los dos artefactos relacionados son los propios pesos precursores:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Nota |
|---|---|---|---|---|---|
| AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp (este) | No disponible | 256K | MIT | Hugging Face | Paquete de ejecución sin pesos, específico para AX8860 |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | No disponible | No disponible | MIT | Hugging Face | Pesos oficiales NVFP4 (476 GB) que consume este paquete |
| deepseek-ai/DeepSeek-V4.1-Flash | No disponible | No disponible | MIT | Hugging Face | Modelo base oficial |

## Limitaciones y advertencias

- El repositorio no contiene los pesos: sin descargar nvidia/DeepSeek-V4.1-Flash-NVFP4 no es funcional. El tamaño de 2,5 GB puede inducir a error.
- Dependencia fuerte del hardware: requiere cuatro AX8860, AXCL 3.1/3.2 y binarios de la bifurcación UOPiceman/ZHEQIUSHUI de llama.cpp y ax-dsl-kernels; no es portable a GPU NVIDIA, AMD ni CPU.
- Idiomas limitados a chino e inglés según la model card; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación no evaluado en la documentación; no hay datos de benchmarks de calidad ni de calibración.
- El recall del 100 % y la ausencia de bytes UTF-8 inválidos son mediciones internas del autor, no verificaciones independientes.
- El script de arranque de la model card descarga desde `UOPiceman/Deepseek-V4.1-flash-AX8860-llama.cpp`, distinto del identificador AXERA-TECH del repositorio: conviene comprobar cuál es el origen canónico antes de automatizar despliegues.
- No se documenta soporte de tool calling ni de uso agéntico, por lo que integrarlo en pipelines con llamadas a funciones requiere validación previa.
- La licencia MIT aplica a los artefactos de este repositorio y, según la model card, también a los pesos base; aun así, revisar el NOTICE y los términos de DeepSeek y NVIDIA antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp
- Pesos NVFP4 oficiales: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- llama.cpp (bifurcación): https://github.com/UOPiceman/llama.cpp/tree/feat/dsv41-ep4-sp4-256k
- llama.cpp (upstream): https://github.com/ZHEQIUSHUI/llama.cpp
- Kernels ax-dsl (bifurcación): https://github.com/UOPiceman/ax-dsl-kernels-fork/tree/feat/dsv41-ep4-sp4-256k
- Kernels ax-dsl (upstream): https://github.com/ZHEQIUSHUI/ax-dsl-kernels
