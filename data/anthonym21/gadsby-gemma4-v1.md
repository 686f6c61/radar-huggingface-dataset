# anthonym21/gadsby-gemma4-v1

## Resumen

Gadsby-Gemma4 v1.1 es un paquete de adaptadores LoRA Rank-16 duales y pesos GGUF cuantizados en `Q4_K_M` construido sobre `google/gemma-4-E4B-it` (8B parámetros totales, ~4,5B activos por token, vocabulario de 262K). Lo desarrolla `anthonym21` con el objetivo de reescribir borradores Markdown generados con asistencia de IA hacia prosa directa de registro profesional adulto, preservando íntegras las afirmaciones factuales, los matices epistémicos, los bloques de código, las tablas, las imágenes y los hipervínculos.

El modelo no optimiza contra detectores neuronales de IA: según la model card, en experimentos controlados con cuatro detectores (`Ouroboros 1.7B`, `Smaug E4B`, `EditLens RoBERTa-large` y `Desklib v1.01`) se observó que optimizar directamente contra la evasión de detectores provoca colapso de registro léxico (-37% de palabras de ocho o más caracteres) o artefactos de rastreo web. Gadsby ataca en su lugar marcas audibles de texto generado: 55 reglas léxicas y estructurales de `jv-k/deslopper`, tics sintácticos descritos en `arXiv:2612.41139` y disciplina de registro y de matiz epistémico.

Su relevancia actual radica en el empaquetado: dos adaptadores complementarios (uno de SFT y otro de DPO), un enrutador automático sensible a la estructura, enmascarado sin pérdidas de artefactos Markdown y selección de candidatos con NLI `DeBERTa-v3`. El repositorio ocupa 10,9 GB y se publica con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base `google/gemma-4-E4B-it` con dos adaptadores LoRA Rank-16 (SFT y DPO) sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Parámetros totales | 8B (modelo base, según model card); cada adaptador LoRA tiene 34,88M parámetros entrenables (139,6 MB por adaptador) |
| Parámetros activos | ~4,5B por token (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `Q4_K_M` (GGUF); adaptadores PEFT en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT), GGUF (`Q4_K_M`) |

## Arquitectura y entrenamiento

El paquete combina dos adaptadores LoRA Rank-16 sobre un único modelo base BF16 compartido. El adaptador `adapter_sft` se entrenó durante 3 épocas sobre objetivos Markdown verificados libres de marcas de IA, junto con pares de contención para prosa ya limpia; actúa como editor quirúrgico de mínimo impacto (0,3% de cambio en palabras sobre prosa ya limpia, frente al 33,2% de cambio innecesario del `gemma-4-E4B-it` sin ajustar). El adaptador `adapter_dpo` se entrenó durante 2 épocas con DPO de tres vías sobre política (`beta=0.22`) contra tres distribuciones de rechazo: salidas de `adapter_sft` en política que dejaban restos de marcas `deslopper` o cláusulas `-ing`, borradores de texto IA sin editar y reescrituras con registro elemental simplificado; actúa como editor estructural que disuelve plantillas del tipo `**Detalle:** / **ELI5:** / **Impacto:**` y listas de viñetas en negrita en párrafos cohesionados.

El pipeline de inferencia v1.1 (`cli/deslop.py`) incorpora enmascarado sin pérdidas de artefactos: los bloques de código delimitados, tablas Markdown, imágenes independientes, incrustaciones HTML y URL largas se sustituyen por marcadores compactos antes de la generación y se restauran byte a byte después. Un enrutador automático sensible a la estructura elige modo: en `--mode auto` y `--mode aggressive`, las secciones limpias pasan sin tocar (0,0% de cambio), las secciones con plantillas o muros de viñetas van a `adapter_dpo` (`structural_aggressive`) y los ensayos cohesionados se dividen en ventanas de ~230 palabras (`cohesive_surgical`). En `--mode surgical` se preservan literalmente los párrafos sin marcas y las etiquetas de llamada en negrita, y solo se editan los párrafos que contienen una marca o una cláusula `-ing`. La selección de candidatos se hace con NLI `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, puntuando recuperación de proposiciones, contradicción en ventana léxica y retención de anclas numéricas y de acrónimos.

## Capacidades

- Edición de prosa Markdown: reescritura de borradores hacia registro profesional directo con preservación de afirmaciones factuales, matices epistémicos, bloques de código, tablas, imágenes e hipervínculos.
- Eliminación de marcas de IA: 55 reglas léxicas y estructurales de `jv-k/deslopper` (intensificadores promocionales, clichés de folleto, eslóganes con giro de negación, guiones em decorativos, muros de viñetas con negrita), tics sintácticos (`-ing` final, aperturas monótonas, longitudes de frase metronómicas) y disciplina de registro.
- Edición quirúrgica a nivel de párrafo con umbral de cambio mínimo (0,3% de cambio sobre prosa ya limpia).
- Edición estructural agresiva: conversión de plantillas y listas en párrafos cohesionados.
- Enrutado automático por estructura y modo de operación (`auto`, `aggressive`, `surgical`).
- Enmascarado sin pérdidas de artefactos Markdown y restauración byte a byte.
- Selección de candidatos con NLI `DeBERTa-v3` y verificación de retención de anclas numéricas y de acrónimos.
- Compatibilidad de puntos finales (`endpoints_compatible`) y ejecución conversacional.
- Generación de texto en inglés; capacidades multilingües distintas del inglés no indicadas.
- Soporte de tool calling, function calling, agentes, razonamiento matemático, visión o audio: no indicado en la información disponible.

## Casos de uso

- Edición de boletines estructurados: en `--mode surgical`, el modelo revisa párrafo a párrafo, preserva byte a byte los párrafos limpios y las etiquetas de llamada (`**Detail:**`, `**ELI5:**`, `**Source:**`) y solo modifica los párrafos que contienen una marca o una cláusula `-ing`, lo que permite pasar un boletín ya redactado por un corrector sin reescritura global.
- Limpieza de documentación técnica: el enmascarado sin pérdidas sustituye bloqueados de código, tablas y URL por marcadores antes de la generación y los restaura después, de modo que la documentación mantiene intactos los ejemplos de código y las tablas de referencia.
- Redacción de ensayos investigativos: los ensayos cohesionados se dividen en ventanas de ~230 palabras con el modo `cohesive_surgical`, para eliminar tics sintácticos sin romper la cohesión entre párrafos ni introducir fragmentos telegráficos.
- Conversión de estructuras de presentación a prosa: el adaptador `adapter_dpo` disuelve plantillas `**Detail:** / **ELI5:** / **Impact:**` y muros de viñetas con negrita en párrafos corridos, útil para transformar notas de presentación en texto publicable.
- Revisión de calidad antes de publicación: en los 18 apartados retenidos de la evaluación, con 74 marcas `deslopper` y 19 cláusulas `-ing`, el pipeline mide marcas restantes, URLs intactas y porcentaje de cambio; puede integrarse en un paso previo a la publicación que marque o corrija secciones con marcas detectadas.
- Despliegue local ligero con Ollama o LM Studio: el GGUF `Q4_K_M` fusionado con `adapter_dpo` (`gadsby-gemma4-e4b-q4_k_m.gguf`) y el fusionado con `adapter_sft` (`gadsby-gemma4-e4b-surgical-q4_k_m.gguf`) permiten edición general o quirúrgica en máquinas sin GPU dedicada grande, con el `Modelfile` incluido.

## Benchmarks y rendimiento

La model card describe una evaluación retenida con n=18 apartados con alta densidad de marcas `deslopper` procedentes de 5 artículos técnicos e investigativos no vistos: 74 marcas `deslopper` originales, 19 cláusulas `-ing` y 58 URL únicas, más 4 apartados sin marcas para pruebas de no daño. Las preferencias de estilo por pares se evaluaron con críticos Gemini en pares A/B aleatorizados y ciegos. La tabla de resultados está truncada en la información disponible ("Mean Edit %", "Avg Wo..."), por lo que no se reproducen cifras concretas.

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Los adaptadores LoRA PEFT en BF16 ocupan 139,6 MB cada uno.
- El modelo base BF16 con los adaptadores y el desvío de las incrustaciones de token congeladas por capa a memoria del sistema ocupa aproximadamente 9,95 GB de VRAM según la model card.
- No se indican GPU concretas recomendadas en la información disponible.
- Opciones de despliegue: inferencia con backend CUDA en `GadsbyEngine` (`--backend cuda`) para los adaptadores PEFT; Ollama, LM Studio y `llama.cpp` con los GGUF `Q4_K_M`; la biblioteca declarada es PEFT.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gadsby-Gemma4 v1.1 | 8B base; 34,88M entrenables por adaptador LoRA | no disponible | Apache 2.0 | Safetensors (PEFT), GGUF Q4_K_M | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E4B-it` | 8B totales, ~4,5B activos | no disponible | no disponible | Safetensors | Modelo base; las pruebas de la model card lo usan como referencia |
| `Ouroboros 1.7B` (detector) | 1,7B | no disponible | no disponible | no disponible | Detector neural en la evaluación de la model card |
| `Smaug E4B` (detector) | no disponible | no disponible | no disponible | no disponible | Detector neural en la evaluación de la model card |

Los tres comparables solo aparecen como referencias de detección o como modelo base; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente a edición de prosa Markdown en inglés; no se indican capacidades multilingües distintas del inglés.
- La longitud de contexto no está disponible, por lo que no se puede garantizar el comportamiento en documentos extensos sin fragmentación (el pipeline usa ventanas de ~230 palabras).
- Recuento de parámetros sin verificar: la información de Hugging Face advierte que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él; los datos de 8B y ~4,5B activos provienen de la model card del autor.
- El modelo está entrenado para evitar la evasión de detectores; su uso con fines de señalar o evadir detección no está contrastado fuera de las cuatro pruebas referidas en la model card.
- Riesgo de alucinación: la model card afirma preservación de afirmaciones factuales y anclas numéricas mediante NLI `DeBERTa-v3`, pero no se publican métodos ni métricas de verificación factual externas.
- En modo `aggressive` se aplican reescrituras estructurales que pueden alterar deliberadamente el formato original (plantillas y listas); para contenido con formato sensible debe emplearse el modo `surgical`.
- El modus `Q4_K_M` introduce pérdida de precisión frente a BF16; no se informa de comparación de rendimiento entre cuantizaciones.
- El modelo tiene 0 descargas y 0 likes en el momento del registro, por lo que no hay evidencia comunitaria de uso en producción.
- No se indica en la información disponible si los adaptadores derivados deben cumplir además el licenciamiento y la política de uso del modelo base `google/gemma-4-E4B-it`.

## Enlaces

- Hugging Face: https://huggingface.co/anthonym21/gadsby-gemma4-v1
- Demos interactivos y detalles de ablaciones: https://gadsby.making-minds.ai
- Código fuente: https://github.com/anthony-maio/gadsby
- Paper de referencia citado en la model card: https://arxiv.org/abs/2612.41139
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Conjunto de reglas `deslopper` citado: https://huggingface.co/jv-k/deslopper
- Modelo NLI empleado en la selección de candidatos: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
