# aaaalex111/DFlux-Qwen3-4B

## Resumen

DFlux-Qwen3-4B (publicado por el usuario aaaalex111, derivado del checkpoint oficial SJTU-DAI-Sys/Qwen3-4B-DFlux) es un modelo borrador de decodificacion especulativa para el modelo objetivo Qwen/Qwen3-4B. No es un modelo generativo autonomo: se entrena para proponer bloques de tokens candidatos que el modelo objetivo verifica mediante rejection sampling, acelerando la inferencia sin alterar la distribucion de salida del modelo grande. Ha sido entrenado con el framework LEGOSpec del grupo SJTU-DAI-Sys.

La arquitectura DFlux combina un backbone hibrido SWA-GQA (cuatro capas de atencion de ventana deslizante seguidas de una capa de atencion completa GQA) con convoluciones locales por bloque, un modulo Residual Corrector que reordena los 16 candidatos mas probables y una supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque. El resultado es un borrador de 632 millones de parametros que reutiliza embeddings y cabeza de salida del modelo objetivo de 4B.

Su relevancia practica es el ahorro de latencia en despliegues de Qwen3-4B: al aumentar la longitud media de aceptacion (de 3,23 a 4,03 tokens en Alpaca y hasta 4,08 en SWE-bench frente a borradores previos), se reducen las llamadas al modelo objetivo por token generado. La licencia Apache 2.0 y el formato safetensors facilitan su integracion, aunque requiere el stack LEGOSpec y el modelo Qwen3-4B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas sliding-window attention + 1 capa GQA full-attention) con convolucion local por bloque y Residual Corrector (R-Corrector) |
| Parametros totales | 632.360.192 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlux es un borrador de decodificacion especulativa disenado para equilibrar rendimiento en contextos cortos y largos. El backbone alterna capas de atencion de ventana deslizante (SWA) con una capa de atencion completa GQA cada cinco capas, y anade a cada una una convolucion agrupada local por bloque que preserva dependencias dentro de bloque. Esto limita el crecimiento del cache KV historico, lo que resulta critico para entradas de decenas de miles de tokens. Sobre el backbone, el Residual Corrector calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos mas probables, manteniendo los logits completos del vocabulario base para que el rejection sampling preserve exactamente la distribucion del modelo objetivo.

El entrenamiento usa 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Las respuestas se regeneran con Qwen/Qwen3-4B a temperatura 1, conservando los prompts. Se entreno durante 6 epocas en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr 6e-4) y Muon (lr 0,01). La supervision es jerarquica: KL forward sobre el backbone para cobertura de candidatos y perdida D-PAL sobre la salida final para optimizar directamente la longitud de aceptacion por bloque.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen3-4B, no generacion autonoma.
- Aceleracion de inferencia sin degradar la distribucion de salida del modelo objetivo (rejection sampling exacto).
- Buen rendimiento en tareas de codigo (MBPP, LCB, SWE-bench) y matematicas (GSM8K, MATH-500) como borrador.
- Soporte de contexto largo: evaluado con entradas de 32K-64K tokens en LongBench-v2 y SWE-bench.
- Reutiliza embeddings y cabeza de salida del modelo objetivo, por lo que hereda el tokenizador y el vocabulario de Qwen3-4B.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades residen en el modelo objetivo.
- Capacidades multilingues: no disponibles de forma independiente; dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion de Qwen3-4B: desplegar el borrador junto al objetivo con LEGOSpec y SGLang para reducir el numero de pasos de verificacion por token generado, aumentando el throughput en servicios de chat.
- Servicio de atencion al cliente con Qwen3-4B: el borrador mantiene una longitud de aceptacion alta en dialogos multi-turno (MT-Bench 4,39), lo que reduce la latencia percibida en conversaciones.
- Generacion de codigo asistida: con longitudes de aceptacion de 5,74 en MBPP y 4,95 en LCB, es adecuado para pipelines de autocompletado donde la latencia importa.
- Razonamiento matematico por lotes: GSM8K (6,47) y MATH-500 (6,35) muestran buena aceptacion, util para procesar grandes volumenes de problemas con Qwen3-4B como motor.
- Analisis de repositorios y contexto largo: las entradas de 32K-64K tokens en SWE-bench (4,08) y LongBench-v2 lo hacen util en tareas de revision de codigo o QA sobre documentos extensos.
- Despliegue en GPU de gama alta con SGLang: integrable en infraestructuras existentes de Qwen3-4B para mejorar el coste por token sin cambiar el modelo de referencia.
- Evaluacion e investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar arquitecturas de borradores (DFlash, DSpark, DLite).

## Benchmarks y rendimiento

Longitud media de aceptacion (τ) a T=1, tamano de bloque 8 (DFlash2 usa bloque 9), maximo 1.024 tokens generados, rejection sampling, media de 5 semillas. Contextos largos con entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,23 | 3,75 | 5,63 | 5,32 | 4,77 | 3,97 | 2,14 | 2,52 | 2,50 | 1,58 |
| DFlash2 | 3,25 | 3,88 | 5,87 | 5,64 | 4,83 | 3,89 | 3,12 | 3,45 | 3,17 | 2,96 |
| DSpark | 3,57 | 3,89 | 6,04 | 5,61 | 5,12 | 4,30 | 2,42 | 2,75 | 2,67 | 2,24 |
| DLite | 3,56 | 3,88 | 6,12 | 5,98 | 5,14 | 4,04 | 2,74 | 3,11 | 2,98 | 3,03 |
| DFlux | 4,03 | 4,39 | 6,47 | 6,35 | 5,74 | 4,95 | 3,60 | 3,81 | 3,63 | 4,08 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible; los datos anteriores miden unicamente la eficiencia del borrador.

## Requisitos de hardware

- El borrador tiene 632M parametros; en bfloat16 ocupa aproximadamente 1,3 GB de VRAM, y el repositorio pesa 2,5 GB.
- Requiere cargar simultaneamente Qwen/Qwen3-4B en bfloat16 (unos 8 GB), por lo que el consumo conjunto ronda los 9-10 GB de VRAM mas el cache KV.
- GPU recomendadas: NVIDIA H800 (usadas en entrenamiento), A100, H100 para produccion; RTX 4090 (24 GB) es suficiente para el par borrador + objetivo en precision bfloat16.
- Cabe en GPU de consumo con al menos 12-16 GB de VRAM si se cuantiza el objetivo; el borrador en si es ligero.
- Opciones de despliegue: LEGOSpec (referencia Python con `spec_generate`) y SGLang para serving; no se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles de forma absoluta; la mejora relativa se refleja en la longitud de aceptacion (a mayor τ, menos pasos de verificacion por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlux (este) | 632M | 32K-64K en evaluacion | SWA-GQA + R-Corrector + D-PAL | apache-2.0 | Hugging Face (LEGOSpec) |
| DFlash | no disponible | no disponible | Borrador especulativo | no disponible | Referencia en paper LEGOSpec |
| DFlash2 | no disponible | no disponible | Borrador con bloque nativo 9 | no disponible | Referencia en paper LEGOSpec |
| DSpark | no disponible | no disponible | Borrador especulativo | no disponible | Referencia en paper LEGOSpec |
| DLite | no disponible | no disponible | Borrador especulativo | no disponible | Referencia en paper LEGOSpec |

No se dispone de datos de parametros ni licencia de los borradores alternativos en la informacion proporcionada. La comparacion se limita a la longitud de aceptacion recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Qwen/Qwen3-4B no puede generar texto; requiere el objetivo para embeddings, cabeza de salida y verificacion.
- Depende del framework LEGOSpec y de su API `spec_generate`; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Los benchmarks publicados miden solo eficiencia de aceptacion, no calidad de las respuestas; la calidad final la determina el modelo objetivo.
- Riesgo de alucinacion: heredado del modelo objetivo Qwen3-4B; el borrador no lo corrige, solo acelera.
- Sesgos: no documentados de forma especifica; dependen de los datasets de entrenamiento (Open-PerfectBlend, Nemotron, WildChat) y del modelo objetivo.
- Idiomas soportados no declarados; el comportamiento multilingue depende de Qwen3-4B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- El checkpoint esta publicado por un usuario tercero (aaaalex111) a partir del original de SJTU-DAI-Sys; conviene validar la procedencia antes de usarlo en produccion.
- No se documentan tipos de cuantizacion ni formato GGUF; solo safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/aaaalex111/DFlux-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
