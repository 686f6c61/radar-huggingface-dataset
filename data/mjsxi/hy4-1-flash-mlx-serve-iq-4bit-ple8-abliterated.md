# mjsxi/Hy4.1-Flash-MLX-Serve-iQ-4bit-PLE8-Abliterated

## Resumen

Hy4.1-Flash-MLX-Serve-iQ-4bit-PLE8-Abliterated es una conversion cuantizada del modelo Tencent/Hy4.1-flash, publicada por el usuario mjsxi para su uso en Apple Silicon mediante MLX y el plugin comunitario `hy4f` de MLX-Serve. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con un drafter DFly2.1 de cinco capas para decodificacion especulativa, cuantizacion mixta de 4 bits en los expertos y una tabla Engram de 8 bits en SSD. Los pesos ocupan 160,74 GB en disco, frente a los 440,53 GB de la version BF16 original.

El modelo esta orientado a generacion de codigo y razonamiento local en equipos con memoria unificada grande (probado en un M5 Max de 128 GB), donde alcanza 75,76 tokens/s con especulacion activada frente a 30,54 tokens/s en modo serial. Incluye torre de vision BF16 y proyector, y declara una ventana de contexto de la configuracion fuente de 1.048.576 posiciones, aunque solo se han validado 32K de entrada.

Actualmente el repositorio no tiene descargas ni likes registrados, y la ficha se limita a la informacion disponible en la model card y los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (family hy_v4_flash) con drafter DFly2.1 de 5 capas y decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones en la configuracion fuente; validado hasta 32.768 tokens de entrada |
| Tipos de cuantizacion | Cuantizacion mixta iQ de 4 bits en expertos, tabla Engram PLE de 8 bits en SSD; pesos BF16 de origen |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | safetensors (43 shards de texto), libreria MLX |

## Arquitectura y entrenamiento

El modelo base, Tencent/Hy4.1-flash, es un transformer MoE. La conversion de mjsxi aplica cuantizacion iQ ponderada por importancia a los expertos en 4 bits, mientras mantiene una tabla Engram de 8 bits en SSD para reducir el impacto en memoria. Adicionalmente incorpora un drafter DFly2.1 de cinco capas para decodificacion especulativa (MTP nativo en MLX-Serve), que propone hasta tres tokens inicialmente, amplia a siete tras rondas exitosas y reduce el ancho cuando baja la aceptacion. El modelo objetivo verifica las propuestas retenidas.

Los pesos cuantizados se cargan a traves del plugin `hy4f` de MLX-Serve; la model card advierte que los cargadores MLX genericos no han sido validados con este layout. En las pruebas de generacion de codigo, el drafter acepto 264 de 309 propuestas verificadas (85,4 %) y emitio 319 tokens en 55 rondas (5,8 tokens por ronda). No se proporcionan detalles sobre el dataset de entrenamiento, numero de tokens de preentrenamiento ni metodologia de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de codigo (Python, TypeScript, JSON) con razonamiento activable.
- Modo de razonamiento (`enable_thinking`): independiente de la decodificacion especulativa; en trazas de codigo, con razonamiento activado, consigue 11/12 frente a 0/12 sin razonamiento.
- Soporte de decodificacion especulativa mediante MTP nativo con el drafter DFly2.1 (controlado por `enable_mtp`).
- Soporte de vision: incluye torre de vision BF16 y proyector; probado en un host con plugin habilitado para medios.
- Tareas de repositorio a 32K: recuperacion de configuraciones en un snapshot de 223 modulos, generacion de actualizaciones JSON de diez modulos y escritura de funciones con tests.
- Contexto largo declarado (1M en configuracion fuente), aunque solo validado hasta 32K.
- No se dispone de informacion sobre tool calling, function calling ni capacidades multilingues especificas.

## Casos de uso

- Programacion asistida local en Apple Silicon: el modelo se sirve con MLX-Serve y el plugin `hy4f`, permitiendo completar y trazar codigo sin depender de APIs remotas. Es adecuado porque la conversion cabe en memoria unificada de 128 GB y la especulacion multiplica por 2,48x la velocidad de decodificacion.
- Refactorizacion y actualizaciones de codigo en repositorios pequenos y medianos: en pruebas de 32K sobre un snapshot de 223 modulos genero actualizaciones JSON de diez modulos con 4 de 4 tareas resueltas sin razonamiento, lo que lo hace util para pipelines de modificacion en lote.
- Trazado y depuracion de ejecucion: con razonamiento activado resuelve 11 de 12 preguntas de tracing con respuestas JSON exactas, apropiado para analizar el comportamiento de iteradores o el bucle de eventos.
- Generacion de funciones con pruebas unitarias: las funciones Python y TypeScript generadas pasaron las 20 comprobaciones de comportamiento en las pruebas publicadas, util para generar codigo con tests incluidos en CI.
- Pruebas de contexto largo en local: la card estima 9,09 GiB de KV cache BF16 para una ventana de 512K, permitiendo experimentos con prompts extensos en un M5 Max de 128 GB, aunque el prompt mas largo efectivamente probado fue de 32.768 tokens.
- Servicios de chat locales con API compatible con OpenAI (`/v1/chat/completions`): permite integrar el modelo en herramientas de desarrollo mediante un endpoint HTTP local, con control independiente de razonamiento y especulacion.
- Analisis de imagenes: la torre de vision y el proyector estan incluidos, aunque el chat de imagenes requiere un host con plugin de medios no validado en el build estandar de MLX-Serve 27.1.1.

## Benchmarks y rendimiento

Los datos disponibles provienen de pruebas propias del autor comparando la conversion local 4-bit con Tencent FP8 (via OpenRouter, sin fallback), a temperatura 0:

| Prueba | Local 4-bit + DFly2.1 | Tencent FP8 |
|---|---:|---:|
| Tareas de repositorio 32K, razonamiento desactivado | 4/4 | 4/4 |
| Trazas cortas de codigo, razonamiento desactivado | 0/12 | 1/12 |
| Las mismas trazas, razonamiento activado | 11/12 | 11/12 |

Rendimiento local (32K de entrada, greedy, un request a la vez, razonamiento desactivado):

| Tarea | Serial (tok/s) | DFly2.1 (tok/s) | Aceleracion |
|---|---:|---:|---:|
| Python, deduplicacion y batcheo | 30,26 | 66,85 | 2,21x |
| TypeScript, fusion de ventanas temporales | 30,68 | 81,36 | 2,65x |
| JSON en diez modulos | 30,51 | 85,29 | 2,80x |
| Recuperar tres configuraciones | 28,04 | 71,83 | 2,56x |
| Python y TypeScript combinados | 30,54 | 75,76 | 2,48x |

Otros datos: prompt de 32K en frio con 39,26 segundos hasta el primer token. La aceptacion del drafter fue del 85,4 % (264/309 propuestas). El autor advierte que estas pruebas son pequenas y no permiten establecer un porcentaje de calidad retenida por la cuantizacion. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 160,74 GB de pesos en disco, disenado para Apple Silicon de memoria unificada grande; probado en un M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon M-series; no se documenta soporte para NVIDIA/A100/H100 ni consumer GPUs con VRAM limitada.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB (RTX 4090); requiere equipos Apple Silicon de alta capacidad.
- Despliegue: MLX-Serve 27.1.1 + MLX 0.33.0 con el plugin `hy4f`; los cargadores MLX genericos no estan validados.
- KV cache: la estimacion para 512K tokens es de 9,09 GiB en BF16 por secuencia, sin contar pesos, prefill ni prefijos cacheados.
- Throughput: 75,76 tok/s combinado con DFly2.1; 30,54 tok/s serial. TTFT de 39,26 s para 32K en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-MLX-Serve iQ 4-bit (este) | no disponible | 1M configurado, 32K validado | 4/4 repo, 11/12 tracing | tencent-hy-license | MLX-Serve + plugin hy4f |
| Tencent/Hy4.1-flash FP8 | no disponible | no disponible | 4/4 repo, 11/12 tracing | tencent-hy-license | API/OpenRouter, pesos completos 440,53 GB BF16 |
| Otros modelos locales de codigo en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con Tencent FP8 en las pruebas del autor muestra paridad en razonamiento activado (11/12) y diferencias en modo sin razonamiento (0/12 frente a 1/12).

## Limitaciones y advertencias

- Solo se han validado 32.768 tokens de entrada; no se ha ejecutado un prompt de 512K ni 1M.
- La cuantizacion de 4 bits puede introducir diferencias numericas que cambien continuaciones largas.
- Las pruebas de calidad son sinteticas y pequenas; el propio autor indica que no permiten medir la calidad retenida.
- El layout requiere el plugin `hy4f` y no funciona con cargadores MLX genericos no validados.
- La licencia tencent-hy-license debe revisarse antes de uso comercial; no se incluyen textos completos de restricciones en la informacion disponible.
- Idiomas soportados no disponibles; no hay evidencia publicada de soporte multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El soporte de vision requiere un host con plugin de medios que no esta validado en el build estandar.
- El modo de razonamiento y la especulacion son ajustes independientes; la configuracion incorrecta degrada el resultado (0/12 sin razonamiento).

## Enlaces

- Hugging Face: https://huggingface.co/mjsxi/Hy4.1-Flash-MLX-Serve-iQ-4bit-PLE8-Abliterated
- Modelo base: https://huggingface.co/Tencent/Hy4.1-flash
- Tencent Hy4.1 Flash en OpenRouter: https://openrouter.ai/tencent/hy4.1-flash
