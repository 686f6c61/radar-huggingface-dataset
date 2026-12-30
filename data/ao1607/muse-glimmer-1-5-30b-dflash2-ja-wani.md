# ao1607/Muse-Glimmer-1.5-30B-DFlash2-JA-Wani

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-JA-Wani 1.0 es un modelo borrador (draft model) de decodificacion especulativa DFlash-2, adaptado al japones, que el usuario ao1607 ha derivado de meta-models/Muse-Glimmer-1.5-30B-assistant para acelerar la inferencia del modelo objetivo Muse Glimmer 1.5 30B. No es un modelo generativo autonomo: se usa como cabezal de propuesta de tokens en llama.cpp, de modo que el modelo de 30B valide las propuestas con rejection sampling y la salida conserve exactamente la distribucion del modelo objetivo.

Se distribuye como GGUF cuantizado en formato todo-en-uno de 1,67 GB (1,56 GiB) que incluye tronco en IQ3_M, selectores y convoluciones en Q8_0, una lista corta d2t de 81.920 tokens de vocabulario publico y el lm_head ponderado en Q4_K (292,5 MiB). El autor publica mediciones en GPU consumer (RTX 5060 Ti 16 GB y RTX 3060 12 GB) que muestran 85,31 t/s globales frente a los 62,89 t/s del drafter oficial, con un ahorro de 202 MiB de huella y 3,4 veces menos tiempo de carga.

Es relevante porque la decodificacion especulativa se ha convertido en la palanca principal de latencia en modelos abiertos de gran tamano, y este paquete demuestra que un borrador especializado por idioma y con lista corta de vocabulario puede funcionar sin modificaciones en el llama.cpp upstream. El repo tiene 0 descargas y 1 like, por lo que se trata de un experimento personal recien publicado (2026-12-29), sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (modelo borrador de decodificacion especulativa derivado de Muse Glimmer 1.5; tronco con fc.weight, selector y conv_proj) |
| Parametros totales | 3.317.501.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el paquete GGUF solo se describe como borrador con lista d2t de 81.920 tokens) |
| Tipos de cuantizacion | IQ3_M (tronco), Q8_0 (selector y conv_proj), Q4_K (lm_head, 292,5 MiB); checkpoint bf16 sin cuantizar en bf16/ |
| Idiomas soportados | japones (ja) y ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors bf16 en dos particiones con index y config |

## Arquitectura y entrenamiento

La arquitectura corresponde a un borrador DFlash-2 para decodificacion especulativa, derivado mediante post-entrenamiento y empaquetado ligero de meta-models/Muse-Glimmer-1.5-30B-assistant. El pack `IQ3_M-Fast` aplica IQ3_M al tronco principal, reserva Q8_0 para los modulos sensibles a precision (`selector_*` y `*_conv_proj`), aplica un escalado de logits `s=1.25`, incorpora la lista corta `d2t` de 81.920 tokens (cobertura del 100 % de los 14.555 tokens JA/CJK de Meta y un 99,9918 % de la cobertura de chat publico) y el `lm_head.weight` oficial Apache-2.0 cuantizado a Q4_K (292,5 MiB). El checkpoint bf16 del directorio `bf16/` tambien esta calibrado con `s=1.25` y sirve para cuantizacion propia o para SGLang/SpecForge.

El autor declara que todos los datos de entrenamiento y la lista corta provienen de recursos publicos con licencias Apache-2.0, MIT, CC-BY-4.0 y PSF, sin datos privados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion clave es el rechazo exacto: al emplear rejection sampling, la distribucion de salida coincide matematicamente con la del modelo objetivo, de modo que la aceleracion no introduce degradacion de calidad. Se reporta una aceptacion media de 3,08 tokens por paso en el total de 42 ejecuciones (2,40 en japones) y 118/1485 propuestas aceptadas en la verificacion con `b13581\\llama-server.exe` sin variables de entorno personalizadas.

## Capacidades

- Decodificacion especulativa de tokens para Muse Glimmer 1.5 30B dentro de llama.cpp, sin degradar la distribucion del modelo objetivo.
- Proposicion rapida de secuencias en japones (objetivo principal del ajuste) e ingles, con lista corta de vocabulario especifica para JA/CJK.
- Integracion directa con llama.cpp upstream sin variables de entorno ni parches, y compatibilidad con el pipeline `text-generation` y con endpoints compatibles.
- Paquete auxiliar: requiere cargar por separado un GGUF del modelo objetivo Muse-Glimmer-1.5 30B; no genera por si solo en produccion.
- Checkpoint bf16 reutilizable para cuantizacion personalizada y para flujos SGLang/SpecForge.
- No dispone de tool calling, agentes, vision, audio ni otras capacidades propias, al no ser un modelo generativo objetivo.

## Casos de uso

- Servicio de chat en japones autoalojado: montado como borrador junto al GGUF Q4_K de Muse Glimmer 1.5 30B en llama.cpp, eleva la generacion en japones de 49,32 a 68,88 t/s sobre el borrador oficial, lo que reduce de forma medible el tiempo hasta el primer bloque completo en aplicaciones conversacionales con usuarios JP.
- Generacion de codigo en pipelines internos: con una mejora del 42,1 % en velocidad frente al drafter oficial (113,75 frente a 80,07 t/s en el conjunto de codigo), resulta adecuado para asistentes de completado en IDE o tareas batch de generacion de snippets en un servidor con GPU consumer.
- Razonamiento matematico y resolucion de problemas: en el conjunto de matematicas reporta 117,03 t/s frente a 97,57 t/s del oficial, con 4,22 tokens aceptados por paso, util para cuadernos interactivos o evaluaciones que generan cadenas de razonamiento largas con `reasoning_effort=low`.
- Validacion y reparacion de JSON estructurado: es la categoria con mayor ganancia (198,80 frente a 149,60 t/s, con 8,12 tokens aceptados por paso), idonea para extraccion de campos, normalizacion de registros y generacion de salidas estrictas en servicios de backoffice.
- Despliegue en hardware modesto: al ocupar 1.595 MiB frente a 1.797 MiB del drafter oficial y cargar en 2,08 s frente a 7,07 s, encaja en estaciones con RTX 3060 12 GB o RTX 5060 Ti 16 GB, reduciendo el tiempo de arranque en entornos donde el modelo se reinicia con frecuencia.
- Ajuste por idioma en aplicaciones bilingues JA/EN: la lista corta `d2t` prioriza tokens japoneses y CJK, por lo que conviene en asistentes de atencion al cliente o documentacion tecnica que alternan ambos idiomas y necesitan baja latencia en japones.
- Investigacion sobre decodificacion especulativa: el checkpoint bf16 calibrado y la configuracion incluida permiten reproducir el experimento, recalibrar `s` o generar variantes con otras cuantizaciones en SGLang o SpecForge.

## Benchmarks y rendimiento

Mediciones publicadas por el autor: 14 prompts no vistos x 3 semillas = 42 ejecuciones, `temperature=1.0`, `top_p=0.95`, `top_k=64`, `max_tokens=512`, `reasoning_effort=low`, sobre `Muse-Glimmer-1.5-30B-JA-EN-Abliterated-QAT-Q4_K.gguf` como objetivo, en Windows 10 con RTX 5060 Ti (16 GB) + RTX 3060 (12 GB). Entre parentesis, tokens medios aceptados por paso (tau).

| Modelo | Tamano (MiB) | Japones (30) | Codigo (3) | Matematicas (3) | JSON (3) | Ingles (3) | Global (42) | Pooled t/s | ms/step |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Drafter oficial (`ISTA-DASLab Q4_K`, sin d2t) | 1.797 | 49,32 (2,19) | 80,07 (3,67) | 97,57 (4,62) | 149,60 (7,20) | 60,08 (2,66) | 62,89 (2,86) | 54,50 | 44,74 |
| `Enpitsu Q4_K_M` (referencia, sin d2t) | 1.865 | 51,12 (2,25) | 76,52 (3,50) | 100,64 (4,95) | 138,41 (6,63) | 59,92 (2,65) | 63,34 (2,88) | 56,55 | 44,59 |
| Wani 1.0 IQ3_M-Fast (con d2t) | 1.595 | 68,88 (2,40) | 113,75 (4,12) | 117,03 (4,22) | 198,80 (8,12) | 75,93 (2,63) | 85,31 (3,08) | 75,81 | 35,25 |

Diferencias frente al drafter oficial: +35,7 % global, +39,1 % pooled, +39,7 % en japones, +42,1 % en codigo, +19,9 % en matematicas, +32,9 % en JSON y +26,4 % en ingles, con -9,49 ms/step y -202 MiB. El autor indica que la ventaja proviene de la lista corta de 81.920 tokens y de la mezcla IQ3_M; no se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es autonomo y la decodificacion especulativa es sin perdida por construccion.

## Requisitos de hardware

- VRAM del borrador: 1,56 GiB para el GGUF `IQ3_M-Fast` (1,595 MiB en las mediciones), que se suma al GGUF del modelo objetivo de 30B; el directorio `bf16/` ocupa 5,54 GB (5,16 GiB).
- GPUs empleadas en las pruebas: RTX 5060 Ti de 16 GB junto con RTX 3060 de 12 GB en el mismo equipo; el autor indica que no ha probado una sola GPU ni otras tarjetas.
- Cabe en GPU consumer: si, el borrador ocupa menos de 2 GiB, aunque el modelo objetivo de 30B cuantizado a Q4_K determina el requisito real de VRAM.
- Motores de despliegue: llama.cpp upstream (verificado en `b13581\\llama-server.exe` sin variables de entorno), SGLang y SpecForge para el checkpoint bf16; tambien sirve para generar cuantizaciones propias.
- Rendimiento medido: 85,31 t/s globales y 75,81 t/s pooled, con 35,25 ms/step y tiempos de carga de 2,08 s; la configuracion de razonamiento recomendada es `low`, ya que `xhigh` (valor por defecto) puede ser varias veces mas lento.
- No se dispone de datos de latencia o throughput en A100, H100 u otras GPUs de centro de datos.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Velocidad global (42) | Pooled t/s | Licencia | Notas |
|---|---:|---|---:|---:|---|---|
| Wani 1.0 IQ3_M-Fast (este) | 1.595 MiB | Drafter DFlash-2 con d2t JA/CJK | 85,31 | 75,81 | Apache-2.0 | Carga 2,08 s; +39,7 % en japones |
| Drafter oficial ISTA-DASLab Q4_K | 1.797 MiB | Drafter DFlash-2 sin d2t | 62,89 | 54,50 | Apache-2.0 | Referencia del autor; carga 7,07 s |
| Enpitsu Q4_K_M | 1.865 MiB | Drafter DFlash-2 sin d2t | 63,34 | 56,55 | no disponible | Referencia interna del autor; carga 6,33 s |

La comparativa se limita a los tres borradores medidos en la model card; no se dispone de datos de otros modelos especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita siempre un GGUF del modelo objetivo Muse Glimmer 1.5 30B; usarlo suelto no produce salida util.
- Las mediciones provienen de un unico equipo (RTX 5060 Ti 16 GB + RTX 3060 12 GB) y 14 prompts; no hay validacion independiente ni pruebas en A100, H100, otras GPU ni en una sola tarjeta.
- El repositorio registra 0 descargas y 1 like: es un derivado personal no oficial, con riesgo de mantenimiento y soporte.
- El checkpoint por defecto del modelo objetivo usa `reasoning_effort=xhigh`, que puede ser varias veces mas lento; hay que forzar `low` o anadir `Reasoning strength: 8.` tras una linea en blanco en el system prompt.
- Cobertura linguistica limitada a japones e ingles; la lista corta `d2t` de 81.920 tokens prioriza JA/CJK, por lo que otros idiomas pueden degradar la tasa de aceptacion.
- Aunque la decodificacion especulativa es sin perdida por rejection sampling, la calidad final depende del modelo objetivo y de su cuantizacion (el benchmark usa un Q4_K concreto).
- La licencia Apache-2.0 se acompanha de `USAGE_POLICY.md` heredado de Meta y de avisos sobre datos publicos; conviene revisarlo antes de uso comercial.
- No se especifican sesgos, filtros de seguridad ni comportamiento ante prompts maliciosos en la informacion disponible.
- Las figuras y tablas referenciadas solo existen en el repositorio; no hay paper ni evaluacion academica asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ao1607/Muse-Glimmer-1.5-30B-DFlash2-JA-Wani
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
