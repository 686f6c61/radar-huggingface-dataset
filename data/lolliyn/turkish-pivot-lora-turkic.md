# lolliyn/turkish-pivot-lora-turkic

## Resumen

`lolliyn/turkish-pivot-lora-turkic` es un repositorio de adaptadores LoRA (rango r=16) entrenados sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientados a transferencia cross-lingual hacia seis lenguas túrquicas de bajos recursos: azerbaiyano (az), turcomano (tk), uzbeko (uz), kazajo (kk), kirguís (ky) y tártaro (tt), incluyendo variantes transliteradas de cirílico a latino (kk_latn, ky_latn, tt_latn). El autor es lolliyn y el repositorio se publica bajo licencia Apache 2.0.

El problema que aborda es el de la transferencia cross-lingual cuando no existe un pivot lingüísticamente cercano de altos recursos: en lugar de usar inglés como lengua pivote, el trabajo evalúa turco como pivote para lenguas túrquicas de bajos recursos. El repositorio incluye adaptadores de tarea para SIB-200 (clasificación de tópicos), Belebele (comprensión lectora) y WikiANN (reconocimiento de entidades nombradas), además de adaptadores de modelo causal de lengua objetivo entrenados sobre FLORES-200 dev. La relevancia actual radica en que demuestra empíricamente que el pivote turco supera al inglés en tareas lingüísticamente exigentes, con ganancias notables en NER y comprensión lectora, y que el merging lineal de adaptadores de tarea y de lengua aporta mejoras adicionales en variantes transliteradas.

El repositorio ocupa 0,3 GB y se distribuye en formato PEFT/safetensors, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptadores LoRA r=16; el modelo base tiene 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Lenguas túrquicas objetivo: az, tk, uz, kk, ky, tt, y variantes kk_latn, ky_latn, tt_latn; pivote: turco (tr) y comparativa con inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino un conjunto de adaptadores LoRA de rango r=16 acoplados al modelo base Qwen/Qwen2.5-1.5B-Instruct. Se organizan en dos familias: adaptadores de tarea (SIB-200, Belebele y WikiANN, cada uno en variante de pivote turco `tr` y de pivote inglés `en`, semilla 42) y adaptadores de modelo causal de lengua objetivo (`lang_{az,tk,uz,kk,kk_latn,ky,ky_latn,tt,tt_latn}_r16`), estos últimos entrenados sobre el split `dev` de FLORES-200. La innovación técnica destacable es el merging lineal ponderado de adaptadores: la combinación `0.8 task + 0.2 lang` con `combination_type="linear"` produce ganancias de hasta +5,24 F1 en `ky_latn` sobre SIB-200.

La evaluación se realizó con un diseño pareado de 3 semillas sobre las lenguas objetivo originales, comparando el pivote turco (TR-LoRA, condición B3) frente al pivote inglés (EN-LoRA, condición B2) con pruebas t pareadas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de tópicos multilingüe mediante el adaptador SIB-200 (macro-F1).
- Comprensión lectora multilingüe mediante el adaptador Belebele (accuracy).
- Reconocimiento de entidades nombradas (NER) mediante el adaptador WikiANN (entity-F1).
- Modelado de lenguaje causal en lenguas túrquicas de bajos recursos mediante los adaptadores `lang_*`, entrenados sobre FLORES-200 dev.
- Transferencia cross-lingual con turco como lengua pivote, explícitamente comparada frente a inglés como pivote.
- Merging de adaptadores LoRA (combinación lineal ponderada de adaptadores de tarea y de lengua) para mejorar el rendimiento en lenguas objetivo.
- Soporte de variantes transliteradas de cirílico a latino (kk_latn, ky_latn, tt_latn).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Reconocimiento de entidades nombradas en lenguas túrquicas de bajos recursos: cargar el adaptador `wikiann_tr_r16_seed42` sobre Qwen2.5-1.5B-Instruct y aplicar el merging con el adaptador de lengua objetivo (`lang_kk_r16`, etc.) para extraer entidades en kazajo, kirguís o tártaro, donde el pivote turco logra 42,57% de entity-F1 frente a 31,54% con pivote inglés.
- Comprensión lectora multilingüe en entornos educativos o de QA: usar el adaptador `belebele_tr_r16_seed42` para responder preguntas sobre pasajes en azerbaiyano, uzbeko o turcomano, aprovechando la ventaja del pivote turco (+4,58 puntos de accuracy sobre el pivote inglés).
- Clasificación temática de contenidos en lenguas túrquicas: emplear el adaptador `sib200_tr_r16_seed42` para etiquetar noticias o documentos por tópico, con especial ventaja en las variantes transliteradas kk_latn, ky_latn y tt_latn tras el merging lineal.
- Investigación en transferencia cross-lingual: reproducir el diseño pareado de 3 semillas para comparar pivotes lingüísticos (turco frente a inglés) en tareas de NLU sobre lenguas de bajos recursos, usando los adaptadores publicados como línea base.
- Modelado de lenguaje y generación de texto en lenguas túrquicas de bajos recursos: cargar los adaptadores `lang_*` (entrenados en FLORES-200 dev) para tareas de continuación de texto o traducción asistida en kazajo, kirguís, tártaro y sus variantes latinas.
- Desarrollo de pipelines de adaptadores PEFT reutilizables: integrar los adaptadores en flujos con la librería `peft` y `transformers` para experimentar con combinaciones ponderadas de adaptadores de tarea y de lengua sin reentrenar el modelo base.
- Evaluación comparativa de estrategias de merging de LoRA: usar el repositorio como banco de pruebas para medir el efecto de distintas ponderaciones (por ejemplo 0,8/0,2) en el rendimiento downstream sobre lenguas de bajos recursos.

## Benchmarks y rendimiento

Evaluación pareada de 3 semillas sobre las lenguas objetivo originales:

| Tarea | Metrica | TR-LoRA (B3) | EN-LoRA (B2) | Diferencia (TR - EN) | p-valor (t-test pareado) |
|---|---|---|---|---|---|
| SIB-200 (clasificación de tópicos) | Macro-F1 | 64,63% | 66,76% | -2,12% | 0,0005 |
| Belebele (comprensión lectora) | Accuracy | 28,62% | 24,04% | +4,58% | 0,0030 |
| WikiANN (NER) | Entity-F1 | 42,57% | 31,54% | +11,03% | < 0,0001 |

Resultados adicionales reportados: en SIB-200, el pivote turco supera al inglés en todas las lenguas objetivo transliteradas de cirílico a latino (kk_latn, ky_latn, tt_latn), y el merging lineal `0,8 task + 0,2 lang` produce hasta +5,24 F1 de ganancia en `ky_latn`. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparativas numéricas frente a otros modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB de pesos, más overhead de activaciones y del adaptador LoRA (el repositorio completo ocupa 0,3 GB).
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo base, cabría en GPU consumer de gama media-alta.
- Cabe en GPU consumer: no confirmado explícitamente en la información proporcionada.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `peft` (`PeftModel`, `load_adapter`, `add_weighted_adapter`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas numéricas frente a otros adaptadores o modelos de la misma categoría. La única comparación interna documentada es entre el pivote turco (TR-LoRA) y el pivote inglés (EN-LoRA) sobre el mismo modelo base Qwen/Qwen2.5-1.5B-Instruct, cuyos resultados se recogen en la sección de benchmarks. Para alternativas externas de adaptadores cross-lingual sobre Qwen2.5 o para modelos de 1,5B orientados a lenguas túrquicas: no disponible.

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA, no un modelo completo: su uso exige cargar Qwen/Qwen2.5-1.5B-Instruct y la librería `peft`.
- En SIB-200 el pivote turco rinde peor que el inglés (-2,12 macro-F1, p=0,0005); la ventaja del pivote turco no es universal y depende de la tarea.
- Los resultados de Belebele son bajos en términos absolutos (28,62% de accuracy con pivote turco), lo que limita su uso directo en producción para comprensión lectora.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto o idioma en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales del autor.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- Los adaptadores de lengua se entrenaron sobre FLORES-200 dev, por lo que su dominio de aplicación está acotado a ese tipo de datos.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lolliyn/turkish-pivot-lora-turkic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
