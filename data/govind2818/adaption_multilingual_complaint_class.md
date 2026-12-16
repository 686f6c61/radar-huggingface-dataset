# Govind2818/adaption_multilingual_complaint_class

## Resumen

`adaption_multilingual_complaint_class` es un adaptador LoRA (PEFT) publicado por el usuario Govind2818 sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un ajuste fino supervisado (SFT) realizado con AutoScientist, la plataforma de Adaption Labs, sobre un conjunto de datos de clasificación de quejas multilingües (`multilingual_complaint_classifier`). El objetivo declarado es especializar un modelo de 2.000 millones de parámetros en tareas de clasificación y gestión de reclamaciones de clientes.

El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye en formato safetensors compatible con la librería `peft`. Al ser un adaptador y no un modelo completo, requiere cargar el modelo base Qwen3.5-2B para funcionar. Los pesos entrenables se guardan en FP32 (procedentes de pesos maestros FP32), aunque el entrenamiento se realizó en precisión mixta BF16.

Su relevancia es limitada pero ilustrativa: muestra un flujo típico de adaptación ligera de un modelo pequeño y abierto para una tarea vertical concreta (clasificación de quejas), con hiperparámetros y distribución de datos documentados. No obstante, el autor solo reporta una métrica de evaluación (win rate del 50 % en el dominio personal-finance) y el modelo no tiene descargas ni valoraciones, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3.5-2B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (`lora_r: 16`) con `lora_alpha: 32` y `lora_dropout: 0`, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3.5-2B. El entrenamiento se realizó mediante SFT en formato de chat (`train_on_inputs: false`), con 3 épocas, learning rate de 5e-5, scheduler coseno con `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.1`, `weight_decay: 0.01` y `max_grad_norm: 1`. El batch size se configuró como `max` y se realizaron 5 evaluaciones intermedias (`n_evals: 5`).

Los datos de entrenamiento consisten en 967 filas adaptadas con una distribución de dominios muy sesgada hacia finanzas personales (51 %), seguida de consejo de productos (16 %), otros (10 %), tecnología (10 %) y negocios corporativos (9 %). El resto de dominios (transporte, moda y belleza, idioma, how-to, médico, crecimiento personal, legal, viajes, gobernanza, agricultura, carrera y atención al cliente) representan porcentajes de entre el 1 % y el 0 %. Esta distribución implica que el adaptador está fuertemente especializado en el dominio financiero y apenas cubre otras categorías de quejas.

## Capacidades

- Generación de texto condicionada a formato de chat, heredada del modelo base Qwen3.5-2B.
- Clasificación de quejas de clientes, presumiblemente orientada al dominio financiero personal según la distribución de datos.
- Capacidad multilingüe nominal (el nombre del adaptador incluye "multilingual"), aunque la model card declara únicamente inglés como idioma soportado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos especiales de pensamiento.
- No se documentan capacidades de visión, audio ni otras modalidades.
- El adaptador puede fusionarse con el modelo base mediante `merge_and_unload()` para inferencia más rápida.

## Casos de uso

- Clasificación de reclamaciones financieras: el adaptador se entrenó con un 51 % de datos de finanzas personales, por lo que puede utilizarse para categorizar quejas de clientes bancarios o de productos financieros en un pipeline de atención al cliente.
- Enrutamiento de tickets de soporte: al recibir una queja en texto libre, el modelo puede asignarla a una categoría (finanzas, producto, tecnología, etc.) para dirigirla al equipo correspondiente.
- Análisis de encuestas de satisfacción: clasificación automática de comentarios abiertos de clientes en dominios predefinidos, aprovechando la distribución de dominios del dataset de entrenamiento.
- Etiquetado asistido en back-office: generación de etiquetas de categoría para grandes volúmenes de reclamaciones antes de su revisión humana, reduciendo el trabajo manual de triaje.
- Prototipado de clasificadores verticales: como ejemplo reproducible de ajuste LoRA con AutoScientist sobre un modelo de 2B, útil para equipos que quieran replicar el flujo con sus propios datos de quejas.
- Filtrado previo en sistemas de gestión de reclamaciones: detectar y priorizar quejas de finanzas personales (el dominio mejor cubierto) antes de pasarlas a un modelo mayor o a un humano.
- Experimentación académica: base para estudiar el efecto de LoRA de rango 16 sobre un modelo de 2B en tareas de clasificación con datos desbalanceados.

## Benchmarks y rendimiento

La única métrica publicada en la model card es un win rate frente al modelo base:

| Dominio | Win rate vs. modelo base |
|---|---|
| personal-finance | 50 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Un win rate del 50 % en el único dominio evaluado indica que el adaptador no muestra una ventaja clara sobre el modelo base en esa métrica, lo que sugiere un ajuste marginal o una evaluación con resultados ambiguos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~0,1 GB; el modelo base Qwen3.5-2B en FP16/BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para el modelo base en precisión completa; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en GPUs consumer con al menos 6 GB (por ejemplo RTX 3060 6 GB o superiores) usando el modelo base en FP16; con cuantización de 4 bits podría caber en GPUs de 4 GB.
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card), con fusión del adaptador mediante `merge_and_unload()`; también sería compatible con vLLM o TGI tras fusionar el adaptador al modelo base, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_multilingual_complaint_class (este) | Adaptador LoRA sobre 2B | No disponible | Win rate 50 % en personal-finance | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia base | No disponible en la informacion proporcionada | Hugging Face |
| Adaptadores LoRA de clasificacion de quejas sobre modelos 2B-3B | ~2-3B | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El único punto de comparación documentado es el propio modelo base, frente al cual el adaptador obtiene un win rate del 50 % en el dominio evaluado.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 51 % de los datos de entrenamiento son de finanzas personales y la mayoría de los demás dominios tienen menos del 1 %, por lo que el rendimiento fuera de finanzas personales es incierto.
- Riesgo de alucinación: al ser un adaptador sobre un modelo generativo de 2B, puede producir clasificaciones o justificaciones incorrectas; no se documenta calibración ni evaluación de fiabilidad.
- Limitación de idioma: aunque el nombre indica "multilingual", la model card declara únicamente inglés como idioma soportado; el soporte real de otros idiomas no está verificado.
- Licencia "other": no se especifican los términos exactos; es necesario revisar la licencia del modelo base Qwen3.5-2B y las condiciones del adaptador antes de cualquier uso comercial.
- Evaluación insuficiente: solo se reporta una métrica (win rate del 50 %) en un único dominio, sin métricas de precisión, recall, F1 ni evaluación en el resto de dominios.
- Artefacto experimental: 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación independiente.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar Qwen3.5-2B y la librería `peft`, lo que añade complejidad de despliegue.
- No se documentan salvaguardas, filtros de contenido ni comportamiento ante entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/Govind2818/adaption_multilingual_complaint_class
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma de entrenamiento (Adaption): https://adaptionlabs.ai
