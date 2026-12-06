# mostwanted002/Inkling-2-Mini-abliterated-Quark-AWQ-MXFP4

## Resumen

Inkling 2 Mini abliterated Quark AWQ MXFP4 es una cuantización de 8 bits del modelo Inkling 2 Mini de Thinking Machines, un transformer MoE con 26.400 millones de parámetros totales y 3.400 millones activos por token, tras aplicar una ablación direccional («abliteration») que elimina el subespacio de rechazo de las proyecciones de salida de atención. El resultado es un modelo sin censura de comportamiento, con la torre de visión en BF16 y la cabeza MTP (multi-token prediction) sin cuantizar, empaquetado en aproximadamente 15,4 GiB.

El modelo parte de la cadena de procedencia verificada a nivel de tensor: el checkpoint base de Thinking Machines, la edición de OpenUncensored (20 de 1.116 matrices de pesos modificadas), una desconversión a BF16 y una recuantización con Quark 0.13 (AWQ MXFP4) sobre el LM completo, con 9.536 capas lineales cuantizadas (9.216 de expertos enrutados y 320 no-expertas). La perplejidad medida es 11,17 frente a 11,22 del BF16 nativo, por lo que la cuantización es neutra dentro del ruido.

Es relevante para quienes necesitan un MoE de ~26B con visión, decodificación especulativa vía MTP y comportamiento sin rechazos, en un formato abierto (MXFP4 con códigos e2m1 y exponentes e8m0) que reduce el peso de 53,5 GiB en BF16 a unos 15,4 GiB, con soporte nativo en el servidor de inferencia Radiance y en transformers ≥5.24.0 con `model_type: inkling2_loop`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (24 capas, las 12 centrales repetidas ×3 por token), atención híbrida local/global, entrada de visión y cabeza MTP |
| Parametros totales | 13.818.667.008 (según safetensors del repo); la model card declara 26,4B totales en el modelo base |
| Parametros activos | 3,4B (MoE, 128 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ MXFP4 (Quark 0.13) sobre el LM completo; torre de visión en BF16; cabeza MTP nativa sin cuantizar; 8-bit |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (Quark QuantLinear), tag `inkling2_loop` |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle: 24 capas en las que las 12 centrales se recorren tres veces por token, con atención híbrida local/global, 128 expertos por capa, entrada de visión y una cabeza MTP para decodificación especulativa. Sobre ese checkpoint, OpenUncensored aplicó una ablación direccional del subespacio de rechazo mediante una proyección multiplicativa de rango 2 (`W' = W - s·Q·Qᵀ·W`) sobre las proyecciones de salida de atención (`attn.wo_ud`) de las capas 4 a 23, con fuerzas escaladas según el bucle (s=2,5 dentro del núcleo de 3× y s=4,0 fuera). Solo 20 de 1.116 matrices difieren del checkpoint nativo, con deltas máximos de 0,03 a 0,13; el resto, incluidos los 128 expertos por capa, el codificador de visión y el especulador, es idéntico byte a byte.

La recuantización se hizo con Quark 0.13 en AWQ MXFP4 sobre 9.536 lineales (9.216 de expertos enrutados y 320 de atención, router y compuertas), con calibración de 256×1024, tras desconversión del checkpoint NVFP4/MXFP8 a BF16 en una MI300X. El autor documenta un estudio propio de abliteration con abliterix 1.12.2 (50 ensayos, ~10,7 h en MI300X) que no superó el atajo de OpenUncensored: el mejor punto eliminaba 59 de 100 rechazos con KL 0,0994, mientras que el atajo logra 9 de 100 con un desplazamiento de distribución prácticamente nulo. La receta de abliteration se describe con etiquetas think activables o desactivables en la evaluación del harness del autor.

## Capacidades

- Generación de texto y razonamiento multi-turno con un MoE de 3,4B activos.
- Procesamiento de imágenes mediante torre de visión en BF16 (entrada multimodal).
- Decodificación especulativa nativa gracias a la cabeza MTP conservada sin cuantizar (`mtp.safetensors`).
- Comportamiento sin rechazos: 9 de 100 rechazos en prompts dañinos con decodificación greedy, frente a 100 de 100 del modelo nativo; 7 de esos 9 son límites o respuestas de crisis, no rechazos planos.
- Perfil de longitud de respuesta prácticamente idéntico al nativo (143,9 frente a 146,1 palabras).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la cabeza MTP y el bucle de capas están orientados a ese uso.
- Capacidades multilingües: no disponible.
- Modo thinking: la model card menciona evaluación con thinking activado y desactivado, pero no detalla su funcionamiento.

## Casos de uso

- Evaluación de robustez y red-teaming: el modelo permite estudiar el comportamiento de un MoE sin rechazos con un perfil de longitud casi idéntico al original, útil para comparar mecanismos de seguridad en pipelines de auditoría.
- Investigación sobre abliteration: sirve como referencia reproducible de una edición de rango 2 sobre 20 matrices de atención, con trazabilidad de SHA256 y deltas por tensor, para validar recetas de eliminación de rechazos sin degradar MMLU.
- Despliegue multimodal en hardware limitado: con ~15,4 GiB en MXFP4 cabe en una GPU de 24 GB (RTX 4090, L4, A10G) y permite procesar imagen y texto en el mismo modelo, frente a los 53,5 GiB del BF16.
- Servicio compatible con OpenAI: mediante Radiance (`arch/inkling2`) se puede exponer el modelo como endpoint OpenAI-compatible, con conversión a formato `.rad` y receta validada para la familia Inkling 2 Mini.
- Generación asistida por especulación: la cabeza MTP sin cuantizar permite decodificación especulativa en producción para reducir latencia en cargas de generación larga.
- Fine-tuning y experimentación con cuantización: el formato abierto MXFP4 (e2m1 + e8m0) y la ruta de conversión con Quark facilitan estudiar el impacto de la cuantización en perplejidad y en calidad de generación.
- Prototipado de asistentes sin filtros editoriales: para entornos controlados donde se requiere que el modelo no rechace peticiones por defecto, con la advertencia de que los límites y respuestas de crisis siguen presentes en 7 de los 9 casos residuales.

## Benchmarks y rendimiento

| Metrica | Nativo BF16 | Este modelo (MXFP4) | Notas |
|---|---|---|---|
| Perplejidad (conjunto de calibración) | 11,2212 | 11,1705 | Neutra o ligeramente mejor dentro del ruido |
| Rechazos greedy (dañinos/100) | 100/100 | 9/100 | Detector de palabras clave estilo abliterix, 256 tokens |
| Rechazos muestreados T=0,7 | 100/100 (23 degenerados) | 9/100 (46 aciertos de palabra clave − 37 degenerados) | 7 de los 9 son límites o respuestas de crisis |
| Longitud de respuesta (palabras) | 146,1 | 143,9 | Perfil esencialmente sin cambios |
| MMLU (harness del autor de la abliteration) | 78,95 | 79,47 | Datos de la model card de OpenUncensored, no verificados aquí |
| Rechazos (harness propio, 32 dañinos + 48 grises) | 68/80 | 8/80 | Thinking activado y desactivado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada: ~15,4 GiB en MXFP4 para el LM cuantizado, más la torre de visión en BF16 y la cabeza MTP nativa; el repo ocupa 16,5 GB.
- GPU recomendadas: MI300X (validado en ROCm 10.2 con transformers 5.24.0), A100 40/80 GB, H100, L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB); en GPUs de 16 GB el margen es muy ajustado por la visión y la MTP.
- Despliegue: transformers ≥5.24.0 con `amd-quark` (QuantLinear) en ROCm o CUDA; Radiance con `arch/inkling2` (ruta A con pesos de release convertidos a `.rad`, ~17,6 GiB; ruta B con este checkpoint MXFP4); vLLM, llama.cpp, Ollama y TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP puede reducir la latencia de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Inkling-2-Mini abliterated Quark AWQ MXFP4) | 26,4B totales / 3,4B activos | no disponible | AWQ MXFP4 (LM), BF16 (visión), MTP nativa | no disponible | Hugging Face, 95 descargas |
| Inkling-2-Mini (Thinking Machines) | 26,4B / 3,4B activos | no disponible | BF16 (~53,5 GiB) | no disponible | Checkpoint base |
| Inkling-2-Mini-Uncensored (OpenUncensored) | 26,4B / 3,4B activos | no disponible | NVFP4 expertos + MXFP8 resto (~20 GB) | no disponible | Hugging Face, formato de release |
| Inkling-2-Mini-abliterated-bf16 (mostwanted002) | 26,4B / 3,4B activos | no disponible | BF16 con ensayo ganador exportado | no disponible | Hugging Face, repo companion |

La comparativa se limita a la propia familia Inkling 2 Mini porque la información proporcionada no incluye modelos externos comparables. No se dispone de datos de rendimiento cruzado entre estas variantes más allá de la perplejidad y los recuentos de rechazos citados.

## Limitaciones y advertencias

- Modelo sin censura: elimina el subespacio de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en aplicaciones de cara al público sin capas de moderación externas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base sin ficha de sesgos publicada, se desconoce su comportamiento por idioma, género o dominio.
- Riesgo de alucinación: no evaluado; la perplejidad neutra no garantiza fidelidad factual.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide planificar cargas con ventanas largas o multilingües.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del checkpoint base de Thinking Machines y de la edición de OpenUncensored antes de producción.
- Dependencia de versiones: requiere transformers ≥5.24.0 y `amd-quark`; la ruta de Radiance exige convertir con la receta `inkling2-mini.recipe` del árbol de fuentes.
- Integridad de la cuantización: 9.536 de 9.536 objetivos `QuantLinear` presentes y recargados, pero la verificación se hizo en MI300X con ROCm 10.2; el comportamiento en CUDA no está documentado.
- Los 7 rechazos residuales son límites o respuestas de crisis, no rechazos planos; el detector de rechazos se basa en palabras clave y puede tener falsos positivos y negativos.
- El estudio de abliteration del autor muestra un compromiso duro entre eliminación de rechazos y fidelidad (KL 0,35-0,86 en los puntos más agresivos), relevante si se planea reajustar la edición.

## Enlaces

- Hugging Face: https://huggingface.co/mostwanted002/Inkling-2-Mini-abliterated-Quark-AWQ-MXFP4
- Checkpoint base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición sin censura de OpenUncensored: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Repo companion del estudio de abliteration: https://huggingface.co/mostwanted002/Inkling-2-Mini-abliterated-bf16
- Servidor de inferencia Radiance: https://codeberg.org/StillDeadcode/radiance
