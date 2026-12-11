# meldlabs/Qwen4-35B-A3B-FastPLE

## Resumen

Qwen4-35B-A3B-FastPLE es una optimizacion de inferencia del modelo Qwen4-35B-A3B, desarrollada por meldlabs y publicada bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino un checkpoint base de Qwen al que se le han aplicado tecnicas de compresion y fusion de kernels para hacer viable su despliegue en una unica GPU de 80 GB, algo que el modelo original no permite (provoca OOM en una sola tarjeta y requiere entre 2 y 4 GPU).

El nucleo de la optimizacion es FastPLE, un esquema de cuantizacion 4-bit (Lloyd-Max con descenso por coordenadas, group size 32 y una LUT de bytes de 1 KB) aplicado a la capa de embeddings n-grama por capa (`layers.1.ple`), que en BF16 ocupa 40,96 GB. Ademas, el autor fusiona en kernels Triton propios los bloques GatedDeltaNet, GatedResidual y el indexador QSA, reduciendo el numero de lanzamientos de kernel y eliminando sincronizaciones GPU-CPU en el enrutado MoE.

El resultado declarado es un modelo que cabe en 65,26 GB de VRAM en una sola GPU de 80 GB, con una decodificacion 2,07 veces mas rapida (17,4 tok/s frente a 8,4 tok/s) y, segun el autor, sin perdida de calidad en las pruebas de matematica realizadas. La arquitectura subyacente es un transformer MoE hibrido con GatedDeltaNet y atencion dispersa QSA, orientado a generacion de texto, razonamiento y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con GatedDeltaNet, GatedResidual (hyper-connection) y atencion dispersa QSA; capa PLE (Per-Layer N-gram Embedding) |
| Parametros totales | 48.503.075.491 segun safetensors; la model card declara 56,82B en BF16 (discrepancia no aclarada) |
| Parametros activos | 3B (denominacion A3B del modelo base); no se detalla el reparto exacto por experto |
| Longitud de contexto | no disponible (la model card menciona un camino rapido para L <= 2048, pero no fija el contexto maximo) |
| Tipos de cuantizacion | 4-bit grupo 32 para la capa PLE (formato `ple_q4_g32`); resto del backbone en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (30 shards de backbone + `ple_q4_g32.safetensors`); requiere `trust_remote_code` y `modeling_qwen4_moe` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de mezcla de expertos con dos mecanismos de secuencia: GatedDeltaNet, un modulo recurrente con compuerta que actualiza estado token a token, y QSA (atencion dispersa) con un indexador que selecciona que posiciones atender. Sobre esa columna vertebral, el modelo incorpora una capa PLE de 20,48B parametros (40,96 GB en BF16) que actua como tabla de embeddings n-grama por capa, y un mecanismo GatedResidual de hyper-connection con inyeccion por bloque.

FastPLE no reentrena el modelo: parte de los pesos BF16 de Qwen4-35B-A3B y aplica compresion post-entrenamiento. La capa PLE se cuantiza a 4 bits con un codebook Lloyd-Max ajustado por descenso por coordenadas y una tabla de busqueda de bytes, y se sirve en dos modos: `lookahead_cpu_q4` (0,04 GB de VRAM, con zero-copy UVA sobre RAM fijada) o `q4_gpu` (11,52 GB en GPU). El resto de la optimizacion son kernels Triton fusionados: proyeccion GEMM 4-en-1 con actualizacion de estado recurrente y RMSNormGated en un solo kernel para GatedDeltaNet; GEMM fusionado con GroupRMSNorm y media con compuerta de 4 ramas para GatedResidual; y un bypass causal SDPA matematicamente equivalente cuando la longitud de secuencia es menor o igual a 2048 para el indexador QSA. El enrutado MoE usa `torch.bmm` vectorizado sin sincronizacion GPU-CPU. No se dispone de informacion sobre el dataset de entrenamiento original, tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con cadena de pensamiento mediante etiquetas think (la model card muestra una traza identica bit a bit frente al baseline en un problema de matematicas).
- Resolucion de problemas de matematicas de competicion (el ejemplo de la model card es un sistema de ecuaciones con numeros complejos).
- Procesamiento de imagen y texto: la etiqueta `image-text-to-text` sugiere entrada multimodal, aunque la model card no detalla el modulo de vision.
- Soporte de tool calling y function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no se detallan mas alla del modo de pensamiento.
- Capacidades multilingues: no disponible.
- Modo thinking: si, con etiquetas think en la salida.

## Casos de uso

- Razonamiento matematico y cientifico en produccion: el modelo resuelve problemas simbolicos y algebraicos con cadena de pensamiento, y el checkpoint FastPLE mantiene la precision del baseline en las pruebas del autor, por lo que sirve para asistentes de calculo o tutoria.
- Despliegue en una sola GPU de 80 GB: equipos que solo disponen de una A100/H100 de 80 GB pueden servir el modelo completo en 65,26 GB de VRAM, algo imposible con el checkpoint BF16 original.
- Generacion de codigo asistida: al ser un modelo de 3B parametros activos con contexto de razonamiento, encaja en autocompletado y generacion de funciones dentro de IDE o pipelines de CI, con latencia de 17,4 tok/s en una GPU.
- Prototipado de agentes con contexto corto: el bypass QSA para secuencias de hasta 2048 tokens acelera 3,87 veces la atencion, lo que resulta util en flujos de agente con prompts y respuestas acotadas.
- Investigacion sobre cuantizacion y kernel fusion: el repositorio incluye el script `fast_ple.quantize_ple` para reproducir la compresion de 40,96 GB a 11,52 GB en 14,4 segundos con 8 GPU, util como referencia para comprimir otras capas de embeddings grandes.
- Evaluacion comparativa de tecnicas de serving: sirve para medir el impacto de kernels Triton fusionados y zero-copy UVA frente a implementaciones estandar de transformers en tareas de decodificacion autoregresiva.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, medidos en una NVIDIA L20Z de 80 GB y comparados contra el checkpoint BF16 oficial.

| Metrica | Baseline BF16 | FastPLE | Mejora |
|---|---|---|---|
| Huella en disco | 113,65 GB (46 shards) | 81,52 GB (31 shards) | -32,13 GB |
| VRAM de la capa PLE | 40,96 GB | 0,04 GB (UVA) / 11,52 GB (GPU) | -99,9% |
| Despliegue en 80 GB | OOM en 1 GPU (necesita 2-4) | 65,26 GB en 1 GPU | Single-GPU |
| Capa PLE (1x/token) | 0,846 ms (28 kernels) | 0,123 ms (Q4-GPU) / 0,138 ms (UVA) | 6,12x-6,88x |
| GatedDeltaNet (30x/token) | 31,84 ms | 6,38 ms | 4,99x |
| GatedResidual (81x/token) | 26,29 ms | 12,99 ms | 2,02x |
| Atencion QSA (10x/token) | 25,27 ms | 6,52 ms | 3,87x |
| Generacion end-to-end | 8,4 tok/s (4 GPU de 80 GB) | 17,4 tok/s (1 GPU de 80 GB) | 2,07x |
| Precision en matematica de competicion | 100% (4/4) | 100% (4/4) | Sin perdida |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son mediciones de latencia y una prueba cualitativa de matematica.

## Requisitos de hardware

- VRAM total en inferencia: 65,26 GB con `ple_mode="lookahead_cpu_q4"` en una GPU de 80 GB; con `ple_mode="q4_gpu"` hay que sumar 11,52 GB de la capa PLE en GPU.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o L20Z 80 GB (la usada en las mediciones). No cabe en GPU de consumo de 24 GB ni en tarjetas de 48 GB.
- Memoria del sistema: el modo UVA requiere RAM fijada (pinned) suficiente para alojar los 11,52 GB de la PLE en CPU.
- Opciones de despliegue: carga mediante `Qwen4MoeForCausalLM.from_fast_pretrained` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,4 tok/s de decodificacion end-to-end en una GPU de 80 GB; carga completa del modelo en aproximadamente 19 segundos.
- Espacio en disco: 81,52 GB para el checkpoint completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,82B totales, 3B activos | no disponible | Apache 2.0 | 2-4 GPU de 80 GB (OOM en 1) | Referencia de calidad; sin las optimizaciones |
| Qwen4-35B-A3B-FastPLE | 48,5B en safetensors (56,82B declarados), 3B activos | no disponible | Apache 2.0 | 1 GPU de 80 GB | 2,07x mas rapido, misma precision declarada |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria que permitan una comparacion con datos contrastados.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: safetensors indica 48,5B y la model card declara 56,82B; conviene verificar antes de dimensionar infraestructura.
- La validacion de calidad se limita a cuatro problemas de matematica y a la similitud coseno residual (0,999998) de la capa PLE; no hay evaluaciones en MMLU, HumanEval ni tareas multilingues.
- El checkpoint depende de codigo personalizado (`custom_code`, `modeling_qwen4_moe`), lo que exige `trust_remote_code=True` y revisar el codigo antes de usarlo en produccion.
- El modo UVA depende de RAM fijada y de UVA de CUDA; en entornos virtualizados o con limites de memoria puede degradar el rendimiento o fallar.
- El bypass QSA solo es valido para secuencias de hasta 2048 tokens; con contextos mayores se pierde la aceleracion de 3,87x.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo ni de robustez del modelo base ni de esta optimizacion.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldlabs/Qwen4-35B-A3B-FastPLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
