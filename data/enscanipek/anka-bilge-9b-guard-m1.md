# enscanipek/ANKA-Bilge-9B-Guard-M1

## Resumen

ANKA-Bilge-9B-Guard-M1 es un adaptador LoRA de investigación publicado por el usuario enscanipek sobre el modelo base Bilge-9B (familia Qwen3), orientado a estudiar la mitigación del colapso de modelos en entrenamiento recursivo. Forma parte de un estudio de transferencia en el que un mismo adaptador inicial se entrena con continuaciones sintéticas generadas por la propia generación del modelo, y donde la rama Guard añade una penalización de divergencia KL hacia el maestro fijo M0.

El adaptador contiene 47.185.920 parámetros entrenables repartidos en 504 tensores FP32 (180,06 MiB) y no es un modelo de chat: sirve para continuar texto en turco y como pieza intermedia de una cadena experimental de tres generaciones (M1 a M3). Su relevancia es metodológica: sobre el mismo conjunto de datos sintéticos D1, Guard M1 alcanza una perplejidad de 23,20 frente a 27,48 de la rama Collapse M1, lo que documenta el efecto de combinar supervisión del maestro con una tasa de aprendizaje más baja.

La evaluación se limita a un panel de 1.024 documentos turcos de Wiki-40B y a métricas de pérdida (NLL y perplejidad). No se publican resultados de benchmarks estándar generativos ni de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder sobre Bilge-9B (etiqueta qwen3), adaptador LoRA en todas las proyecciones (q, k, v, o, gate, up, down) de las 36 capas |
| Parámetros totales | No disponible para el modelo base completo; el adaptador LoRA tiene 47.185.920 parámetros |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó prefijos de 48 tokens y objetivos de hasta 128 tokens) |
| Tipos de cuantización | No disponible (pesos del adaptador en FP32; base FP16) |
| Idiomas soportados | Turco (tr), únicamente |
| Licencia | bilge-community-1.0 (identificador "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT, 504 tensores FP32, 180,06 MiB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre el modelo base Bis de la familia Bilge-9B (etiqueta qwen3). Se debe cargar en este orden: primero se fusiona el adaptador de referencia ANKA-Bilge-9B-M0 sobre la base FP16 fijada y después se adjunta únicamente este estudiante desde el directorio `student/`. La configuración del estudiante deja vacía la referencia a la base cruda de forma intencionada.

El entrenamiento de Guard M1 usa 8.192 continuaciones sintéticas con prefijos de 48 tokens y hasta 128 tokens objetivo, generadas con temperatura 0,8 y top-p 0,9 sin penalización de repetición. La función de pérdida combina entropía cruzada con una KL forward muestreada desde el maestro M0 fijo a temperatura 1 (un microbatch de ocho muestreado uniformemente, multiplicado por ocho y ponderado por 0,25). Hiperparámetros: tasa de aprendizaje 5 × 10⁻⁵, optimizador AdamW con weight decay 0,01, clipping de gradiente 1,0, 512 actualizaciones, batch 16, microbatch 2, semilla 2204, 1.048.576 tokens objetivo puntuados y 131.072 puntuados por el maestro. Precisión: base FP16, LoRA FP32, entrenado en dos Tesla T4. El bucle se implementó con la librería anka-guard 0.1.1. La revisión R1 corrigió un error de decodificación de texto de la ejecución anterior y reconstruyó el panel turco, M0 y los seis estudiantes.

## Capacidades

- Continuación de texto en turco: la tarea para la que está entrenado y evaluado.
- Generación de texto autorregresiva sobre prefijos cortos (48 tokens en configuración experimental).
- Investigación reproducible: sirve como eslabón intermedio de la cadena Guard M1 a M3 y genera los objetivos de entrenamiento de Guard M2.
- No es un modelo de chat: no está ajustado con instrucciones, RLHF ni DPO.
- Sin soporte de tool calling, function calling ni razonamiento multietapa.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Monolingüe en turco: no hay evidencia de competencia en castellano ni en otros idiomas.

## Casos de uso

- Estudio de colapso por entrenamiento recursivo: sirve como referencia intermedia para medir la degradación de la perplejidad al retroalimentar continuaciones sintéticas, comparando Guard frente a Collapse en las mismas condiciones.
- Validación de técnicas de mitigación: permite reproducir la comparación entre entropía cruzada sola y entropía cruzada más KL hacia un maestro fijo, con los hiperparámetros documentados.
- Generación de objetivos de destilación: este checkpoint produjo los objetivos de Guard M2, por lo que puede utilizarse como generador en experimentos de destilación recursiva posteriores.
- Enseñanza y reproducción de arquitectura PEFT: la carga en dos pasos sobre M0 y el adaptador de rango 16 sobre las 36 capas sirven como ejemplo práctico de carga de adaptadores encadenados.
- Evaluación de perplejidad sobre corpus turco: el panel de 1.024 documentos de Wiki-40B con 175 tokens objetivo por documento permite comparar los seis estudiantes bajo el mismo protocolo.
- Investigación de costes de entrenamiento en hardware modesto: el entrenamiento completo se realizó en dos Tesla T4, lo que lo hace reproducible en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en formato estándar (MMLU, HumanEval, GSM8K u similares) en la información disponible. Los únicos datos publicados son métricas de la función de pérdida sobre el panel de validación de 1.024 documentos turcos:

| Checkpoint | NLL medio | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Referencia M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 desde Collapse M1 |
| Guard M2 | 3,3224 | 27,73 | D2 desde Guard M1 |
| Collapse M3 | 5,3306 | 206,56 | D3 desde Collapse M2 |
| Guard M3 | 3,3645 | 28,92 | D3 desde Guard M2 |

En M3, la perplejidad de Guard fue un 86,00% inferior a la de Collapse (intervalo de confianza pareado del 95%: 85,55% a 86,43%). La comparación preespecificada de la diferencia media de pérdida pareada por documento fue de −1,96605 nats por token objetivo (intervalo del 95%: −1,99725 a −1,93422). Cada documento aporta 175 tokens objetivo. Las perplejidades brutas entre familias de modelos no son directamente comparables.

## Requisitos de hardware

- El entrenamiento se ejecutó en dos Tesla T4, con base FP16 y LoRA en FP32.
- VRAM estimada para inferencia: el adaptador ocupa 180,06 MiB; al fusionarlo sobre Bilge-9B en FP16 el modelo completo ronda los 18 GB de pesos, más caché KV. No se publica una cifra oficial de consumo.
- GPU recomendadas: no se especifican en la documentación. Una T4 de 16 GB permite el entrenamiento documentado; equipos como A100 de 40/80 GB o H100 resultan holgados para la base fusionada en FP16.
- Cabe en GPU de consumo? No hay dato publicado. Como indicación técnica, la base de 9B en FP16 no cabe en una GPU de 16-24 GB junto con caché KV; en cuantización de 4 bits sí sería factible en GPUs de 12-24 GB, pero no se publican conversiones GGUF.
- Opciones de despliegue: la librería indicada es PEFT, con un script de carga específico (`load_anka.py`) y un orden de fusión estricto: M0 primero, este adaptador después. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica publicada | Licencia |
|---|---|---|---|---|
| ANKA-Bilge-9B-Guard-M1 | LoRA 47.185.920 sobre Bilge-9B | No disponible | PPL 23,20 en panel turco | bilge-community-1.0 |
| ANKA-Bilge-9B-Collapse-M1 | LoRA 47.185.920 sobre Bilge-9B | No disponible | PPL 27,48 en panel turco | bilge-community-1.0 |
| ANKA-Bilge-9B-M0 | LoRA sobre Bilge-9B | No disponible | PPL 18,90 en panel turco | bilge-community-1.0 |
| Bilge-9B-base | 9B (denominación) | No disponible | No disponible | Términos gated de BILGEM-AI |

No se han documentado comparaciones contra modelos turcos de terceros; las únicas alternativas comparables son los demás checkpoints de la propia colección ANKA Guard.

## Limitaciones y advertencias

- No es un modelo de chat ni un asistente conversacional: no está ajustado con instrucciones, RLHF ni DPO.
- Monolingüe en turco; no hay capacidades demostradas en otros idiomas, incluido el castellano.
- Las métricas publicadas son de perplejidad sobre un único panel de 1.024 documentos; no hay evaluaciones generativas ni de preferencia para esta versión intermedia (solo para M0, Guard M3 y Collapse M3).
- Riesgo de alucinación no cuantificado: no hay evaluación factual ni de seguridad.
- La licencia bilge-community-1.0 ("other") no es una licencia OSI; hay que aceptar los términos oficiales del modelo base gated de BILGEM-AI para la base Bilge-9B. No se detallan restricciones comerciales en la información disponible.
- Advertencia de carga crítica: cargar este adaptador sobre Bilge-9B sin fusionar antes M0, o apilar estudiantes anteriores, invalida el experimento.
- Los artefactos deben usarse conjuntamente con la revisión R1: las revisiones anteriores describen una representación de entrada distinta tras un error de decodificación de texto.
- Los resultados de KL no se pueden aislar: la tasa de aprendizaje menor forma parte de la configuración de Guard, por lo que la comparación no permite separar la contribución de la divergencia KL.
- Las perplejidades brutas no son directamente comparables entre familias de modelos.
- Repositorio auditable en torno a los datos de entrenamiento: los objetivos son sintéticos generados por el propio modelo, con el riesgo de sesgos que ello implica.

## Enlaces

- Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Modelo base de la colección: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Checkpoint Collapse M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Checkpoint Guard M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2
- Checkpoint Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Colección ANKA Guard: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Space del proyecto: https://huggingface.co/spaces/enscanipek/anka-guard
- Código: https://github.com/enscanipek/anka-guard
- Paquete PyPI anka-guard 0.1.1: https://pypi.org/project/anka-guard/0.1.1/
- Modelo base gated de BILGEM-AI: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset Wiki-40B: https://huggingface.co/datasets/google/wiki40b
- Licencia Bilge: https://bilge.gov.tr/license
- Historial de revisiones: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1/commits/main
