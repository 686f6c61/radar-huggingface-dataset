# Feyd89/Inkling-2-Mini-NVFP4-capy-flash

## Resumen

Inkling-2-Mini-NVFP4-capy-flash es un artefacto listo para servir del modelo Inkling 2 Mini de Thinking Machines, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash (v0.16.6 o superior). No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de formato que reorganiza los pesos del checkpoint original (ya cuantizado en NVFP4 y MXFP8) para que el modelo completo quepa en dos GPU de 16 GB en paralelo tensorial, con decodificación especulativa mediante dos drafters y hasta 253.952 tokens de contexto.

El interés de este artefacto es práctico: permite ejecutar un modelo de tipo Mixture-of-Experts (los pesos enrutan expertos por capas, con las capas 0-19 en NVFP4 y las 20-23 en MXFP8) en hardware de consumo de gama alta, algo que el checkpoint original no facilita directamente. La conversión no altera los valores de los pesos, según declara el autor; solo cambia el empaquetado y añade componentes de decodificación especulativa opcionales (DSpark y DFlash2).

La relevancia actual radica en que demuestra una ruta viable de despliegue de modelos MoE cuantizados en dos tarjetas sm_120 (probado en dos RTX 5070 Ti), con endpoints compatibles con OpenAI y Anthropic, y con la reproducibilidad garantizada por sumas SHA256 y revisiones anteriores conservadas como fallback.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture-of-Experts (MoE), con expertos enrutados por capas; pesos densos en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 253.952 tokens (por defecto); configurable a la baja (p. ej. 229.376 con `NINFER_DRAFTER=auto` y LoopCD) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23), BF16 (pesos densos y drafter DSpark), q8_g32_fp16 (proyecciones del drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de capy-flash); fichero `capy-flash-inkling2-mini-nvfp4.ninfer` de 20.329.426.176 bytes |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, del que este artefacto hereda la arquitectura MoE con expertos enrutados distribuidos en capas. La conversión preserva los valores originales: las capas 0-19 mantienen sus expertos enrutados en NVFP4 con códigos y escalas E4M3 copiados tal cual, las capas 20-23 en MXFP8 copiadas literalmente, y los pesos densos (atención, compuertas, convoluciones, cabeza de salida y embedding de tokens) en BF16. Ni las activaciones ni la caché KV están cuantizadas.

Sobre el checkpoint se añaden dos drafters para decodificación especulativa. El drafter DSpark (componente `mtp`) es un ajuste fino realizado el 26 de noviembre de 2026 sobre la misma arquitectura y tamaño del checkpoint, en BF16. El drafter DFlash2 proviene de `incoai/Inkling-2-Mini-DFlash2` (revisión `4f9088ea`) y no fue reentrenado: sus proyecciones de atención, MLP y características se almacenan como enteros de 8 bits con escala FP16 por grupo de 32 (`q8_g32_fp16`), mientras que las proyecciones de kernel de las convoluciones, la proyección oculta del selector y el resto permanecen en BF16. Ambos drafters solo proponen tokens que el modelo verifica, por lo que el texto generado es idéntico con cualquiera de ellos, con ambos o sin ninguno; el autor reporta una coincidencia del 98,1 % en el token más probable frente a la implementación de referencia, atribuible al redondeo BF16 entre órdenes válidos de las sumas.

## Capacidades

- Generación de texto con soporte de contexto largo (hasta 253.952 tokens).
- Razonamiento multi-paso y decodificación especulativa mediante dos drafters intercambiables (DSpark, DFlash2) o ambos en modo `auto`.
- Endpoints compatibles con las APIs de OpenAI y Anthropic, servidos en el puerto 8080.
- Prefill en bloques de 4096 tokens y embedding de tokens en memoria anfitriona fijada (pinned).
- Compatibilidad con LoopCD (`NINFER_LOOPCD=1`) para escenarios de contexto reducido.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: ejecutar un MoE cuantizado completo en dos RTX 5070 Ti (16 GB cada una) en paralelo tensorial, sin necesidad de peer-to-peer, para prototipado e investigación local.
- Procesamiento de documentos largos: los 253.952 tokens de contexto permiten analizar contratos, informes o bases de código extensas en una sola pasada, con prefill en bloques de 4096 tokens.
- Servicio compatible con OpenAI/Anthropic: integrar el modelo en aplicaciones existentes que ya hablan esos protocolos sin reescribir clientes, apuntando al puerto 8080 del launcher.
- Evaluación de decodificación especulativa: comparar el rendimiento de los drafters DSpark y DFlash2 (o el modo `auto`) mediante la variable `NINFER_DRAFTER`, útil para estudiar el compromiso entre VRAM libre y velocidad de decodificación.
- Reproducibilidad y auditoría: verificar la integridad del artefacto con `sha256sum -c SHA256SUMS` y reconstruirlo desde los checkpoints originales con el comando de conversión documentado (solo CPU, unos 30 segundos).
- Investigación sobre cuantización: analizar el impacto de NVFP4 y MXFP8 en capas seleccionadas de un MoE, dado que la conversión preserva los valores y permite aislar el efecto del formato frente al del contenido.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad de decodificación realizadas en un Ryzen 9 9900X con 2 x RTX 5070 Ti, relojes de GPU desbloqueados y capy-flash v0.16.6, con una petición a la vez, los días 26-27 de noviembre de 2026, con media de 3 arranques del servidor por drafter y prompts cortos (4 por idioma, 384 tokens cada uno). La información proporcionada corta la tabla de resultados, por lo que no se dispone de las cifras concretas de tokens/s.

| Metrica | Valor |
|---|---|
| Tokens/s en decodificación (DSpark) | no disponible |
| Tokens/s en decodificación (DFlash2) | no disponible |
| Tokens/s en decodificación (auto) | no disponible |
| VRAM libre por tarjeta a 253.952 tokens (DSpark) | ~580 MiB |
| VRAM libre por tarjeta a 253.952 tokens (auto) | ~130 MiB |
| VRAM libre por tarjeta a 253.952 tokens (DSpark + LoopCD) | ~30 MiB |
| VRAM libre por tarjeta a 229.376 tokens (auto + LoopCD) | ~70 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dos GPU NVIDIA `sm_120` con 16 GB de VRAM cada una (probado en 2 x RTX 5070 Ti); no se requiere peer-to-peer.
- Controlador NVIDIA con soporte para CUDA 13.1 y Linux x86_64.
- RAM y CPU sin requisitos especiales según el autor.
- VRAM estimada: el fichero pesa 20,3 GB, distribuido entre las dos tarjetas; quedan ~580 MiB libres por tarjeta con el drafter DSpark a máxima longitud de contexto.
- Opciones de despliegue: capy-flash v0.16.6 o superior mediante el instalador oficial (`install.sh --model inkling2-mini`) y el script `capy-serve-inkling2-mini.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Si la tarjeta también alimenta una pantalla, se requiere reducir `NINFER_MAX_CONTEXT`.
- Latencia y throughput: no disponibles en la información proporcionada (la tabla de mediciones está truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-capy-flash | no disponible (MoE) | 253.952 | Apache 2.0 | `.ninfer` | Hugging Face, 2.107 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto dependiente de un motor específico: requiere capy-flash v0.16.6 o superior; v0.16.5 solo sirve el texto y el drafter DSpark, no DFlash2.
- Formato propietario `.ninfer`, no interoperable con vLLM, llama.cpp, Ollama ni TGI.
- La coincidencia del 98,1 % con la implementación de referencia implica que las salidas no son bit-idénticas; puede haber divergencias en aplicaciones sensibles al determinismo exacto.
- El drafter DFlash2 usa proyecciones en 8 bits, lo que altera sus borradores (no el texto final verificado).
- El ajuste fino del drafter DSpark se realizó el 26 de noviembre de 2026; su calidad depende de los datos de ajuste, no documentados en detalle.
- Con `NINFER_DRAFTER=auto` y LoopCD se requiere reducir el contexto a 229.376 tokens; con pantalla conectada, reducir aún más.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponible; verificar antes de usar en producción multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter de Inco AI pueden tener condiciones propias no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Feyd89/Inkling-2-Mini-NVFP4-capy-flash
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Revisión anterior `ceb67a49`: https://huggingface.co/Feyd89/Inkling-2-Mini-NVFP4-capy-flash/tree/ceb67a49691e6cb953527555461123e656bf09ad
- Revisión anterior `7c6104e`: https://huggingface.co/Feyd89/Inkling-2-Mini-NVFP4-capy-flash/tree/7c6104e983567bf4078f64c5b6bb3bbbb3531499
