# anthonym21/gadsby-gemma4-v1

## Resumen

Gadsby-Gemma4 v1 es un paquete de adaptadores LoRA y pesos GGUF cuantizados publicado por anthonym21 sobre el modelo base `google/gemma-4-E4B-it`, orientado a la edición de prosa en Markdown generada por IA. Concretamente, transforma borradores asistidos por modelos en texto técnico directo, eliminando lo que el autor denomina "tells" de IA (fórmulas publicitarias, viñetas con etiquetas en negrita, participios colgantes y plantillas de presentación) sin alterar afirmaciones factuales, bloques de código, tablas, imágenes ni hipervínculos.

El modelo se distribuye como dos adaptadores LoRA de rango 16 (uno entrenado con SFT y otro con DPO) más dos GGUF `Q4_K_M`, uno para cada adaptador, y una configuración de enrutado. Según la model card, el base tiene 8B parámetros totales con unos 4,5B activos por token y vocabulario de 262K, lo que indica una arquitectura de mezcla de expertos (MoE) con 4 expertos activos.

Su relevancia radica en el enfoque: en lugar de optimizar contra detectores de IA (que, según los experimentos del autor, degradan el registro léxico de los modelos pequeños), el entrenamiento se dirige a rasgos observables por lectores humanos, con preservación de matices epistémicos y verificación NLI de fidelidad. Está etiquetado solo en inglés y tiene licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según model card: 8B totales, ~4,5B activos, vocabulario de 262K), ajustado con LoRA rango 16 |
| Parametros totales | 8B (modelo base `google/gemma-4-E4B-it`) |
| Parametros activos | Aproximadamente 4,5B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K_M` (GGUF); adaptadores LoRA en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT en BF16) y GGUF |
| Tamano de los adaptadores | 139,6 MB cada uno |
| Parametros entrenables por adaptador | 34,88M |
| Tamano del repositorio | 10,9 GB |
| Biblioteca | PEFT |

## Arquitectura y entrenamiento

Sobre el modelo base `google/gemma-4-E4B-it` (MoE, 8B totales y ~4,5B activos), el proyecto aplica dos LoRA de rango 16 con 34,88M parámetros entrenables cada uno, dirigidos a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El primer adaptador (`adapter_sft`) se entrenó durante 4 épocas sobre 131 secciones de prosa técnica pública en inglés, deduplicadas y con URL y código enmascarados, procedentes de 39 artículos. El segundo (`adapter_dpo`) se entrenó con DPO on-policy a 2 épocas y `beta=0.22` sobre 94 pares de preferencia generados en entorno limpio con licencia Apache-2.0; los rechazos provienen de tres distribuciones: borradores con "slop" de IA (36), salidas del adaptador SFT con rasgos residuales (38) y salidas del Gemma base sin ajustar (20).

El pipeline de inferencia (`cli/deslop.py`) añade enmascarado sin pérdida de artefactos Markdown (bloques de código anidados, tablas, imágenes, embeds HTML, definiciones de enlaces y URL), un enrutador automático según la estructura del documento (secciones con viñetas plantilla van al adaptador DPO; ensayos cohesionados se dividen en ventanas de ~230 palabras para el adaptador SFT) y una puerta estricta de aceptación o conservación del original: si el candidato queda vacío, truncado, pierde un enlace o bloque de código, o falla la fidelidad NLI o de anclas, se descarta. La selección de candidatos por ventana usa `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` para comprobar contradicción y retención de anclas numéricas y acrónimos cuando se ejecuta con `--backend cuda`; los backends HTTP (`ollama`, `openai-compat`) solo aplican comprobación determinista de anclas y reportan `fidelity_mode: "anchor_only"`.

## Capacidades

- Generación y reescritura de texto en inglés, orientada específicamente a prosa técnica y ensayística en Markdown.
- Eliminación de "slop" léxico y estructural según 55 reglas derivadas de `jv-k/deslopper`: intensificadores promocionales, clichés de folleto, eslóganes con giro de negación, guiones largos decorativos y listas de viñetas con etiquetas en negrita.
- Corrección de tics sintácticos documentados por Kasa et al. (`arXiv:2612.41139`): participios finales del tipo ", &lt;verbo&gt;ing", aperturas monótonas y longitudes de frase metronómicas.
- Preservación de matices epistémicos ("may", "often", "suggests", "roughly") y ausencia de simplificación léxica.
- Enmascarado y restauración íntegros de bloques de código CommonMark, tablas, imágenes, embeds HTML y enlaces.
- Enrutado por estructura del documento en tres modos: `auto`, `aggressive` y `surgical` (edición párrafo a párrafo que respeta etiquetas de llamada como `**Detail:**` o `**ELI5:**`).
- Verificación de fidelidad mediante NLI con DeBERTa-v3 y retención de anclas numéricas y acrónimos.
- Compatible con Ollama, LM Studio y llama.cpp a través de los GGUF incluidos.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico.

## Casos de uso

- Limpieza editorial de documentación técnica: el pipeline enmascara código, tablas y enlaces antes de reescribir la prosa circundante y los restaura después, de modo que las referencias y fragmentos de código permanecen intactos.
- Revisión de borradores de artículos generados con asistentes de IA: los modos `auto` y `aggressive` disuelven plantillas de tipo `**Detail:** / **ELI5:** / **Impact:**` y muros de viñetas en párrafos cohesionados, manteniendo las afirmaciones factuales verificadas por NLI.
- Boletines y documentación estructurada: el modo `surgical` edita únicamente los párrafos con rasgos detectados y preserva byte a byte los párrafos limpios y las etiquetas de llamada intencionales.
- Integración en flujos de publicación técnicos: al incluir GGUF y `Modelfile`, el modelo puede ejecutarse localmente con Ollama o llama.cpp como paso previo a la publicación, sin enviar texto a servicios externos.
- Análisis de registro lingüístico: el diagnóstico de 55 reglas y tics sintácticos permite auditar de forma reproducible cuántos rasgos de "slop" contiene un texto antes y después de la edición, con un router que deja las secciones limpias sin cambios (0,0 % de modificaciones).
- Edición asistida de ensayos científicos o empíricos: la conservación explícita de hedges epistémicos ("may", "suggests", "roughly") y de anclas numéricas hace que el modelo sea adecuado para textos donde matizar la certeza es crítico.

## Benchmarks y rendimiento

La model card menciona una evaluación held-out sobre 18 secciones con alto nivel de "slop" de 5 artículos técnicos no vistos, pero el contenido de esa sección quedó truncado en la información disponible y no se publican cifras concretas en ella. Los únicos datos numéricos citados son:

| Dato | Valor |
|---|---|
| Secciones held-out evaluadas | 18 (5 artículos no vistos) |
| Secciones con fragmentación al pedir limpieza al Gemma base | 9/18 (50 %) |
| Secciones sin rasgos que pasan sin cambios con el enrutador | 0,0 % de modificaciones |
| Prosa humana pre-2021 frente a 4 detectores neuronales | 30/30 clasificadas como Humanas |
| Reducción de palabras de 8 o más caracteres al optimizar contra detectores | -37 % |

No se han publicado resultados de benchmarks de referencia estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM para el paquete completo con el base BF16 (según la model card): 9,95 GB en una GPU de consumo de 16 GB, descargando a RAM del sistema los embeddings de token congelados por capa.
- Inferencia con GGUF `Q4_K_M`: los dos archivos incluidos son cuantizaciones 4 bits del modelo fusionado con cada adaptador, por lo que el consumo de VRAM es sustancialmente inferior al del base BF16; el valor exacto no está disponible.
- Cabe en GPU de consumo (p. ej. RTX 4090 de 24 GB y tarjetas de 16 GB con descarga de embeddings a RAM); no se especifican requisitos mínimos para GPUs de 8 GB.
- Despliegue: Ollama y LM Studio mediante los `Modelfile` incluidos, llama.cpp con los GGUF, y backend `cuda` con adaptadores PEFT para el pipeline `deslop.py`; también backends HTTP `ollama` y `openai-compat`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Observaciones |
|---|---|---|---|---|---|
| Gadsby-Gemma4 v1 | 8B totales / ~4,5B activos (base MoE) + 2 LoRA rango 16 | No disponible | Edición de prosa Markdown orientada a rasgos humanos de IA | Apache-2.0 | Dos adaptadores más GGUF `Q4_K_M` y router |
| `google/gemma-4-E4B-it` | 8B totales / ~4,5B activos | No disponible | Modelo generalista conversacional | Gemma (no disponible en detalle) | Base sin ajustar; según la card deja ~la mitad de rasgos y fragmenta el 50 % de las secciones al pedir limpieza |
| "Humanizers" entrenados contra detectores | No disponible | No disponible | Evasión de detectores neuronales de IA | No disponible | El autor los cita como referencia negativa: colapso de registro léxico (-37 % de palabras de 8+ caracteres) |

## Limitaciones y advertencias

- Solo admite inglés (`en`); no hay soporte multilingüe documentado.
- Entrenado sobre 131 secciones de prosa técnica pública de un solo autor/estructura editorial, por lo que el dominio de aplicación se limita a ese tipo de texto; el rendimiento fuera de él no está evaluado.
- Categoría orientada a edición de prosa: no es un modelo para generación nueva, razonamiento, matemáticas, código o tareas agénticas.
- La verificación NLI (DeBERTa-v3) solo está disponible con `--backend cuda`; en modo `ollama` u `openai-compat` la fidelidad es solo por anclas (`anchor_only`), lo que reduce la protección frente a alteraciones semánticas.
- Riesgo de alucinación no cuantificado; la puerta de aceptación reduce cambios no fieles pero no garantiza ausencia de errores en textos muy densos.
- The repo pesa 10,9 GB aunque los adaptadores son pequeños (139,6 MB cada uno); revisar el tamaño de descarga antes de clonar.
- El tamaño de parámetros está sin verificar según la propia Hugging Face; los datos de 8B/4,5B provienen de la model card del autor.
- No hay datos publicados sobre sesgos.
