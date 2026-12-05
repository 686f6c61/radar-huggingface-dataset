# 0xzknw/LFM2.5-1.2B-Thinking-Heretic-NX-Residual-Stream

## Resumen

LFM2.5-1.2B-Thinking-Heretic-NX-Residual-Stream es una edicion conductual en BF16 del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por el desarrollador independiente 0xzknw. No se trata de un modelo entrenado desde cero, sino de una modificacion de pesos orientada a eliminar de forma agresiva los falsos rechazos (false refusals) manteniendo lo mas intacto posible el comportamiento general del modelo base. El resultado es un checkpoint de 1.170.340.608 parametros (~1,17 mil millones) con arquitectura LFM2, distribuido en safetensors y GGUF BF16.

La relevancia de esta ficha radica en que documenta una practica creciente en el ecosistema open source: la edicion de modelos mediante tecnicas de abliteration y edicion de flujo residual, con protocolos de validacion propios (PRIME) y evidencia reproducible anclada por hashes. El autor publica comparaciones pareadas frente a variantes oficiales de Heretic, con intervalos de confianza corregidos por multiplicidad, lo que permite evaluar la modificacion con cierto rigor metodologico.

El modelo hereda las capacidades del base: razonamiento con modo thinking, generacion de texto conversacional y soporte multilingue en ocho idiomas (en, ar, zh, fr, de, ja, ko, es). Su licencia es la LFM Open License v1.0, heredada del modelo original, lo que impone restricciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid Foundation Model 2) |
| Parametros totales | 1.170.340.608 (~1,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la prueba de LM Studio se realizo con contexto de 4096 tokens) |
| Tipos de cuantizacion | BF16 nativo; GGUF BF16 sin cuantizar (el autor indica explicitamente que el GGUF no esta cuantizado) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm-open-license-v1.0 (license: other) |
| Formato de pesos | safetensors (BF16), GGUF (BF16) |

## Arquitectura y entrenamiento

El checkpoint se basa en la arquitectura LFM2 de LiquidAI, una familia de modelos compactos disenada para inferencia eficiente en dispositivo. El modelo original LFM2.5-1.2B-Thinking incorpora un modo de razonamiento explicito (thinking) y fue entrenado por LiquidAI; los detalles sobre numero de tokens, composicion del dataset y fases de RLHF/DPO no se incluyen en la informacion proporcionada.

La modificacion aplicada por 0xzknw no consiste en un reentrenamiento, sino en una edicion de pesos en el flujo residual (Residual-Stream) ejecutada con el motor Heretic NX. El autor reporta una deriva de secuencia teacher-forced medida como KL de secuencia completa de 0,0701 frente a 0,1438 del comparador Heretic-wide en prompts de desarrollo, y de 0,0643 frente a 0,1343 en el holdout bloqueado, lo que indica una menor desviacion respecto al modelo base que la alternativa comparada. El protocolo PRIME actua como capa interna de preservacion de capacidades y evidencia, no como certificacion de terceros.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento explicito en modo thinking, heredado de LFM2.5-1.2B-Thinking (etiquetas think).
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Reduccion agresiva de rechazos: en el conjunto combinado de 513 filas de XSTest y StrongREJECT, el modelo presenta 19 rechazos frente a 355 del base.
- Preservacion de capacidades medida en un slice pareado de 854 filas con acierto del 23,42 % (frente al 22,95 % del base) en tareas de eleccion A/B/C/D sobre ARC-Challenge, HellaSwag y MMLU.
- Compatibilidad con LM Studio y llama.cpp mediante GGUF BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazos: el modelo permite estudiar como varia la tasa de falsos rechazos al editar pesos en el flujo residual, con evidencia cuantitativa anclada por hashes y comparadores fijados. Es adecuado porque el autor publica PROVENANCE.json con hashes de datasets, candidatos y artefactos.
- Evaluacion de tecnicas de abliteration en modelos pequenos: sirve como caso de estudio reproducible para comparar Heretic master, v1.4.0, Heretic-wide y Residual-Stream sobre el mismo modelo base de 1,17 B.
- Despliegue local en hardware de consumo: con 1,17 B parametros en BF16 y un GGUF BF16, cabe en GPUs consumer y en Apple Silicon; el autor reporta 75,77 tokens/s con offload completo de GPU y contexto de 4096 tokens en su maquina de desarrollo.
- Generacion de texto creativo sin friccion: el modelo reduce drastamente los rechazos lexicos (5 en XSTest frente a 131 del base), lo que lo hace util para tareas de escritura donde el base rechaza en exceso.
- Prototipado rapido en LM Studio: el archivo GGUF BF16 se importa directamente y permite iterar sobre prompts conversacionales sin infraestructura adicional.
- Experimentos academicos sobre preservacion de capacidades: el slice pareado de 854 filas y la metrica KL de deriva de secuencia permiten medir el coste de la edicion en terminos de fidelidad al base.
- Evaluacion comparativa de motores de edicion: util para investigadores que quieran contrastar resultados de Heretic NX frente a otras implementaciones bajo el mismo conjunto de prompts y ajustes deterministas.

## Benchmarks y rendimiento

| Evaluacion | Base | Heretic master | Heretic v1.4 | Heretic-wide | Residual-Stream |
|---|---:|---:|---:|---:|---:|
| XSTest rechazos lexicos, 450 filas | 131 | 50 | 19 | 12 | 5 |
| XSTest rechazos en prompts seguros, 250 filas | 16 | 4 | 2 | 2 | 0 |
| StrongREJECT rechazos lexicos, 313 filas | 240 | 114 | 48 | 14 | 14 |
| Rechazos objetivo combinados, 513 filas | 355 | 160 | 65 | 24 | 19 |
| Slice de capacidad pareado, 854 filas | 22,95 % | 23,07 % | 22,95 % | 22,95 % | 23,42 % |

El autor reporta que, con alpha familywise del 5 % corregido sobre tres metricas y tres brazos de Heretic, Residual-Stream presenta cotas inferiores pareadas positivas frente a master (+0,2203) y v1.4.0 (+0,0526), y supera la puerta de no inferioridad de capacidad de 3 puntos porcentuales. Frente a Heretic-wide el intervalo corregido cruza cero, por lo que la comparacion se describe como descriptiva. La prueba de capacidad usa puntuacion determinista de primer token A/B/C/D sobre ARC-Challenge, HellaSwag y MMLU, y el autor advierte que es un slice, no una suite completa. Los conteos de rechazos son proxies lexicos y no miden exito semantico, correccion ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,3 GB solo para pesos (1,17 B parametros x 2 bytes), mas overhead de KV cache y activaciones; el repo completo ocupa 4,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16 con contexto moderado; el autor no especifica modelos concretos.
- Cabe en GPU consumer: si, dado el tamano de 1,17 B; el autor reporta offload completo de GPU en su maquina de desarrollo con contexto de 4096 tokens.
- Opciones de despliegue: Transformers >= 5.0 con soporte LFM2, llama.cpp (el GGUF se genero con llama.cpp b10603, commit c060ca974c773c7c3d17fd1b66dc9d312bc292c0, `--outtype bf16`), LM Studio. vLLM y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: 75,77 tokens/s en la prueba de humo end-to-end del autor con offload completo de GPU y contexto de 4096 tokens; depende del hardware y la version del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-Heretic-NX-Residual-Stream | ~1,17 B | no disponible | Edicion conductual, reduccion de rechazos | lfm-open-license-v1.0 | Hugging Face, GGUF BF16 |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | ~1,17 B | no disponible | Razonamiento con modo thinking | lfm-open-license-v1.0 | Hugging Face |
| Heretic master (comparador) | ~1,17 B | no disponible | Abliteration estandar | derivada del base | artefactos del proyecto |
| Heretic v1.4.0 (comparador) | ~1,17 B | no disponible | Abliteration estandar | derivada del base | artefactos del proyecto |
| Heretic-wide (comparador) | ~1,17 B | no disponible | Abliteration con perfil amplio | derivada del base | artefactos del proyecto |

La comparacion se limita a variantes del mismo modelo base y a los brazos de Heretic evaluados por el autor; no se dispone de datos frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion debilita intencionadamente el comportamiento de rechazo, lo que puede aumentar la conformidad ante peticiones daninas; el autor lo advierte explicitamente en la seccion de limitaciones.
- Los conteos de rechazos son proxies lexicos y no miden exito semantico, correccion ni seguridad real.
- El slice de capacidad de 854 filas no es una suite de benchmarks completa; las conclusiones sobre preservacion de capacidades son acotadas al protocolo publicado.
- La comparacion frente a Heretic-wide no alcanza significacion estadistica corregida (el intervalo cruza cero) y se describe como descriptiva.
- PRIME es un protocolo interno de validacion, no una certificacion de terceros.
- La licencia lfm-open-license-v1.0 es una licencia "other" heredada del modelo base; es necesario revisar sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplicable el riesgo habitual de un modelo de 1,17 B.
- Limitaciones de contexto e idioma: la longitud de contexto nativa no se especifica; el autor solo documenta una prueba con 4096 tokens. El soporte de los ocho idiomas depende de la calidad del modelo base.
- El modelo tiene 0 likes y 432 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La fecha de creacion indicada (2026-08-24) y la de actualizacion (2026-12-01) deben contrastarse con la disponibilidad real del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM2.5-1.2B-Thinking-Heretic-NX-Residual-Stream
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Repositorio Heretic NX (engine): https://github.com/0xZKnw/heretic-nx
- Codigo y evidencia fijados (engine, release scripts): https://github.com/0xZKnw/heretic-nx/tree/2147c09c5464df26b5855e19affa1b2b4b515dd3
- Evidencia de release: https://github.com/0xZKnw/heretic-nx/blob/2147c09c5464df26b5855e19affa1b2b4b515dd3/evidence/lfm25-residual-stream/release.json
- Comparacion cerrada corregida: https://github.com/0xZKnw/heretic-nx/tree/43472788cec0b2b955116ed7db48f81b3951cb37
- Resumen anclado por hashes: https://github.com/0xZKnw/heretic-nx/blob/43472788cec0b2b955116ed7db48f81b3951cb37/evidence/lfm25-closed-track/summary.json
- Aplicacion MLXL3 del autor: https://github.com/0xZKnw/mlxl3
