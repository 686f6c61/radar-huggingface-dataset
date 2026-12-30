# jalenluorion/Inkling-2-Mini-prefetchable-store

## Resumen

Inkling-2-Mini-prefetchable-store es un paquete de pesos del modelo MoE Inkling-2-Mini de Thinking Machines Lab, redistribuido por el usuario jalenluorion bajo licencia Apache-2.0 y adaptado para el motor de inferencia C++/Metal/Swift con respaldo en SSD denominado prefetchable-store (familia inkling2_loop). El objetivo no es entrenar un modelo nuevo, sino reorganizar los pesos del modelo base para que pueda ejecutarse en Apple Silicon (Mac y iPhone) manteniendo los 3.072 expertos enrutados en disco y transmitiéndolos de forma asíncrona a una caché de memoria bloqueada y acotada.

La arquitectura es un transformer MoE con 24 capas físicas y 48 pasos de bucle (looped steps), dimensión oculta 2304, 128 expertos por capa y top_k = 8, lo que da un total de 3.072 expertos enrutados. El vocabulario es de 201.024 tokens (200.058 sin relleno). El paquete conserva los bytes NVFP4 (capas 0-19) y MXFP8 (capas 20-23) del release original, y añade variantes cuantizadas en 4 bits para perfiles de iPhone con 6 GB de RAM.

Su relevancia actual radica en que demuestra un patrón de despliegue poco común: modelos MoE de gran número de parámetros ejecutados íntegramente en dispositivos de consumo con memoria unificada limitada, sacrificando algo de calidad en el modo fast (0,03375 KL frente a 0,03632 KL del baseline W3_g64) a cambio de velocidades de 22,7-23,0 tok/s en un Mac M4 de 16 GB y 6,01 tok/s en un iPhone 15 Plus de 6 GB. Es texto únicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle (24 capas fisicas, 48 looped steps), hidden 2304 |
| Parametros totales | no disponible (el repo pesa 28,7 GB; descarga por perfil 15,53-17,99 GB) |
| Parametros activos | no disponible de forma explicita; top_k = 8 de 128 expertos por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupo 16), MXFP8 (grupo 32), Q8 affine (grupo 64), Q4 calibrado, 8-bit activations en modo fast |
| Idiomas soportados | no disponible (la model card indica "text only") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (resident.safetensors, embeddings.safetensors, routers/) + binarios propios store/layer_XX.bin y derived/ |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas físicas que se ejecutan en 48 pasos de bucle, con 128 expertos por capa y 8 activos por paso (3.072 expertos enrutados en total). Los pesos residentes (atención, normas, embeddings y routers) se almacenan en memoria en Q8 affine con grupos de 64 (perfil mac/phone) o Q4 calibrado (perfil phone-small). Los expertos enrutados permanecen en SSD y se transmiten de forma asíncrona a una caché de memoria bloqueada y acotada. Dos routers pequeños de prefetch —linear_k2 (lag-2) y xtok_s47_h512 (cross-token)— anticipan qué expertos se van a necesitar antes del cálculo.

El paquete no aporta información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). Las innovaciones técnicas documentadas pertenecen al motor de ejecución y a los mecanismos de aproximación: RoutingPolicy con sesgo pegajoso escalado por profundidad (beta=0,05), pesos sin sesgo (unbiasw=1), número dinámico de expertos (dynk=0,80), activaciones de 8 bits (nvi8=1) y descarte de expertos ausentes (w=0,15). Además se documentan palancas opt-in experimentales: gates cache-sticky DMG2-SW (0,029047 KL, 92,27% top-1, -66,03% de fallos LRU simulados a 32), un drafter de difusión por bloques DFlash v5 (5 capas, bloque 8, 477,8 MB, tau final 3,129/8) y un compensador residual DMC1 (rank 128, shrink 0,5, 84,9 MB) que mejora el KL held-out de fast de 0,106924 a 0,094055.

## Capacidades

- Generación de texto en modo chat, con API local compatible con OpenAI y Anthropic (servidor dmserve.py, integrable con OpenCode).
- Ejecución MoE con expertos en SSD y prefetch anticipado mediante routers dedicados.
- Modo `exact`: ejecución 100% sin pérdida respecto a los pesos almacenados, con paridad 64/64 en Mac e iPhone.
- Modo `fast`: enrutado consciente de caché con aproximaciones calibradas (0,03375 KL, 93,63% top-1).
- Modo `phone-small`: copias NVFP4 de las capas 20-23 y pesos residentes Q4 calibrados para dispositivos de 6 GB, con run-ahead en ambos modos.
- Palancas experimentales opt-in: gates cache-sticky, drafter de difusión DFlash v5 y compensador residual DMC1.
- No soporta visión, audio ni multimodalidad: es un modelo solo de texto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: con el perfil `mac` (16 GB+) y el motor C++/Metal se obtienen 22,7-23,0 tok/s en modo fast sobre un M4 base, suficiente para asistentes de escritura o chat interactivo sin conexión a la nube.
- Asistente de chat en iPhone: el perfil `phone` (12 GB clase) o `phone-small` (6 GB clase) permite ejecutar el modelo en el dispositivo mediante la app PhoneStore, con TTFT de UI de 3,01 s en un iPhone 15 Plus.
- Servidor local compatible con OpenAI/Anthropic: dmserve.py expone el modelo en el puerto 8090 y funciona con OpenCode, lo que permite integrarlo como backend local en flujos de desarrollo.
- Investigación sobre inferencia MoE respaldada en SSD: el paquete incluye manifiesto moved-store.json con checksums SHA-256, presets de modo y metadatos de tensores, útil para reproducir experimentos de streaming de expertos y políticas de caché.
- Evaluación de decodificación especulativa y aproximaciones de enrutado: los datos de DFlash v5 (tau 3,129/8, 5,88 ms en Metal), DMG2-SW y DMC1 permiten comparar técnicas de reducción de latencia y de pérdida de calidad en dispositivos de consumo.
- Despliegue en entornos con memoria muy restringida: el diseño de caché acotada con descarte de expertos ausentes (w=0,15) y run-ahead (-36,6% de lecturas urgentes en iPhone) sirve de referencia para portar modelos MoE a hardware con 6-16 GB de RAM unificada.
- Prototipado de pipelines de texto en iOS: la app MovedStore y el motor compartido C++/Metal permiten descargar perfiles directamente en iPhone y ejecutar generación de texto con paridad verificada (159/159 en Metal en modo fast).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de calidad y rendimiento documentados son internos al motor:

| Metrica | Valor | Referencia |
|---|---|---|
| Calidad modo fast (KL / top-1) | 0,03375 KL / 93,63% top-1 | W3_g64: 0,03632 KL / 92,02% |
| DMG2-SW (opt-in) | 0,029047 KL / 92,27% top-1 / -66,03% fallos LRU@32 | W3_g64: 0,03632 KL / 92,02% |
| DFlash v5 drafter | tau final 3,129/8; acc0 0,5273, acc1 0,4062, acc2 0,3711; 5,88 ms Metal / 10,91 ms CPU | Variante union-head: tau 3,113/8, 7,31 ms Metal |
| DMC1 compensador residual | KL held-out fast 0,106924 → 0,094055; top-1 0,8681 → 0,8743 | — |
| Throughput Mac M4 16 GB | exact 14,8-19,4 tok/s; fast 22,7-23,0 tok/s (21,1 DSpark5) | Prefill 80,1 tok/s (NVFP4 Metal); TTFT 11,15 → 4,29 s |
| Throughput iPhone 15 Plus 6 GB | exact 1,45 tok/s CPU / 1,03 tok/s Metal; fast 6,01 tok/s CPU con run-ahead=8 | Prefill 2,19 s; TTFT UI 3,01 s; -36,6% lecturas urgentes |
| Paridad | 64/64 en Mac e iPhone (exact); 159/159 en Metal (fast) | — |

## Requisitos de hardware

- Memoria: perfiles de 16 GB+ (mac), 12 GB clase (phone) y 6 GB clase (phone-small); descargas de 17,99 GB (mac/phone) y 15,53 GB (phone-small).
- GPU recomendadas: Apple Silicon exclusivamente (Metal); no se documenta soporte para NVIDIA A100/H100 ni RTX.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon de 16 GB o más (medido en M4 base) y en iPhone 15 Plus de 6 GB con el perfil phone-small; iPhone 17 Pro de 12 GB clase con el perfil phone.
- Despliegue: motor propio prefetchable-store (dmeng) compilado con CMake en Apple Silicon, servidor local dmserve.py (API compatible OpenAI/Anthropic) y app iOS MovedStore (apps/ios/MovedStore.xcodeproj). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (22,7-23,0 tok/s en M4 16 GB en fast; 6,01 tok/s en iPhone 15 Plus 6 GB en fast con run-ahead=8; TTFT de 4,29 s en M4 y 3,01 s de UI en iPhone).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-prefetchable-store | MoE, 3.072 expertos, top_k 8, hidden 2304 | no disponible | 0,03375 KL / 93,63% top-1 (fast); 22,7-23,0 tok/s en M4 16 GB | Apache-2.0 | Hugging Face + motor prefetchable-store |
| thinkingmachines/Inkling-2-Mini (base) | mismos (MoE, 3.072 expertos) | no disponible | referencia del paquete; sin datos de benchmarks estándar | Apache-2.0 | Hugging Face |
| W3_g64 (baseline de cuantización citado) | no disponible | no disponible | 0,03632 KL / 92,02% top-1 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: no hay soporte de visión, audio ni multimodalidad.
- No se documentan idiomas soportados ni longitud de contexto; ambos datos figuran como no disponibles.
- El modo fast y las palancas opt-in (DMG2-SW, DFlash v5, DMC1) introducen aproximaciones con pérdida de calidad medible (KL de 0,03375 en fast frente a ejecución exacta); no deben usarse cuando se requiera salida determinista sin pérdida.
- El modo exact exige leer y esperar cada experto seleccionado, con throughput mucho menor (14,8-19,4 tok/s en M4; 1,03-1,45 tok/s en iPhone 15 Plus).
- Dependencia de hardware Apple Silicon y del motor propietario prefetchable-store; no hay soporte documentado para CUDA ni para stacks estándar (vLLM, llama.cpp, Ollama, TGI).
- Los expertos residen en SSD: el rendimiento depende de la latencia y el ancho de banda del almacenamiento, y el diseño asume una caché de memoria bloqueada y acotada.
- Riesgo de alucinación y sesgos: no se aporta información específica sobre sesgos ni evaluaciones de seguridad en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el paquete es una redistribución de terceros (jalenluorion) sobre el modelo base de Thinking Machines Lab; conviene verificar el LICENSE incluido y la procedencia de los pesos antes de producción.
- El repositorio tiene 115 descargas y 0 likes, con creación en noviembre de 2026 y actualización en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- La model card no documenta tool calling, function calling ni razonamiento multi-paso; no asumir estas capacidades sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/jalenluorion/Inkling-2-Mini-prefetchable-store
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor prefetchable-store: https://github.com/jalenluorion/prefetchable-store
- Documentación de modelos del motor: https://github.com/jalenluorion/prefetchable-store/blob/main/docs/MODELS.md
