# ahrazzle/Silqing

## Resumen

Silqing es un paquete de pesos cuantizados y motor de inferencia bare-metal publicado por el usuario ahrazzle (Moissanite Labs / Foundation-0) sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se distribuye como un archivo binario propietario `.slqi` de 12.067.738.528 bytes (11,239 GiB) con cuantizacion de lattice A16 (3,125 bits por peso en los expertos de las capas L0-L19 y 4,5 bpw en L20-L23, lineales de atencion y `lm_head`), y se ejecuta mediante un motor escrito en CUDA `sm_86` con ruta AVX-512 para CPU, sin dependencias de Python ni PyTorch.

El modelo subyacente es un transformer MoE de 26,39B parametros totales (26,07B de texto, 5,35B activos con K=3) con 24 capas fisicas, un nucleo recurrente de 12 capas (L6-L17) que se reejecuta en bucle y 128 expertos enrutados por capa con top-8. Silqing es relevante porque demuestra la ejecucion de un MoE de 26B en una GPU consumer de 8 GiB manteniendo 6,179 GiB de VRAM estatica y streaming de expertos frios desde RAM del host, con 46,38 tok/s a B=1 K=3 en una RTX 3080 Laptop.

La ficha describe el paquete de inferencia y cuantizacion, no un modelo entrenado desde cero: los pesos provienen de Inkling-2-Mini y la licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (24 capas fisicas, bucle de 12 capas L6-L17, 128 expertos enrutados por capa, top-8) |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B con K=3 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lattice A16: 3,125 bpw SoA `g=128` en expertos L0-L19; 4,5 bpw `g=32` en expertos de salida L20-L23, 132 lineales de atencion y `lm_head`; 168 tensores del nucleo recurrente en BF16 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, heredada de `thinkingmachines/Inkling-2-Mini` |
| Formato de pesos | `.slqi` (archivo binario propietario de 12.067.738.528 B, 11,239 GiB) |
| Libreria | custom-cuda (motor bare-metal CUDA `sm_86` + AVX-512) |
| Tamano del repositorio | 12,1 GB |
| Hardware de referencia | NVIDIA RTX 3080 Laptop GPU (8 GiB) + Intel Core i9-11900H |
| VRAM estatica | 6,179 GiB (0 B de asignacion dinamica) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 24 capas fisicas y un nucleo recurrente de 12 capas (L6-L17) que se ejecuta en bucle, lo que reduce el numero de capas distintas manteniendo profundidad efectiva. Cada capa dispone de 128 expertos enrutados con seleccion top-8; con K=3 se activan 5,35B de los 26,07B parametros de texto. El paquete Silqing no entrena pesos: redistribuye los del modelo base en un formato de cuantizacion de lattice A16 con planos de bits sin tablas de desbordamiento, y anade 168 tensores del nucleo recurrente en BF16 sin cuantizar para preservar la fidelidad numerica en la parte recurrente.

El motor incorpora varias tecnicas especificas: contraccion doble de Gram-Schmidt para amortiguar la oscilacion al reejecutar las capas del bucle (con `keep_leak = 1,93e-7` y `rho = 0,5600 < 0,618` en K=4/5), una guarda de outliers que enmascara un canal que alcanza 38,34 veces su RMS antes de la extrapolacion del bucle, cache ClassLRU con puntuacion exponencial y semivida de 128 pasos para la eviction de expertos, y kernels sin spill (39 kernels principales dentro de 48 registros, 0 B de memoria local, 0 instrucciones LDL/STL). El motor divide el trabajo entre GPU (expertos calientes) y CPU (expertos frios) con streaming desde RAM del host. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con un modelo MoE de 26,39B parametros y 5,35B activos (K=3).
- Razonamiento multi-paso mediante el nucleo recurrente de 12 capas reejecutado en bucle.
- Inferencia por lotes: el motor reporta 144,13 tok/s a B=16 K=3 y 85,60 tok/s a B=1 K=1.
- Ejecucion en hardware consumer de 8 GiB mediante streaming de expertos frios desde RAM del host.
- Paridad numerica con FP32: error maximo de logit de 9,06e-6 a B=1, 3,81e-5 a B=16 seq_pos=0..7 (16/16 top-1) y 2,35e-4 a B=16 seq_pos=0.
- Cache de expertos con 95,07% de hit rate, 89,67% de recall de prefetch y 96,22% de reduccion de swaps frente a LRU filtrado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.

## Casos de uso

- Inferencia local de un MoE de 26B en portatil con GPU de 8 GiB: el motor mantiene 6,179 GiB de VRAM estatica y transmite expertos frios desde RAM, permitiendo ejecutar Inkling-2-Mini en una RTX 3080 Laptop sin cuantizacion adicional ni servidor remoto.
- Evaluacion de tecnicas de cuantizacion de lattice: el paquete sirve como referencia reproducible de cuantizacion A16 con planos de bits sin desbordamiento y error de logit medido frente a FP32 (9,06e-6 a B=1).
- Despliegue en entornos sin Python ni PyTorch: el motor bare-metal CUDA `sm_86` + AVX-512 elimina el stack de Python, adecuado para sistemas embebidos o contenedores minimos donde no se quiere arrastrar dependencias.
- Procesamiento por lotes en una sola GPU consumer: a B=16 K=3 el motor alcanza 144,13 tok/s con 0,514 J/tok, util para generacion offline de lotes de texto en ingles.
- Investigacion sobre enrutamiento de expertos y politicas de cache: la cache ClassLRU con semivida de 128 pasos y el 96,22% de reduccion de swaps frente a LRU filtrado ofrecen un caso de estudio medible para politicas de eviction en MoE.
- Benchmarking de eficiencia energetica en inferencia: las cifras de 1,653 J/tok a B=1 K=3 y 0,514 J/tok a B=16 K=3 permiten comparar coste energetico por token entre configuraciones de decodificacion.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| Throughput | 46,38 tok/s | B=1 K=3 (2,17x sobre la version anterior) |
| Throughput | 60,93 tok/s | B=1 Adaptive (2,02x sobre V1) |
| Throughput | 85,60 tok/s | B=1 K=1 |
| Throughput | 144,13 tok/s | B=16 K=3 |
| Energia | 1,653 J/tok | B=1 K=3 |
| Energia | 0,514 J/tok (1,947 tok/J) | B=16 K=3 |
| Paridad FP32 (logit max error) | 9,06e-6 | B=1 |
| Paridad FP32 (logit max error) | 2,35e-4 | B=16 seq_pos=0 |
| Paridad FP32 (logit max error) | 3,81e-5 | B=16 seq_pos=0..7 (16/16 top-1) |
| Reduccion de swaps | 96,22% (720 vs 19.030) | Frente a LRU filtrado |
| Reduccion de swaps | 97,00% (vs 23.972) | Frente a LRU 1-hit |
| Hit rate de cache | 95,07% | - |
| Recall de prefetch | 89,67% | - |
| Cold stall | 31,65% (<= 35%) | - |
| VRAM estatica | 6,179 GiB | 0 B dinamico |

El autor declara explicitamente varios techos pre-registrados no alcanzados: 144,13 frente a 220 tok/s a B=16, 85,60 frente a 100 a B=1 K=1, y 60,93 frente a 65 tok/s en decodificacion Adaptive. Tambien se reportan fallos en verificaciones live posteriores a R2: `collapse_kv_1pass` A/B con 1,61e-4 de paso y 4,44 en secuencia de 4 tokens frente a un umbral de 1e-5; split-KV a B=2 seq_pos=0..259 con 1,06e-3 frente a 1e-3 (cos_min = 0,99999994); y NLL de GSM8K a K=4 con 1,3874 frente a la linea base Form A de 1,2832. No se publican resultados de MMLU, HumanEval ni GSM8K como precision de tarea.

## Requisitos de hardware

- VRAM estimada: 6,179 GiB estaticos en GPU, con 0 B de asignacion dinamica; el resto de los pesos se sirve por streaming desde RAM del host.
- GPU recomendada: NVIDIA RTX 3080 Laptop GPU (sm_86, 8 GiB) es el hardware de referencia verificado; el motor esta compilado para CUDA `sm_86` (Ampere), por lo que otras arquitecturas no estan verificadas.
- CPU: Intel Core i9-11900H con ruta AVX-512 es el hardware de referencia; se requiere soporte AVX-512 para la parte de CPU.
- Cabe en GPU consumer: si, en GPUs de 8 GiB o mas con arquitectura Ampere `sm_86`.
- Opciones de despliegue: motor propio Moissanite Inkling 1.0 (repositorio `Moissanite-Labs/qing`) con kernels CUDA `sm_86` y AVX-512; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,38 tok/s a B=1 K=3, 60,93 tok/s a B=1 Adaptive, 85,60 tok/s a B=1 K=1 y 144,13 tok/s a B=16 K=3, medidos en RTX 3080 Laptop + i9-11900H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silqing (sobre Inkling-2-Mini) | 26,39B totales / 5,35B activos (K=3) | No disponible | 46,38 tok/s B=1 K=3; 144,13 tok/s B=16 K=3 | Apache 2.0 | Hugging Face, 12,1 GB, 447 descargas, 1 like |
| `thinkingmachines/Inkling-2-Mini` | 26,39B totales / 5,35B activos (K=3) | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| `ahrazzle/Inkling-2-Mini-A16-BlockH4-CUDA-sm86-AVX512-v1-mlabs` | 26,39B (mismo base) | No disponible | No disponible (version anterior; Silqing reporta 2,17x a B=1 K=3) | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La comparativa se limita al modelo base y a la version anterior del mismo autor.

## Limitaciones y advertencias

- Modelo solo en ingles: el campo `language: en` restringe el uso multilingue; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio; el paquete esta orientado a generacion de texto.
- El autor declara explicitamente techos pre-registrados no alcanzados (144,13 frente a 220 tok/s a B=16; 85,60 frente a 100 a B=1 K=1; 60,93 frente a 65 tok/s en Adaptive), lo que indica margen de rendimiento sin cubrir.
- Se reportan fallos en verificaciones live posteriores a R2: `collapse_kv_1pass` (1,61e-4 de paso y 4,44 en 4 tokens frente a umbral 1e-5), split-KV a B=2 (1,06e-3 frente a 1e-3) y NLL de GSM8K a K=4 (1,3874 frente a 1,2832), que afectan a la fidelidad en secuencias largas y razonamiento matematico.
- Error de logit de 2,35e-4 a B=16 seq_pos=0, superior al de B=1 (9,06e-6); la paridad numerica depende de la posicion en la secuencia.
- Dependencia de hardware especifico: kernels compilados para CUDA `sm_86` y ruta AVX-512; no hay verificacion en otras arquitecturas de GPU ni en CPUs sin AVX-512.
- Formato de pesos propietario `.slqi` y libreria `custom-cuda`: no es compatible con ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI) y requiere el motor `Moissanite-Labs/qing`.
- Licencia Apache 2.0 heredada del modelo base; no se anaden restricciones adicionales conocidas, pero el uso comercial debe verificar los terminos del modelo base `thinkingmachines/Inkling-2-Mini`.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni de tareas de conocimiento.
- El paquete tiene 447 descargas y 1 like, con una unica verificacion de hardware reportada; el soporte de la comunidad es minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Silqing
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version anterior del mismo autor: https://huggingface.co/ahrazzle/Inkling-2-Mini-A16-BlockH4-CUDA-sm86-AVX512-v1-mlabs
- Coleccion Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio del motor: https://github.com/Moissanite-Labs/qing
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
