# GazTrab/Qwen4-35B-A3B-Unbound-MLX-Q8-BF16-PLE-BF16-MTP

## Resumen

Qwen4-35B-A3B-Unbound-MLX-Q8-BF16-PLE-BF16-MTP es un empaquetado para MLX (Apple Silicon) del modelo Qwen4-35B-A3B-Unbound v1.4 de nokeep, que a su vez deriva de Qwen/Qwen4-35B-A3B de Alibaba Cloud. Se trata de un modelo de mezcla de expertos (MoE) de 35B de parámetros totales con aproximadamente 3B activos por token, afinado en la variante "Unbound" (abliterated/uncensored) y convertido a cuantización afín de 8 bits con grupo de 64 para el cuerpo principal y la torre de visión, manteniendo en BF16 el módulo de embeddings n-gram (PLE) y la cabeza MTP (multi-token prediction).

El valor de este repositorio concreto es que agrupa en un solo paquete los pesos en MLX listos para oMLX, con el módulo PLE de aproximadamente 41 GB en BF16 separado para poder descargarlo a SSD mediante SSD N-gram Offload, y con la cabeza MTP intacta para habilitar decodificación especulativa. El repositorio ocupa 80,82 GB en decimal (25 archivos safetensors, 3034 tensores).

Es relevante ahora porque permite ejecutar un MoE de 35B con contexto de hasta 200.000 tokens en equipos Apple Silicon de gama alta (el autor midió con un M3 Max de 96 GB), algo que sin la separación del PLE y sin cuantización de 8 bits sería inviable en memoria unificada de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con módulo PLE de embeddings n-gram y cabeza MTP; torre de visión incluida |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado en la información proporcionada) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | Hasta 200.000 tokens (probado en benchmark PP200000) |
| Tipos de cuantizacion | MLX afín 8 bits, group size 64 (cuerpo y visión); PLE y MTP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con NOTICE adicional de atribución para uso alojado) |
| Formato de pesos | safetensors (MLX): 8 shards de modelo/visión 8-bit, 16 shards PLE BF16, 1 shard MTP BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de la familia Qwen4, con 35B de parámetros totales y unos 3B activos por token. Incluye tres componentes diferenciales: una torre de visión (pipeline image-text-to-text), un módulo PLE (n-gram embedding) que en este empaquetado se conserva en BF16 con 137 tensores repartidos en 16 shards (41,00 GB), y una cabeza MTP (multi-token prediction) en BF16 con 31 tensores (1,72 GB) que habilita decodificación especulativa. El cuerpo principal y la visión ocupan 38,10 GB en 8 shards con 2866 tensores.

El autor indica que el PLE en BF16 es byte-idéntico a los pesos BF16 originales de Qwen/Qwen4-35B-A3B, y que los 128 shards n-gram se recuantizan exactamente a la tabla de 8 bits de Unbound v1.4; la cabeza MTP también es idéntica a la del modelo original. La variante "Unbound" v1.4 es un afinado abliterated/uncensored de nokeep sobre el modelo base de Alibaba Cloud. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 200.000 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión incluida en el paquete.
- Razonamiento y matemáticas: no hay benchmarks publicados en la información disponible que lo confirmen con cifras.
- Generación de código: el benchmark del autor usa el contexto "Code (Python)", aunque no se reportan métricas de calidad de código, solo de rendimiento.
- Decodificación especulativa mediante la cabeza MTP, con soporte en oMLX.
- Comportamiento "uncensored": el autor advierte que el modelo puede responder a peticiones dañinas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: el modelo cabe en un Mac con 96 GB de memoria unificada (pico MLX medido de 38,88 a 47,03 GB según longitud de prompt), lo que permite ejecutar un MoE de 35B sin GPU dedicada y con el PLE descargado a SSD mediante SSD N-gram Offload.
- Análisis de documentos largos: con contexto de hasta 200.000 tokens, se pueden procesar informes, contratos o bases de código completas en una sola petición; el benchmark muestra que a PP131072 el TTFT es de 195 s y el throughput de 661 tok/s, útil para tareas por lotes donde la latencia inicial no es crítica.
- Procesamiento de capturas y documentos escaneados: la torre de visión permite pasar imágenes junto con texto, adecuado para extracción de información de facturas, formularios o gráficos en flujos locales.
- Generación de código asistida en local: el benchmark se ejecutó con contexto "Code (Python)" y el modelo soporta ventanas de 32K a 65K con TTFT de 36 a 72 s y generación de 68 a 84 tok/s, viable para autocompletado y refactorización en IDE con paciencia en la fase de prefill.
- Servicio con batching continuo en estación de trabajo: con batching de 4x el throughput de generación sube de 77,9 a 95,0 tok/s (1,22x) y con 8x a 111,5 tok/s (1,43x), útil para servir a un pequeño equipo interno desde un único Mac.
- Investigación sobre modelos sin censura: la variante Unbound permite estudiar comportamientos de modelos abliterated, siempre con moderación externa y control de efectos secundarios, tal como advierte el autor.
- Evaluación de decodificación especulativa: la cabeza MTP en BF16 permite medir el impacto de la decodificación especulativa en MLX frente a la decodificación estándar.

## Benchmarks y rendimiento

Benchmark integrado de oMLX 0.8.6rc2, M3 Max 96 GB, engine Auto, contexto "Code (Python)", MTP activado, ejecutado por el autor el 2026-12-16.

Petición única:

| Test | TTFT (ms) | TPOT (ms) | PP tok/s | TG tok/s | E2E (s) | Throughput tok/s | Peak MLX |
|---|---:|---:|---:|---:|---:|---:|---:|
| PP1024/TG128 | 1032,5 | 12,94 | 991,8 | 77,9 | 2,677 | 430,3 | 38,88 GB |
| PP4096/TG128 | 3895,2 | 14,64 | 1051,5 | 68,8 | 5,756 | 733,9 | 41,03 GB |
| PP8192/TG128 | 7723,6 | 11,82 | 1060,6 | 85,3 | 9,225 | 901,9 | 41,25 GB |
| PP16384/TG128 | 16491,6 | 10,20 | 993,5 | 98,8 | 17,788 | 928,3 | 41,61 GB |
| PP32768/TG128 | 36293,7 | 12,05 | 902,9 | 83,7 | 37,825 | 869,7 | 42,07 GB |
| PP65536/TG128 | 72499,6 | 14,79 | 903,9 | 68,2 | 74,378 | 882,8 | 42,90 GB |
| PP131072/TG128 | 195045,6 | 26,75 | 672,0 | 37,7 | 198,445 | 661,1 | 44,78 GB |
| PP200000/TG128 | 284385,9 | 23,97 | 703,3 | 42,1 | 287,431 | 696,3 | 47,03 GB |

Batching continuo (PP1024/TG128):

| Batch | TG tok/s | Speedup | PP tok/s | PP tok/s por petición | TTFT (ms) | E2E (s) |
|---|---:|---:|---:|---:|---:|---:|
| 1x | 77,9 | 1,00x | 991,8 | 991,8 | 1032,5 | 2,677 |
| 2x | 70,6 | 0,91x | 773,8 | 386,9 | 2634,3 | 6,231 |
| 4x | 95,0 | 1,22x | 793,7 | 198,4 | 5095,2 | 10,442 |
| 8x | 111,5 | 1,43x | 754,2 | 94,3 | 10439,1 | 19,719 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico MLX medido entre 38,88 GB (prompt de 1024 tokens) y 47,03 GB (prompt de 200.000 tokens), con SSD N-gram Offload activado para descargar el PLE de 41 GB a disco. Sin offload, el PLE en BF16 sumaría unos 41 GB adicionales.
- GPU recomendadas: Apple Silicon de gama alta; el benchmark se hizo en un M3 Max de 96 GB. No se dispone de datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, específico de Apple Silicon.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 64 GB de memoria unificada si se usa SSD N-gram Offload; con 96 GB se ejecuta con holgura. No es ejecutable en GPUs NVIDIA de consumo sin reconvertir los pesos a otro formato.
- Opciones de despliegue: oMLX (con SSD N-gram Offload y soporte MTP), librería MLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: TTFT de 1,03 s a 284 s según longitud de prompt; TPOT entre 10,20 y 26,75 ms; generación de 37,7 a 98,8 tok/s en petición única. No se requiere Trust Remote Code.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GazTrab/Qwen4-35B-A3B-Unbound-MLX-Q8-BF16-PLE-BF16-MTP | 35B totales / 3B activos | Hasta 200.000 tokens | TTFT 1,03 s a 284 s; TG 37,7-98,8 tok/s (M3 Max 96 GB) | Apache 2.0 | Hugging Face, MLX |
| nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |

Los tres primeros son la misma familia en distintos empaquetados: el modelo de GazTrab mantiene PLE y MTP en BF16 y separa el PLE para offload a SSD, mientras que la versión MLX-8bit de nokeep es el origen del cuerpo cuantizado. El Qwen4-35B-A3B original es el modelo base sin el afinado Unbound. No se dispone de datos de benchmarks de calidad para comparar el rendimiento real entre ellos.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": el autor advierte explícitamente de que puede responder a peticiones dañinas. Es obligatorio añadir moderación independiente y aprobación humana para efectos secundarios fuera del modelo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar un buen rendimiento multilingüe sin datos.
- Licencia Apache 2.0 con NOTICE adicional de atribución para uso alojado: hay que conservar LICENSE y NOTICE del upstream; el uso comercial está permitido, pero con obligaciones de atribución.
- Formato exclusivo MLX: no es directamente ejecutable en GPUs NVIDIA ni en la mayoría de stacks de servidor (vLLM, TGI); requiere Apple Silicon y oMLX o la librería MLX.
- Dependencia de SSD N-gram Offload: sin esta función de oMLX, el PLE en BF16 (41 GB) debe residir en memoria, lo que eleva los requisitos a más de 80 GB de memoria unificada.
- Contexto largo con latencia alta: a 200.000 tokens el TTFT es de 284 s y el E2E de 287 s, por lo que no es adecuado para interacción en tiempo real con prompts muy largos.
- Batching limitado: con 2x el throughput de generación cae a 0,91x; solo a partir de 4x y 8x hay ganancia (1,22x y 1,43x), con TTFT que sube a 10,4 s en 8x.
- Recuento de parámetros sin verificar: la información de Hugging Face indica que el recuento no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GazTrab/Qwen4-35B-A3B-Unbound-MLX-Q8-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Origen del cuerpo 8-bit MLX: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Página de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Sitio de nokeep: https://nokeep.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
