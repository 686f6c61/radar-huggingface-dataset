# MRiabov/longcadqa-p1-v29-nemotron-3.5-decision-8b-lora

## Resumen

LongCAD-QA Nemotron 3.5 Decision 8B LoRA (p1 v29) es un adaptador LoRA publicado por MRiabov sobre el checkpoint base nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16. No es un modelo completo ni un checkpoint fusionado: el repositorio contiene únicamente los pesos del adaptador (r=32, alpha=64) junto con el código personalizado de decisión del modelo base, el tokenizador y los ficheros de plantilla. Su propósito es resolver tareas de decisión sobre LongCAD-QA, un conjunto de preguntas tipo CAD con respuestas cerradas, mediante clasificación en nueve significados de valor cerrado y un dominio de conteo de 1 a 8.

El adaptador se entrenó con la receta NeMo AutoModel Decision LoRA sobre la release equilibrada p1 v29 de LongCAD-QA, renderizada con longcadqa-decision-v3. Los datos de entrenamiento comprenden 2.353 tareas de entrenamiento, 733 de validación y 703 de test, sin preguntas descartadas. Sobre el split de test, el adaptador alcanza un 54,77% de exact match (385/703) frente al 33,14% (233/703) del modelo base, una mejora de +21,62 puntos con significación estadística (McNemar p=1,01e-19).

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a una tarea muy específica y no a uso conversacional general. Su interés técnico está en el bajo número de parámetros entrenables (89.128.960, un 1,04% de los 8,58B del modelo base) y en la mejora sustancial que consigue con dos épocas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Nemotron 3.5 Decision 8B con código de decisión personalizado |
| Parametros totales | 8,58B en el modelo base; 89.128.960 parámetros entrenables en el adaptador (1,04%) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible (max_tokens de entrenamiento: 8.192) |
| Tipos de cuantizacion | no disponible (adaptador en BF16; el base se distribuye en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | other (rige la licencia del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors), más adapter_config.json y automodel_peft_config.json |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=32, alpha=64 y dropout 0 sobre las proyecciones de atención y MLP del encoder, en 238 módulos, lo que suma 89.128.960 parámetros entrenables sobre un modelo base de 8,58B. El modelo base es nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, en la revisión cb83b363e8cbef0b2345a5f656eee0c5fc820146, e incluye código personalizado de decisión (modeling_nemotron_decision.py, decision_attention.py y decision_utils.py) que el adaptador necesita para funcionar. Los pesos del adaptador no están fusionados.

El entrenamiento usó la receta NeMo AutoModel Decision LoRA sobre la release equilibrada p1 v29 de LongCAD-QA, renderizada con longcadqa-decision-v3 (nueve significados de valor cerrado, dominio de conteo 1..8). Hiperparámetros: 2 épocas, batch global 16, AdamW con LR 1e-4 y schedule coseno, warmup del 5%, canonical_fraction 0,5, max_tokens 8.192 y precisión BF16. La selección del checkpoint se hizo por accuracy de validación y, en caso de empate, por NLL, quedando elegido el paso 280 (LOWEST_VAL). No se menciona entrenamiento con RLHF ni DPO.

## Capacidades

- Clasificación y decisión sobre preguntas LongCAD-QA con valores cerrados en nueve significados: position, identity, length, volume, count, rank, area, membership y angle.
- Dominio de conteo restringido al rango 1..8.
- Razonamiento de tipo decisión sobre representaciones CAD, no generación libre de texto.
- Soporte de tool calling: no indicado en la model card.
- Soporte de agentes y razonamiento multi-paso: no indicado.
- Capacidades multilingües: no indicadas.
- Capacidades especiales: no indicadas (no se menciona modo de razonamiento, visión ni audio).

## Casos de uso

- Evaluación de modelos de decisión CAD: el adaptador sirve como referencia reproducible para medir exact match en el split de test de LongCAD-QA (703 tareas), comparando frente al 33,14% del base.
- Clasificación automática de preguntas sobre geometría de piezas: útil en pipelines de verificación de atributos CAD como posición, longitud o área, donde la salida es una etiqueta cerrada y no texto libre.
- Investigación sobre adaptación eficiente (PEFT): con solo un 1,04% de parámetros entrenables se obtiene una mejora de +21,62 puntos, lo que lo convierte en un caso de estudio de LoRA en tareas de decisión estructurada.
- Integración en entornos de solo etapa de adaptador: al requerir el checkpoint base sin fusionar, encaja en flujos con NeMo AutoModel que cargan adaptadores por etapas (step_00000280).
- Exportación a checkpoint fusionado: la propia model card documenta el script examples/decision/export_nemotron_decision.py para generar un modelo fusionado, aprovechable en despliegues que no admitan PEFT.
- Validación de sesgos por categoría: las métricas por significado permiten auditar dominios concretos (por ejemplo, area con 26,7% o membership con 47,8% frente a position con 73,0%) y priorizar mejoras del dataset.

## Benchmarks y rendimiento

| Metrica | Base Nemotron 3.5 Decision 8B | Adaptador LoRA | Diferencia |
|---|---|---|---|
| Exact match test (703 tareas) | 233/703 = 33,14% | 385/703 = 54,77% | +21,62 puntos |
| Exact match validación (733 tareas) | 190/733 = 25,92% | 389/733 = 53,07% | +27,15 puntos |
| McNemar (test, emparejado) | — | — | p=1,01e-19; IC 95% +17,07..+26,03 |

Accuracy en test por significado de valor (solo adaptador): position 73,0%; identity 67,9%; length 50,5%; volume 41,7%; count 42,9%; rank 30,7%; area 26,7%; membership 47,8%; angle 71,4% (n=7).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador añade una carga mínima sobre el base de 8,58B en BF16 (del orden de dos veces el número de parámetros en bytes, sin cuantización).
- GPU recomendadas: no disponibles; la información no indica hardware de referencia.
- ¿Cabe en GPU de consumo? no disponible; depende del modelo base y del nivel de cuantización aplicado a él, dato no aportado.
- Opciones de despliegue: PEFT junto con transformers (con trust_remote_code=True y revisión fijada del base), o exportación a checkpoint fusionado mediante examples/decision/export_nemotron_decision.py de NeMo AutoModel. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LongCAD-QA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MRiabov/longcadqa-p1-v29-nemotron-3.5-decision-8b-lora (LoRA) | 89.128.960 entrenables sobre 8,58B | no disponible | 54,77% exact match | other (la del base) | Hugging Face (PEFT) |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,58B | no disponible | 33,14% exact match | no disponible | Hugging Face |
| Otro adaptador comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores LoRA o modelos específicos de decisión CAD en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint fusionado: requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 en la revisión cb83b363e8cbef0b2345a5f656eee0c5fc820146 y su código personalizado (trust_remote_code=True).
- La salida está restringida a nueve significados cerrados y un dominio de conteo 1..8; no sirve para generación abierta ni para preguntas fuera de ese esquema.
- Rendimiento desigual por categoría: en test, area (26,7%), rank (30,7%) y volume (41,7%) están muy por debajo de position (73,0%); angle tiene solo n=7, por lo que su 71,4% es una estimación poco fiable.
- La métrica es exact match en una tarea cerrada: no hay indicación de calibración ni de fiabilidad cuando la respuesta correcta cae fuera de las etiquetas aprendidas.
- Sesgos conocidos: no se documentan sesgos en la model card.
- Riesgo de alucinación: no se evalúa; el formato de respuesta cerrada lo reduce, pero no se publican datos de errores por tipo ni de casos fuera de dominio.
- Licencia: el campo es "other" y la model card indica que rige la licencia del modelo base, incluidos LICENSE y NOTICE del base; las condiciones concretas de uso comercial no están detalladas en la información disponible y deben consultarse en el repositorio del base.
- Idiomas no disponibles: no se indica cobertura multilingüe.
- Uso en producción: con 0 descargas y 0 likes en el momento de la consulta y un tamaño de repositorio de 0,2 GB (solo adaptador), su alcance parece de investigación y no de un componente listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MRiabov/longcadqa-p1-v29-nemotron-3.5-decision-8b-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 (revisión cb83b363e8cbef0b2345a5f656eee0c5fc820146)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
