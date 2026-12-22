# enscanipek/ANKA-Bilge-9B-Guard-M2

## Resumen

ANKA-Bilge-9B-Guard-M2 es un adaptador LoRA de investigación publicado por enscanipek sobre el modelo base Bilge-9B (familia Qwen3), orientado a estudiar la mitigación del colapso de modelo en entrenamiento recursivo con texto sintético en turco. No es un modelo conversacional: es un modelo de continuación de texto entrenado sobre continuaciones generadas por la generación anterior (Guard M1) a partir de prefijos humanos de Turkish Wiki-40B, con una función de pérdida que combina entropía cruzada y divergencia KL hacia un profesor congelado (M0).

El checkpoint corresponde a la segunda iteración de la rama "Guard" de un experimento controlado de tres generaciones que compara dos estrategias de entrenamiento recursivo: una rama "Collapse" (solo entropía cruzada) y una rama "Guard" (entropía cruzada más KL directa hacia el profesor M0, con tasa de aprendizaje reducida). En validación sobre texto humano en turco, Guard M2 obtiene un NLL medio de 0,9829 y una perplejidad de 2,6721, frente a 1,2506 y 3,4924 de Collapse M2, lo que evidencia que la brecha de degradación entre ramas se amplía con cada generación.

Su relevancia es metodológica: proporciona evidencia cuantitativa reproducible sobre cómo la destilación de conocimiento desde un profesor congelado y una tasa de aprendizaje menor frenan la degradación de modelos entrenados sobre datos sintéticos recursivos, un problema central en pipelines de datos sintéticos a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (base Bilge-9B) con adaptadores LoRA; 36 capas |
| Parametros totales | 9B en el modelo base (Bilge-9B); el adaptador LoRA añade 47.185.920 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se distribuyen en FP32 y el base en FP16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other", enlazada en el repositorio) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 180,06 MiB, 504 tensores en FP32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las proyecciones q, k, v, o, gate, up y down de las 36 capas del base Bilge-9B (arquitectura Qwen3). El adaptador debe cargarse sobre la revisión fusionada de ANKA-Bilge-9B-M0 en FP16; la configuración del estudiante deja intencionadamente sin definir el base crudo, de modo que cargarlo sobre Bilge sin adaptar o apilar estudiantes anteriores invalida el experimento.

El entrenamiento de Guard M2 usa 8.192 continuaciones sintéticas con prefijo de 48 tokens y hasta 128 tokens objetivo, generadas por Guard M1 con temperatura 0,8 y top-p 0,9 sin penalización de repetición. La función de pérdida combina entropía cruzada con una KL forward muestreada desde el profesor M0 congelado a temperatura 1; en cada actualización se muestrea uniformemente uno de ocho microbatches, la suma KL se multiplica por ocho antes de normalizar por el total de objetivos válidos y se pondera por 0,25. Se entrenó con AdamW (weight decay 0,01, gradient clipping 1,0), tasa de aprendizaje 5 × 10⁻⁵, 512 actualizaciones con batch 16 y microbatch 2, semilla 2204, en dos Tesla T4 con base FP16 y LoRA en FP32. En total, 1.048.576 objetivos puntuados y 131.072 puntuados por el profesor. La tasa de aprendizaje inferior forma parte de la rama Guard, por lo que el diseño no aísla la contribución de la KL.

## Capacidades

- Continuación de texto en turco a partir de un prefijo humano; el modelo completa texto, no mantiene conversaciones.
- Modelado de lenguaje autorregresivo con evaluación mediante NLL y perplejidad sobre texto humano de validación.
- Entrenamiento recursivo controlado: sirve como eslabón intermedio de una cadena de destilación con profesor congelado.
- No dispone de modo chat, etiquetas think, tool calling, function calling ni capacidades de agente.
- Sin capacidades de visión, audio ni multimodalidad.
- Soporte multilingüe limitado al turco según la model card.

## Casos de uso

- Investigación sobre colapso de modelo: el checkpoint permite reproducir la curva de degradación NLL/perplejidad a lo largo de generaciones recursivas y comparar la rama Guard frente a la rama Collapse con el mismo presupuesto de datos.
- Estudio de destilación con profesor congelado: sirve para analizar el efecto de una penalización KL forward ponderada (0,25) frente a entrenamiento solo con entropía cruzada en datos sintéticos.
- Evaluación de pipelines de datos sintéticos: puede usarse como referencia para medir cuánto se degrada un modelo cuando se reentrena sobre sus propias continuaciones en lugar de sobre texto humano.
- Reproducibilidad experimental: el repositorio incluye hashes de ficheros, configuración LoRA y registro de entrenamiento, lo que permite reconstruir el checkpoint en dos Tesla T4 y verificar que los scores de siguiente token cambian con el adaptador.
- Generación de continuaciones en turco para construcción de corpus sintéticos de investigación, siempre que se documente que el modelo no es conversacional.
- Línea base para comparar métodos de mitigación (KL, tasas de aprendizaje, mezcla de datos humanos) en modelos de 9B con adaptadores de bajo rango.

## Benchmarks y rendimiento

| Checkpoint | NLL medio | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0,8890 | 2,4327 | Texto humano |
| Collapse M1 | 0,9996 | 2,7171 | D1 compartido |
| Guard M1 | 0,9370 | 2,5524 | D1 compartido |
| Collapse M2 | 1,2506 | 3,4924 | D2 de Collapse M1 |
| Guard M2 | 0,9829 | 2,6721 | D2 de Guard M1 |
| Collapse M3 | 1,5000 | 4,4816 | D3 de Collapse M2 |
| Guard M3 | 0,9978 | 2,7123 | D3 de Guard M2 |

La comparación primaria fue Guard M3 menos Collapse M3, con una diferencia de NLL medio por documento de −0,50219 nats por token (intervalo bootstrap pareado al 95 %: −0,51674 a −0,48773) sobre 1.024 documentos de 175 objetivos cada uno. La brecha entre Guard y Collapse creció de 0,0626 en M1 a 0,2677 en M2. Las pruebas de generación y preferencia cubren solo M0 y los dos puntos finales M3; no se interpolaron tasas de generación intermedias. Los resultados no son comparables con el estudio de Qwen por diferencias de tokenización y evaluación.

## Requisitos de hardware

- El adaptador LoRA ocupa 180,06 MiB en FP32; el modelo base Bilge-9B en FP16 requiere aproximadamente 18 GB de VRAM.
- El entrenamiento documentado se realizó en dos Tesla T4 (16 GB cada una) con base FP16 y LoRA en FP32.
- Para inferencia en GPU de consumo, un modelo de 9B en FP16 no cabe en tarjetas de 8-12 GB; sería necesaria cuantización del base (no se distribuye en el repositorio) o GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: carga mediante la librería PEFT sobre el base fusionado M0 en FP16; el repositorio no documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NLL / PPL en validación turca | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Guard-M2 | 9B base + 47,2M LoRA | No disponible | 0,9829 / 2,6721 | bilge-community-1.0 | Adaptador LoRA en HF |
| ANKA-Bilge-9B-Collapse-M2 | 9B base + LoRA | No disponible | 1,2506 / 3,4924 | bilge-community-1.0 | Adaptador LoRA en HF |
| ANKA-Bilge-9B-Guard-M1 | 9B base + LoRA | No disponible | 0,9370 / 2,5524 | bilge-community-1.0 | Adaptador LoRA en HF |
| ANKA-Bilge-9B-M0 (referencia) | 9B | No disponible | 0,8890 / 2,4327 | bilge-community-1.0 | Modelo fusionado en HF |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: solo completa texto en turco y no debe usarse como asistente conversacional.
- La licencia bilge-community-1.0 es de tipo "other"; las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero LICENSE del repositorio.
- El adaptador debe cargarse estrictamente sobre la revisión fusionada de M0 en FP16; cargarlo sobre Bilge sin adaptar o apilar estudiantes previos cambia el experimento y produce resultados no válidos.
- La tasa de aprendizaje inferior forma parte de la rama Guard, por lo que la mejora frente a Collapse no puede atribuirse únicamente a la penalización KL.
- Las comparaciones de datos sintéticos entre ramas incluyen diferencias tanto en los datos como en el objetivo de entrenamiento y la tasa de aprendizaje.
- Los resultados de generación y preferencia solo se midieron en M0 y en los puntos finales M3, no en M2.
- Los NLL y PPL solo son comparables dentro de esta familia de checkpoints, no con el estudio de Qwen, por diferencias de tokenización y evaluación.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser un modelo de continuación entrenado sobre datos sintéticos recursivos, puede reproducir artefactos de las generaciones previas.
- Cobertura lingüística restringida al turco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2
- Modelo base fusionado M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Rama Collapse M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2
- Rama Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Colección del proyecto: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Espacio Research Atlas: https://huggingface.co/spaces/enscanipek/anka-guard
- Código: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
