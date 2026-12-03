# karwin7664/VX-P6-NL3-XXS

## Resumen

VX-P6-NL3-XXS es una cuantización no lineal de 3 bits (esquema propietario `NL3_32`, tipo 51) del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664 bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino una redistribución empaquetada específicamente para el motor de inferencia VoltaXceed (>= v0.1.1), desarrollado por el mismo autor. El objetivo es hacer viable la ejecución de un modelo MoE de aproximadamente 177.000 millones de parámetros en configuraciones de 48 GB de VRAM, un umbral habitual en estaciones de trabajo con GPUs V100 de 16 GB o tarjetas profesionales de 24 GB.

La arquitectura subyacente es un transformer MoE de 48 capas con configuración `512E-K10` (512 expertos, 10 activos por token, según la model card) y una tabla PLE (probablemente "Per-Layer Embedding" o similar) residente en RAM de 28,80 GB. El repositorio contiene dos shards: uno de 46,52 GB con pesos densos, de atención y de expertos enrutados, y otro de 28,80 GB con la tabla PLE que el motor mapea mediante page cache. Incluye además un drafter de decodificación especulativa de una capa (`mtp.vxd`, 1,89 GB) que promete una aceleración de decodificación de aproximadamente 2,5x sin pérdida.

La relevancia actual radica en que demuestra una vía para servir modelos de escala frontier en hardware Volta (V100), que carece de soporte nativo para muchos formatos modernos de cuantización en llama.cpp. El coste es una dependencia total del motor VoltaXceed: los tipos `NL3_*` no son compatibles con llama.cpp estándar, lo que limita la portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512E-K10), con tabla PLE separada |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible (10 expertos activos por token, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 (3 bits no lineal, 2,96 bpw en pesos no PLE) |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 46,52 GB + 28,80 GB) + drafter `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos de 48 capas y configuración 512E-K10, es decir, 512 expertos enrutados con 10 activos por token. Esta ficha no redistribuye el modelo original sino una cuantización del mismo, por lo que los detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) corresponden al modelo base y no se detallan en la información disponible.

La innovación técnica principal es el esquema de cuantización no lineal `NL3_32` (tipo 51 en el motor), que empaqueta los pesos de los expertos en 3 bits con empaquetado L4 y decodificación nativa en VoltaXceed. Los 19 expertos enrutados se almacenan en este formato, mientras que los pesos densos y de atención se mantienen en mayor precisión. La tabla PLE se separa en un shard de 28,80 GB residente en RAM, mapeada por page cache, lo que libera VRAM para el KV cache. El drafter `mtp.vxd` implementa predicción multi-token (MTP) de una capa con fingerprint `5a393b88a1ee86be`, detectado automáticamente por el motor para decodificación especulativa sin pérdida (0 mismatches según el autor).

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento multi-paso y conversaciones multi-turno (tag `conversational`).
- Soporte multilingüe limitado a inglés, coreano y chino.
- Decodificación especulativa integrada mediante el drafter MTP incluido, con aceleración de aproximadamente 2,5x según el autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere exposición vía API HTTP mediante `vx serve`.
- Cuantización con imatrix (tag `imatrix`), lo que implica calibración de importancia por capa.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con 3x V100 de 16 GB: el shard de 46,52 GB encaja en 48 GB de VRAM con margen para KV cache, y la tabla PLE se sirve desde RAM, lo que permite ejecutar un modelo de ~177B en hardware Volta sin GPUs de nueva generación.
- Servicio de chat multilingüe en inglés, coreano y chino: el modelo cubre los tres idiomas declarados y puede exponerse mediante `vx serve` en el puerto 8080 para integrarse en aplicaciones web.
- Prototipado de agentes conversacionales: la ventana de contexto no está documentada, pero el formato conversacional y la compatibilidad con endpoints permiten construir asistentes multi-turno sobre la API HTTP del motor.
- Inferencia de bajo coste en clústeres legacy: al soportar V100, permite reutilizar infraestructura Volta que de otro modo quedaría fuera de juego para modelos de esta escala.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia de 2,96 bpw frente a las variantes de mayor precisión de la misma familia (CNY256 a 3,55 bpw, T4 a 4,36 bpw, Q8_0 a 8,50 bpw) para medir el impacto de la cuantización en calidad.
- Aceleración de decodificación en producción: el drafter MTP incluido permite reducir la latencia por token sin añadir GPUs, útil en servicios con requisitos de throughput ajustados.
- Investigación sobre cuantización no lineal: el esquema NL3_32 y su decodificación L4 son un caso de estudio para quienes trabajan en formatos de 3 bits fuera de los estándares de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de throughput para la familia, aunque no específicamente para esta variante Base XXS:

| Modelo de la familia | bpw | Throughput reportado |
|---|---|---|
| VX-P6-Uncensored-NL3-XXS | 2,96 | 187,24 tok/s (3x) / 272,70 tok/s (4x) |
| VX-P6-NL3-CNY256 (Base) | 3,55 | 295,50 / 318,64 tok/s |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 4,36 | 183,22 tok/s (5x Hyb 1+4) |
| VX-P6-Uncensored-Q8_0 | 8,50 | 88,14 / 78,69 tok/s (4x) |

Estos datos corresponden a variantes Uncensored o de mayor precisión; para VX-P6-NL3-XXS Base no se publica una cifra de throughput propia.

## Requisitos de hardware

- VRAM estimada: 48 GB para el shard GPU (46,52 GB de pesos + margen para KV cache y drafter de 1,89 GB).
- Configuraciones objetivo: 3x V100 de 16 GB, 2x GPU de 24 GB o 1x GPU de 48 GB.
- RAM: al menos 28,80 GB adicionales para la tabla PLE residente en RAM (mapeada por page cache).
- GPUs recomendadas: V100 (arquitectura Volta, requisito del motor), así como GPUs de 24 GB o 48 GB compatibles con VoltaXceed.
- No cabe en GPUs de consumo de 24 GB o menos de forma completa; requeriría configuraciones multi-GPU.
- Despliegue: exclusivamente mediante VoltaXceed (`vx chat` o `vx serve`); llama.cpp estándar no soporta los tipos `NL3_*`.
- Almacenamiento: repositorio de 77,2 GB (dos shards GGUF más drafter y sumas de verificación).
- Throughput: no disponible para esta variante concreta; el autor reporta aceleración de ~2,5x por decodificación especulativa en la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-NL3-XXS | ~177B (MoE) | no disponible | NL3_32 (2,96 bpw) | Apache-2.0 | VoltaXceed |
| VX-P6-NL3-CNY256 | ~177B (MoE) | no disponible | NL3 (3,55 bpw) | Apache-2.0 | VoltaXceed |
| VX-P6-Uncensored-Q8_0 | ~177B (MoE) | no disponible | Q8_0 (8,50 bpw) | Apache-2.0 | VoltaXceed |
| Qwen3.8-Flash-Next (base) | ~177B (MoE) | no disponible | safetensors / GGUF original | Apache-2.0 (según base) | llama.cpp, vLLM, etc. |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks que permitan contrastar con modelos de otras organizaciones. La diferencia clave entre las variantes es el equilibrio entre precisión (bpw) y requisitos de VRAM: XXS apunta a 48 GB, CNY256 a 64 GB y Q8_0 a 128 GB.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los tipos `NL3_*` no son compatibles con llama.cpp estándar ni con otros motores convencionales, lo que ata el despliegue a un único runtime mantenido por el autor.
- La cuantización de 3 bits no lineal puede degradar la calidad frente a las variantes de mayor precisión de la misma familia; no se publican benchmarks que cuantifiquen esa pérdida.
- Idiomas limitados a inglés, coreano y chino; el castellano no está declarado como soportado.
- No se documenta la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación de fidelidad publicada.
- Sesgos: no se documentan análisis de sesgo del modelo base ni de la cuantización.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next y del repositorio ISTA-DASLab del que deriva.
- El shard PLE requiere 28,80 GB de RAM adicionales; en sistemas con poca memoria el page cache puede degradar el rendimiento.
- El drafter `mtp.vxd` está ligado a un fingerprint concreto; sustituciones o actualizaciones del motor pueden invalidarlo.
- Modelo con 0 likes y 545 descargas en el momento de la consulta: comunidad pequeña, menor probabilidad de soporte y validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base cuantizada de referencia: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante Uncensored XXS: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante Base CNY256: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Variante Uncensored CNY256: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante T4 IQ4XS/IQ4NL: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Variante T5 Q5K/Q51: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante T6 Q6K/Q80: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
