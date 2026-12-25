# kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FI (publicado por Kataguru con licencia Apache 2.0, en inglés) es un modelo "drafter" para decodificación especulativa en finés sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. No es un modelo generativo generalista de 30 000 millones de parámetros: los metadatos del Hub indican 2 772 159 744 parámetros reales en los pesos, y el repo ocupa 10,6 GB. Su función es proponer tokens candidatos que el modelo principal verifica sin modificar, acelerando la inferencia en finés sin degradar la calidad de salida (solo admite decodificación telescópica en modo greedy y mantiene paridad bit a bit; en modo muestreo su estado en producción está pendiente de validar completamente).

Se ha obtenido mediante entrenamiento on-policy a partir del drafter oficial `meta-models/Muse-Glimmer-1.5-30B-assistant`, con el fin de mejorar la tasa de aceptación en textos en finés. La medición del autor muestra un 100 % de paridad bit a bit en cadenas greedy y un aumento de velocidad comprendido entre el 5,5 % y el 14,3 % en fi_prose y fi_tech, por lo que es relevante para quien sirva Muse-Glimmer-1.5-30B a usuarios finófonos con `llama.cpp` o `Basalt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 especulativa, modelo drafter para decodificación especulativa de Muse-Glimmer-1.5-30B |
| Parametros totales | 2 772 159 744 |
| Parametros activos | no aplica (modelo denso; no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; no se especifica en la documentación) |
| Tipos de cuantizacion | Q4_K (GGUF), Q8_0 (GGUF), BF16 (safetensors) y NVFP4_PLANES (usado en la evaluación) |
| Idiomas soportados | finlandés (fi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K, Q8_0) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de tipo DFlash 2. Se apoya en los estados ocultos del modelo objetivo: el autor especifica un muestreo de 5 capas en los índices `[1, 13, 25, 37, 49]` y un `block_size` de 16, por lo que cada paso propone hasta 16 tokens candidatos que luego se verifican uno a uno.

El entrenamiento parte del drafter oficial `Muse-Glimmer-1.5-30B-assistant` (que anota como "Official-Origin Only"), con `base_model_relation: drafter`. Los datos de entrenamiento, el número de tokens consumidos, la composición del dataset y si hubo RLHF o DPO no están disponibles. La innovación destacable es la especialización lingüística en finés: la precisión de aceptación en la ranura 0 (Top-1) pasa del 42,60 % al 50,29 % (±7,69 pp) en la validación de 58 secuencias finlandesas, con una media de tokens aceptados de 1,727→1,894. La verificación con el modelo objetivo permite mantener la salida intacta (bit a bit en greedy), de modo que el cambio no tiene coste en calidad.

## Capacidades

- Decodificación especulativa (drafting) en finés para el modelo objetivo Muse-Glimmer-1.5-30B, con propuesta de hasta 16 tokens por bloque (`block_size=16`).
- Verificación por el modelo principal: en modo greedy se demuestra paridad bit a bit del 100 %.
- Uso con modo de razonamiento configurado en el objetivo (`reasoning_effort=low` en las pruebas) y generación con `temperature=0.0`.
- Integración con `llama.cpp` (vía `--draft-max 16` y `-md`) y «pkg Basalt» (pkg de peso). También, según el autor, con SGLang, vLLM y Basalt.
- Soporte parcial de inglés: la línea `en_code` del drafter FI rinde un 6,3 % menos que el drafter estándar, aunque con paridad 100 % bit a bit.
- No ejecuta generación autónoma ni tiene tool calling ni agentes: cualquier Tarea de ese tipo corresponde al modelo principal.
- Cuantizaciones publicadas: GGUF Q4_K (1,76 GiB) y Q8_0 (2,95 GiB), más safetensors BF16 (5,16 GiB).

## Casos de uso

- Servicio de chat local en finés con llama.cpp: combinando el drafter Q4_K (1,76 GiB) con el modelo objetivo Muse-Glimmer-1.5-30B en `llama-server`, se acelera la generación de proverbos/diálogos en finés sin modificar las respuestas en modo greedy (paridad bit a bit verificada).
- Atender usuarios finlandeses con un modelo principal ya en producción: si ya se sirve Muse-Glimmer-1.5-30B (por ejemplo vía Basalt o SGLang), añadir este drafter es un cambio separable que el autor mide con `1,93×` en prosa finlandesa frente al baseline v0.10.0 de Basalt.
- Redacción técnica/médica en finés (fi_tech): se obtiene un +14,3 % de tokens por segundo (75,57→86,44 tok/s), lo que reduce la latencia percibida en documentos largos sin tocar la salida del modelo principal.
- Control industrial y documentación PLC (fi_plc): en esa línea de evaluación el autor obtiene +6,0 % de velocidad y la tasa de aceptación pasa de 19 % a 25 %, con «lossless» declarado frente al mismo modelo objetivo.
- Inferencia con razonamiento activado: el drafter se ha probado con el objetivo en `reasoning_effort=low` y temperatura 0,0; es útil para cualquier flujo con modo think del objetivo que deba seguir generando con baja latencia.
- Evaluación comparativa de herramientas de decodificación especulativa: sus datos de validación (90 secuencias, 33 138 tokens) permiten reproducir la línea base frente a un drafter genérico DFlash 2 sin contaminación de benchmarks (según el autor, cero prompts de Kotus/Ind80/EvalPlus/GPQA).

## Benchmarks y rendimiento

| Prueba | DFlash 2 estándar (↑) | DFlash 2 FI (↑) | Diferencia (↑) | Paridad |
|---|---|---|---|---|
| Prosa finlandesa (fi_prose) | 69,09 tok/s | 72,91 tok/s | +5,5 % | 100 % bit a bit (sha=b11e97cc) |
| Técnico finlandés (fi_tech) | 75,57 tok/s | 86,44 tok/s | +14,3 % | sin pérdida (mismo modelo objetivo) |
| PLC industrial finlandés (fi_plc) | 103,02 tok/s | 109,22 tok/s | +6,0 % | sin pérdida (acc 19 % → 25 %) |
| Código en inglés (en_code) | 141,92 tok/s | 133,01 tok/s | −6,3 % | 100 % bit a bit (sha=3ed90c55) |
| Aceptación del 1er token, finlandés (58 sec.) | 42,60 % | 50,29 % | +7,69 pp | — |
| Aceptación del 1er token, código y JSON (18 sec.) | 58,34 % | 63,28 % | +4,94 pp | — |
| Aceptación del 1er token, total (90 sec.) | 48,46 % | 54,72 % | +6,27 pp | — |

Medición según el autor con `Muse-Glimmer-1.5-30B-NVFP4` (kv=nvfp4), Basalt v0.11.0, en un clúster BIGIPA (RTX 5070 Ti + 2× RTX 5060 Ti), concurrencia `c=1`, `temperature=0.0`, `max_tokens=256` y `reasoning_effort=low`. Frente al baseline original Basalt v0.10.0 (37,7 tok/s en prosa finlandesa y 50,6 tok/s en técnico), la aceleración declarada es de 1,93× y 1,71× respectivamente.

## Requisitos de hardware

- VRAM del drafter: aproximadamente entre 1,76 GiB (Q4_K) y 2,95 GiB (Q8_0) en GGUF, y 5,16 GiB en BF16 safetensors. Esto se suma a la memoria del modelo objetivo Muse-Glimmer-1.5-30B.
- GPU de referencia empleadas por el autor: RTX 5070 Ti + 2× RTX 5060 Ti (configuración de tres GPU). No se publican pruebas en A100, H100 ni otras.
- Cabe en GPU de consumo y sí puede ejecutarse en «drafting» con llama.cpp (`-md` con los GGUF Q4_K o Q8_0 y `-ngld 99`).
- Opciones de despliegue: llama.cpp y LM Studio (GGUF Q4_K/Q8_0), Basalt v0.11.0 (codificador NVFP4_PLANES) y, según el autor, SGLang y vLLM con el formato safetensors.
- Velocidad declarada en la configuración de referencia: 72,91/86,44/109,22/133,01 tok/s en fi_prose/fi_tech/fi_plc/en_code (ver tabla de benchmarks). Latencia absoluta y throughput multiusuario no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash 2 FI (este) | Drafter especulativo para Muse-Glimmer-1.5-30B | 2 772 159 744 | n/d (depende del objetivo) | 72,91 tok/s fi_prose; aceptación 50,29 % en fi | Apache 2.0 | Hugging Face (GGUF Q4_K, Q8_0; BF16 safetensors) |
| DFlash 2 estándar (drafter oficial de Muse-Glimmer) | Drafter genérico multilingüe | no disponible | no disponible | 69,09 tok/s fi_prose; 141,92 tok/s en_code | no disponible | no disponible fuera de Muse-Glimmer-1.5-30B-assistant |
| Muse-Glimmer-1.5-30B-assistant | Drafter oficial de origen | no disponible | no disponible | base del entrenamiento de este drafter | no disponible | meta-models |
| Muse-Glimmer-1.5-30B (modelo objetivo) | LLM generalista | «30-B» según nombre; no se detalla | no disponible | modelo verificado en todas las líneas | no disponible | meta-models |

No se dispone de otros drafters de este tipo comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter, no una alternativa al modelo objetivo. No produce respuestas por sí mismo ni puede usarse sin Muse-Glimmer-1.5-30B.
- No es un modelo multimodal ni de agentes, y no ofrece tool calling ni agentes por sí mismo.
- En la línea `en_code` rinde un 6,3 % menos que el drafter estándar (141,92→133,01 tok/s); en inglés no es una mejora.
- La paridad bit a bit del 100 % está verificada en modo greedy (`temperature=0.0`). En modo muestreo aleatorio no está documentada la paridad.
- Los datos de benchmarks y de salida corresponden a una única configuración de hardware (RTX 5070 Ti + 2× RTX 5060 Ti, Basalt v0.11.0, concurrencia 1). No hay datos de escalabilidad a A100/H100 ni de concurrencia alta.
- Es un deriva de un modelo base propietario (`base_model_relation: drafter`) y la model card indica «Official-Origin Only»; conviene verificar las condiciones de uso del modelo base antes de producción.
- Solo finlandés e inglés. Sesgos, alucinación y contextos largos no están documentados, y la ventana de contexto real está pendiente de validar completamente.
- El modelo se ha publicado con cero descargas y cero «likes»; no hay evidencia comunitaria de uso.
- Licencia Apache 2.0 declarada, pero la dependencia del modelo base puede añadir restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial de origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Paper y blog: no disponibles en la información proporcionada
