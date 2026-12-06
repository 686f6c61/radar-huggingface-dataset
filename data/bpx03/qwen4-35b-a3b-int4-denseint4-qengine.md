# bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT4-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta version concreta la publica el usuario bpx03 y esta empaquetada especificamente para QEngine, el motor de inferencia del mismo autor. El objetivo es permitir ejecutar un modelo MoE de gran tamano en una sola GPU de 24 GB, o en dos GPUs sin necesidad de conexion P2P entre ellas.

La particularidad de este checkpoint (etiquetado como "B" dentro de la familia de checkpoints QEngine) es que tanto las capas de expertos como las capas densas (atencion y proyecciones Gated DeltaNet) estan cuantizadas a INT4 con tamano de grupo 128 y redondeo GPTQ. Esto reduce los bytes por paso de decodificacion, lo que se traduce en una decodificacion mas rapida a costa de una ligera perdida de calidad frente a la variante con capas densas en INT8.

Es relevante ahora porque demuestra una via practica para servir modelos MoE de decenas de miles de millones de parametros en hardware de consumo o semi-profesional, con decodificacion especulativa integrada (DFlash2) y soporte de torre de vision. El autor recomienda, no obstante, el checkpoint A-KF (KL 0.072) como opcion por defecto para QEngine 1.7.3 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de atencion y proyecciones Gated DeltaNet, cabecera MTP y torre de vision |
| Parametros totales | 23.803.242.899 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | aproximadamente 3B (indicado por el sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona prompts de hasta 90K tokens en pruebas de prefill) |
| Tipos de cuantizacion | INT4 con grupo de 128 y GPTQ en expertos, experto compartido, embeddings por capa y capas densas; cabecera MTP en el formato original |
| Idiomas soportados | no disponibles (el dataset de calibracion incluye prosa en varios idiomas, codigo y datos estructurados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint para QEngine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una cabecera de prediccion multi-token (MTP) y una torre de vision opcional. La model card menciona explicitamente proyecciones Gated DeltaNet dentro de las capas densas, lo que sugiere una arquitectura hibrida que combina atencion con mecanismos de estado recurrente lineal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO.

El proceso de cuantizacion si esta documentado: los expertos, el experto compartido, los embeddings por capa y las capas densas se redondean a INT4 con tamano de grupo 128 mediante GPTQ, usando retroalimentacion de error contra las activaciones del propio modelo sobre texto publico (codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas resueltas). La innovacion practica es la integracion con QEngine: decodificacion especulativa mediante el drafter DFlash2 (hasta +29 % en decodificacion de codigo), prefill paralelo en dos tarjetas (D3) y decodificacion con paralelismo tensorial.

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion de codigo, con aceleracion especifica mediante el drafter DFlash2 (hasta +29 % en decodificacion de codigo).
- Razonamiento matematico (el dataset de calibracion incluye respuestas matematicas resueltas).
- Llamadas a herramientas y function calling (las llamadas a herramientas forman parte del conjunto de calibracion).
- Procesamiento de datos estructurados.
- Capacidades multilingues (prosa en varios idiomas en el conjunto de calibracion).
- Vision, mediante la torre de vision incluida, activada con el flag `--vision 1`.
- Prediccion multi-token (cabecera MTP) para decodificacion especulativa.
- Servicio multi-conversacion concurrente (probado con 4 y 8 conversaciones simultaneas).

## Casos de uso

- Asistente de codigo en local: el checkpoint decodifica codigo a 510 tok/s en una RTX 3090 con el drafter DFlash2, lo que lo hace apto para autocompletado y generacion de funciones en un flujo de trabajo de desarrollo individual sin depender de la nube.
- Agentes con llamadas a herramientas: el modelo fue calibrado con llamadas a herramientas y datos estructurados, y QEngine expone un nombre de servicio (`qwen4-35b-a3b-qengine-int4`) que facilita integrarlo en orquestadores de agentes.
- Procesamiento de documentos largos: con tiempos de primer token de 0,96 s para 10K tokens y 9,60 s para 90K en una tarjeta (0,70 s y 6,07 s en dos), es viable para resumen y extraccion sobre contratos o informes extensos.
- Analisis de imagenes y documentos escaneados: la torre de vision permite tareas de descripcion, extraccion de campos y respuesta a preguntas sobre capturas o PDFs renderizados.
- Servicio multiusuario en un solo servidor: con 681 tok/s a 4 conversaciones y 857 tok/s a 8 en una tarjeta, puede atender a un equipo pequeno desde una unica GPU de 24 GB.
- Razonamiento matematico y tutoring: util para resolver y explicar problemas paso a paso, dado que el conjunto de calibracion incluye respuestas matematicas trabajadas.
- Despliegue en estaciones de trabajo con dos GPUs consumer: el prefill paralelo D3 y la decodificacion con paralelismo tensorial permiten aprovechar dos tarjetas sin interconexion P2P.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 (medida por el autor):

| Metrica | Valor |
|---|---|
| KL de siguiente token vs BF16 | 0.131 |
| Acuerdo top-1 | 85,4 % |
| NLL | 1.8556 (BF16: 1.8224) |

Rendimiento en RTX 3090 con valores por defecto del servidor:

| Escenario | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Un solo flujo, narrativa / codigo (tok/s) | 339 / 510 | 442 / 659 |
| 4 / 8 conversaciones (tok/s) | 681 / 857 | 918 / 1.230 |
| Prefill 10K / 90K tokens, tiempo al primer token | 0,96 s / 9,60 s | 0,70 s / 6,07 s (sin D3) |

Comparativa interna de checkpoints QEngine:

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---:|---|---|---|
| A-KF (recomendado) | rejilla kf de 4 bits | 0.072 | similar | 1 o 2 | 1.7.3+ |
| A-INT6 | 6 bits | 0.041 | 2 tarjetas: -8 a -10 % (1 conversacion), -25 % (4 a la vez) | 2 | 1.7.3+ |
| A | INT4 | 0.088 | referencia | 1 o 2 | 1.7.0+ |
| B (este) | INT4, densas INT4 | 0.131 | mas rapido que A | 1 o 2 | 1.7.0+ |

## Requisitos de hardware

- VRAM estimada: cabe en una sola GPU de 24 GB; el repositorio ocupa 44,0 GB, por lo que en dos tarjetas se reparte la carga.
- GPU recomendadas: RTX 3090 (mediciones oficiales del autor); cualquier GPU con 24 GB o mas deberia funcionar, y dos GPUs sin P2P son suficientes.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090; en dos tarjetas consumer se obtiene mayor throughput y menor latencia de prefill.
- Opciones de despliegue: QEngine 1.7.0 o superior mediante `server/run.sh`; el drafter DFlash2 requiere QEngine 1.7.2 o superior y se descarga aparte. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 0,96 s (10K) y 9,60 s (90K) en una tarjeta; decodificacion de 339 a 510 tok/s en un flujo y hasta 1.230 tok/s con 8 conversaciones en dos tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B (este checkpoint) | 23,8B (MoE, ~3B activos) | no disponible | 0.131 | no disponible | Hugging Face, QEngine |
| Qwen4-35B-A3B-INT4-DenseINT8-QEngine (A) | 23,8B (MoE) | no disponible | 0.088 | no disponible | Hugging Face, QEngine |
| Qwen4-35B-A3B-KF4-DenseINT8-QEngine (A-KF) | 23,8B (MoE) | no disponible | 0.072 | no disponible | Hugging Face, QEngine 1.7.3+ |
| Qwen4-35B-A3B-INT6-DenseINT8-QEngine (A-INT6) | 23,8B (MoE) | no disponible | 0.041 | no disponible | Hugging Face, QEngine 1.7.3+ |

No se dispone de datos para comparar con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Mayor error de cuantizacion de la familia: KL 0.131 frente a 0.072 del checkpoint recomendado A-KF, con un acuerdo top-1 del 85,4 %; no es la opcion adecuada si prima la fidelidad al modelo BF16.
- El propio autor recomienda A-KF como opcion por defecto con QEngine 1.7.3 o superior.
- Dependencia fuerte de QEngine: no hay indicios de compatibilidad con otros motores de inferencia, lo que limita la portabilidad.
- Licencia no declarada en la informacion disponible: es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier uso comercial.
- Idiomas soportados no declarados; el rendimiento fuera de los idiomas de calibracion puede degradarse.
- Longitud de contexto no declarada; las pruebas llegan a 90K tokens, pero no se confirma cual es el maximo soportado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva de las capas densas.
- La torre de vision solo se activa con el flag `--vision 1`; sin el, las capacidades multimodales no estan disponibles.
- El drafter DFlash2 es una descarga adicional y opcional; sin el, el rendimiento en codigo es menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint recomendado A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A (densas INT8): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Documentacion del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
