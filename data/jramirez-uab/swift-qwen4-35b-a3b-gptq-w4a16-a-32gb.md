# JRamirez-UAB/Swift-Qwen4-35B-A3B-GPTQ-W4A16-A-32GB

## Resumen

Swift-Qwen4-35B-A3B-GPTQ-W4A16-A-32GB es una cuantización GPTQ no oficial, publicada por el usuario JRamirez-UAB, del modelo ukisai/Swift-Qwen4-35B-A3B. Se trata de un modelo de arquitectura Qwen4-35B-A3B con mezcla de expertos (MoE) y una innovación poco habitual: una tabla de embeddings n-gram por capa (PLE, *per-layer n-gram embedding*) que vive fuera del paquete de pesos. Esta ficha corresponde a la receta A de cuantización, pensada para servir el modelo en una única GPU de 32 GB, aunque el autor la ha validado sobre una A40 de 48 GB.

El modelo está orientado a un caso de uso muy concreto: un agente local de administración de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, utilizado en castellano. De ahí que los tags incluyan sysadmin, opencode y linux, y que los idiomas declarados sean es y en. La licencia es Apache-2.0, heredada del modelo base, y el pipeline es image-text-to-text, lo que confirma soporte de visión.

La relevancia de este paquete es doble: por un lado, demuestra que un modelo MoE con contexto de 524.288 tokens puede servirse con cuantización INT4 en hardware de gama profesional; por otro, documenta con detalle sus límites, en particular que la cabeza MTP (multi-token prediction) incluida en el checkpoint no es compatible con vLLM actual, por lo que se sirve sin decodificación especulativa. El autor lo marca explícitamente como EXPERIMENTAL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla de embeddings n-gram por capa (PLE) y torre de visión |
| Parametros totales | 7.229.858.918 (según safetensors del repo cuantizado); el nombre comercial indica 35B totales y 3B activos |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | 524.288 tokens por sesión |
| Tipos de cuantizacion | GPTQ W4A16: expertos enrutados INT4 con group size 64, proyecciones densas W8, lm_head INT8, embeddings BF16; KV cache en fp8 |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 21,9 GiB), compatible con vLLM y compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token. La innovación arquitectónica destacable es la tabla de embeddings n-gram por capa (PLE), un componente de 41 GB que no forma parte del paquete de pesos y que se sirve externamente mediante el proyecto service-ple. El checkpoint incluye además una cabeza MTP con 797 tensores en BF16, así como la torre de visión y todos los procesadores necesarios (encoding_qwen4.py, tokenization_qwen4.py, qwen4_detector.py).

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de cuantización: la receta A aplica GPTQ con group size 64 sobre los expertos enrutados, mantiene las proyecciones densas en W8 y los embeddings en BF16, e incluye los tensores MTP canónicos aunque no sean utilizables por vLLM. Los datos de calibración empleados incluyen conversaciones reales de sysadmin y agente en castellano, lo que sesga la evaluación hacia ese dominio.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de hasta 524.288 tokens.
- Tool calling y function calling: la batería de herramientas del autor reporta 30/30 en la petición real de opencode.
- Razonamiento agéntico multi-paso: 10/10 tareas de agente completadas en 163 s.
- Visión: pipeline image-text-to-text con torre de visión incluida y modo dinámico; 13/15 en la batería de visión del autor.
- Capacidades multilingües limitadas a español e inglés, con un guardián CJK que evita fugas de caracteres chinos.
- Generación de código: la prueba de crear un juego de la serpiente compila y ejecuta en 3/3 intentos.
- Recuperación de información en contexto largo (*needle in a haystack*): 8/8 a 64k, 128k y 482k tokens.
- Modo MTP (multi-token prediction) presente en los pesos pero no soportado por vLLM actual, por lo que se sirve sin decodificación especulativa.

## Casos de uso

- Agente de administración de sistemas Linux: el modelo se ha validado específicamente con opencode y tool calling sobre tareas reales de sysadmin en castellano, lo que lo hace adecuado para automatizar diagnósticos, consultas de estado y ejecución controlada de comandos en entornos universitarios.
- Asistente de atención al cliente con contexto largo: sus 524.288 tokens permiten arrastrar historiales completos de conversación o documentación de producto sin truncar, manteniendo coherencia multi-turno.
- Análisis de documentación técnica extensa: la recuperación de agujas a 482k tokens con 8/8 aciertos lo habilita para responder preguntas sobre manuales, normativas o repositorios de código de gran tamaño.
- Generación y revisión de código en pipelines: soporta tool calling y puede integrarse en flujos de CI/CD para proponer parches, explicar errores de compilación o generar scripts, con la salvedad de que su calibración está sesgada a sysadmin.
- Procesamiento de capturas y diagramas: la torre de visión permite extraer información de pantallas de terminal, paneles de monitorización o diagramas de red en flujos de soporte técnico.
- Despliegue en una sola GPU de 32 GB: la receta A está pensada para servir una sesión de 524k tokens en tarjetas Blackwell sm_120 con pool KV fp8 de unos 7 GB, lo que facilita entornos de laboratorio o estaciones de trabajo individuales.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de GPTQ INT4 frente a NVFP4 o EXL3 sobre el mismo modelo base, con métricas KLD y PPL publicadas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| KLD medio vs BF16 | 0,076840 ± 0,003974 |
| KLD mediana / p90 / p95 / p99 | 0,000628 / 0,183877 / 0,392434 / 1,231546 |
| Mismo token top-1 | 93,55 % |
| Ratio de perplejidad vs BF16 | 1,059× |
| Decodificación 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 97,6 / 172,5 / 291,3 / 452,5 tok/s agregados |
| Prefill 17k / 129k / 500k tokens | 5,1 s / 25,9 s / 98,9 s |
| Aguja a 486.903 tokens | encontrada en 90,4 s |
| Agujas 64k / 128k / 482k | 8/8 en cada una |
| Herramientas (petición real de opencode) | 30/30 |
| Razonamiento | 17/18, sin respuestas truncadas |
| Visión | 13/15 |
| Tareas de agente | 10/10 en 163 s |
| Juego de la serpiente | 3/3 compilan y ejecutan |
| Humo: 4 respuestas largas hasta 14.926 tokens | correctas, 0 fugas CJK |

Como referencia, el propio autor compara con otras cuantizaciones del mismo modelo base: NVFP4 con KLD 0,0638 y EXL3 4 bpw con KLD 0,0512, ambas con mejor fidelidad al BF16 pero peores resultados en las baterías de tareas. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 21,9 GiB; con pool KV fp8 de unos 7 GB cabe en una GPU de 32 GB para una sesión de 524k tokens (configuración no probada por el autor, solo simulada).
- Configuración validada: NVIDIA A40 de 48 GB con 8 sesiones de 524.288 tokens, pool KV fp8 de 20 GB y expertos residentes.
- GPU recomendadas: A40 48 GB (probada), tarjetas Blackwell sm_120 de 32 GB (prevista, no probada), H100 o A100 para mayor concurrencia.
- No se documenta compatibilidad con GPU de consumo tipo RTX 4090; el requisito de 32 GB como mínimo la excluye en la práctica.
- Opciones de despliegue: vLLM nightly 2026-12-10 con soporte Qwen4, service_ple_connector 0.4.0, CUDA 13 y `--trust-remote-code`; requiere el proxy local de service-ple respaldado por un servidor central para la tabla n-gram.
- Latencia y throughput: decodificación agregada de 452,5 tok/s con 8 peticiones; prefill de 500k tokens en 98,9 s; aguja a 486.903 tokens en 90,4 s.
- La tabla n-gram de 41 GB no está incluida en el paquete y debe servirse aparte, lo que añade requisitos de infraestructura más allá de la GPU de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B GPTQ W4A16 (esta ficha) | 35B totales / 3B activos | 524.288 | GPTQ INT4 g64, W8 denso, KV fp8 | Apache-2.0 | Hugging Face, comunidad |
| Swift-Qwen4-35B-A3B NVFP4 (Basalt) | 35B totales / 3B activos | 524.288 | NVFP4 | Apache-2.0 | Hugging Face, comunidad |
| Swift-Qwen4-35B-A3B EXL3 4 bpw (Basalt) | 35B totales / 3B activos | 524.288 | EXL3 4 bpw | Apache-2.0 | Hugging Face, comunidad |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 524.288 | BF16 | Apache-2.0 | Hugging Face, modelo base |

Las tres cuantizaciones comparten arquitectura y contexto; difieren en fidelidad al BF16 (EXL3 0,0512 < NVFP4 0,0638 < GPTQ 0,0768 en KLD) y en rendimiento en tareas, donde GPTQ obtiene las mejores baterías según el autor. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como EXPERIMENTAL por el propio autor; no es un lanzamiento oficial de ukisai, Qwen ni RadixArk.
- La cabeza MTP incluida no es compatible con vLLM actual, por lo que se pierde la decodificación especulativa y parte del rendimiento teórico.
- La tabla n-gram PLE de 41 GB no está en el paquete y requiere el servicio externo service-ple; sin él, el modelo no funciona según lo previsto.
- Los datos de calibración están sesgados hacia conversaciones de sysadmin en castellano, por lo que el rendimiento en otros dominios o idiomas puede degradarse.
- Mayor pérdida de fidelidad al BF16 que NVFP4 o EXL3 (KLD 0,0768 frente a 0,0638 y 0,0512), con un 6,45 % de casos en los que el token top-1 difiere del modelo de referencia.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de factualidad.
- Idiomas limitados a español e inglés; el guardián CJK sugiere que el modelo puede producir fugas en otros alfabetos si no se filtra.
- La configuración de 32 GB no ha sido probada por el autor, solo simulada con un precedente de la misma receta.
- Requiere vLLM nightly con soporte Qwen4 y `--trust-remote-code`, lo que implica ejecutar código del repositorio y depender de versiones no estables.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y de los componentes externos (service-ple) antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-GPTQ-W4A16-A-32GB
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio service-ple: https://github.com/jramirez-uab/service-ple
