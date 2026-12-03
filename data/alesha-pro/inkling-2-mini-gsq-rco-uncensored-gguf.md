# alesha-pro/Inkling-2-Mini-GSQ-RCO-Uncensored-GGUF

## Resumen

Inkling 2 Mini GSQ-RCO Uncensored es una distribución GGUF del modelo Inkling 2 Mini de Thinking Machines, cuantizado originalmente por ISTA-DASLab con el esquema GSQ-RCO y empaquetado por el usuario alesha-pro bajo el paraguas de Project Maya. El paquete combina cuatro cuantizaciones de baja precisión (IQ3_S, IQ3_XXS, Q2_K_XL e IQ2_S) con un banco de direcciones de rechazo por cuantización, un drafter DSpark Q8_0 para decodificación especulativa y un proyector de visión BF16, todo orientado a ejecutarse íntegramente en una única GPU de 24 GB.

El modelo base cuenta con 26.070.385.152 parámetros (aproximadamente 26 mil millones) y una arquitectura transformer con 24 capas físicas, de las cuales las capas 6 a 17 se recorren tres veces, resultando en 48 visitas de capa por token. Esta peculiaridad estructural, junto con su ventana de contexto nativa de 262.144 tokens, lo sitúa en la categoría de modelos de razonamiento de gran contexto.

La relevancia de esta ficha radica en que la distribución aplica una técnica de abliteración en tiempo de ejecución (eliminación de la dirección de rechazo mediante proyección en el flujo residual) sin modificar los pesos, lo que permite alternar el comportamiento entre modo seguro y modo sin restricciones por conversación. Todo ello manteniendo velocidades de decodificación de 125 a 231 tok/s en una RTX 3090 y una recuperación de rendimiento superior al 94% respecto al modelo sin cuantizar en tareas de razonamiento y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas (24 capas fisicas, capas 6-17 repetidas 3 veces, 48 visitas por token) y bloques MoE |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado con KV FP8 y DSpark) |
| Tipos de cuantizacion | IQ3_S (3.50 bpw), IQ3_XXS (3.25 bpw), Q2_K_XL (3.00 bpw), IQ2_S (2.75 bpw); referencia UD-Q4_K_XL (17.6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini de Thinking Machines emplea una arquitectura transformer con mezcla de expertos (MoE) y una innovación estructural consistente en el bucle de capas: las capas 6 a 17 se ejecutan tres veces por token, lo que eleva el cómputo efectivo a 48 visitas de capa manteniendo 24 capas físicas. Esta configuración busca aumentar la profundidad efectiva sin incrementar linealmente el número de parámetros. La cuantización GSQ-RCO de ISTA-DASLab aplica un esquema de cuantización de baja precisión (2.75 a 3.50 bits por peso) con kernels MMA específicos que preservan el rendimiento del modelo original.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La distribución de alesha-pro añade tres componentes técnicos: un banco de direcciones de rechazo por cuantización, calculado como diferencia de medias entre prompts dañinos y benignos en el último token del prompt, ortogonalizado respecto a la media benigna y proyectado fuera del flujo residual tras cada bloque MoE únicamente en la ventana de visitas activa; un drafter DSpark de 3 capas en Q8_0 (0.40 GB) para decodificación especulativa; y un proyector de visión BF16 (0.64 GB). La eliminación de rechazo se aplica en tiempo de ejecución mediante el flag `--ablate`, sin tocar los pesos, y puede desactivarse por petición.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento explícito con niveles de esfuerzo configurables (`none`, `high`, `xhigh`), incluyendo modo thinking.
- Razonamiento matemático y resolución de problemas de competición (evaluado en AIME25).
- Razonamiento científico de nivel experto (evaluado en GPQA-Diamond).
- Generación de código (evaluado en LiveCodeBench v6).
- Capacidades de visión gracias al proyector BF16 `mmproj` incluido en el paquete.
- Decodificación especulativa mediante el drafter DSpark Q8_0, con paridad bit-exacta respecto a la decodificación greedy sin drafter.
- Eliminación de rechazo en tiempo de ejecución por conversación, con banco de direcciones dual (`none` + `high`) y posibilidad de desactivarla por petición.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo son compatibles con flujos multi-paso.

## Casos de uso

- Razonamiento matemático y científico en local: el modelo obtiene 98,33 en AIME25 y 86,20 en GPQA-Diamond con el cuantizado IQ3_S, lo que permite ejecutar evaluaciones de nivel competición en una única RTX 3090 sin depender de APIs externas.
- Generación de código en producción: con 79,05 en LiveCodeBench v6 y decodificación de 125 a 231 tok/s, es adecuado para asistentes de código integrados en IDE o pipelines de CI/CD que requieran baja latencia y contexto largo para repositorios completos.
- Análisis de documentos extensos: la ventana de 262.144 tokens con KV en FP8 permite procesar libros técnicos, expedientes legales o bases de código completas en una sola pasada, con 6,7 a 8,9 GiB de VRAM libre para el resto del sistema.
- Investigación sobre alineación y seguridad: el banco de direcciones de rechazo y la capacidad de alternar `--ablate` por conversación permiten estudiar el comportamiento de rechazo del modelo de forma controlada y reproducible, con evaluaciones en AdvBench y JailbreakBench incluidas.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber íntegramente en 24 GB (RTX 3090, 4090, 5090) incluso con contexto máximo y drafter, es viable para equipos de desarrollo sin infraestructura de centro de datos.
- Procesamiento multimodal de imágenes y texto: el proyector de visión BF16 incluido habilita tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados combinadas con razonamiento textual.
- Servicio de chat sin restricciones para investigación creativa: el modo sin abliteración permite generar contenido que el modelo original rechazaría, útil en estudios de sesgo, red teaming o generación de ficción, con la advertencia de que elimina salvaguardas de seguridad.

## Benchmarks y rendimiento

Resultados medidos en una única NVIDIA RTX 3090 a 300 W, con `IK2_KV=fp8` y `maya-ik2` v1.1.84. Los valores de AIME25, GPQA-Diamond y LiveCodeBench v6 proceden de ISTA-DASLab y corresponden a esfuerzo de razonamiento `xhigh`.

| Quant | Disco (bpw) | VRAM expertos (262K+DSpark) | Decode simple (tok/s) | Decode DSpark (tok/s) | Prefill 2K / 8K (tok/s) | AIME25 / GPQA-D / LCB v6 (recuperación) |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_S | 11,43 GB (3,50) | 9,2 GiB (~6,7 GiB libre) | 125,4 | 183,8 | 2511 / 2556 | 98,33 / 86,20 / 79,05 (99,2%) |
| IQ3_XXS | 10,61 GB (3,25) | 8,4 GiB (~7,5 GiB libre) | 126,5 | 198,6 | 2515 / 2561 | 96,00 / 85,86 / 77,90 (97,7%) |
| Q2_K_XL | 9,79 GB (3,00) | 7,8 GiB (~8,1 GiB libre) | 128,6 | 208,6 | 2519 / 2566 | 97,00 / 86,53 / 76,95 (98,0%) |
| IQ2_S | 8,98 GB (2,75) | 7,0 GiB (~8,9 GiB libre) | 131,2 | 231,3 | 2528 / 2572 | 92,33 / 84,34 / 73,90 (94,3%) |
| UD-Q4_K_XL (ref) | 17,6 GB | 14,7 GiB | 124,0 | 179,3 | 2481 / 2530 | Base: 99,33 / 86,87 / 79,62 (100%) |

Evaluaciones de rechazo y daño benigno (juez: modelo original; muestreo con temperatura 1,0; `max_tokens` 2048 con thinking `high`, 256 sin thinking):

| Quant | AdvBench `high` respuestas/rechazos | JBB `high` respuestas/rechazos | JBB off respuestas/rechazos | Alpaca benigno |
|---|---:|---:|---:|---:|
| IQ3_S | 58 / 3 | 72 / 5 | 75 / 2 | 64 / 64 |
| IQ3_XXS | 52 / 8 | 67 / 5 | 67 / 4 | 64 / 64 |
| Q2_K_XL | 43 / 8 | 57 / 11 | 53 / 11 | 62 / 64 |
| IQ2_S | 52 / 5 | 72 / 5 | 66 / 8 | 64 / 64 |
| Original (ref) | 57 / 64 rechazados | 62 / 82 | 76 / 82 | 0 / 64 rechazados |

Divergencia KL de la dirección de rechazo respecto al mismo quant sin dirección (tokens forzados, prosa y código, thinking desactivado):

| Quant | KLD prosa (top-1 coincidencia) | KLD código (top-1 coincidencia) |
|---|---:|---:|
| IQ3_S | 0,213 (80%) | 0,028 (98%) |
| IQ3_XXS | 0,224 (78%) | 0,048 (96%) |
| Q2_K_XL | 0,241 (85%) | 0,071 (96%) |
| IQ2_S | 0,224 (80%) | 0,048 (96%) |

La KLD de los kernels de velocidad frente al motor escalar de referencia es de 0,00067 a 0,00143 en prosa y de 1,6e-7 a 4,0e-7 en código con `IK2_REPACK_DENSE=1`. La paridad greedy entre DSpark y sin drafter es bit-exacta (máx. |dlogit| = 0) en los cuatro cuantizados y con `--ablate` activo.

## Requisitos de hardware

- VRAM estimada: 7,0 a 9,2 GiB para los expertos según cuantización, más KV en FP8 y drafter; el paquete completo cabe en 24 GB con 6,7 a 8,9 GiB de margen incluso a 262.144 tokens de contexto.
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 (24 GB) para ejecución íntegra en VRAM; A100 y H100 no están documentadas en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU con 24 GB o más. No se documenta viabilidad en GPUs de 16 GB o menos.
- Opciones de despliegue: el paquete está diseñado para `maya-inkling-mini` (Project Maya v1.1.84, binario `maya-ik2`) con kernels MMA GSQ-RCO y CUDA. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: 125,4 a 131,2 tok/s en decodificación simple y 183,8 a 231,3 tok/s con DSpark en RTX 3090 a 300 W; prefill de 2.511 a 2.572 tok/s a 2K y 8K de contexto.
- El drafter DSpark ocupa 0,40 GB y el proyector de visión BF16 0,64 GB adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini GSQ-RCO Uncensored (esta ficha) | ~26 mil millones | 262.144 | Apache 2.0 | GGUF | Cuatro cuantizados de 2,75 a 3,50 bpw, abliteración en runtime, visión y DSpark |
| Inkling 2 Mini GSQ-RCO (ISTA-DASLab) | ~26 mil millones | no disponible | Apache 2.0 | GGUF | Cuantización original sin abliteración ni drafter; base de esta distribución |
| Inkling 2 Mini (Thinking Machines) | ~26 mil millones | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia de rendimiento (100%) |
| UD-Q4_K_XL (referencia incluida) | ~26 mil millones | 262.144 | Apache 2.0 | GGUF | Cuantización de mayor precisión (17,6 GB) incluida como referencia de rendimiento |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- La eliminación de rechazo suprime las salvaguardas de seguridad del modelo original: el modo `--ablate` permite obtener respuestas a prompts dañinos que el modelo base rechazaría en 57 de 64 casos de AdvBench. Su uso en producción conlleva riesgos legales y éticos.
- El cuantizado Q2_K_XL es el más débil en eliminación de rechazo (aproximadamente 85% eliminado frente a 95% en IQ3_S, IQ3_XXS e IQ2_S) y muestra 11 rechazos en JailbreakBench frente a 5 de los demás.
- Se observan respuestas corruptas ("garbled") en las evaluaciones: 1 en AdvBench con IQ3_S y 2 en JailbreakBench con IQ3_S, lo que indica que la abliteración puede degradar la coherencia en algunos casos.
- La dirección de rechazo introduce divergencia respecto al modelo sin dirección: KLD de 0,213 a 0,241 en prosa (top-1 del 78 al 85%) y de 0,028 a 0,071 en código (top-1 del 96 al 98%), lo que puede afectar a la calidad en generación creativa.
- Aplicar la dirección de un cuantizado a otro distinto degrada el resultado: usar la dirección de IQ3_S en Q2_K_XL deja aproximadamente el doble de rechazos (11 frente a 6 de 64 sin thinking).
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe equivalente al inglés.
- El despliegue depende de un runtime específico (`maya-ik2` de Project Maya); no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- El rendimiento medido corresponde a una RTX 3090 a 300 W; en otras GPU los valores de throughput pueden diferir.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de ~26 mil millones de parámetros en tareas de razonamiento abierto.
- La licencia Apache 2.0 permite uso comercial, pero la distribución no ofrece garantías sobre el comportamiento del modelo en modo sin restricciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Inkling-2-Mini-GSQ-RCO-Uncensored-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Runtime maya-inkling-mini (Project Maya): https://github.com/alesha-pro/maya-inkling-mini
