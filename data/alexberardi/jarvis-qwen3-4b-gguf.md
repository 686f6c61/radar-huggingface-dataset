# alexberardi/jarvis-qwen3-4b-GGUF

## Resumen

Jarvis Qwen3 4B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B de Alibaba, publicado por el usuario alexberardi en Hugging Face. El modelo está especializado en las tareas de "Jarvis Automation", un asistente de voz privado y autoalojado: seleccionar la herramienta adecuada ante una petición hablada (luces, temporizadores, recordatorios, listas, control del escritorio y del navegador), rellenar sus argumentos a partir de lo dicho y enrutar entre respuestas rápidas, acciones de escritorio y encargos en segundo plano.

Se distribuye únicamente en formato GGUF con cuantización Q4_K_M (2,5 GB de repositorio), con el LoRA ya fusionado en los pesos, de modo que funciona como reemplazo directo de Qwen/Qwen3-4B-GGUF: misma arquitectura, tamaño, contexto y plantilla de chat. El modelo base cuenta con 4.022.468.096 parámetros y licencia Apache 2.0.

Su relevancia es acotada: no es un modelo de propósito general mejorado, sino un especialista en tool calling para un ecosistema concreto. Fuera de Jarvis, el autor indica que debe esperarse el comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivada de Qwen/Qwen3-4B; ajuste LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. Sobre él se aplicó un LoRA con r=16, alpha=32, dropout 0,05, sobre todas las proyecciones de atención y MLP. El conjunto de entrenamiento consta de 479 conversaciones (media de aproximadamente 3.800 tokens cada una) con el system prompt completo de Jarvis y su lista de herramientas, escritas y respondidas por un modelo profesor de mayor tamaño, con cada respuesta validada contra la llamada de herramienta esperada antes de usarse. Posteriormente el LoRA se fusionó en los pesos base, se convirtió con llama.cpp y se cuantizó a Q4_K_M.

No se aplicó RLHF ni DPO según la información disponible; el ajuste es supervisado sobre datos sintéticos filtrados por corrección de la llamada a herramienta. La innovación técnica destacable es la preservación de la plantilla de chat y del formato de tool calling de Qwen3, lo que permite usarlo con `llama-server` sin cambios en la integración.

## Capacidades

- Llamada a herramientas (tool calling / function calling) para el conjunto de herramientas de Jarvis: luces, temporizadores, recordatorios, listas, escritorio y navegador.
- Relleno de argumentos de herramientas a partir de lenguaje natural hablado.
- Enrutamiento entre tres modos: respuesta directa, acción en el escritorio y encargo en segundo plano, incluido el caso de control por computador desactivado.
- Control de computador básico (tareas de navegador y escritorio sobre sitios y aplicaciones locales de prueba).
- Modo de razonamiento (thinking mode) de Qwen3, con sus etiquetas think.
- Generación de texto conversacional multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de voz doméstico: el modelo traduce una petición hablada ("pon un temporizador de diez minutos") en una llamada de herramienta con argumentos correctos, que es exactamente la tarea para la que fue ajustado.
- Automatización de recordatorios y listas: integrado en un servidor local, gestiona la creación y consulta de recordatorios y listas a partir de lenguaje natural sin necesidad de interfaz gráfica.
- Control de escritorio y navegador en un entorno autoalojado: ejecuta tareas sencillas sobre aplicaciones locales; los resultados del autor muestran mejora en fixtures fáciles (6/15 frente a 1/15 del base), aunque sigue siendo limitado.
- Enrutamiento de peticiones en un pipeline de agentes: decide si una solicitud se responde al momento, requiere acción en el escritorio o debe lanzarse como tarea en segundo plano, lo que permite construir un orquestador ligero sobre él.
- Despliegue en hardware modesto: al ser un GGUF Q4_K_M de 2,5 GB, cabe en equipos de consumo y sirve para prototipar asistentes de voz sin GPU dedicada.
- Base para fine-tunes propios de tool calling: al estar bajo Apache 2.0 y mantener la plantilla de Qwen3, puede reutilizarse como punto de partida para otros conjuntos de herramientas.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando con Qwen3 4B Q4_K_M original, con los prompts y herramientas de Jarvis, 3 ejecuciones por caso, en llama.cpp sobre CPU:

| Evaluacion | Qwen3 4B Q4_K_M original | Este build |
|---|---|---|
| Llamadas voz/herramienta, conjunto ciego D: casos correctos en las 3 ejecuciones | 175 / 286 | 198 / 286 |
| Llamadas voz/herramienta, conjunto ciego D: ejecuciones correctas | 534 / 858 | 613 / 858 |
| Enrutamiento: casos correctos en las 3 ejecuciones | 76 / 113 | 81 / 113 |
| Enrutamiento: ejecuciones correctas | 234 / 306 | 254 / 306 |
| Control de computador, fixtures faciles (5 tareas x 3) | 1 / 15 | 6 / 15 |
| Control de computador, fixtures dificiles (5 tareas x 3) | 0 / 15 | 0 / 12 |

El conjunto ciego D son 286 peticiones habladas escritas de forma independiente a los datos de entrenamiento. El autor señala que las mejoras se limitan a los prompts y herramientas de Jarvis y que no se repitieron benchmarks generales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el archivo Q4_K_M, más overhead de contexto; cabe en GPUs de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU, que es la configuración usada en las evaluaciones del autor.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Despliegue: llama.cpp (`llama-server`) es el soporte indicado por el autor, con la plantilla de chat estándar de Qwen3; también es compatible con Ollama y otros runners GGUF.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que la velocidad es la misma que la del Qwen3-4B-GGUF original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jarvis Qwen3 4B (este) | 4.022 M | no disponible | Tool calling para Jarvis | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-4B | 4.022 M | no disponible | Proposito general | Apache 2.0 | safetensors y GGUF |
| Qwen/Qwen3-4B-GGUF | 4.022 M | no disponible | Proposito general | Apache 2.0 | GGUF (varias cuantizaciones) |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las mejoras medidas son específicas de los prompts y herramientas de Jarvis; fuera de ese entorno el comportamiento es el del modelo base.
- El control de computador sigue fallando en las tareas difíciles: 0/12 en fixtures difíciles, sin mejora frente al base.
- Riesgo de alucinación en la selección de herramientas y en el relleno de argumentos fuera de la distribución de entrenamiento; el conjunto de entrenamiento es pequeño (479 conversaciones).
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen3-4B.
- Idiomas soportados no declarados; el ajuste se orienta a peticiones habladas en el idioma de los datos de entrenamiento, no especificado.
- Solo se publica la cuantización Q4_K_M; no hay versiones de mayor precisión en este repositorio.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B.
- Repositorio sin descargas ni likes y creado recientemente: no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/alexberardi/jarvis-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF del modelo base: https://huggingface.co/Qwen/Qwen3-4B-GGUF
