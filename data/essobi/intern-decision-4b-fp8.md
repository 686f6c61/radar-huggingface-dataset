# essobi/Intern-Decision-4B-FP8

## Resumen

Intern-Decision-4B es un modelo multimodal de toma de decisiones estructurada desarrollado por InternLM, afinado a partir de Qwen3.5-4B. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un estado compartido, un esquema de preguntas con nombre y, opcionalmente, imagenes, y devuelve una distribucion de probabilidad sobre las opciones de cada pregunta en un unico pase forward. Resuelve el problema de obtener decisiones tipadas, calibradas y consistentes en pipelines de agentes y automatizacion, donde la salida libre de un LLM resulta fragil de parsear y dificil de auditar.

La version aqui descrita, `essobi/Intern-Decision-4B-FP8`, es una cuantizacion runtime en FP8 (W8A8 por fila) del checkpoint original `internlm/Intern-Decision-4B`, generada con TorchAO para servir en el runtime DecisionEngine. Mantiene en BF16 los modulos `lm_head` y `model.visual`, y conserva el chat template, tokenizer y processor originales. El modelo base combina un transformer de 4.540 millones de parametros con un codificador visual, lo que lo situa en la categoria de modelos pequenos desplegables en GPU de consumo.

Su relevancia actual radica en que propone una interfaz distinta para el razonamiento: en lugar de generar cadenas de texto y extraer la respuesta, puntua directamente candidatos discretos con calibracion de probabilidades, lo que reduce la latencia (44 ms por consulta en una RTX 4090) y mejora la fiabilidad en tareas de clasificacion multiple, puntuacion ordinal y decisiones booleanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con cabecera de puntuacion de candidatos |
| Parametros totales | 4.540.397.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 W8A8 por fila (TorchAO `Float8DynamicActivationFloat8WeightConfig`); `lm_head` y `model.visual` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`safe_serialization=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only con capacidad de procesamiento de imagen y texto, y anade un objetivo de decision enmascarada sobre el siguiente token. En lugar de generar la respuesta, el modelo rellena un esqueleto JSON de asistente con un marcador `<decision>` por campo y se leen los logits en la posicion inmediatamente anterior a cada marcador. Sobre esos logits se aplica un softmax restringido al conjunto de simbolos candidatos permitidos para ese campo (mapeados a `A`-`Z`, `a`-`z`, `0`-`9`), seguido de una calibracion de temperatura especifica del checkpoint. El resultado es una distribucion de probabilidad tipada por pregunta.

El entrenamiento se realizo mediante fine-tuning supervisado sobre el checkpoint Qwen3.5-4B, con un objetivo de prediccion estructurada que cubre preguntas de tipo eleccion, puntuacion ordinal y booleano (`noul`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal es el propio paradigma de inferencia: un unico pase causal, sin `generate()` ni muestreo, con calibracion de probabilidades ajustada (temperatura T=1.992418 para la variante de 4B) y soporte de multiples campos por peticion.

## Capacidades

- Decision estructurada multimodal: acepta estado textual, esquema de preguntas con criterios y, opcionalmente, imagenes, devolviendo una distribucion de probabilidad por campo.
- Preguntas de eleccion multiple (mapeo de opciones a simbolos de un solo token).
- Preguntas de puntuacion ordinal (escalas tipo Low/Medium/High).
- Preguntas booleanas (`noul`).
- Multiples campos por peticion en un solo pase forward.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Salida JSON tipada con calibracion de probabilidades (Brier y ECE reportados).
- No soporta generacion de texto libre ni tool calling generativo: la API es de puntuacion de candidatos, no de `generate()`.
- No se documentan capacidades de agente multi-paso ni modo thinking mas alla del bloque vacio del chat template.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y un esquema con preguntas como equipo responsable (eleccion), urgencia (puntuacion) y si se solicita reembolso (booleano), devolviendo todo en un unico pase de 44 ms. Adecuado por su baja latencia y salida tipada directamente consumible por un orquestador.
- Enrutamiento de correo entrante: clasificacion en categorias predefinidas con distribucion de probabilidad, lo que permite umbrales de confianza y derivacion a revision humana cuando la entropia es alta.
- Moderacion y evaluacion de riesgo: preguntas booleanas y ordinales sobre contenido (por ejemplo, presencia de lenguaje abusivo, gravedad) con calibracion ECE baja (0.065 en la evaluacion publicada).
- Extraccion de decisiones en formularios: dado un documento o imagen y un esquema de campos, obtener valores tipados sin necesidad de parsear texto generado.
- Automatizacion de encuestas y anotacion: puntuacion de respuestas abiertas en escalas ordinales con distribuciones calibradas, util para agregacion estadistica.
- Sistemas de recomendacion con criterios: eleccion entre opciones con criterios descriptivos, donde la distribucion de salida alimenta un ranking posterior.
- Evaluacion de imagenes en contextos de decision: al aceptar imagenes, puede incorporar evidencia visual en la puntuacion de campos (por ejemplo, clasificacion de incidencias a partir de fotos).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes de acierto; Brier y ECE menores es mejor):

| Modelo | Jevbench-Easy | Jevbench-Original | Jevbench-Hard | Typed Decision | ToolACE | AG News | WildJailBreak | Media | Brier | ECE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jev | 100.00 | 98.61 | 72.07 | 73.35 | 91.29 | 89.57 | 96.29 | 88.74 | 0.358 | 0.095 |
| Laya | 95.83 | 72.22 | 28.83 | 35.95 | 63.87 | 92.84 | 14.84 | 57.77 | 0.804 | 0.246 |
| SemIf | 100.00 | 98.61 | 61.26 | 62.80 | 85.16 | 89.22 | 92.53 | 84.23 | 0.498 | 0.112 |
| Kev | 100.00 | 93.06 | 45.05 | 65.60 | 87.42 | 89.82 | 75.97 | 79.56 | 0.738 | 0.262 |
| JevK5 | 100.00 | 97.22 | 73.87 | 64.50 | 80.97 | 89.13 | 90.45 | 85.16 | 0.366 | 0.047 |
| Intern-Decision-0.8B | 97.92 | 80.56 | 52.25 | 77.35 | 94.52 | 88.61 | 64.48 | 79.38 | 0.530 | 0.066 |
| Intern-Decision-2B | 100.00 | 84.72 | 63.96 | 79.35 | 96.45 | 89.96 | 78.33 | 84.68 | 0.437 | 0.100 |
| Intern-Decision-4B | 100.00 | 98.61 | 73.87 | 80.55 | 96.45 | 90.82 | 89.86 | 90.02 | 0.347 | 0.065 |

Latencia por consulta medida en una RTX 4090 con la ruta de inferencia HF local:

| Modelo | Media | Mediana / P50 | P95 |
|---|---:|---:|---:|
| Jev | 109.70 ms | 106.30 ms | 146.70 ms |
| Intern-Decision-0.8B | 33.98 ms | 33.44 ms | 37.50 ms |
| Intern-Decision-2B | 33.28 ms | 33.15 ms | 33.55 ms |
| Intern-Decision-4B | 44.16 ms | 44.03 ms | 44.60 ms |

Piloto de calibracion sobre distribucion conocida (96 casos, Brier / ECE, menor es mejor):

| Categoria | 4B antes | 4B despues | Jev |
|---|---:|---:|---:|
| Aleatoriedad directa y soporte | 0.483 / 0.181 | 0.421 / 0.129 | 0.490 / 0.216 |
| Eventos compuestos y mezclas | 0.677 / 0.254 | 0.577 / 0.150 | 0.682 / 0.274 |
| Historia, condicionamiento y estado oculto | 0.711 / 0.219 | 0.613 / 0.108 | 0.657 / 0.113 |
| Evidencia diaria y sesgo de observacion | 0.701 / 0.328 | 0.575 / 0.210 | 0.603 / 0.114 |
| Divulgacion selectiva y acertijos de probabilidad | 0.540 / 0.119 | 0.510 / 0.049 | 0.483 / 0.138 |
| Procesos secuenciales y combinatorios | 0.656 / 0.180 | 0.605 / 0.058 | 0.657 / 0.116 |
| Global (Brier / ECE) | 0.628 / 0.213 | 0.550 / 0.089 | 0.595 / 0.130 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 5.5 GB; en FP8 la inferencia cabe holgadamente en GPUs de 16 GB o mas, dejando margen para el codificador visual en BF16 y el contexto.
- GPUs recomendadas: Ada, Hopper o Blackwell con soporte FP8 nativo (RTX 4090, L40S, A100, H100, B200). La model card cita la RTX 4090 como plataforma de medida.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs Ada con 16 GB o mas. En GPUs sin soporte FP8 habria que recurrir a la version BF16 original.
- Despliegue: la ruta documentada es el runtime propio `DecisionEngine` sobre `transformers` + `torchao`, con Python 3.12+ y CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el paradigma de puntuacion de candidatos no encaja directamente con servidores de generacion estandar.
- Latencia: 44.16 ms de media, 44.03 ms de mediana y 44.60 ms en P95 por consulta en RTX 4090. El throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks | Brier | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Intern-Decision-4B | 4.540 M | No disponible | 90.02 | 0.347 | 0.065 | Apache 2.0 | HF (original y FP8) |
| Intern-Decision-2B | No disponible | No disponible | 84.68 | 0.437 | 0.100 | Apache 2.0 | HF |
| Intern-Decision-0.8B | No disponible | No disponible | 79.38 | 0.530 | 0.066 | Apache 2.0 | HF |
| Jev | No disponible | No disponible | 88.74 | 0.358 | 0.095 | No disponible | No disponible |
| JevK5 | No disponible | No disponible | 85.16 | 0.366 | 0.047 | No disponible | No disponible |

Frente a los modelos de la familia Intern-Decision, el 4B lidera en media de benchmarks (90.02) y en Typed Decision (80.55), a costa de una latencia mayor (44 ms frente a 33 ms del 2B). Frente a Jev, mejora la media y el Brier, y queda ligeramente por detras en ECE (0.065 frente a 0.095, donde menor es mejor, por lo que en realidad el 4B es mejor en ECE que Jev). No se dispone de datos de parametros ni contexto de los competidores.

## Limitaciones y advertencias

- No es un modelo generativo: no admite `generate()` ni texto libre; solo puntua candidatos definidos en el esquema. Usarlo fuera de ese contrato produce resultados invalidos.
- La cuantizacion FP8 es una conversion runtime del checkpoint original; puede introducir divergencias menores respecto a la version BF16, especialmente en las colas de la distribucion.
- Requiere GPUs con soporte FP8 (Ada, Hopper, Blackwell); en otras plataformas hay que usar el checkpoint BF16 original.
- La calibracion de probabilidades depende de la temperatura ajustada del checkpoint (T=1.992418 en el 4B); reutilizar logits sin aplicar esa calibracion invalida las probabilidades reportadas.
- El piloto de calibracion es de 96 casos y no se uso para ajustar la temperatura publicada; sus cifras son indicativas, no garantia en dominios nuevos.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto y debe validarse por dominio.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; persiste el riesgo de sesgo heredado de Qwen3.5-4B y de los datos de afinado.
- Riesgo de alucinacion reducido por el formato de puntuacion, pero la seleccion de opciones sigue dependiendo de la calidad del esquema y del estado proporcionado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento no documentados.
- Solo 30 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/Intern-Decision-4B-FP8
- Modelo original: https://huggingface.co/internlm/Intern-Decision-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo: https://huggingface.co/spaces/internlm/intern-decision
- Pesos (coleccion): https://huggingface.co/collections/internlm/intern-decision
- GitHub: https://github.com/internlm/Intern-Decision
- Informe tecnico: https://arxiv.org/abs/2610.22131
