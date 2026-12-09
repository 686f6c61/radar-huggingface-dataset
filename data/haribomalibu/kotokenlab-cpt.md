# haribomalibu/kotokenlab-cpt

## Resumen

KoTokenLab-cpt es un conjunto de checkpoints de investigación publicados por el usuario haribomalibu (vinculado al repositorio GitHub jinsan02/kotokenlab) que documenta un experimento controlado de cirugía de tokenizer sobre Qwen2.5-0.5B. El objetivo no es ofrecer un modelo listo para producción, sino medir empíricamente si reemplazar 30.000 entradas del vocabulario original por tokens coreanos mejora la eficiencia de compresión y la calidad del modelado del coreano tras un entrenamiento continuado (CPT) sobre el mismo corpus.

El experimento compara dos ramas entrenadas con idénticos datos (168,5 MB de texto crudo): C0, con el vocabulario original de Qwen2.5, y T2b, con 30.000 slots sustituidos por tokens coreanos. La conclusión publicada es negativa para la hipótesis de partida: aunque la tokenización coreana se reduce un 30 %, el modelo T2b obtiene un BPB (bits per byte) de 1,461594 frente a 1,112956 de C0 en el conjunto Final Test coreano, es decir, un empeoramiento de +0,348637 con intervalo de confianza al 95 % de [+0,345985, +0,351245].

Se trata, por tanto, de material de referencia para investigadores interesados en tokenizer surgery, no de un modelo de chat ni de instrucciones. La model card lo declara explícitamente: los checkpoints no están ajustados por instrucciones y no están pensados para uso downstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B) |
| Parámetros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada (pesos publicados en safetensors) |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 5,0 GB (incluye cinco subcarpetas de checkpoints) |
| Subcarpetas incluidas | cpt_c0_qwen_ft_seed42, cpt_t2b_mean_ft_seed42, cpt_c0_qwen_main_seed42, cpt_t2b_mean_main_seed42, kot2b_v2_n30000_mean |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B, un transformer decoder-only denso de 0,5 mil millones de parámetros. Sobre esa base, el experimento aplica una cirugía de tokenizer: en la rama T2b se reemplazan 30.000 entradas del vocabulario por tokens coreanos, y las filas nuevas de la matriz de embeddings se inicializan como la media de los embeddings de los tokens componentes (mean initialization). El checkpoint kot2b_v2_n30000_mean captura precisamente ese estado inmediatamente posterior al reemplazo, antes de cualquier CPT.

Ambas ramas (C0 y T2b) se someten a continued pretraining sobre exactamente los mismos 168,5 MB de texto crudo, procedente de FineWeb-2 en coreano y de documentos paralelos inglés-código. El diseño experimental incluye dos configuraciones de tasa de aprendizaje: constante (carpetas *_ft_seed42, que constituyen la evaluación representativa del Final Test) y coseno (carpetas *_main_seed42, primer experimento principal). Se realizaron además experimentos auxiliares de repetición de semillas, WSD, warm-start y comparación de inicializaciones, cuyos 21 checkpoints adicionales se alojan en haribomalibu/kotokenlab-cpt-archive. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva básica, heredada de la arquitectura Qwen2.5-0.5B.
- Modelado de lenguaje sobre coreano e inglés, orientado a la medición de BPB, no a tareas generativas.
- Tokenización coreana optimizada en la rama T2b (30 % menos tokens para texto coreano según la model card).
- No dispone de ajuste por instrucciones ni de modo de razonamiento explícito.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada a coreano e inglés según los metadatos.

## Casos de uso

- Investigación en tokenizer surgery: reproducir el pipeline completo (reemplazo de vocabulario, inicialización por media de embeddings y CPT) para validar o refutar los hallazgos en otros idiomas o tamaños de modelo.
- Estudio de eficiencia de compresión: comparar el BPB de C0 y T2b sobre corpus coreanos propios para medir el impacto real de la sustitución de vocabulario en la relación tokens/bytes.
- Análisis de inicialización de embeddings: usar kot2b_v2_n30000_mean como punto de partida para probar estrategias alternativas de inicialización de filas nuevas antes del CPT.
- Reproducibilidad de experimentos: los checkpoints con semilla fija (seed 42) y el MANIFEST.tsv con sha256 permiten replicar exactamente las condiciones del estudio y auditar la integridad de los pesos.
- Docencia y formación: ilustrar en cursos de NLP el efecto de la tokenización en el rendimiento de modelos pequeños con un caso empírico documentado y con intervalos de confianza publicados.
- Línea base para escalado: emplear C0 y T2b como referencia contra la que comparar experimentos con modelos de mayor tamaño, dado que los autores señalan que no han verificado si el resultado se mantiene al escalar.
- Auditoría de tokenizers coreanos: comparar el tokenizer kot2b_v2_n30000 con el vocabulario original de Qwen2.5 en tareas de conteo de tokens y cobertura léxica.

## Benchmarks y rendimiento

Los únicos datos publicados son de BPB (bits per byte) sobre el Final Test coreano, con 5.067 documentos:

| Conjunto | Documentos | BPB (C0) | BPB (T2b) | d = T2b − C0 | IC 95 % por documento |
|---|---:|---:|---:|---:|---|
| Final Test (coreano) | 5.067 | 1,112956 | 1,461594 | +0,348637 | [+0,345985, +0,351245] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los 0,5 mil millones de parámetros, más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,5-0,7 GB; en 4 bits, alrededor de 0,3-0,5 GB (estimaciones teóricas, no verificadas en la información disponible).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o más de VRAM es suficiente; los autores realizaron el entrenamiento en una única RTX 5070 Ti de 16 GB.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: transformers (método documentado en la model card con AutoModelForCausalLM y subfolder); vLLM, llama.cpp, Ollama y TGI no están documentados para estos checkpoints en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoTokenLab-cpt (T2b/C0) | 0,5 B | no disponible | CPT con cirugía de tokenizer coreano | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5 B | 32.768 tokens (según documentación pública de Qwen) | Modelo base multilingüe | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens (según documentación pública de Qwen) | Ajustado por instrucciones | Apache-2.0 | Hugging Face |

La comparación relevante es contra el propio modelo base: KoTokenLab-cpt no supera a Qwen2.5-0.5B en modelado de coreano según sus propios resultados (BPB peor en +0,348637), y carece de ajuste por instrucciones, por lo que no es intercambiable con Qwen2.5-0.5B-Instruct en aplicaciones conversacionales.

## Limitaciones y advertencias

- Los checkpoints no están ajustados por instrucciones y la model card indica explícitamente que no están pensados para uso downstream.
- El resultado principal es negativo: la sustitución de vocabulario empeora el BPB coreano en +0,348637 pese a reducir un 30 % el número de tokens.
- El experimento se limita a un modelo de 0,5 B, 168,5 MB de texto y una única RTX 5070 Ti de 16 GB; no se ha verificado si el resultado se mantiene al escalar.
- El Final Test se evaluó con un único checkpoint por rama (seed 42); la variabilidad entre semillas se midió por separado en dev.
- Los datos de entrenamiento (FineWeb-2 coreano y documentos paralelos inglés-código) no se incluyen en el repositorio, lo que limita la reproducción completa.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-0.5B y de FineWeb-2 hereda los sesgos de ambos.
- Riesgo de alucinación inherente a un modelo de 0,5 B sin ajuste por instrucciones; no apto para producción conversacional.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza de investigación y la falta de ajuste desaconsejan cualquier despliegue productivo.
- El repositorio ocupa 5,0 GB por incluir cinco checkpoints; conviene descargar solo la subcarpeta necesaria mediante el parámetro subfolder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haribomalibu/kotokenlab-cpt
- Checkpoints auxiliares: https://huggingface.co/haribomalibu/kotokenlab-cpt-archive
- Tokenizers del proyecto: https://huggingface.co/haribomalibu/kotokenlab-tokenizers
- Repositorio de código y informe: https://github.com/jinsan02/kotokenlab (etiqueta p3-closed)
- Tabla del Final Test: https://github.com/jinsan02/kotokenlab/blob/main/reports/tables/heldout.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
