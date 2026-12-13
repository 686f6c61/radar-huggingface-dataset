# Harisundar/inkling-2-mini-sgs-arc

## Resumen

Inkling-2-Mini SGS-ARC es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Harisundar (HARISUNDARRAJENDRAN) en el marco de la competición White Circle Halo. El adaptador está diseñado específicamente para tareas de razonamiento abstracto del benchmark ARC-AGI-2 (Abstraction and Reasoning Corpus), en concreto para la variante ConceptARC-80. Su objetivo es mejorar la capacidad del modelo base para resolver puzles de inducción de conceptos a partir de pocos ejemplos.

El adaptador tiene rango y alpha 64 aplicados sobre 120 proyecciones de atención del modelo base, y se distribuye como pesos PEFT en formato safetensors con un tamaño de repositorio de 0,1 GB. Requiere obligatoriamente el modelo base Inkling-2-Mini para funcionar, ya que no es un modelo autónomo sino un conjunto de pesos diferenciales.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino especializado en razonamiento abstracto con métricas concretas: según la model card, el adaptador eleva el pass@2 en ConceptARC-80 del 36,53 % al 56,67 % y el exacto estricto del 33,75 % al 46,67 %, con una reducción de la truncación de razonamiento del 68,54 % al 45,31 %. No obstante, también muestra regresiones en otras configuraciones de evaluación, lo que lo convierte en un caso de estudio útil sobre los compromisos del ajuste fino especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer Inkling-2-Mini; rango y alpha 64 en 120 proyecciones de atención |
| Parametros totales | no disponible (adaptador de 0,1 GB; depende del modelo base) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base Inkling-2-Mini); en evaluación se usan 4.096 tokens y configuraciones de 32k y 64k |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base |

## Arquitectura y entrenamiento

El adaptador se construye sobre Inkling-2-Mini mediante PEFT con LoRA de rango y alpha 64 aplicado a 120 proyecciones de atención. Según la model card, White Circle Halo 1.3.0 entrenó cuatro LoRAs de atención: un primer par con supervisión concisa y un segundo par con auto-destilación usando una solución de referencia en la rama del profesor. La actualización empaquetada combina los pesos como 0,35 × P5 + 0,35 × P6 + R2 + 1,5 × R3.

El proceso de entrenamiento se reproduce mediante el wrapper `scripts/data/train_sgs_arc.py`, que verifica hashes de entrada y recuentos retenidos antes de invocar los entrenadores de Halo. Las cuatro recetas residen en `configs/sgs_arc/`. Una candidata cuádruple de Sprint v5 falló la validación y quedó excluida. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades

- Razonamiento abstracto sobre tareas ARC-AGI-2, en particular la variante ConceptARC-80 y su extensión ConceptARC-160.
- Inducción de conceptos a partir de pocos ejemplos (few-shot concept induction).
- Generación de soluciones en modo programa (program mode) con selección informada por C80.
- Razonamiento multi-paso con presupuestos de tokens configurables (4.096 tokens en la comparativa Sprint v5.1).
- Decodificación directa larga (long direct decoding) en ventanas de 32k y 64k, aunque con regresiones documentadas.
- Reproducción con archive replay y muestreo múltiple (cuatro muestras por tarea en la evaluación reportada).
- No se documentan en la información disponible capacidades de tool calling, function calling, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Evaluación de razonamiento abstracto en investigación: el adaptador sirve para medir la mejora en ConceptARC-80 con pass@2 y exacto estricto, usando el script de evaluación con vLLM y semillas fijas (42, 101, 202) para reproducibilidad.
- Estudio de compromisos del ajuste fino: permite analizar cómo un adaptador especializado mejora una métrica (ConceptARC-80) mientras degrada otras (Eval-120 high 32k de 9,17 % a 6,67 %), útil para diseñar estrategias de regularización.
- Benchmarking de decodificación especulativa y modos de esfuerzo: el adaptador se evalúa con modos low effort, high 32k y xhigh 64k, lo que permite comparar configuraciones de inferencia bajo un mismo modelo.
- Reproducción de experimentos de competición: el wrapper de entrenamiento y las recetas en `configs/sgs_arc/` permiten replicar el pipeline completo con verificación de hashes.
- Análisis de truncación de razonamiento: la reducción de truncación del 68,54 % al 45,31 % lo hace útil para estudiar la estabilidad de cadenas de razonamiento largas en modelos pequeños.
- Selección informada de candidatos: el adaptador incorpora selección basada en C80, aplicable a pipelines de generación de múltiples candidatos y reranking en tareas de razonamiento.

## Benchmarks y rendimiento

Datos reportados en la model card (una H200, vLLM 0.35.0rc1.dev869+g1b13e120a, semillas 42, 101 y 202, modo programa, low effort, cuatro muestras, 4.096 tokens):

| Metrica | Base Inkling-2-Mini | Adaptador SGS-ARC |
|---|---|---|
| ConceptARC-80 pass@2 | 36,53 % | 56,67 % |
| ConceptARC-80 exacto estricto | 33,75 % | 46,67 % |
| Truncacion de razonamiento | 68,54 % | 45,31 % |
| Eval-120 high 32k | 9,17 % | 6,67 % |
| Eval-40 xhigh 64k | 31,25 % | 25,00 % |
| Eval-120 R3 (recuperacion) | 12,083 % | 13,333 % (presupuestos desiguales) |
| val_100 (archive replay + inferencia extra) | no disponible | 71 % (desde 66 %) |

Nota: los resultados de recuperación en val_100 y Eval-120 no forman parte del cómputo de C80. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,1 GB, pero requiere cargar el modelo base Inkling-2-Mini completo, cuyo tamaño no se especifica en la información disponible.
- GPU recomendadas: la evaluación oficial se realizó en una NVIDIA H200; también se menciona vLLM como motor de inferencia.
- GPU de consumo: no disponible; no se documenta si el modelo base cabe en GPU consumer como RTX 4090.
- Opciones de despliegue: vLLM 0.35.0rc1.dev869+g1b13e120a (recomendado); se menciona un fallback con Transformers que puede diferir en velocidad y muestreo. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini SGS-ARC (este) | Adaptador LoRA r64 sobre Inkling-2-Mini | no disponible | ARC-AGI-2 / ConceptARC | Apache 2.0 | Hugging Face (4 descargas) |
| Inkling-2-Mini (base) | no disponible | no disponible | Modelo generalista de razonamiento | no disponible | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | ARC-AGI-2 | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos comparables de la misma categoría para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- El adaptador no es autónomo: requiere el modelo base thinkingmachines/Inkling-2-Mini para funcionar.
- Regresión documentada en decodificación directa larga: Eval-120 high 32k baja de 9,17 % a 6,67 % y Eval-40 xhigh 64k de 31,25 % a 25,00 %.
- Los resultados de recuperación en val_100 (71 %) y Eval-120 (13,333 %) usan presupuestos desiguales y archive replay con inferencia extra, por lo que no son directamente comparables con C80.
- C80 informó la selección y solapa con ConceptARC-160, lo que puede introducir sesgo de selección en las métricas reportadas.
- La truncación de razonamiento sigue siendo del 45,31 %, lo que indica que casi la mitad de las cadenas de razonamiento se truncan en la configuración evaluada.
- El fallback con Transformers puede diferir en velocidad y muestreo respecto a vLLM, lo que afecta a la reproducibilidad.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al depender del modelo base deben respetarse las condiciones de licencia de Inkling-2-Mini.
- Modelo con muy baja adopción (4 descargas, 0 likes) y sin validación independiente más allá de la reportada por el autor.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Harisundar/inkling-2-mini-sgs-arc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup: https://huggingface.co/spaces/Harisundar/inkling-sgs-arc
- Codigo: https://github.com/HARISUNDARRAJENDRAN/halo/tree/ft-inkling-sgs-arc
- Dataset de entrenamiento: https://huggingface.co/datasets/Harisundar/inkling-sgs-arc-dataset
- Dataset de evaluacion: https://huggingface.co/datasets/Harisundar/inkling-sgs-arc-eval
