# bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe

## Resumen

Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe es un repositorio de configuración, no un modelo de pesos en sí. Lo publica el usuario bitlifter en Hugging Face como espejo de una receta de despliegue alojada en GitHub, y su objetivo es servir el modelo Qwen4-35B-A3B-Uncensored (cuantización Q4_K_M) en una única GPU RTX 4080 Super de 16 GB mediante el motor de inferencia Strata. El repositorio en Hugging Face tiene un tamaño de 0.0 GB, lo que confirma que no contiene archivos de pesos sino documentación y configuración.

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token (según la nomenclatura A3B), derivado de la familia Qwen4 y ajustado para eliminar filtros de contenido por el usuario OpenUncensored. La receta reporta velocidades de decodificación de ~157 tok/s en chat en solitario y ~132 tok/s a 128K de contexto, con dos slots paralelos de 131.072 tokens cada uno y soporte de entrada de visión.

La relevancia de esta ficha radica en que documenta una configuración reproducible y medida para ejecutar un modelo de 35B en hardware de consumo, algo poco habitual con modelos de esa escala. No obstante, la información disponible sobre el modelo base es limitada: no se publican detalles de arquitectura interna, datos de entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura del modelo (A3B = 3B activos); detalles internos no disponibles |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 131.072 tokens por slot, 2 slots en configuracion de produccion; ventana maxima probada de 2M tokens (carga) y 4M no carga en el host de referencia |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Motor de inferencia | Strata |
| Hardware de referencia | 1x RTX 4080 Super 16 GB (16.376 MiB), host HP Z8 G4 con 2x Intel Xeon, 64 GiB RAM |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de indicar que es un MoE de 35B parámetros totales con 3B activos. El nombre "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos de la familia Qwen4, pero no se dispone de datos sobre número de capas, dimensión de atención, número de expertos, ni si emplea atención lineal o híbrida.

Tampoco se documentan los datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El sufijo "Uncensored" indica un ajuste para eliminar restricciones de contenido, pero no se especifica la metodología empleada. La receta sí documenta el proceso de cuantización a Q4_K_M y la configuración del motor Strata (caché de expertos de 5120 MiB, dos slots paralelos de 131K), pero no el entrenamiento del modelo.

## Capacidades

- Generación de texto en chat multi-turno con prefijos de sistema de ~15K tokens.
- Razonamiento y matemáticas: la receta reporta GSM8K de 0.868 con puntuación generativa.
- Generación de código: HumanEval pass@1 de 0.8293 con puntuación generativa.
- Entrada de visión: la receta menciona "vision input" como capacidad soportada.
- Contexto largo: probado hasta 2M tokens de ventana (carga) y hasta ~2,05M tokens de profundidad de prompt con sonda de recuperación superada.
- Concurrencia de dos flujos: ~57 + ~47 tok/s (~104 agregado) con `--parallel 2`.
- Modo "uncensored": sin filtros de contenido, según el nombre del modelo base.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Chat local de larga duración: el modelo mantiene conversaciones multi-turno con un prefijo de sistema de ~15K tokens y decodifica a ~157 tok/s en una sola RTX 4080 Super, lo que permite uso interactivo en hardware de consumo sin depender de la nube.
- Análisis de documentos extensos: con dos slots de 131K tokens y decodificación de ~132 tok/s a 128K de contexto, es adecuado para resumir o consultar contratos, informes o bases de código largas sin truncar.
- Procesamiento de contexto ultra-largo en modo mantenimiento: la receta documenta pruebas con ventanas de 256K, 512K y 2M tokens con sonda de recuperación superada, útil para tareas de recuperación de información en corpus masivos cuando se acepta una sola secuencia.
- Asistencia de programación local: con HumanEval pass@1 de 0.8293 (puntuación generativa), puede integrarse en un flujo de autocompletado o revisión de código en local, evitando enviar código propietario a servicios externos.
- Resolución de problemas matemáticos: con GSM8K de 0.868, sirve para tutoría o verificación de cálculos en entornos educativos o de análisis.
- Atención al cliente sin filtros: el ajuste "uncensored" permite desplegar un asistente que no rechace consultas sensibles por política de contenido, útil en nichos donde los modelos alineados son demasiado restrictivos, siempre que se asuma la responsabilidad legal correspondiente.
- Servicio concurrente de dos usuarios: con `--parallel 2` y ~104 tok/s agregados, puede atender dos sesiones simultáneas en una sola GPU.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| GSM8K | 0.868 | Puntuación generativa |
| HumanEval pass@1 | 0.8293 | Puntuación generativa |
| Decodificación chat en solitario | ~157 tok/s (± ~9) | Servidor de producción, temp 0, prefijo de ~15K tokens |
| Decodificación chat (A/B controlado) | 132–148 tok/s | Temp 0, prefijo de ~9,3K tokens, 8 turnos × 192 tok |
| Decodificación a ~74K contexto | ~135 tok/s | Servidor de producción |
| Decodificación a ~128K contexto | ~132 tok/s (131,8 ± 3,8) | 5 turnos × 256 tok a 127,8K–129K de profundidad |
| Decodificación a ~256K contexto | 120,0 ± 6,6 tok/s | `--parallel 1`, ventana 262.144, sonda superada |
| Decodificación a ~512K contexto | 108,8 ± 3,8 tok/s | `--parallel 1`, ventana 524.288, sonda superada |
| Decodificación a ~2,05M contexto | 66,8 ± 6,6 tok/s | `--parallel 1`, ventana 2.097.152 al 97,8%, sonda superada |
| Concurrencia dos flujos | ~57 + ~47 tok/s (~104 agregado) | `--parallel 2`, ambos slots activos |
| VRAM en reposo (caché 5120) | ~14,8 GB | Configuración de producción adoptada |
| VRAM pico doble llenado 128K | 14.942 MiB | De 16.376 MiB, 1.434 MiB de margen |

Nota: las cifras de capacidad son generativas (el modelo genera respuestas que luego se puntúan). Las sondas de opción múltiple por loglikelihood se comportan de forma degenerada en esta combinación de modelo y motor, por lo que no son comparables con cifras de otros setups.

## Requisitos de hardware

- VRAM estimada: ~14,8 GB en reposo con caché de expertos de 5120 MiB; pico de 14.942 MiB con doble llenado a 128K. Con caché de 3100 MiB el reposo era ~11,0 GB.
- GPU recomendada: 1x RTX 4080 Super 16 GB (16.376 MiB), hardware de referencia de la receta.
- Cabe en GPU de consumo: sí, en RTX 4080 Super 16 GB; no se documentan pruebas en GPUs con menos VRAM.
- Host de referencia: HP Z8 G4 con 2x Intel Xeon y 64 GiB de RAM. El techo de contexto de 2M está limitado por los 64 GiB de RAM del invitado, no por la VRAM; 4M no carga.
- Opciones de despliegue: motor Strata (el documentado en la receta). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~157 tok/s en chat en solitario; ~132 tok/s a 128K; ~104 tok/s agregados con dos flujos.
- Margen de seguridad: la receta exige 1 GiB de margen de VRAM; la caché de 6144 MiB se descartó por dejar solo 734 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (esta receta) | 35B totales / 3B activos | 131K por slot × 2; hasta 2M probado | GSM8K 0.868, HumanEval 0.8293; ~157 tok/s en RTX 4080 Super | no disponible | GGUF, receta en GitHub |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con alternativas de 35B MoE o de despliegue local en 16 GB queda como no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Verificar antes de desplegar en producción.
- El ajuste "Uncensored" elimina filtros de contenido; el operador asume la responsabilidad legal y ética de las salidas generadas.
- Riesgo de alucinación no cuantificado: no se publican datos de evaluación de fidelidad ni de tasas de alucinación.
- Idiomas soportados no disponibles: no se confirma el rendimiento multilingüe.
- Las cifras de benchmarks son generativas y no comparables con sondas de loglikelihood de otros setups.
- El contexto máximo de 2M tokens está limitado por los 64 GiB de RAM del host de referencia; 4M no carga.
- La configuración de producción usa dos slots de 131K; las peticiones que exceden la ventana se rechazan con HTTP 400, nunca se truncan.
- La caché de expertos de 6144 MiB mejora el rendimiento (+21–52%) pero se descartó por margen de VRAM insuficiente; no usarla en 16 GB.
- El repositorio de Hugging Face es solo un espejo de la receta (0.0 GB); el paquete desplegable real está en GitHub.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio GitHub de la receta: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe
- Artículo Part 1: blog/part-1.md (en el repositorio GitHub)
- Artículo Part 2: blog/part-2.md (en el repositorio GitHub)
- Documentación de benchmarks: bench/BENCH.md (en el repositorio GitHub)
- Variantes descartadas: GRAVEYARD.md (en el repositorio GitHub)
- Procedencia y versiones: PROVENANCE.md (en el repositorio GitHub)
- Prompt de instalación para agentes: INSTALL-PROMPT.md (en el repositorio GitHub)
- Script de preflight: preflight/preflight.sh (en el repositorio GitHub)
