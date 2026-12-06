# Iker/Latxa-3-122B-A10B-reasoning-lang-r16-lr1e-4-490-s625

## Resumen

Latxa-3-122B-A10B-reasoning-lang es un checkpoint fusionado (merged) del modelo base HiTZ/Latxa-3-122B-A10B, un transformer de tipo Mixture of Experts (MoE) con 122.562.817.776 parámetros totales y aproximadamente 10B activos por token, orientado a generación de texto con modo de razonamiento. Lo desarrolla el usuario Iker sobre la familia Latxa-3 del centro HiTZ, y su aportación concreta es un ajuste fino con LoRA por experto (SFT) que permite controlar el idioma en el que el modelo razona internamente (etiquetas think) entre euskera, castellano e inglés, manteniendo el idioma de la respuesta final en el idioma del usuario.

El problema que resuelve es la falta de control sobre el idioma del razonamiento en modelos bilingües o multilingües: el modelo puede pensar en un idioma distinto al de la respuesta, con lo que se degrada la calidad en lenguas minoritarias como el euskera y se dificulta la auditoría del proceso. Mediante una etiqueta de sistema ("Reasoning language: Basque/Spanish/English") se fuerza el idioma del bloque de razonamiento, y sin etiqueta el modelo replica el idioma del prompt.

Es relevante ahora porque combina tres factores poco habituales: un tamaño MoE grande con coste de inferencia contenido (10B activos), soporte declarado de visión (pipeline image-text-to-text) y una evaluación empírica detallada de compromisos entre idioma de razonamiento, precisión en benchmarks y cumplimiento de la instrucción. El repositorio ocupa 248,9 GB e incluye también un adaptador LoRA de 3,71 GB para quien ya disponga del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase Qwen3_5MoeForConditionalGeneration), con atención, Gated DeltaNet y expertos compartidos/enrutados |
| Parametros totales | 122.562.817.776 |
| Parametros activos | ~10B (A10B, según nomenclatura del modelo) |
| Longitud de contexto | Hasta 81.920 tokens en la configuración de inferencia recomendada (vLLM, `--max-model-len 81920`); entrenamiento con contexto empaquetado de 262k |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Euskera (eu), castellano (es), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); adaptador LoRA en formato PEFT 3D-MoE (`FusedMoE3DWithLoRA`) |

## Arquitectura y entrenamiento

El modelo parte de HiTZ/Latxa-3-122B-A10B, un MoE de 122B parámetros totales y ~10B activos, con atención más capas Gated DeltaNet y expertos compartidos y enrutados. Sobre esa base se aplicó un ajuste fino supervisado con LoRA por experto (r16, lr 1e-4 en la variante publicada), exportado directamente a formato PEFT 3D-MoE. El entrenamiento se ejecutó en 1×8 H200 en BF16 puro con CP8/EP8 y contexto empaquetado de 262k, durante 1 época (1.225 pasos, batch global 2). Se entrenaron cuatro brazos (r16 lr 5e-5, r16 lr 1e-4, r8 lr 5e-5 y nonrouted-r32 lr 1e-4) y se evaluaron 16 checkpoints.

El dataset, denominado latxa3-crossed-tag-v2 (build b), contiene 616,5M tokens con 371,2M tokens de pérdida, compuesto por 17 familias sintéticas de razonamiento generadas con CompactifAI, distribuidas en euskera (34,4%), castellano (31,9%) e inglés (33,7%). La partición por idioma es disjunta: ~20% sin etiqueta, ~40–53% emparejada (el idioma de razonamiento coincide con el del prompt) y ~26–41% cruzada (razonamiento en un idioma distinto al de la respuesta). La pérdida se calcula estrictamente sobre los turnos del asistente, desde el inicio del bloque de razonamiento hasta el token de fin de mensaje. El checkpoint publicado corresponde a `iter_0000490` con escala de LoRA 0,625× (alpha 32 → 20), un punto elegido empíricamente por superar al checkpoint de época completa en precisión y en menor tasa de bucles de repetición.

## Capacidades

- Generación de texto conversacional con modo de razonamiento explícito en etiquetas think, con control del idioma interno mediante etiqueta de sistema.
- Razonamiento matemático y de sentido común multilingüe (evaluado en AIME25, MGSM y Belebele en euskera e inglés).
- Respuesta de preguntas de conocimiento experto (GPQA Diamond).
- Tool calling y function calling en modo agéntico, con parser `qwen3_coder` en vLLM y evaluación mediante BFCL-v4.
- Capacidades de visión declaradas por el pipeline image-text-to-text y por la conservación de los pesos de visión del modelo base.
- Multilingüismo activo en euskera, castellano e inglés, con razonamiento forzable en cualquiera de los tres idiomas independientemente del idioma de la pregunta.
- Cumplimiento de instrucción de idioma de razonamiento medido con GlotLID v4 (96,3% en euskera, 90,4% en castellano).
- Compatibilidad con endpoints estilo OpenAI (tag `endpoints_compatible`).

## Casos de uso

- Asistentes en euskera con razonamiento auditable: forzar "Reasoning language: Basque" permite que el bloque de razonamiento quede en euskera mientras la respuesta se adapta al idioma del usuario, lo que facilita la revisión por parte de lingüistas y reduce el cambio de código.
- Atención al cliente multilingüe en el País Vasco: con contexto de hasta ~80k tokens se pueden gestionar conversaciones multi-turno largas e historiales extensos en euskera y castellano sin truncar.
- Generación de código con verificación de pasos: el modo de razonamiento y el soporte de tool calling permiten integrar el modelo en pipelines que ejecutan tests y consultan APIs antes de emitir la respuesta final.
- Evaluación comparativa de razonamiento entre idiomas: útil en investigación para medir si el rendimiento cae al razonar en una lengua de bajos recursos frente a inglés, usando la misma pregunta con etiquetas de idioma distintas.
- Procesamiento de documentos con imagen y texto: al conservar los pesos de visión, puede emplearse en tareas de extracción o descripción de contenido visual combinado con texto.
- Agentes con llamadas a herramientas en producción: BFCL-v4 de 73,34% tras el ajuste de escala de LoRA lo sitúa como opción viable para flujos agénticos con parser dedicado en vLLM.
- Anonimización o moderación con trazas de razonamiento: el control del idioma del bloque think permite generar explicaciones en el idioma que exija la política interna o la normativa de la organización.

## Benchmarks y rendimiento

Datos publicados en la model card para el checkpoint `iter_0000490` con escala de LoRA 0,625×, comparados con el modelo base y con el mismo adaptador sin reescalar:

| Benchmark | Base | LoRA escala 1,0× | LoRA escala 0,625× |
|---|---|---|---|
| GPQA Diamond (inglés, media) | 86,4% (media de 4 ejecuciones) | 82,6% | 85,6% (88,4% sin etiqueta / 82,8% con etiqueta en) |
| BFCL-v4 | 77,01% | 64,45% | 73,34% |
| AIME25 euskera | no disponible | 78,3% | 86,7% |
| MGSM euskera | no disponible | 85,2% | 89,2% |
| Belebele euskera | no disponible | 90,7% | 95,0% |
| AIME25 inglés | no disponible | 90–95% (con muestreo ajustado) | no disponible |
| Cumplimiento de idioma de razonamiento (GlotLID v4) | no disponible | no disponible | 96,3% euskera / 90,4% castellano |

Observaciones del autor: con muestreo por defecto (T=0,5, presence_penalty=0,0) entre el 35% y el 82% de las generaciones en los LoRA sufrían truncamiento por bucles de repetición en las etiquetas think (0% en el modelo base); con T=1,0, top_p=0,95, top_k=20 y presence_penalty=1,5 el problema se reduce drásticamente. Los checkpoints tempranos (`iter_0000490` y `iter_0000735`) superaron al de época completa (`iter_0001225`) en AIME25, GPQA y BFCL-v4, con cumplimiento ya saturado en el 95–98%.

## Requisitos de hardware

- Pesos completos en BF16: 248,9 GB de repositorio, lo que exige al menos 2×H100 80GB o 4×A100 80GB para caber con margen; el autor recomienda tensor-parallel-size 4.
- Configuración de referencia del autor: 1×8 H200 para entrenamiento; para inferencia, 4 GPUs de 80 GB es un punto de partida razonable con `--max-model-len 81920`.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, ni siquiera en cuantizaciones agresivas no publicadas) por el tamaño total de 122B parámetros; el coste de cómputo por token sí es contenido al tener ~10B activos.
- Adaptador LoRA de 3,71 GB: permite reutilizar una instalación local del modelo base sin descargar los 229 GiB de pesos fusionados.
- Despliegue recomendado: vLLM con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3` y `--mamba-ssm-cache-dtype float32`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Latxa-3-122B-A10B-reasoning-lang (este) | 122,6B | ~10B | ~80k en inferencia | no disponible | Control del idioma de razonamiento; visión; tool calling |
| HiTZ/Latxa-3-122B-A10B (base) | 122,6B | ~10B | ~80k | no disponible | Sin control de idioma de razonamiento; referencia de los benchmarks anteriores |
| Alternativas de la familia Qwen3.5 MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |
| Modelos MoE abiertos de escala similar (p. ej., familia Mixtral o DeepSeek) | no disponible | no disponible | no disponible | no disponible | No se dispone de cifras comparables en la información proporcionada |

La comparación cuantitativa solo es posible frente al modelo base, ya que la información proporcionada no incluye resultados de terceros medidos con la misma configuración.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base; el repositorio no incluye el campo de licencia.
- Riesgo de bucles de repetición en las etiquetas think si se usan parámetros de muestreo por defecto (T=0,5, presence_penalty=0,0); el autor documenta entre 35% y 82% de truncamientos en los LoRA con esa configuración.
- El ajuste de escala de LoRA a 0,625× es un compromiso: recupera GPQA y BFCL-v4 respecto al adaptador sin reescalar, pero sigue por debajo del modelo base en BFCL-v4 (73,34% frente a 77,01%) y ligeramente por debajo en GPQA (85,6% frente a 86,4%).
- El modelo está entrenado para tres idiomas (eu, es, en); el rendimiento fuera de ese conjunto no está evaluado y probablemente degrade.
- El razonamiento cruzado (pensar en un idioma y responder en otro) puede introducir inconsistencias terminológicas o de matices que no se detectan en métricas automáticas.
- Los benchmarks propios se han medido con una configuración de muestreo concreta y en un número reducido de ejecuciones; la varianza entre ejecuciones no se reporta de forma completa.
- Riesgo de alucinación inherente a los modelos generativos, agravado en dominios especializados y en euskera por menor volumen de datos de entrenamiento disponibles en esa lengua.
- El checkpoint publicado es un punto intermedio del barrido (`iter_0000490`), no el de época completa; quien lo sustituya por otro checkpoint debe revalidar el cumplimiento de idioma y la tasa de bucles.
- El uso de `--trust-remote-code` implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iker/Latxa-3-122B-A10B-reasoning-lang-r16-lr1e-4-490-s625
- Modelo base: https://huggingface.co/HiTZ/Latxa-3-122B-A10B
- Adaptador LoRA incluido en el repositorio: directorio `lora-adapter/` del mismo repo
- Resultados de búsqueda web: no se han encontrado enlaces técnicos relevantes (los resultados disponibles corresponden a un consultor energético, a páginas sobre el nombre propio Iker y al laboratorio IKER UMR5478 de estudios vascos, sin relación con el modelo).
