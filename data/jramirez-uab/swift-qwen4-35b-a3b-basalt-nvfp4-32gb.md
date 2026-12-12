# JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-NVFP4-32GB

## Resumen

Swift-Qwen4-35B-A3B-Basalt-NVFP4-32GB es un pack de cuantización NVFP4 publicado por el usuario JRamirez-UAB sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, una variante de la arquitectura Qwen4-35B-A3B con expertos MoE y una embedding n-gram por capa. El pack está pensado para GPUs Blackwell (sm_120) con 32 GB o más de VRAM y está empaquetado para el motor de inferencia Basalt 0.7.3, con un parche específico que permite servir la tabla n-gram externa mediante el servicio service-ple.

El modelo resuelve un caso de uso muy concreto: un agente local de administración de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, usado en castellano. Incorpora visión, decodificación especulativa mediante el drafter DFlash2 y contexto nativo de 1.048.576 tokens, con cuantización mixta: expertos en NVFP4, proyecciones densas y cabeza en INT8, y hyper-connections en FP8. El pack ocupa 21,3 GiB y deja espacio para una KV cache INT8 de unos 8 GB en tarjetas de 32 GB.

Es relevante ahora porque demuestra que un MoE de 35B con contexto de un millón de tokens y visión puede servirse en una GPU Blackwell de 32 GB, aunque el autor lo marca explícitamente como experimental y no lo ha probado en ese tamaño de tarjeta. La calidad de cuantización medida (KLD 0,0638 frente al BF16) es competitiva con otros packs del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con embedding n-gram por capa, torre de visión y drafter DFlash2 para decodificación especulativa |
| Parametros totales | 35B (aproximado por el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; 524.288 tokens por sesión en configuración de 32 GB |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, INT8 en proyecciones densas y cabeza, FP8 en hyper-connections |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamaño 22.852.314.081 bytes (21,3 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4-35B-A3B, que incorpora una embedding n-gram por capa (denominada PLE en la documentación) y una torre de visión. Sobre esta arquitectura, el pack añade el drafter DFlash2 de RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa con MTP de 8 tokens, y embebe la torre de visión en el propio pack. La cuantización se realizó con estadísticas de enrutamiento extraídas de una ejecución de calibración real, con trazas de conversaciones de sysadmin y agente en castellano.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es la separación de la tabla n-gram (41 GB) fuera del pack, servida por service-ple mediante un proxy local contra un servidor central, lo que permite mantener el pack en 21,3 GiB y liberar VRAM para la KV cache. El parche `basalt-073-ple.diff` habilita la ruta de visión con tabla externa y permite a `convert.py` aceptar un pack base sin tabla.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento (etiquetas think) según la batería de pruebas del autor.
- Tool calling y function calling, validado con la petición real de opencode (30/30 en pruebas directas, 29/30 a través del portal).
- Capacidades de agente para tareas de administración de sistemas Linux (10/10 tareas de agente completadas en 191 s a través del portal).
- Visión image-text-to-text con torre de visión dinámica embebida (14/15 en la batería de pruebas).
- Contexto largo nativo de hasta 1.048.576 tokens, con recuperación de needles verificada hasta 965k tokens (8/8).
- Decodificación especulativa mediante DFlash2 con MTP de 8 tokens.
- Multilingüe limitado a español e inglés, con foco declarado en castellano para sysadmin.
- Generación de código, incluyendo la prueba del juego de la serpiente (3/3 compilan y ejecutan).

## Casos de uso

- Agente local de administración de sistemas Linux: el modelo puede gestionar tareas de sysadmin con tool calling en opencode, interpretando comandos, leyendo salidas y encadenando pasos multi-turno gracias a su contexto de 524.288 tokens por sesión en 32 GB. Es el caso de uso principal declarado por el autor.
- Asistencia en terminal con contexto de proyecto completo: con hasta 1M de tokens nativos, puede cargar logs extensos, ficheros de configuración y trazas de sistema en una sola sesión para diagnosticar fallos sin truncar información.
- Automatización de soporte técnico en castellano: el modelo está calibrado con conversaciones reales de sysadmin en español, lo que lo hace adecuado para atención a usuarios internos de un departamento de TI.
- Análisis de capturas de pantalla y documentación técnica: la torre de visión permite interpretar imágenes de terminales, paneles de monitorización o diagramas de red junto con texto, útil para diagnóstico asistido.
- Generación y revisión de código en pipelines de CI/CD: el soporte de tool calling y la generación de código verificada (juego de la serpiente compilado y ejecutado) permiten integrarlo en flujos de revisión automática o generación de scripts.
- Despliegue multi-sesión en servidor: con 8 sesiones paralelas de 30k tokens verificadas (8/8, 19.607 tok/s de prefill agregado) en una tarjeta de 48 GB, sirve para un pequeño equipo de administradores concurrentes.
- Procesamiento de documentación larga con recuperación de needles: la verificación hasta 965k tokens lo hace apto para extraer información concreta de manuales, normativas o registros extensos.

## Benchmarks y rendimiento

Calidad de cuantización (417 conversaciones retenidas del conjunto BF16, top-256, tabla vía service-ple, 2026-12-12):

| Métrica | Valor |
|---|---|
| KLD media | 0,063828 ± 0,003334 |
| KLD mediana / p90 / p95 / p99 | 0,000481 / 0,151664 / 0,322349 / 1,009809 |
| Mismo token top | 93,87 % |
| Ratio PPL vs modelo BF16 | 1,044× |

Referencia del mismo autor en el mismo conjunto: packs ThinkingCap Basalt con 0,0733 (NVFP4) y 0,0580 (EXL3 4 bpw).

Rendimiento del pack servido (RTX PRO 6000 Max-Q 48 GB, Basalt 0.7.3 + parche, 2026-12-11/12):

| Prueba | Resultado |
|---|---|
| Prefill, 16k → 524k tokens | 31,5k → 24,3k tok/s |
| Decode, 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 426 / 525 / 836 / 990 tok/s agregados |
| Needles 64k / 128k / 256k / 512k / 965k | 8/8 en cada nivel (motor directo) |
| Needles 64k / 128k / 482k vía portal | 8/8 en cada nivel |
| Batería de herramientas (motor directo) | 30/30 |
| Batería de razonamiento | 18/18, 0 respuestas truncadas |
| Batería de visión | 14/15 |
| 8 sesiones paralelas de 30k | 8/8 (19.607 tok/s de prefill agregado) |
| Tareas de agente vía portal | 10/10 (191 s) |
| Juego de la serpiente | 3/3 compilan y ejecutan |
| VRAM en régimen estable / pico | ~20,6 GiB / ~24,3 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,3 GiB para el pack; ~20,6 GiB en régimen estable y ~24,3 GiB de pico observado durante la batería de pruebas en una tarjeta de 48 GB.
- En 32 GB Blackwell (sm_120): configuración prevista con 524.288 tokens por sesión, KV INT8 (~8 GB de pool), MTP 8, visión dinámica y tabla vía service-ple. El autor indica que debería funcionar pero no lo ha probado en ese tamaño.
- En 48 GB Blackwell (RTX PRO 6000 Max-Q): probado con 8 sesiones de 524.288 tokens vía portal o 1.048.576 tokens en local.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q 48 GB (probada); cualquier Blackwell sm_120 de 32 GB o más debería ser compatible según el autor.
- No cabe en GPUs consumer de gama anterior (no Blackwell) ni en tarjetas con menos de 32 GB de VRAM.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.3 (solo Blackwell) con el parche `basalt-073-ple.diff` de este repositorio, más el servicio service-ple para la tabla n-gram externa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 31,5k a 24,3k tok/s según longitud de contexto; decode de 426 a 990 tok/s agregados según número de peticiones concurrentes (1 a 8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt-NVFP4-32GB | 35B (3B activos) | 1.048.576 nativo | NVFP4 / INT8 / FP8 | Apache-2.0 | Hugging Face, experimental |
| ThinkingCap Basalt NVFP4 (referencia del autor) | no disponible | no disponible | NVFP4 | no disponible | no disponible |
| ThinkingCap Basalt EXL3 4 bpw (referencia del autor) | no disponible | no disponible | EXL3 4 bpw | no disponible | no disponible |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |

Los únicos puntos de comparación publicados son los packs del mismo autor sobre el conjunto de evaluación BF16: KLD 0,0733 para NVFP4 y 0,0580 para EXL3 4 bpw, frente a 0,0638 de este pack. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como EXPERIMENTAL por el autor; no es un lanzamiento oficial de ukisai, Qwen ni RadixArk.
- La configuración para 32 GB Blackwell no ha sido probada por el autor; solo se ha validado en una RTX PRO 6000 Max-Q de 48 GB.
- Dependencia fuerte del motor Basalt 0.7.3 (solo Blackwell) y de un parche específico del repositorio; no es portable a otros motores de inferencia.
- La tabla n-gram (41 GB) no está incluida en el pack y requiere service-ple con un proxy local contra un servidor central; sin ella, el modelo no funciona según lo diseñado.
- Los datos de calibración son conversaciones internas de sysadmin en castellano; el rendimiento en otros dominios o idiomas puede diferir, según advierte el propio autor.
- Idiomas limitados a español e inglés; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; la batería de visión obtuvo 14/15, lo que indica un fallo ocasional en tareas visuales.
- La licencia Apache-2.0 permite uso comercial, pero al ser un pack comunitario no oficial conviene verificar la cadena de licencias del modelo base y del drafter DFlash2 antes de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validación externa nula.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-NVFP4-32GB
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Servicio service-ple: https://github.com/jramirez-uab/service-ple
