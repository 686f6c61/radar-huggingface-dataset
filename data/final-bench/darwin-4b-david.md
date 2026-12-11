# FINAL-Bench/Darwin-4B-David

## Resumen

Darwin-4B-David es un modelo de lenguaje publicado por FINAL-Bench bajo licencia Apache 2.0, presentado como el primer modelo de segunda generación de la familia Darwin. Se construye mediante fusión evolutiva recursiva: parte del modelo base Gemma 4 E4B (arquitectura `gemma4`, densa, ~4,5B parámetros declarados) y aplica dos rondas de cruce, la primera con una destilación de Claude sobre el modelo original (Darwin-4B-Opus) y la segunda con el modelo DECKARD-Expresso-Universe de DavidAU como progenitor materno. El resultado es un modelo denso orientado a razonamiento y modo thinking, con contexto declarado de 128K tokens y soporte declarado de 140+ idiomas.

La relevancia del modelo reside en su propuesta metodológica: aplicar el motor Darwin V6 de fusión guiada por MRI (dare-ties) de forma recursiva, de manera que un modelo ya evolucionado vuelve a fusionarse con otro linaje. El autor declara una mejora de +26,4 puntos porcentuales en GPQA Diamond respecto al Gemma 4 E4B original (58,6% a 85,0%), lo que sitúa a un modelo de ~4,5B en territorio de razonamiento de modelos mucho mayores. No obstante, el dato de GPQA procede del propio autor y figura como no verificado en el model-index.

El repositorio contiene pesos en safetensors con 7.996.156.490 parámetros reales según el recuento del archivo de pesos (unos 8B efectivos, por encima de los 4,5B declarados en la model card), lo que probablemente refleja el empaquetado de los tensores fusionados. El pipeline declarado es `text-generation`, aunque las etiquetas incluyen `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Gemma 4 (tag `gemma4`), con modo thinking |
| Parametros totales | 7.996.156.490 según safetensors; 4,5B declarados en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (declarado) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en BF16; existen builds GGUF en la familia Darwin, no confirmados para esta variante) |
| Idiomas soportados | Ingles, coreano, japones, chino y multilingue (140+ idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Gemma 4 E4B, con modo thinking y una ventana de contexto declarada de 128K tokens. No se trata de un modelo entrenado desde cero, sino de una fusión de pesos: el motor Darwin V6 combina los tensores del modelo progenitor (Darwin-4B-Opus, a su vez una evolución del Gemma 4 E4B con destilación de Claude) con los del modelo DECKARD-Expresso-Universe de DavidAU. La técnica de fusión declarada es dare-ties con guiado por MRI, un método de selección y poda de parámetros durante la combinación de checkpoints.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores a la fusión. Tampoco se especifican innovaciones de inferencia como decodificación especulativa o atención lineal. La única innovación técnica documentada es el propio proceso de evolución recursiva ("evolution of evolution"), que aplica la fusión sobre un modelo ya fusionado en lugar de sobre el modelo base original.

## Capacidades

- Generacion de texto y conversacion multi-turno con modo thinking (etiquetas think) para razonamiento explicito.
- Razonamiento de nivel avanzado: el autor declara 85,0% en GPQA Diamond, un benchmark de preguntas de posgrado en fisica, quimica y biologia.
- Capacidades multimodales potenciales: las etiquetas del repositorio incluyen `image-text-to-text`, aunque la model card no detalla el soporte de vision.
- Multilingue: ingles, coreano, japones, chino y 140+ idiomas declarados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: modo thinking, herencia de la familia Gemma 4.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede emplearse para resolver preguntas de nivel posgrado en fisica, quimica y biologia, dado su rendimiento declarado en GPQA Diamond, con el modo thinking activado para exponer la cadena de razonamiento.
- Analisis de documentos largos: con 128K tokens de contexto, resulta adecuado para resumir y extraer informacion de informes extensos, contratos o articulos academicos en una sola pasada.
- Atencion al cliente multilingue: el soporte declarado de 140+ idiomas permite desplegar un unico modelo para conversaciones de soporte en ingles, coreano, japones y chino sin cambiar de checkpoint.
- Generacion de codigo y explicaciones tecnicas: util en asistentes de desarrollo que requieran explicar decisiones de diseno o depurar errores, aunque el soporte de tool calling no esta confirmado.
- Investigacion sobre fusion de modelos: sirve como caso de estudio reproducible para quienes estudian tecnicas dare-ties y evolucion recursiva de checkpoints, al estar los pesos y la licencia disponibles.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo denso de ~4,5B declarados, puede ejecutarse en una sola GPU de consumo, lo que facilita iteracion en laboratorios sin acceso a clusters.
- Educacion y tutoria: el modo thinking permite mostrar pasos intermedios en la resolucion de problemas de matematicas y ciencias, util en plataformas de aprendizaje.

## Benchmarks y rendimiento

| Benchmark | Darwin-4B-David | Gemma 4 E4B (Gen 0) | Verificado |
|---|---|---|---|
| GPQA Diamond (accuracy) | 85,0% | 58,6% | No (dato del autor) |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato procedente del model-index es GPQA Diamond, marcado como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB para los 8B parametros reales del checkpoint (el repositorio ocupa 16,0 GB).
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB (estimaciones a partir del recuento de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40GB o H100 para BF16 con contexto completo de 128K; RTX 4090 (24 GB) para BF16 con contexto reducido o cuantizacion; RTX 3090/4080 para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion y en RTX 3060 12GB con cuantizacion de 4 bits y contexto moderado.
- Opciones de despliegue: transformers de forma nativa; vLLM y TGI previsiblemente compatibles al ser un transformer denso estandar, aunque no confirmado; llama.cpp/Ollama requeririan conversion a GGUF, no publicada para esta variante.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-4B-David | 4,5B declarados / ~8B reales | 128K | 85,0% (autor) | Apache 2.0 | Hugging Face |
| Gemma 4 E4B (base) | 4,5B | 128K | 58,6% | Apache 2.0 | Hugging Face |
| Darwin-4B-Opus (Gen 1) | 4,5B | 128K | No disponible | Apache 2.0 | Hugging Face |
| Darwin-35B-ZTC-ColdWeight | 35B | No disponible | 88,89% | No disponible | Hugging Face |

La comparativa se limita a la propia familia Darwin y al modelo base, ya que no se dispone de datos de benchmarks de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- El dato de GPQA Diamond (85,0%) procede del autor y figura como no verificado; no debe tratarse como resultado independiente.
- Existe una discrepancia entre los 4,5B declarados en la model card y los 7.996.156.490 parametros del archivo safetensors; conviene verificar el recuento real antes de planificar el despliegue.
- La model card no documenta el dataset de entrenamiento, el volumen de tokens ni las fases de alineacion, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- El modelo es una fusion de pesos sin entrenamiento posterior documentado; el rendimiento en tareas fuera de GPQA puede degradarse respecto al modelo base.
- El soporte de tool calling, agentes y vision no esta confirmado, pese a las etiquetas del repositorio.
- Aunque la licencia es Apache 2.0, los pesos derivan de Gemma 4 y de DECKARD; conviene revisar las condiciones de los modelos progenitores antes de un uso comercial.
- No hay informacion sobre sesgos conocidos ni sobre comportamiento en idiomas distintos de los declarados.
- El numero de descargas (170) y likes (64) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-4B-David
- Modelo Gen 1: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Modelo Gen 3: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Paper DARE (arxiv:2311.03099): https://arxiv.org/abs/2311.03099
- Paper arxiv:2510.13940: https://arxiv.org/abs/2510.13940
- Paper arxiv:2605.14386: https://arxiv.org/abs/2605.14386
