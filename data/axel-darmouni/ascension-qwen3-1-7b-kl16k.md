# axel-darmouni/ascension-qwen3-1.7b-kl16k

## Resumen

Ascension Qwen3-1.7B KL16K es un adaptador LoRA de destilación por imitación construido sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el usuario axel-darmouni en el contexto de la competición White Circle Halo, con @axeld5 como líder de equipo. El adaptador no es un modelo de propósito general: está especializado en seleccionar acciones legales dentro de un entorno externo que describe el estado de una partida de Slay the Spire 2 v0.114.0 y le presenta un menú ordenado de opciones válidas.

El problema que aborda es el de la destilación de políticas para agentes de juego: se entrena al modelo pequeño para imitar a un profesor de mayor capacidad, AlphaDefect Ironclad EMA v24782. El entrenamiento consistió en una época sobre 16.000 decisiones compartidas, con LoRA de rango 16 sobre las proyecciones de atención, alpha 32, precisión BF16, padding a la derecha, batch de 8, semilla 42 y 2.000 actualizaciones con decaimiento coseno desde una tasa de aprendizaje de 0,0001.

La relevancia es acotada: se trata de un artefacto de investigación con métricas de imitación sobre un panel de desarrollo de 256 decisiones, sin evaluación de retención de capacidades generales ni de rendimiento real en partida. Su interés radica en documentar un proceso de destilación reproducible sobre un modelo de 1.700 millones de parámetros, no en su uso como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre atención |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16 (recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; el entrenamiento se realizó en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros, mediante PEFT. La configuración LoRA concreta es rango 16 sobre las proyecciones de atención, con alpha 32 y precisión BF16. El entrenamiento usó padding a la derecha, batch de 8, semilla 42 y 2.000 actualizaciones con decaimiento coseno desde 0,0001. Una primera iteración con padding a la izquierda se detuvo por pérdida no finita, y la comparación se reinició con padding a la derecha.

El objetivo es destilación por imitación: el modelo aprende a reproducir las decisiones del profesor AlphaDefect Ironclad EMA v24782 sobre Slay the Spire 2 v0.114.0, a partir de 16.000 decisiones del conjunto ascension-transfer-16k. La observación que recibe el modelo es compacta y el espacio de acciones se presenta como un menú ordenado de opciones legales, lo que convierte la tarea en una clasificación restringida sobre elecciones válidas. No se documenta uso de RLHF ni DPO, sino únicamente ajuste supervisado sobre las decisiones del profesor.

## Capacidades

- Selección de acciones legales en un entorno de Slay the Spire 2 v0.114.0, dado un estado compacto y un menú ordenado de opciones.
- Imitación de la política del profesor AlphaDefect Ironclad EMA v24782 en el dominio del juego.
- Decodificación greedy restringida al conjunto de acciones legales proporcionado por el entorno externo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito para este adaptador.
- Capacidades multilingües: no disponibles; el adaptador está entrenado para una tarea concreta y no se evalúa su comportamiento lingüístico general.
- Retención de capacidades generales del modelo base: no evaluada según la model card.

## Casos de uso

- Agente de decisión en Slay the Spire 2: el adaptador recibe el estado compacto y el menú de acciones legales del entorno y devuelve la elección, imitando al profesor AlphaDefect. Es su uso previsto y el único validado por el autor.
- Investigación en destilación de políticas: sirve como referencia reproducible de un pipeline LoRA de rango 16 sobre un modelo de 1.700 millones de parámetros, con hiperparámetros y conjunto de datos publicados.
- Estudio de sensibilidad al padding: el contraste documentado entre padding izquierdo (pérdida no finita) y derecho (entrenamiento estable) es un caso práctico para quienes ajustan modelos pequeños en BF16.
- Evaluación de imitación restringida: útil para comparar métricas de acuerdo con el profesor y divergencia KL entre configuraciones de adaptadores sobre el mismo panel de 256 decisiones.
- Base para experimentos de destilación con profesores de mayor tamaño en dominios de decisión discreta, replicando el esquema de observación compacta y menú ordenado.
- Referencia negativa o de control en competiciones de agentes: al no haberse probado el rendimiento real en partida, puede emplearse como línea base de imitación frente a políticas entrenadas con refuerzo.

## Benchmarks y rendimiento

| Metrica | Antes de recargar | Despues de recargar |
|---|---|---|
| Coincidencias con AlphaDefect (greedy restringido, panel de 256 decisiones) | 84 | 137 |
| KL profesor-politica | 3,52997 | 0,65524 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son medidas de imitación sobre un panel de desarrollo que, según el autor, informó la selección del modelo; no constituyen una evaluación de rendimiento en partida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 1.700 millones de parámetros en BF16 requiere del orden de 3,4 GB solo para pesos, más memoria para el adaptador y el contexto; en cuantización de 8 bits o 4 bits la huella se reduce aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200. Para inferencia, cualquier GPU con suficiente VRAM para el modelo base de 1.700 millones es candidata; no se especifican modelos concretos.
- GPU de consumo: no se documenta confirmación de funcionamiento en GPU de consumo; por tamaño, el modelo base es compatible con tarjetas de 8 GB o más en cuantizaciones bajas, pero este adaptador no ha sido probado en ese escenario.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3-1.7B (revisión fijada 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) y aplicar el adaptador con la librería PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen3-1.7B KL16K | 1.700 M (base) + LoRA rango 16 | No disponible | Destilación de política para Slay the Spire 2 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B | 1.700 M | No disponible en la información proporcionada | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Otros adaptadores de la competición Halo | No disponible | No disponible | Destilación sobre el mismo conjunto de 16.000 decisiones | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea y un único entorno (Slay the Spire 2 v0.114.0); fuera de ese contexto su comportamiento no está caracterizado.
- La retención de capacidades generales del modelo base no se ha evaluado, por lo que su uso como modelo de propósito general no está respaldado.
- El rendimiento real en partida no se ha probado; las métricas publicadas miden imitación sobre un panel de desarrollo de 256 decisiones que además se usó para seleccionar el modelo, lo que puede introducir sesgo de selección.
- Riesgo de alucinación y de elección de acciones no válidas si el menú de opciones legales no se restringe externamente; el diseño asume decodificación greedy limitada al conjunto legal.
- Sesgos conocidos: no documentados, pero al imitar a un profesor concreto el adaptador hereda sus sesgos de política.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero los derechos de terceros sobre el juego y el profesor pertenecen a sus titulares, según indica el aviso del autor.
- Requiere la revisión exacta del modelo base indicada por el autor; aplicar el adaptador sobre otras revisiones puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen3-1.7b-kl16k
- Modelo base Qwen3-1.7B (revisión fijada): https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Conjunto de datos de transferencia: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-16k
- Informe de transferencia (Space): https://huggingface.co/spaces/axel-darmouni/ascension-transfer
