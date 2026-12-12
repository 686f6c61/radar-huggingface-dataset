# fab7hq/sense-xs

## Resumen

sense-xs es un modelo de clasificación zero-shot desarrollado por fab7hq, distribuido en formato ONNX y construido sobre el encoder `microsoft/deberta-v3-xsmall` (congelado) con adaptadores LoRA específicos por tarea. No es un modelo generativo: emite un único logit por par (texto, pregunta) que se interpreta como la diferencia entre "sí" y "no", lo que lo convierte en un clasificador binario configurable mediante preguntas en lenguaje natural. Cada fila se codifica como `[CLS] texto [SEP] pregunta [SEP]`.

El modelo forma parte de Weft, un harness de agentes que se ejecuta localmente: sense-xs decide el estado de un agente a partir de la pantalla del terminal, clasifica entradas de transcripción, determina si un turno termina con una pregunta al usuario y evalúa las peticiones (Asks) de un agente según su tarea, efectos, ruta y reglas de práctica. Su relevancia radica en que toda la inferencia ocurre en la máquina del usuario, sin enviar datos a servicios externos, y en que las preguntas y la calibración son datos editables en `manifest.json` en lugar de estar fijadas en los pesos.

Con un tamaño de repositorio de 0,1 GB, pesos int8 con escalas fijas, longitud máxima de 256 tokens y latencias de decenas a cientos de milisegundos en CPU, está pensado para entornos de escritorio y portátiles más que para servidores de alto rendimiento. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall) congelado + adaptadores LoRA por tarea |
| Parametros totales | No disponible (base DeBERTa-v3-xsmall; adaptadores de ~1,5 millones de valores cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`input_ids` y `attention_mask` de forma `int64[B, L]`, L ≤ 256) |
| Tipos de cuantizacion | int8 con escalas fijas (`sense-xs.int8.onnx`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (base `sense-xs.int8.onnx` y adaptadores `adapters/state.onnx_adapter`, `adapters/ask.onnx_adapter`) |

## Arquitectura y entrenamiento

El modelo se compone de un encoder DeBERTa-v3-xsmall congelado que procesa cada par texto-pregunta y dos adaptadores LoRA (rango 16 en cada capa lineal del encoder, más una cabeza propia, unos 1,5 millones de valores por adaptador): `state` para el estado del harness y `ask` para las peticiones del agente. La base se entrenó primero en entailment con los pares anotados por humanos y de uso comercial permitido de `MoritzLaurer/dataset_train_nli`, y después se congeló. Cada adaptador se entrenó durante 3 épocas en una sola GPU.

Los datos de entrenamiento del adaptador `state` provienen de pantallas y transcripciones de sesiones de harness en sandbox sobre modelos locales, etiquetadas por reglas y revisadas por lectores y un revisor. El adaptador `ask` se entrenó con Asks escritas para cada regla de los packs de práctica de Fab7, sus casos de uso y near misses, además de Asks reales de uso propio; dos modelos frontera etiquetaron cada ejemplo a través de sus harness de programación y un revisor resolvió los desacuerdos. Las preguntas, la calibración y la normalización de texto son datos en `manifest.json` (esquema `fab7.sense.xs/1`, normalizador `fab7.sense.decision.normalize/2`), de modo que las reglas de práctica definidas por el usuario se leen igual que las incluidas.

## Capacidades

- Clasificación zero-shot mediante preguntas en lenguaje natural, con un logit por par (texto, pregunta) interpretado como sí menos no.
- Clasificación del estado de un agente a partir de la pantalla del terminal en 7 estados: idle, working, tras su hook Stop, esperando permiso, esperando una pregunta, esperando confianza o inicio de sesión, o detenido por un error.
- Clasificación de entradas de transcripción: mensaje de la persona, respuesta del agente, paso de herramienta exitoso o fallido, o texto interno.
- Detección de fin de turno: si la respuesta del agente plantea una pregunta a la persona.
- Clasificación de Asks: tarea, efectos (lectura, escritura, ejecución, más allá de la máquina) y ruta (directa, plan, objetivo, revisión).
- Evaluación de reglas de práctica: el texto de cada regla es la pregunta, con posibilidad de ponderar la probabilidad según su uso pasado (peso configurable en `manifest.json`).
- Clasificación de planes: si un Ask continúa, implementa o modifica un plan.
- Ejecución local sin salida de datos de la máquina.
- No incluye generación de texto, tool calling nativo, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Monitorización de agentes en terminal: leer la pantalla de un agente y clasificar su estado en una de 7 categorías para que el harness decida si intervenir, esperar o notificar al usuario; el modelo nunca ve los hooks del harness, que se ponderan por separado.
- Registro estructurado de sesiones: clasificar cada entrada de la transcripción como mensaje humano, respuesta del agente, paso de herramienta correcto o fallido, o texto interno, para construir trazas auditables.
- Gestión de interrupciones: detectar si el último turno del agente contiene una pregunta al usuario y evitar que el sistema continúe sin respuesta humana.
- Enrutado de peticiones de agentes: clasificar la tarea, los efectos y la ruta de un Ask antes de ejecutarlo, de modo que las peticiones de escritura o ejecución puedan requerir confirmación explícita.
- Aplicación de políticas de práctica: evaluar reglas de dominio (por ejemplo, trading autónomo, machine learning o desarrollo de software) contra una petición concreta, con la posibilidad de ajustar la probabilidad según cuántas veces se ha aceptado esa regla en el pasado.
- Seguimiento de planes: determinar si una petición continúa un plan existente, lo implementa o lo modifica, para mantener la coherencia en flujos multi-paso.
- Despliegue en escritorio sin conexión: ejecutar la clasificación en CPU o en un Mac con Apple Silicon para entornos donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

Resultados publicados en la model card (versión 0.0.2, split de test con textos no vistos en entrenamiento):

| Adaptador | Cabeza | Métrica | Valor |
|---|---|---|---|
| `state` | Screen | accuracy | 0,981 (1.344 pantallas) |
| `state` | Transcript entry | accuracy | 1,000 (433) |
| `state` | Turn end | average precision | 0,931 (51) |
| `ask` | Task | micro F1 a 0,5 | 0,882 (1.000 Asks) |
| `ask` | Effects | micro F1 a 0,5 | 0,983 |
| `ask` | Route | accuracy | 0,944 |
| `ask` | Practice rules | mAP intra-pack (trading autónomo) | 0,871 |
| `ask` | Practice rules | mAP intra-pack (machine learning) | 0,830 |
| `ask` | Practice rules | mAP intra-pack (desarrollo de software) | 0,830 |

Comparación con la versión 0.0.1 sobre las mismas filas: mejora en pantallas (0,981 frente a 0,974, con muchas menos respuestas inseguras), en el plan que nombra un Ask (0,87 frente a 0,70) y en la tarea de los Asks propios de Fab7 (F1 0,72 frente a 0,62); empeora en reglas de práctica de desarrollo de software (0,83 frente a 0,93) y machine learning (0,83 frente a 0,85), y la ruta de los Asks propios queda en 0,79 frente a 0,88. El adaptador `ask` queda unos 0,02 por debajo de un fine-tune completo del mismo modelo en tarea y 0,03 a 0,04 en ranking de reglas, y dentro del ruido en efectos y ruta.

Latencias medidas en CPU sobre un Mac con Apple Silicon: lectura de pantalla (7 filas) ~76 ms, tarea, efectos y ruta de un Ask (17 filas) ~195 ms, y un pack de 20 reglas ~300 ms.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB y los pesos son int8, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifica ninguna; el modelo está pensado para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo y en CPU; las latencias publicadas corresponden a CPU en Apple Silicon.
- Despliegue mediante ONNX Runtime 1.20 o superior: cargar cada adaptador una vez con `LoraAdapter` y nombrarlo en las opciones de cada ejecución con `RunOptions.add_active_adapter`; configurar `session.disable_quant_qdq = 1` para que cada fila produzca su propia respuesta.
- Latencia: ~76 ms por pantalla (7 filas), ~195 ms por Ask (17 filas) y ~300 ms por pack de 20 reglas en CPU Apple Silicon.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| sense-xs (fab7hq) | Base DeBERTa-v3-xsmall + LoRA (~1,5 M por adaptador) | 256 tokens | Clasificación zero-shot por preguntas, local | Apache 2.0 | ONNX int8 |
| microsoft/deberta-v3-xsmall | No disponible en la información | No disponible | Encoder base de entailment | MIT (según el modelo original; no confirmado en la información) | Safetensors |
| MoritzLaurer/deberta-v3-xsmall-zeroshot-v2.0 | No disponible en la información | No disponible | Clasificación zero-shot NLI | No disponible | Safetensors |

No se dispone de datos de benchmarks comparativos directos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce un logit por par (texto, pregunta); no genera texto, código ni respuestas.
- Longitud máxima de 256 tokens; los textos más largos deben truncarse o dividirse, con posible pérdida de información.
- Idiomas soportados no declarados; el comportamiento multilingüe no está documentado.
- El adaptador `ask` rinde peor que un fine-tune completo en tarea y ranking de reglas, y la cabeza de reglas de práctica tiende a marcar más reglas de las que aplican (regresión respecto a 0.0.1 en software y machine learning).
- Riesgo de calibración dependiente del dominio: las preguntas y la calibración son datos editables en `manifest.json`, por lo que un cambio en las preguntas puede alterar el comportamiento sin reentrenar.
- Dependencia de un runtime concreto (ONNX Runtime 1.20+) y de opciones específicas (`disable_quant_qdq`, adaptadores LoRA); un uso incorrecto puede mezclar respuestas entre filas.
- Los datos de entrenamiento provienen de sesiones de harness y de etiquetado por modelos frontera con revisión humana, lo que puede introducir sesgos de esos modelos o de las reglas de etiquetado.
- No se documentan sesgos demográficos, lingüísticos ni de otro tipo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias de la base DeBERTa-v3-xsmall y del dataset NLI utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fab7hq/sense-xs
- Repositorio de Weft: https://github.com/fab7hq/weft
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Dataset de entrenamiento NLI: https://huggingface.co/datasets/MoritzLaurer/dataset_train_nli
