# EuLocal-Ai/NemoChonk-Flash-422B-A24B-IQ8R-Radiance

## Resumen

NemoChonk-Flash-422B-A24B-IQ8R-Radiance es una conversión cuantizada en formato IQ8R del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario EuLocal-Ai. Se trata de un modelo de tipo Mixture of Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, orientado a despliegue en hardware AMD mediante el motor Radiance y kernels ROCm específicos para la arquitectura `gfx1201` (Radeon AI PRO R9700).

La ficha técnica del repositorio describe una configuración de producción probada sobre 4 GPU R9700 de 32 GiB con tensor parallelism TP4, contexto de 512.000 tokens, visión activada, caché KV cuantizada en formatos propietarios I6R e I4R, y decodificación especulativa con profundidad MTP 2. El modelo base es de Mistral y soporta más de 40 idiomas, incluyendo español, catalán, euskera y gallego.

Es relevante ahora porque documenta una vía de despliegue de un MoE de gran escala sobre GPU de consumo/profesional AMD en lugar de NVIDIA, con benchmarks medidos de prefill y decode, y porque el formato IQ8R con expertos enrutados en MXFP4 nativo reduce el peso del checkpoint a unos 230 GiB. La licencia es `other` (hereda las condiciones del modelo base), por lo que su uso comercial debe verificarse en la página de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según tags del repositorio (mistral, moe) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 512.000 tokens en la configuración de producción probada (512K); se menciona también un baseline de 1M con FP8 disk-tier |
| Tipos de cuantizacion | IQ8R (tronco denso/shared/SDSA/GDP en w8a8, formato fwht128), expertos enrutados en MXFP4 nativo, cabeza/router/visión/normas en BF16; caché KV en I6R (6 bits) e I4R (4 bits) |
| Idiomas soportados | Más de 40: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | other (`see-base-model`), sujeta a la licencia del modelo base |
| Formato de pesos | `.rad` (contenedor propietario del motor Radiance); checkpoint de ~230 GiB |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral con 422B parámetros totales y 24B activos, lo que permite un coste de inferencia por token equivalente a un modelo denso de ~24B mientras se mantiene la capacidad de un modelo mucho mayor. La conversión IQ8R cuantiza a 8 bits con formato `fwht128` las capas lineales densas, compartidas, SDSA y GDP del tronco; `gdp_out` permanece en BF16 por una restricción de sharding TP4 (640 columnas no forman un grupo de escala completo de 256 columnas), y `ffn_latent_out` también permanece en BF16 porque consume el latente completo de 1536 dimensiones. Los expertos enrutados se copian bit a bit desde los bytes MXFP4 nativos de Mistral, sin recuantizar.

La innovación técnica destacada es el sistema de caché KV cuantizada con rotación Walsh-Hadamard: `i6r` almacena códigos de 6 bits (388 bytes por token de cabeza de 256 dimensiones, 64 niveles de reconstrucción) e `i4r` códigos de 4 bits (260 bytes, 16 niveles). La rotación `R = H D / sqrt(HD)` con tabla de signos fija se aplica a Q una vez por split/cabeza activa, mientras K y V permanecen en el espacio rotado. El motor Radiance añade decodificación especulativa MTP (Multi-Token Prediction) con profundidad configurable, y la configuración de producción fija profundidad 2 por su mejor aceptación de tokens draft (61,4 % frente a 53,5 % con profundidad 3).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card solo documenta la conversión y el despliegue.

## Capacidades

- Generación de texto y razonamiento en más de 40 idiomas, con niveles de razonamiento configurables `low`, `high` y `max` expuestos por el servidor compatible con OpenAI.
- Capacidades de visión activadas en la configuración de producción (tokens de visión en BF16, vision enabled en el perfil I6R 512K).
- Soporte de tool calling y llamadas a herramientas en paralelo (parallel tool calls) a través del endpoint OpenAI-compatible del motor Radiance.
- Decodificación especulativa MTP con profundidad configurable (2 en producción, 3 en pruebas) para acelerar la generación.
- Contexto largo de hasta 512.000 tokens de entrada, con caché de prefijos de 1 GiB y 8 checkpoints en la configuración recomendada.
- Modo de razonamiento con niveles seleccionables, útil para tareas que requieren cadenas de pensamiento más largas.
- Capacidad multilingüe amplia, incluyendo lenguas minoritarias europeas (ga, mt, ne, sr, hr, etc.) y asiáticas (ta, te, kn, ml, mr, gu, ur, or).

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo puede gestionar conversaciones multi-turno con hasta 512.000 tokens de contexto, lo que permite mantener historiales extensos de cliente, documentación de producto y políticas internas en la misma ventana; los niveles de razonamiento permiten ajustar el coste entre respuestas rápidas (`low`) y análisis profundos (`high`/`max`).
- Generación y revisión de código en pipelines CI/CD: el soporte de tool calling y llamadas paralelas permite integrarlo como agente que consulta repositorios, ejecuta linters y propone parches; el contexto de 512K admite incluir varios ficheros y el historial de commits en la misma petición.
- Análisis de documentos largos con visión: la combinación de contexto de 512K y visión permite procesar informes extensos con figuras, tablas escaneadas y gráficos, extrayendo resúmenes estructurados o respondiendo preguntas sobre el contenido.
- Asistentes de investigación multilingües: con más de 40 idiomas soportados, el modelo puede resumir y comparar literatura en inglés, alemán, francés, japonés, chino o árabe dentro de una misma sesión, manteniendo coherencia terminológica.
- Agentes de automatización con múltiples herramientas: el servidor expone tool calling y parallel tool calls, de modo que un orquestador puede delegar en el modelo la planificación de pasos y la selección de herramientas en tareas de extracción de datos o gestión de tickets.
- Despliegue soberano en hardware AMD: al estar optimizado para ROCm y `gfx1201` con TP4 sobre 4× R9700, encaja en entornos que requieren inferencia local de un MoE de gran escala sin depender de GPU NVIDIA, por ejemplo en administraciones públicas o centros de investigación con infraestructura AMD.
- Evaluación de técnicas de cuantización de caché KV: los formatos I6R e I4R documentados en `docs/KV_FORMAT.md` y los benchmarks incluidos sirven como referencia reproducible para investigadores que comparan esquemas de cuantización de KV con rotación Walsh-Hadamard.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card se midieron sobre el host de pruebas con 4× R9700, configuración 512K I6R/I4R, `max-num-seqs: 1`, visión activada, TP4 exacto, decodificación greedy con `ignore_eos: true` (128 tokens × 3 ensayos) y prompt de 3030 tokens para prefill.

| Configuración | Prefill tok/s (3 ensayos) | Decode tok/s (3 ensayos) | Aceptación MTP |
|---|---:|---:|---:|
| IQ8R 1M FP8 disk-tier baseline | 154,1 / 203,6 / 221,2 | 5,4 / 6,5 / 7,5 | 73,1 % |
| I6R 512K depth 3 | 205,4 / 360,3 / 388,5 | 6,5 / 11,0 / 9,9 | 53,5 % |
| I6R 512K depth 2 (seleccionada) | 250,2 / 369,5 / 394,5 | 7,8 / 11,7 / 14,7 | 61,4 % |
| I4R 512K depth 3 | 278,5 / 349,5 / 373,6 | 7,2 / 11,4 / 13,2 | 54,6 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; los únicos datos son de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa unos 230 GiB en formato `.rad`; en la configuración probada se reparte con tensor parallelism TP4 sobre 4 GPU de 32 GiB (128 GiB de VRAM total) más un pool de expertos en RAM host de 154 GiB (I6R) o 151 GiB (I4R).
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 de 32 GiB (`gfx1201`), con TP4 repartido entre dos sockets de CPU (2 GPU por socket) y P2P por PCIe Gen3 x16. No se documenta soporte para GPU NVIDIA ni para otras GPU AMD en la información disponible.
- RAM host: 183 GiB utilizables sin swap en el host de pruebas; con I6R quedan unos 3 GiB libres al arrancar y el motor emite la advertencia `memory-low`, mientras que I4R deja unos 8 GiB.
- Cabe en GPU de consumo: no en el sentido habitual; requiere el conjunto de 4 GPU profesionales de 32 GiB más RAM host abundante. No se documenta una configuración de una sola GPU.
- Opciones de despliegue: motor Radiance con plugin/binarios `gfx1201` probados y runtime ROCm 10.1; el servidor expone un endpoint compatible con OpenAI en `:8000` y se integra con LiteLLM/admin-server usando el nombre servido `nemochonk-flash-422b-a24b-512k-tier4`.
- Latencia y throughput: según la tabla de benchmarks, prefill entre ~250 y ~395 tok/s y decode entre ~7,8 y ~14,7 tok/s con `max-num-seqs: 1` en la configuración I6R depth 2.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-IQ8R-Radiance (esta ficha) | 422B / 24B | 512K en producción (baseline 1M FP8) | other (see-base-model) | Hugging Face, formato `.rad` para Radiance |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B / 24B | no disponible en la información proporcionada | other | Hugging Face, checkpoint original de Mistral |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a otros MoE de escala similar.

## Limitaciones y advertencias

- Licencia `other` con `license_name: see-base-model`: el uso comercial y la redistribución están sujetos a los términos del modelo base de Mistral; es obligatorio revisar la página del modelo base antes de usar o redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,3 GB, muy inferior a los ~230 GiB del checkpoint descrito; conviene verificar la integridad y disponibilidad real de los pesos antes de planificar un despliegue.
- El formato `.rad` es propietario del motor Radiance y requiere un árbol parcheado/forkeado (PR `hazyumps/radiance#2`), no una release upstream sin modificar; esto limita la portabilidad a otros motores como vLLM, llama.cpp u Ollama, que no se mencionan como soportados.
- La configuración de producción está probada únicamente en 4× R9700 con ROCm 10.1 y `gfx1201`; no hay evidencia de funcionamiento en otras GPU o en NVIDIA.
- Con I6R en el host de 183 GiB solo quedan ~3 GiB de RAM libre al arrancar y se emite la advertencia `memory-low`; I4R es la alternativa recomendada cuando se necesita margen de memoria, a coste de menor precisión en la caché KV (4 bits frente a 6 bits).
- El rendimiento de decode medido es bajo (7,8-14,7 tok/s con un solo stream), adecuado para cargas interactivas moderadas pero no para alto throughput concurrente; los benchmarks usan `max-num-seqs: 1`.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni análisis de sesgos o tasas de alucinación en la información disponible; el riesgo de alucinación debe asumirse como el de cualquier modelo de la familia Mistral sin datos específicos.
- La cuantización IQ8R del tronco y la caché KV en 4/6 bits pueden introducir degradación de precisión frente al modelo base en BF16; no se cuantifica esa pérdida en la documentación.
- La model card está truncada en la sección de caché KV, por lo que la descripción completa del contrato de slots y precisión no está disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/EuLocal-Ai/NemoChonk-Flash-422B-A24B-IQ8R-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- PR de Radiance: https://codeberg.org/hazyumps/radiance/pulls/2
- Rama del PR: `mwyborski/radiance-mistrallarge5:mistrallarge5-i4r-i6r`
- Commit base upstream: `bbf93b222d9ca589f8c5242030ef29cf65c3dfa1`
- Commits de características: `4319924f`, `d4591372`, `d9674ad1`
- Pesos: `nemochonk-flash-422b-a24b-preview-iq8r.rad` (~230 GiB)
