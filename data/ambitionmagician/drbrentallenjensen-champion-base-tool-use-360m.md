# ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m

## Resumen

Champion Base Tool Use 360M es un modelo de lenguaje de 360 millones de parámetros especializado en tool calling, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Parte del modelo base SmolLM2-360M de HuggingFaceTB y se distribuye como GGUF cuantizado en Q4_K_M (270,6 MB), con licencia Apache-2.0. Su objetivo es ejecutar una única tarea de forma fiable: interpretar una petición, seleccionar la herramienta adecuada, emitir la llamada como JSON exacto dentro de etiquetas `tool_call`, esperar el resultado real y responder de forma anclada a los datos devueltos.

El modelo forma parte de una receta de tres tamaños (360M, 1,7B y 3B) que comparten el mismo comportamiento de tool calling, de modo que el desarrollador puede elegir el tamaño según su hardware sin cambiar el protocolo de interacción. Es relevante por su enfoque totalmente offline y su huella mínima: puede ejecutarse en un portátil modesto, una placa tipo Raspberry Pi, un kiosco sin conexión o un robot sin acceso a la nube, sin cuentas ni costes de API.

La ficha del autor reporta un salto en un examen sellado de tool use de 0,1375 (base) a 0,51875 (ajustado), con una tasa de JSON válido de 1,0. Se trata de un modelo de demostración gratuito; el autor comercializa aparte kits "Pro" con modelos mayores y bibliotecas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-360M) con adaptador LoRA fusionado |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | GGUF Q4_K_M (270,6 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo se construye sobre HuggingFaceTB/SmolLM2-360M, un transformer decoder-only de 361,8 millones de parámetros, al que se le fusiona un adaptador LoRA con rango 64 y alpha 128 entrenado específicamente para tool use. El entrenamiento se realizó en una GPU L4 de Modal con cuantización NF4 de 4 bits, durante 1.000 pasos de optimizador, sobre un conjunto de 22.000 ejemplos de entrenamiento y 1.200 de validación que cubren un repertorio de 38 herramientas. El ajuste se centró en un único tema: tool calling.

El protocolo de entrenamiento exige que las llamadas se emitan como JSON exacto dentro de etiquetas `tool_call`, que el modelo espere la respuesta real de la herramienta y que la respuesta final se base estrictamente en los datos recibidos. Además, se le entrenó con reflejos de seguridad para rechazar acciones destructivas y no fabricar resultados de herramientas que no haya recibido. El prompt format esperado usa los marcadores `<|system|>`, `<|user|>` y `<|assistant|>`, con un mensaje de sistema que instruye sobre el formato JSON y las reglas de anclaje.

## Capacidades

- Generación de llamadas a herramientas en JSON exacto dentro de etiquetas `tool_call`, sobre un repertorio de entrenamiento de 38 herramientas.
- Tool calling y function calling con esquemas definidos por el código anfitrión.
- Respuestas ancladas a los resultados devueltos por las herramientas (grounded answers).
- Reflejos de seguridad: rechazo de acciones destructivas y prohibición de inventar resultados de herramientas.
- Ejecución totalmente offline en entornos sin conexión.
- Generación de texto en inglés como capacidad base heredada de SmolLM2-360M.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades multimodales.

## Casos de uso

- Asistentes de automatización en el hogar: el modelo puede interpretar peticiones como "enciende la luz del salón" y emitir la llamada JSON a la herramienta correspondiente, ejecutándose en una Raspberry Pi sin conexión a la nube.
- Kioscos y terminales sin conexión: en entornos con conectividad restringida (aeropuertos, fábricas, zonas rurales), el modelo gestiona consultas de herramientas locales como estado de inventario o información de servicios sin depender de APIs externas.
- Robótica de borde: en robots que no pueden enviar datos a la nube, el modelo traduce instrucciones en lenguaje natural a llamadas de herramientas de control, con la ventaja de que el código anfitrión mantiene el control último sobre la ejecución.
- Prototipado rápido de agentes: al tener un formato de llamada fijo y una tasa de JSON válido reportada de 1,0, sirve para validar pipelines de agentes y esquemas de herramientas antes de escalar a modelos mayores de la misma receta (1,7B o 3B).
- Enrutamiento de consultas en pipelines de datos: el modelo puede clasificar una petición y seleccionar la herramienta o función adecuada dentro de un flujo de procesamiento por lotes, con un coste computacional mínimo.
- Educación y demostraciones de tool calling: por su tamaño reducido y su licencia permisiva, es adecuado para talleres y entornos de aprendizaje donde se enseña cómo funciona el ciclo petición-llamada-resultado-respuesta.
- Integración en aplicaciones de escritorio con llama.cpp: cualquier aplicación que ya use llama.cpp puede cargar el GGUF y añadir capacidades de llamada a herramientas sin infraestructura adicional.

## Benchmarks y rendimiento

El autor reporta resultados en un examen sellado propio de 160 ejemplos de tool use, congelado antes del entrenamiento:

| Metrica | Base (SmolLM2-360M) | Ajustado (Champion 360M) | Delta |
|---|---|---|---|
| Exact-match en examen sellado | 0,1375 | 0,51875 | +0,38125 |
| Tasa de JSON válido | no disponible | 1,0 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte explícitamente que el delta del examen sellado demuestra aprendizaje sobre su distribución de tool use, no dominio de las herramientas del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 270,6 MB, por lo que la inferencia cabe en menos de 1 GB de memoria en la mayoría de configuraciones.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (por ejemplo, GTX 1050 o superior).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años, así como en placas integradas y en CPU.
- Opciones de despliegue: Ollama (el autor publica el modelo en su registro), llama.cpp y cualquier runner compatible con GGUF. El Modelfile de Ollama ya configura el prompt format.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Champion Base Tool Use 360M | 361,8M | 512 tokens | Tool calling especializado | Apache-2.0 | GGUF en HF y Ollama |
| SmolLM2-360M (base) | 361,8M | no disponible en la información | Modelo generalista | Apache-2.0 | HF |
| SmolLM2-1.7B | 1,7B (según receta del autor) | no disponible en la información | Generalista / base de la receta | Apache-2.0 | HF |
| Champion 1.7B / 3B (misma receta) | 1,7B / 3B | no disponible en la información | Tool calling especializado | no disponible en la información | no disponible en la información |

La ventaja diferencial del Champion 360M frente al SmolLM2-360M base es el ajuste específico para tool calling, que eleva el exact-match en el examen sellado del autor de 0,1375 a 0,51875. Frente a los modelos mayores de la misma receta, ofrece la misma interfaz de llamada con una huella mucho menor, a costa de una capacidad general más limitada.

## Limitaciones y advertencias

- Es un modelo pequeño: el propio autor advierte que los modelos pequeños pueden ser fluidos y equivocarse, por lo que recomienda verificar cualquier resultado crítico.
- Longitud de contexto de 512 tokens: los esquemas de herramientas y las salidas de herramientas extensas quedan fuera de la forma de entrenamiento; hay que mantener los prompts compactos.
- El modelo solo emite llamadas; el código anfitrión decide qué se ejecuta realmente. Debe mantenerse una supervisión humana o una lista blanca estricta delante de cualquier acción destructiva.
- El delta del examen sellado mide aprendizaje sobre la distribución del autor, no el rendimiento con las herramientas concretas del usuario; es necesario probarlo con el propio harness antes de usarlo en producción.
- Riesgo de alucinación inherente a modelos de este tamaño, aunque se entrenó para no fabricar resultados de herramientas.
- Solo soporta inglés; no hay capacidades multilingües.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base SmolLM2-360M.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El autor comercializa kits "Pro" aparte; el modelo publicado es la versión de demostración gratuita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m
- Modelo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Página del autor (kits Pro): https://drbrentallenjensen.gumroad.com
