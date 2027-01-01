# Humsy/redress

## Resumen

Redress es un ajuste fino (fine-tune) de SmolLM2-135M-Instruct, el modelo pequeño de Hugging Face, entrenado por el usuario Humsy para una única tarea: actuar como agente de soporte de una tienda de ropa ficticia, respondiendo a clientes y decidiendo qué herramienta interna invocar con qué argumentos. Con 134,5 millones de parámetros, está diseñado para ejecutarse en dispositivos muy limitados, incluido un navegador en un teléfono móvil.

El modelo sigue el formato de conversación ChatML y emite un paso por línea; las líneas que comienzan por `>` representan llamadas a herramientas del sistema de la tienda (por ejemplo, `pull-up-account`). Sobre 1.001 conversaciones de prueba no vistas, el modelo acierta el 76% de las veces la herramienta y los detalles correctos, frente al 73% de Qwen3-8B con instrucciones extensas o el 47% de un clasificador con reglas.

Su relevancia actual radica en que demuestra que un modelo de 135 millones de parámetros puede superar a modelos de 8.000 millones en una tarea vertical concreta cuando se ajusta con datos específicos del dominio, con un coste de inferencia mínimo y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-135M-Instruct) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantización | No disponible (se ofrece formato GGUF sin detallar variantes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Redress parte de SmolLM2-135M-Instruct (Hugging Face, Apache 2.0) y se ajusta con todos los pesos. La arquitectura subyacente es un transformer decoder-only de 134,5 millones de parámetros; la model card no detalla dimensiones, número de capas ni longitud de contexto efectiva.

Los datos de entrenamiento son 8.021 conversaciones del Action-Based Conversations Dataset de ASAPP Research (licencia MIT), generadas por dos personas que interpretan cliente y empleado en cada chat. El entrenamiento se realizó de forma distribuida en diez ordenadores sin GPU, con cada equipo entrenando con una décima parte de los datos y promediando las copias del modelo tras cada una de las cuatro rondas. No se indica si hubo refuerzo por retroalimentación humana (RLHF) ni optimización por preferencias (DPO). No se han publicado Tokens de entrenamiento exactos.

## Capacidades

- Generación de respuesta en inglés en formato ChatML, siguiendo el flujo de una conversación de soporte.
- Selección y llamada de herramientas mediante líneas que empiezan por `>` (por ejemplo, `> pull-up-account: aaliyah okafor`), con extracción de los argumentos desde el mensaje del usuario.
- Decisión de si debe hablar, esperar o invocar una herramienta en cada turno (77% de acierto en la evaluación).
- Relleno de marcadores `{code}`, `{password}` y `{username}` que el programa cliente debe sustituir.
- Conocimiento limitado a los procedimientos de la tienda ficticia Redress y dominado por la estructura de las conversaciones del dataset.
- No se describen capacidades de razonamiento general, código, matemáticas, visión, audio ni agentes multi-paso fuera del dominio de atención al cliente.
- Solo inglés.

## Casos de uso

- Soporte automatizado de primer nivel en una tienda de ropa: el modelo gestiona conversaciones multi-turno, saluda, pide datos del cliente y emite llamadas a herramientas (`pull-up-account`, gestión de devoluciones) con argumentos derivados del texto.
- Enrutado de peticiones: decide si debe responder, esperar a la siguiente intervención del cliente o invocar una herramienta, lo que simplifica orQUESTar el flujo sin reglas externas complejas.
- Extracción de entidades para herramientas internas: a partir de texto libre (nombre completo, correo, ID de pedido) genera el argumento que espera el sistema, útil en CRMs ligeros.
- Asistente de devolución de pedidos: cadenas de conversación en las que el modelo pide nombre y pedido, consulta la cuenta y confirma la devolución; requiere validación programática de cada llamada.
- Despliegue en entornos de recursos mínimos: al tener 135 millones de parámetros y ofrecer GGUF, puede ejecutarse en un navegador en un móvil o en un contenedor sin GPU, por ejemplo para demos o pruebas A/B de flujos de soporte.
- Generación de datos sintéticos o de prueba para entrenar o evaluar otros clasificadores de intención y herramientas en dominios similares.
- Prototipado rápido de pipelines de function calling con Hugging Face Text Generation Inference (TGI) y endpoints compatibles.

## Benchmarks y rendimiento

Resultados sobre 1.001 conversaciones no vistas (intervalos de confianza del 95% entre paréntesis). Las dos filas con instrucciones extensas se evaluaron sobre 200 conversaciones por coste computacional.

| Métrica | Antes del ajuste (instrucciones largas) | Clasificador y reglas | Qwen3-8B con instrucciones largas | Redress |
|---|---|---|---|---|
| Herramienta correcta con los detalles correctos | 28% (24%–31%) | 47% (45%–50%) | 73% (69%–78%) | 76% (75%–78%) |
| Herramienta correcta | 46% (42%–50%) | 87% (85%–88%) | 81% (77%–85%) | 86% (84%–88%) |
| Sabe si hablar, esperar o usar herramienta | 60% (58%–62%) | 77% (76%–78%) | 63% (61%–65%) | 77% (77%–78%) |
| Encuentra la respuesta correcta entre 20 | 10% (6%–14%) | No disponible | No disponible | 32% (28%–36%) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: unos 270 MB en fp16, aproximadamente 140 MB en 8 bits y en torno a 70-100 MB en cuantizaciones GGUF de 4 a 8 bits (estimación a partir de 134,5 millones de parámetros).
- GPU recomendadas: innecesarias; cabe en cualquier GPU de consumo, incluso en integradas, y en CPU sin problema. No requiere A100, H100 ni RTX 4090.
- Consumo en consumer GPU: cabe holgadamente en tarjetas de gama baja (GTX 1650, RTX 3050) y se puede ejecutar solo en CPU.
- Opciones de despliegue: transformers (librería indicada en el repo), GGUF con llama.cpp u Ollama, y Text Generation Inference (etiquetas "text-generation-inference" y "endpoints_compatible"). El autor distribuye una demo web en Vercel que sugiere soporte en navegador.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo fue entrenado en diez ordenadores sin GPU, lo que orienta a un perfil de inferencia muy ligero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea (herramienta + detalles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humsy/redress | 134,5 M | No disponible | 76% (75%–78%) | Apache 2.0 | Hugging Face, GGUF, demo web |
| HuggingFaceTB/SmolLM2-135M-Instruct (base) | 134,5 M | No disponible | 28% (24%–31%) con instrucciones largas | Apache 2.0 | Hugging Face |
| Qwen3-8B (con instrucciones largas) | ~8.000 M | No disponible | 73% (69%–78%) | No disponible en la ficha | Hugging Face |
| Clasificador + reglas (línea base del autor) | No disponible | No disponible | 47% (45%–50%) | No disponible | No disponible |

La comparativa muestra que Redress iguala o supera a Qwen3-8B en precisión de llamadas a herramientas en el dominio Redress, con unas 60 veces menos parámetros, a costa de perder cualquier capacidad general fuera de la tienda.

## Limitaciones y advertencias

- Aproximadamente una de cada cuatro llamadas a herramientas evaluadas es incorrecta: cualquier sistema en producción debe validar y sanear los argumentos antes de ejecutar la acción. Nunca debe permitirse que el modelo mueva dinero por sí solo.
- El modelo espera una respuesta directa a la pregunta que acaba de formular; si el cliente cambia de tema o contesta con información distinta, puede registrar un dato erróneo.
- Puede inventar detalles y transcribir mal identificadores largos de forma ocasional.
- Entrenado con conversaciones interpretadas por personas remuneradas; el lenguaje de clientes reales difiere del de estos datos.
- Solo inglés y sin conocimiento fuera del dominio de la tienda ficticia Redress.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM2-135M-Instruct también debe cumplir Apache 2.0 y los datos ABD de ASAPP Research están bajo licencia MIT, por lo que conviene revisar las condiciones de atribución correspondientes.
- En cada turno conviene decidir el fin de la respuesta mediante la probabilidad de `<|im_end|>` (a partir del 50% es el turno del cliente) y comparar la probabilidad de `>` con la suma del resto de tokens antes de emitir una línea de herramienta; no debe elegirse solo el token más probable. Las líneas de herramienta deben generarse sin aleatoriedad.
- No se especifica la longitud de contexto ni los detalles de arquitectura en la model card; conviene verificarlos en los pesos antes de usos con historiales largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Humsy/redress
- Demo web: https://talk-to-redress.vercel.app
- Código, entrenamiento y pruebas: https://github.com/Aisha-Aliyu/redress
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset ABD (ASAPP Research): no se proporciona enlace directo en la información disponible
