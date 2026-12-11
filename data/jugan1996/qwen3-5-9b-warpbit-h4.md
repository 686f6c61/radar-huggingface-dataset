# Jugan1996/Qwen3.5-9B-WarpBit-H4

## Resumen

Qwen3.5-9B-WarpBit-H4 es un checkpoint cuantizado del modelo base Qwen/Qwen3.5-9B, publicado por el usuario Jugan1996 y construido sobre la tecnologia WarpBit de Lishu Technologies. Se trata de una cuantizacion GPTQ de 4 bits en dominio Hadamard (formato H4-G128) que comprime el 100% de las proyecciones lineales y las capas de vocabulario a 4,125 bits por peso, incluyendo `embed_tokens`, `lm_head` y las proyecciones de atencion lineal hibrida, que en esquemas AWQ/GPTQ convencionales suelen quedar en FP16/BF16.

El modelo hereda la arquitectura de Qwen3.5-9B (transformer hibrido con atencion lineal, segun los tags del repositorio) y anade un formato de pesos propietario empaquetado en registros que requiere el runtime CUDA WarpBit para su ejecucion. El repositorio ocupa 4,6 GB en disco y el autor reporta una huella de pesos en VRAM de 4,59 GiB, un 39,0% inferior a la de vLLM AWQ-Marlin sobre el mismo modelo.

Su relevancia actual radica en que demuestra que es posible servir un modelo de 9B en una GPU de consumo de 12 GB (RTX 3060) con contexto efectivo de hasta 16K tokens sin OOM, algo que el autor situa fuera del alcance de AWQ-Marlin en ese mismo hardware. La contrapartida es la dependencia de un runtime externo con licencia AGPL-3.0 o comercial, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (derivada de Qwen3.5-9B; detalles completos no disponibles) |
| Parametros totales | 9B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16K tokens verificado en el checkpoint cuantizado; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | WarpBit H4-G128-GPTQ (4,125 bits/peso: INT4 simetrico + escala FP16 grupo-128 en dominio ortogonal Walsh-Hadamard Block-128) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los pesos; runtime WarpBit dual AGPL-3.0 / comercial |
| Formato de pesos | Formato de registros WarpBit (no safetensors ni GGUF estandar); requiere plugin CUDA WarpBit sobre vLLM |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-9B y aplica una cuantizacion GPTQ secuencial en dominio Hadamard sobre las 32 capas del decodificador y sobre `lm_head`. La calibracion utiliza un subconjunto disjunto de entrenamiento de WikiText-2-raw-v1 con 96 secuencias de 1024 tokens (98.304 tokens en total). El esquema H4-G128 combina pesos INT4 simetricos con escalas FP16 por grupo de 128, transformados mediante una matriz ortogonal de Walsh-Hadamard de bloque 128, lo que reparte la energia de los pesos y reduce el error de cuantizacion en las proyecciones mas sensibles.

El kernel es propio: un FWHT-128 con warp-shuffle y cero memoria compartida (3,40 microsegundos con B=8 y K=4096), instrucciones `lop3.b32` sin tabla de busqueda y multiplicacion con Tensor Cores `mma.f16`, alcanzando 314,3 GB/s de pico en una RTX 3060. No se documenta en la informacion disponible si el modelo base fue sometido a RLHF, DPO u otras fases de alineamiento posteriores al preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Generacion de codigo y matematicas (capacidad del modelo base; sin benchmarks publicados en este checkpoint).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles en la ficha del checkpoint.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.
- Vision o audio: no disponible.
- Servido mediante API compatible con OpenAI a traves de `warpbit serve`.

## Casos de uso

- Despliegue en GPU de consumo para prototipado: una RTX 3060 de 12 GB puede servir el modelo con contexto de 16K tokens, lo que permite validar aplicaciones de chat o RAG en estaciones de trabajo sin GPU de datacenter.
- Atencion al cliente multi-turno: la capacidad de KV cache de 75.589 tokens a 4K y 91.168 tokens a 16K permite mantener muchas conversaciones concurrentes en una sola GPU, adecuado para entornos de demo o pequenos despliegues.
- Generacion de codigo asistida en local: el modelo hereda las capacidades de codigo de Qwen3.5-9B y cabe en VRAM consumer, lo que lo hace util para asistentes de IDE autoalojados con requisitos de privacidad.
- Investigacion en cuantizacion: sirve como referencia reproducible para comparar GPTQ en dominio Hadamard frente a AWQ-Marlin y GGUF Q4_K_M en terminos de precision, VRAM y throughput.
- Procesamiento por lotes de documentos: con 241,30 tok/s a B=4 y 416,88 tok/s a B=8 en una RTX 3060, es viable para tareas de resumen o extraccion sobre lotes moderados de texto.
- Evaluacion de pipelines vLLM personalizados: util para equipos que quieran medir el impacto de un runtime CUDA alternativo en latencia y concurrencia antes de adoptar WarpBit en produccion.
- Despliegue con proteccion de pesos (WarpBit Vault): el autor ofrece una variante empresarial con pesos cifrados en VRAM, orientada a escenarios donde la propiedad intelectual del fine-tuning debe permanecer protegida en hardware on-premise.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones de eficiencia y una prueba de precision, no benchmarks academicos estandar.

| Metrica | WarpBit-H4 | AWQ-Marlin (vLLM) | GGUF Q4_K_M |
|---|---|---|---|
| Huella de pesos en VRAM | 4,59 GiB | 7,53 GiB | 5,78 GB (disco) |
| KV cache a 4K | 75.589 tokens (18,45x) | 18.711 tokens (4,36x) | no disponible |
| KV cache a 16K | 91.168 tokens (5,50x) | OOM (max 11.520) | no disponible |
| Throughput 1K, B=1 | 71,19 tok/s (14,4 ms) | 45,78 tok/s (22,1 ms) | no disponible |
| Throughput 1K, B=4 | 241,30 tok/s (17,5 ms) | 168,62 tok/s (23,8 ms) | no disponible |
| Throughput 1K, B=8 | 416,88 tok/s (pico 461,3) | 342,34 tok/s (27,0 ms) | no disponible |
| Precision Top-1 en ficcion | 44,43% | no disponible | 44,12% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible. Las mediciones se realizaron en una unica RTX 3060 de 12 GB con vLLM 0.34.0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,59 GiB solo de pesos; el total depende de la longitud de contexto y del tamano de lote, pero el autor confirma funcionamiento estable con 16K de contexto en 12 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor); arquitecturas soportadas por los kernels: sm_80, sm_86, sm_89 y sm_90 (A100, H100, RTX 3090, RTX 4090, L40S, L20).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y superiores con arquitectura compatible.
- Opciones de despliegue: `warpbit serve` (API compatible con OpenAI sobre vLLM); requiere Linux o WSL2, CUDA Toolkit con `nvcc`, PyTorch >= 2.3 y vLLM >= 0.30. No es compatible con llama.cpp, Ollama ni TGI en el formato actual.
- Latencia y throughput: 14,4 ms y 71,19 tok/s con B=1 y contexto de 1K; 17,5 ms y 241,30 tok/s con B=4; pico de 461,3 tok/s con B=8 en RTX 3060.
- Compilacion requerida: `warpbit build` compila los kernels CUDA para la GPU objetivo antes del primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-WarpBit-H4 | 9B | 16K verificado en 12 GB | WarpBit H4-G128 | Apache-2.0 (pesos) + runtime AGPL-3.0/comercial | Hugging Face, runtime externo |
| Qwen3.5-9B (base) | 9B | Contexto nativo no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B en AWQ-Marlin | 9B | 11.520 tokens max en RTX 3060 | AWQ 4-bit | Apache-2.0 | vLLM oficial |
| Qwen3.5-9B en GGUF Q4_K_M | 9B | no disponible | GGUF | Apache-2.0 | llama.cpp, Ollama |

La ventaja diferencial de WarpBit-H4 frente a AWQ-Marlin es la reduccion de huella (39,0% menos VRAM) y el mayor throughput (+55,5% a B=1), a costa de depender de un runtime con licencia AGPL-3.0 o comercial. Frente a GGUF Q4_K_M, ofrece una precision Top-1 ligeramente superior (44,43% frente a 44,12%) con 1,16 GB menos de disco, pero pierde la portabilidad de llama.cpp.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el formato de pesos no es estandar y solo se ejecuta con el plugin CUDA WarpBit; sin el, el checkpoint es inutilizable.
- Licencia del runtime: AGPL-3.0 para uso personal, investigacion y open source; cualquier despliegue SaaS o empresarial propietario requiere licencia comercial de Lishu Technologies, lo que puede no ser compatible con productos de codigo cerrado.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinacion para este checkpoint; hereda los del modelo base Qwen3.5-9B, no caracterizados en la informacion disponible.
- Idiomas: no se especifica la cobertura linguistica del checkpoint cuantizado.
- Precision: la unica validacion publicada es una prueba Top-1 sobre texto de ficcion (44,43%), insuficiente para garantizar calidad en tareas de razonamiento, codigo o matematicas.
- Madurez: el repositorio tiene 31 descargas y 0 likes, con fecha de creacion en diciembre de 2026; no hay evidencia de validacion independiente.
- Compatibilidad de hardware: limitada a GPUs NVIDIA con sm_80, sm_86, sm_89 o sm_90; no funciona en GPUs anteriores ni en aceleradores no NVIDIA.
- Entorno: requiere Linux o WSL2 con CUDA Toolkit y compilacion de kernels, lo que anade complejidad frente a un despliegue vLLM convencional.
- Contexto: el limite de 16K verificado es una restriccion practica del hardware de prueba, no necesariamente del modelo; el contexto nativo de Qwen3.5-9B no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-9B-WarpBit-H4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Contacto comercial: founder@lishudijun.com
- WeChat: MG31t96
