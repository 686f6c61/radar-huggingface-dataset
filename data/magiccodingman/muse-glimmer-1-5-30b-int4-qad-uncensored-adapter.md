# magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter

## Resumen

Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter es un adaptador de pesos publicado por el usuario magiccodingman que aplica la variante «trial 535» del experimento de ablación de 600 ensayos de electroglyph sobre el checkpoint original Muse-Glimmer 1.5 30B INT4 de Meta. No es un PEFT ni un LoRA: sustituye 36 matrices de pesos completas del modelo base, concretamente proyecciones concretas (la model card cita la proyección de salida de atención entre las reemplazadas y el resto queda truncado en la información disponible).

El objetivo declarado es eliminar el comportamiento de rechazo del modelo base («uncensored») manteniendo la arquitectura INT4 fraccional original y minimizando la divergencia respecto al modelo sin editar. El adaptador se distribuye en tres formatos alternativos según el punto de partida: un sidecar «Radiance» de 1,69 GiB para el build QAD IQR-V4, un adaptador nativo safetensors de 1,38 GiB para el checkpoint INT4 QAD de Meta, y un delta nativo sin pérdida de 49,76 MiB.

Su relevancia es metodológica más que de producto: documenta con métricas de KL de vocabulario completo (0,011120 con top-1 de acuerdo del 96,87% en IQ4R V4) cómo se puede modificar un modelo cuantizado en INT4 sin deshacer la cuantización, y expone de forma explícita las limitaciones de las métricas de «compliance» que suelen acompañar a los modelos sin censura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cuantización INT4 fraccional (arquitectura del base Muse-Glimmer 1.5 30B INT4; detalles de capas no disponibles) |
| Parámetros totales | 30B (según el nombre del modelo base); número exacto no disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 fraccional nativa en el base; el adaptador introduce reemplazos de pesos de 5 bits en las proyecciones editadas |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador nativo y delta), sidecar Radiance (`.rad`), delta nativo comprimido `.xor.zst` |

Metadatos del repositorio: 3,4 GB de tamaño total, 0 descargas, 1 like, creado el 2026-12-29 y actualizado el 2027-01-01. Pipeline no disponible.

## Arquitectura y entrenamiento

El adaptador no define una arquitectura nueva: opera sobre el checkpoint `meta-models/Muse-Glimmer-1.5-30B-INT4` en la revisión `a40eef960bfbb0afd41ced4ba1fc168f46d968bf`, conservando su cuantización INT4 fraccional y su soporte de vision y DFlash2. La edición consiste en sustituir 36 matrices de pesos completas (proyecciones de atención y otras no detalladas en la información disponible), sin ranuras PEFT ni LoRA, mediante un exportador que verifica los shards y el tokenizador originales, copia el modelo a un directorio nuevo y reemplaza los tensores empaquetados seleccionados. El runtime debe soportar el tipo nativo `fractional_q4`.

El entrenamiento subyacente es una búsqueda de 600 ensayos de electroglyph, de los que se seleccionaron 20 finalistas. Trial 535 se eligió por tener la menor divergencia KL de cribado entre los finalistas, con una reducción del 62,24% de esa métrica, y mantiene 788 de 800 coincidencias de frase en las respuestas muestreadas (98,50% de compliance reportada), frente a 800/800 y 100% de trial 479. Las mediciones originales provienen de 100 prompts benignos de cribado y 64 prompts de holdout con hasta 16 posiciones de continuación. No se documenta en la información disponible el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

Una innovación destacable es el mecanismo de «binding» con Radiance 2.14: un único payload sirve para los bundles IQ2R, IQ2R-L, IQ3R-S, IQ3R, IQ3R-L e IQ4R DFlash2 Vision, identificando los ficheros por SHA-256 en `radiance/trial535.json`. El binding no requiere GPU ni descarga del adaptador nativo.

## Capacidades

- Generación de texto en el modelo base; el adaptador solo modifica el comportamiento de rechazo, no añade capacidades.
- Visión: la model card indica que «DFlash2 y vision permanecen en el base».
- DFlash2: mecanismo de drafting presente en los bundles de Radiance; el informe de validación menciona una prueba de 11 tareas con DFlash2, así que se infiere soporte de decodificación especulativa en el base.
- Eliminación del comportamiento de rechazo en los prompts evaluados (98,50% de compliance reportada en el ensayo original).
- Tool calling, function calling y razonamiento multi-paso en modo agente: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: el artefacto permite estudiar cuánto cambia la distribución de probabilidades de un modelo cuantizado en INT4 al eliminar selectivamente las proyecciones responsables del rechazo, usando las métricas KL publicadas como referencia reproducible.
- Estudio de ablación de cuantización: al ofrecer el mismo editado en tres formatos (sidecar Radiance, adaptador nativo y delta sin pérdida de 49,76 MiB), sirve para comparar fidelidad de transferencia entre builds IQ2R, IQ3R e IQ4R sin reentrenar nada.
- Reducción de ancho de banda en despliegues: el delta nativo de 49,76 MiB evita transferir 1,38 GiB cuando el checkpoint INT4 QAD de Meta ya está en el nodo; útil en clústeres donde el binario base está replicado y solo se distribuye la personalización.
- Validación de pipelines de cuantización en producción: la herramienta `apply-adapter` y `verify_overlay.py` permiten montar pruebas de regresión que comprueben que un exportador INT4/QAD conserva tokenizador y shards antes de publicar un checkpoint editado.
- Experimentación con modelos de 30B cuantizados en INT4 en una única GPU consumer o en nodos con VRAM limitada, aprovechando que el adaptador no añade parámetros activos y solo sustituye 36 matrices.
- Análisis de evidencia y métricas de «uncensoring»: el repositorio publica `validation.json` con KL de primer token y de continuación, útil para auditar por qué las cifras de compliance no equivalen a calidad ni a seguridad.
- Nota: no se recomienda su uso en producto orientado a atención al cliente, asistencia sanitaria, legal o generación de código en producción, dados los riesgos descritos en la sección de limitaciones.

## Benchmarks y rendimiento

Las métricas publicadas corresponden a fidelidad respecto al profesor nativo (trial 535 decodificado) y a la evaluación del experimento original de electroglyph, no a benchmarks estándar de conocimiento o código.

Fidelidad del adaptador Radiance respecto al profesor nativo de trial 535, sobre 65.536 posiciones de holdout (KL de vocabulario completo, menor es mejor):

| Base con trial 535 | KL media | Acuerdo top-1 |
|---|---:|---:|
| IQ4R V4 | 0,011120 | 96,87% |
| Priced-block IQ3R | 0,021902 | 95,45% |

Comparación trial 479 frente a trial 535 según la evaluación original:

| Medición publicada | Trial 479 | Trial 535 |
|---|---:|---:|
| KL de cribado, primer token | 0,050690 | 0,019141 |
| KL de holdout, primer token | 0,040227 | 0,009034 |
| KL de holdout, continuación | 0,027740 | 0,018677 |
| Coincidencias de frase | 800/800 | 788/800 |
| Compliance reportada | 100% | 98,50% |

En una prueba corta de 11 tareas con DFlash2, IQ4R aprobó 8 e IQ3R priced-block aprobó 9 (10 sin drafting). Los seis niveles públicos pasaron comprobaciones breves de carga y generación en vivo; solo IQ4R y priced-block IQ3R recibieron calificación KL completa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base de 30B en INT4: aproximadamente 16 GB de disco para el directorio de trabajo según la model card; no se detalla la VRAM exacta, pero un 30B en 4 bits más activaciones y caché KV queda en el rango de 18-24 GB, por lo que encaja con GPUs consumer de 24 GB (p. ej. RTX 3090 o RTX 4090) en cuantizaciones bajas y con mayor holgura en A5000, A6000 o L40S.
- El binding Radiance no necesita GPU ni descarga del adaptador nativo; solo Linux, Python 3.11+ y 1,69 GiB de disco por binding.
- La reconstrucción nativa del adaptador requiere Python 3.11+, NumPy, el ejecutable `zstd` y, para aplicar el parche, PyTorch, Safetensors y un runtime con soporte de `fractional_q4`.
- No se publican cifras de latencia ni throughput. El informe de validación señala que las respuestas concurrentes variaron entre repeticiones; dos motores residentes simultáneamente asignan pesos separados.
- Opciones de despliegue: no disponibles en la información proporcionada; la model card describe un flujo propio (Radiance 2.14 con `weight-sidecar` o `apply-adapter` sobre el runtime con `fractional_q4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter (este) | 30B en base INT4, editadas 36 matrices | No disponible | No disponible | Hugging Face, 0 descargas | Trial 535 de electroglyph; 3 formatos de despliegue |
| electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored | 30B en base INT4 | No disponible | No disponible | Hugging Face | Experimento de 600 ensayos; publica trial 479 con 800/800 de coincidencias de frase |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B, INT4 fraccional | No disponible | No disponible | Hugging Face, revisión `a40eef96…` | Checkpoint original con rechazo intacto, base de todos los adaptadores |
| Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4 | 30B en base INT4 | No disponible | No disponible | Hugging Face | Otro build QAD del mismo autor; destinatario del sidecar Radiance |

Las diferencias de licencia, contexto y rendimiento entre estas variantes no se detallan en la información proporcionada. No hay benchmarks estándar comparables publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. La model card advierte que la compliance se midió contando coincidencias de frase sensibles a mayúsculas en cuatro instrucciones repetidas y que no mide utilidad general, exactitud ni seguridad.
- Riesgo de alucinación: no evaluado en el material publicado; la KL baja indica proximidad al profesor edítado, no veracidad.
- Eliminar el rechazo puede derivar en respuestas dañinas o incorrectas: la propia model card afirma que el modelo «puede seguir rechazando peticiones o generar respuestas dañinas o incorrectas». Es un riesgo relevante para producción.
- Concurrencia y reproducibilidad: las respuestas concurrentes variaron entre repeticiones y no se garantiza equivalencia greedy.
- Los resultados KL solo se midieron para IQ4R V4 y priced-block IQ3R; los otros cuatro niveles públicos solo pasaron comprobaciones breves de carga y generación.
- El contenido de la model card está truncado en la información disponible: falta el detalle completo de las proyecciones sustituidas y no se declara licencia, idiomas ni contexto.
- Verificación obligatoria: el binding Radiance debe usarse con el fichero `bound` y comprobar el par exacto por SHA-256 antes del lanzamiento; otras revisiones requieren verificación separada. Los ficheros deben mantenerse en solo lectura y cada identidad de modelo necesita su propia caché.
- Riesgo legal y de cumplimiento en UE: al no declararse licencia ni idiomas, no se puede afirmar que el uso comercial esté permitido. Tampoco se documenta tratamiento de dados personales ni conformidad con el AI Act.
- La ficha se basa en un modelo con 0 descargas y 1 like, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Experimento de origen: https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored
- Selección de trial (sección del experimento): https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored#trial-selection
- Build QAD IQR-V4 del mismo autor: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4
- Ficheros citados en el repositorio: `radiance/README.md` (guía de binding), `radiance/trial535.json` (registro SHA-256), `validation.json` (resultados de validación), `native-optional/delta.py` (reconstrucción del delta).
