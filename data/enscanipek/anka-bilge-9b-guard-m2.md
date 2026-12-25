# enscanipek/ANKA-Bilge-9B-Guard-M2

## Resumen

ANKA-Bilge-9B-Guard-M2 es un adaptador LoRA de investigación sobre el modelo base Bilge-9B (identificado en los tags como familia Qwen3) desarrollado por el usuario enscanipek. Forma parte de un estudio experimental sobre mitigación del colapso de modelos (*model collapse*) en entrenamiento recursivo: cuando un modelo se entrena sucesivamente con datos generados por sí mismo, la calidad de la distribución se degrada generación tras generación. Guard M2 es la segunda generación del brazo "Guard", que introduce una penalización de divergencia KL hacia un profesor fijo (M0) junto con la pérdida de entropía cruzada estándar.

El adaptador sirve para continuar texto en turco sobre documentos de Wiki-40B, no como modelo conversacional. Su relevancia radica en que, tras dos generaciones de entrenamiento recursivo, mantiene una perplejidad de 27,73 frente a los 68,36 del brazo "Collapse" equivalente, una diferencia del 59 % que sugiere que la regularización KL ralentiza de forma medible la degradación.

El repositorio contiene solo los pesos del adaptador (180,06 MiB en safetensors FP32, 504 tensores, 47.185.920 parámetros entrenables). Requiere cargar primero el modelo base gated Bilge-9B en FP16 y aplicar sobre él el adaptador M0 como referencia antes de adjuntar este estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, 36 capas) con adaptador LoRA; modelo base Bilge-9B |
| Parametros totales | 47.185.920 parámetros LoRA entrenables (tamaño total del modelo base no disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (prefijo de 48 tokens y hasta 128 tokens objetivo durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenamiento en FP16 base + FP32 LoRA) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (otra) |
| Formato de pesos | safetensors (adapter_model.safetensors, FP32), config PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica como LoRA de rango 16, alpha 32 y dropout 0 sobre las proyecciones q, k, v, o, gate, up y down de las 36 capas del modelo base Bilge-9B, lo que suma 47.185.920 parámetros entrenables. El modelo base se identifica en los tags del repositorio como perteneciente a la familia Qwen3, aunque la model card no detalla su configuración interna (número total de parámetros, cabezas, contexto máximo). El entrenamiento se realizó con dos Tesla T4 en FP16 para el base y FP32 para los pesos LoRA, con AdamW (weight decay 0,01, clipping de gradiente 1,0), 512 actualizaciones, batch 16, microbatch 2 y semilla 2204.

El procedimiento experimental parte de M0 (adaptador de referencia sobre texto humano, Wiki-40B en turco). Los documentos humanos solo aportan el prefijo; los objetivos de entrenamiento son continuaciones sintéticas generadas por la generación anterior del mismo brazo. En Guard, la función de pérdida combina entropía cruzada con divergencia KL directa frente al profesor M0 fijo a temperatura 1 (KL ponderada 0,25, normalizada sobre el total de tokens objetivo válidos). Se puntuaron 1.048.576 tokens objetivo y 131.072 tokens evaluados por el profesor. El muestreo sintético usó temperatura 0,8, top-p 0,9 y sin penalización de repetición. La tasa de aprendizaje empleada fue 5×10⁻⁵, inferior a la del brazo Collapse, por lo que la comparación no aísla el efecto de la KL.

## Capacidades

- Continuación de texto en turco sobre prefijos de 48 tokens, generando hasta 128 tokens objetivo por ejemplo.
- Entrenamiento recursivo estabilizado mediante destilación con divergencia KL hacia un profesor fijo (M0).
- Investigación de la dinámica de colapso de modelos en cadenas de generaciones auto-generadas.
- Soporte PEFT/LoRA: el adaptador se carga sobre el modelo base fusionado con M0 y no puede aplicarse directamente sobre Bilge-9B sin adaptar.
- Evaluación de perplejidad y NLL reproducida con el panel compartido de 1.024 documentos turcos.
- No ofrece capacidades conversacionales, ni tool calling, ni razonamiento multi-paso, ni agentes: la model card indica explícitamente que no es un modelo de chat.

## Casos de uso

- **Investigación sobre colapso de modelos:** usar Guard M2 como segunda generación de un brazo experimental con regularización KL y comparar su perplejidad (27,73) frente al brazo sin KL (68,36) sobre el mismo panel turco de validación.
- **Reproducción de experimentos de destilación recursiva:** cargar M0, cargar Guard M1, generar D2 con M1 y entrenar Guard M2 con la combinación de pérdidas publicada (CE + KL ponderada 0,25), usando la librería `anka-guard` 0.1.1.
- **Estudio de la interacción entre tasa de aprendizaje y estabilidad recursiva:** Guard M2 emplea una LR diez veces menor que el brazo Collapse, por lo que sirve para diseñar ablaciones que separen el efecto de la LR del efecto de la term KL.
- **Evaluación lingüística en turco:** el panel de validación de 1.024 documentos de Wiki-40B turco permite medir NLL y perplejidad de forma comparable entre adaptadores de la misma familia de base.
- **Docencia sobre PEFT y LoRA:** el repositorio incluye `adapter_config.json`, hashes de ficheros y un script de carga (`load_anka.py`) que ilustran el flujo completo de fusionar el base, cargar un adaptador y encadenar estudiantes.
- **Referencia metodológica para auditoría de datasets sintéticos:** documenta explícitamente cuántos tokens objetivo y cuántos tokens evaluados por el profesor se usaron (1.048.576 y 131.072), útil como plantilla de trazabilidad en trabajos con datos auto-generados.

## Benchmarks y rendimiento

Resultados de validación sobre el mismo panel turco de 1.024 documentos (175 tokens objetivo por documento):

| Checkpoint | NLL medio | Perplejidad | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 de Collapse M1 |
| **Guard M2** | **3,3224** | **27,73** | **D2 de Guard M1** |
| Collapse M3 | 5,3306 | 206,56 | D3 de Collapse M2 |
| Guard M3 | 3,3645 | 28,92 | D3 de Guard M2 |

Diferencia comparada prescrita (Guard M3 frente a Collapse M3, el análisis formal recae en M3): −1,96605 nats por token objetivo con intervalo de confianza pareado al 95 % de [−1,99725, −1,93422]; la perplejidad de Guard es un 86,00 % menor (IC 95 % [85,55 %, 86,43 %]). Para M2 la mejora observada es 68,36 → 27,73, sin intervalo publicado en la model card.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- **GPU de entrenamiento original:** dos Tesla T4 con el base en FP16 y el LoRA en FP32, PyTorch 2.11.0 con CUDA 13.0.
- **VRAM para inferencia:** no disponible en la model card; el peso del adaptador es de 180,06 MiB, pero requiere cargar en memoria el modelo base Bilge-9B fusionado con M0 (tamaño de pesos totales del base no disponible).
- **GPU recomendadas:** no especificadas; el entrenamiento usó T4, lo que implica que el base cabe en 16 GB por tarjeta en FP16.
- **Consumer GPU:** no disponible para el base completo; el adaptador por sí solo (180 MiB) sí cabe en cualquier GPU, pero no es funcional sin el base.
- **Opciones de despliegue:** la carga oficial es mediante PEFT con el script `load_anka.py`, requiriendo token gated de Hugging Face para el base. No se documenta ni vLLM, ni llama.cpp, ni Ollama, ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros LoRA | Perplejidad (mismo panel) | Objetivos | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ANKA-Bilge-9B-Guard-M2 | 47.185.920 | 27,73 | D2 de Guard M1 | bilge-community-1.0 | Público |
| ANKA-Bilge-9B-Collapse-M2 | no disponible | 68,36 | D2 de Collapse M1 | bilge-community-1.0 | Público |
| ANKA-Bilge-9B-Guard-M1 | no disponible | 23,20 | D1 compartido | bilge-community-1.0 | Público |
| ANKA-Bilge-9B-M0 (referencia) | no disponible | 18,90 | Texto humano | bilge-community-1.0 | Público |

No se han encontrado en la información disponible modelos externos de la misma categoría (adaptadores de investigación sobre colapso recursivo) para comparar.

## Limitaciones y advertencias

- **No es un modelo conversacional:** la model card indica explícitamente que solo sirve para continuar texto en turco; no hay chat template ni capacidades de instrucción.
- **Carga dependiente del base:** el adaptador requiere fusionar Reference M0 sobre Bilge-9B en FP16 antes de aplicar únicamente este estudiante. Aplicarlo sobre un base sin adaptar o apilar varios estudiantes cambia el experimento.
- **Revisión R1:** la model card advierte de que R1 corrija un error de decodificación de texto en un run anterior de Bilge; es obligatorio usar solo artefactos R1 en conjunto. Las revisiones previas describen una representación de entrada distinta.
- **Base gated:** el modelo base Bilge-9B está restringido y exige token de lectura y aceptación de términos oficiales.
- **Idioma:** solo turco. Sin cobertura documentada de castellano, inglés u otros idiomas.
- **Cuantización:** no se publican recetas de cuantización, y el adaptador es FP32; no hay garantía de que GGUF o AWQ funcionen sin pruebas adicionales.
- **Comparación no completamente aislada:** Guard incorpora una tasa de aprendizaje inferior a Collapse, por lo que la mejora de perplejidad no puede atribuirse únicamente a la KL.
- **Riesgo de alucinación:** no evaluado; el panel de evaluación es de continuación sobre documentos turcos, no de factualidad.
- **Licencia `bilge-community-1.0`:** es una licencia no estándar; conviene revisar el fichero LICENSE antes de uso comercial o redistribución.
- **Reproducción completa:** requiere descargar el base y el adaptador M0 adicionalmente; el script `load_anka.py` documenta el orden de carga.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2
- Modelo base (gated): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Adapter LoRA: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2/blob/main/student/adapter_model.safetensors
- Referencia M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Brazo Collapse M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2
- Brazo Guard M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Brazo Collapse M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Brazo Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Brazo Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Colección ANKA Guard: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Atlas de investigación (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Código: https://github.com/enscanipek/anka-guard
- Librería PyPI (`anka-guard` 0.1.1): https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Historial de revisiones: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2/commits/main
- Dataset Wiki-40B: https://huggingface.co/datasets/google/wiki40b
