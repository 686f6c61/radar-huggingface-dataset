# enscanipek/ANKA-Bilge-9B-Guard-M1

## Resumen

ANKA-Bilge-9B-Guard-M1 es un adaptador LoRA de investigación publicado por el usuario enscanipek sobre el modelo de base ANKA-Bilge-9B-M0, un modelo de 9.000 millones de parámetros de la familia Qwen3 especializado en turco. El adaptador forma parte de un estudio sobre mitigación del colapso de modelos (model collapse) en entrenamiento recursivo, en el que un estudiante aprende únicamente de continuaciones generadas por la generación anterior. Guard M1 es la primera iteración de la rama "guardada", que añade una penalización de divergencia KL hacia el profesor fijo M0 para frenar la degradación.

El modelo no es un asistente conversacional: su única tarea es la compleción de texto en turco. El repositorio distribuye únicamente los pesos LoRA (47.185.920 parámetros, 180,06 MiB en FP32, 504 tensores) que deben aplicarse sobre el modelo M0 ya fusionado en FP16. La relevancia del trabajo es metodológica: demuestra que la divergencia entre la rama Guard y la rama Collapse aparece ya en la primera generación (NLL de 0,9370 frente a 0,9996 sobre el mismo conjunto de datos sintéticos D1), antes de que los datos de entrenamiento diverjan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (36 capas) con adaptador LoRA |
| Parametros totales | 9B en el modelo base; 47.185.920 parametros en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en FP32; base en FP16) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (PEFT/LoRA), 504 tensores FP32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Qwen3 de 36 capas con LoRA de rango 16, alpha 32 y dropout 0, proyectado sobre las matrices q, k, v, o, gate, up y down de todas las capas. El entrenamiento parte del modelo M0 fusionado en FP16 y utiliza 8.192 continuaciones sintéticas con prefijos de 48 tokens y objetivos de hasta 128 tokens. La función de pérdida combina entropía cruzada con una divergencia KL forward muestreada desde el profesor fijo M0 a temperatura 1: en cada actualización se muestrea uniformemente uno de ocho microbatches, se multiplica la suma KL por ocho, se normaliza por el total de objetivos válidos y se pondera por 0,25. Las posiciones de prompt y padding están enmascaradas.

La configuración de entrenamiento usa AdamW con weight decay 0,01, gradient clipping 1,0, tasa de aprendizaje 5 × 10⁻⁵ (la mitad que la rama Collapse), 512 actualizaciones con batch 16 y microbatch 2, semilla 2204, y precisión FP16 para la base y FP32 para el LoRA sobre dos GPUs Tesla T4. El muestreo sintético emplea temperatura 0,8, top-p 0,9 y sin penalización de repetición. El orden de carga es crítico: primero se fusiona M0 sobre la base FP16 fijada y después se adjunta únicamente este estudiante; cargarlo sobre Bilge sin adaptar o apilar estudiantes anteriores invalida el experimento.

## Capacidades

- Generación de texto y compleción de texto en turco (no es un modelo de chat).
- Aprendizaje por destilación de conocimiento desde un profesor fijo (M0) mediante KL forward muestreada.
- Mitigación del colapso de modelos en entrenamiento recursivo: el adaptador está diseñado para mantener la fidelidad a la distribución humana a lo largo de generaciones sucesivas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni de etiquetas think.
- No tiene capacidades de visión ni audio.
- Capacidades multilingües limitadas al turco.

## Casos de uso

- Investigación sobre colapso de modelos: reproducir el experimento comparando Guard M1 con Collapse M1 sobre el mismo conjunto D1 y medir la NLL en texto humano retenido; el adaptador permite aislar el efecto de la penalización KL y la tasa de aprendizaje reducida.
- Evaluación de modelos de lenguaje en turco: utilizar la NLL y la perplejidad (2,5524 en M1) como referencia de fidelidad a la distribución de Wiki-40B turco para calibrar otros modelos.
- Estudio de destilación recursiva: entrenar generaciones sucesivas (M2, M3) a partir de las continuaciones de este estudiante y comparar la degradación frente a la rama Collapse.
- Benchmarking de técnicas de regularización: servir como línea base "guardada" en experimentos que comparen KL forward, KL inversa, mezcla con datos humanos u otras estrategias anti-colapso.
- Análisis de divergencia temprana: comprobar si la diferencia entre ramas aparece antes de que los datos diverjan, replicando la comparación 0,9370 frente a 0,9996 en NLL.
- Validación de pipelines de entrenamiento PEFT: verificar la correcta carga del adaptador (fusionar M0, adjuntar solo este estudiante) y la reproducibilidad de las puntuaciones next-token sobre prefijos turcos.

## Benchmarks y rendimiento

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0,8890 | 2,4327 | Texto humano |
| Collapse M1 | 0,9996 | 2,7171 | D1 compartido |
| Guard M1 | 0,9370 | 2,5524 | D1 compartido |
| Collapse M2 | 1,2506 | 3,4924 | D2 de Collapse M1 |
| Guard M2 | 0,9829 | 2,6721 | D2 de Guard M1 |
| Collapse M3 | 1,5000 | 4,4816 | D3 de Collapse M2 |
| Guard M3 | 0,9978 | 2,7123 | D3 de Guard M2 |

La comparación principal (Guard M3 menos Collapse M3) arroja una diferencia de NLL media por documento de −0,50219 nats por token, con intervalo bootstrap pareado del 95 % de −0,51674 a −0,48773, sobre 1.024 documentos con 175 objetivos cada uno. La perplejidad se calcula como exp(NLL media). Estas cifras solo son comparables dentro de esta familia, ya que la tokenización y la evaluación difieren del estudio de Qwen.

## Requisitos de hardware

- El adaptador LoRA ocupa 180,06 MiB en FP32; el modelo base M0 de 9B en FP16 requiere aproximadamente 18 GB de VRAM.
- El entrenamiento documentado se realizó sobre dos GPUs Tesla T4.
- Para inferencia del modelo fusionado se recomienda una GPU con al menos 24 GB de VRAM (RTX 4090, A10G, L4) en FP16; con cuantización a 8 bits o 4 bits cabría en GPUs consumer de 16 GB o 12 GB, aunque no se han publicado configuraciones de cuantización específicas.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3, es compatible con el ecosistema Hugging Face Transformers y PEFT; no se han publicado instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL en panel turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Guard-M1 | 9B + LoRA 47M | No disponible | 0,9370 | bilge-community-1.0 | Hugging Face (adaptador) |
| ANKA-Bilge-9B-Collapse-M1 | 9B + LoRA 47M | No disponible | 0,9996 | bilge-community-1.0 | Hugging Face (adaptador) |
| ANKA-Bilge-9B-M0 | 9B | No disponible | 0,8890 | bilge-community-1.0 | Hugging Face |

La comparativa con modelos externos de la misma categoría (compleción de texto en turco) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no está ajustado para instrucciones ni diálogo, solo para compleción de texto.
- Solo soporta turco; no se ha evaluado su comportamiento en otros idiomas.
- El adaptador debe cargarse en el orden exacto indicado (fusionar M0 en FP16 y adjuntar solo este estudiante); cualquier otra combinación invalida el experimento y produce resultados no representativos.
- La comparación con Collapse M1 no aísla el efecto de la penalización KL, ya que Guard también usa una tasa de aprendizaje menor (5 × 10⁻⁵ frente a la de Collapse).
- Las pruebas de generación y preferencia solo cubren M0 y los dos puntos finales M3; no se interpolaron tasas de generación intermedias.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas; al ser un modelo de compleción entrenado sobre Wiki-40B turco, hereda los sesgos de esa fuente.
- Restricciones de licencia: la licencia bilge-community-1.0 es de tipo "other"; no se dispone del texto completo en la información proporcionada, por lo que debe revisarse antes de cualquier uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Modelo base M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Rama Collapse M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Punto final Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Colección ANKA Guard: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Research Atlas (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Código en GitHub: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
