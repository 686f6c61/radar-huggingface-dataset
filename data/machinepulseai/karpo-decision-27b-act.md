# MachinePulseAI/karpo-decision-27B-act

## Resumen

Karpo Decision 27B Act es un modelo de decisión para agentes de navegador desarrollado por MachinePulseAI (Karpo). No es un modelo generativo al uso: en cada paso sobre una página web lee una lista numerada de elementos, una captura de pantalla, un resumen del objetivo y los efectos de las últimas acciones, y selecciona la opción más probable entre las disponibles (una acción o uno de siete tipos de finalización). Funciona con un único forward pass, sin muestreo ni generación de texto, leyendo directamente las probabilidades sobre los códigos de opción mediante un readout lineal.

El modelo es el componente "System 1" de karpo-browser, el agente de navegador open source de Karpo, y se publica junto a él. Se obtiene por fine-tuning desde Karpo Decision 27B (modelo general de decisión no publicado) sobre Qwen/Qwen3.8-27B, un modelo multimodal con codificador de visión propio. Cuenta con 26.085 millones de parámetros en bf16 y una ventana de contexto de 32.768 tokens por secuencia.

Su relevancia radica en la arquitectura de dos niveles: como System 1 rápido y barato (unos 931 ms de mediana por decisión en KBB) que se combina con un System 2 (DeepSeek V4.1 Flash) para tareas de razonamiento. Según datos del autor, esta combinación alcanza un 84% de acierto en las 38 tareas core de Browserbase Benchmark v2 con un coste de 0,096 dólares por tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B) con readout lineal sobre códigos de opción |
| Parámetros totales | 26.085.330.160 (26,1B en bf16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por secuencia (por defecto en el código de inferencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con codificador de visión propio, y se post-entrena primero como Karpo Decision 27B (modelo general de decisión, no distribuido) y después se ajusta específicamente para acciones web. La innovación clave es el mecanismo de decisión: en lugar de generar texto, el modelo realiza un único forward pass y aplica un readout lineal en fp32 de dimensiones 255 × 5.120 sobre los códigos de las opciones disponibles, devolviendo directamente la distribución de probabilidad sobre las acciones posibles.

El modelo se entrena con y sin capturas de pantalla, de modo que funciona también cuando no se envía imagen. Las preguntas que resuelve son de tres tipos: elección única por paso (acciones sobre elementos, acciones de página y siete finalizaciones), una elección de seguimiento para las acciones `FILL` y `SELECT`, y una pregunta sí/no sobre si el agente está entrando en un bucle. En karpo-browser, cada petición admite hasta unas 32.000 tokens y 255 opciones; la entrada mediana es de 7,3k a 7,7k tokens, captura incluida. Si una petición excede el contexto, se divide por preguntas manteniendo el estado completo en cada parte; una pregunta que no cabe con su estado se rechaza, nunca se trunca. No se han publicado detalles sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Decisión de acciones web: selecciona en cada paso la acción más probable entre las opciones numeradas de la página (clics, rellenos, selecciones, navegación) o una de siete finalizaciones.
- Procesamiento multimodal: acepta texto y captura de pantalla, y funciona también sin imagen.
- Relleno de formularios: elección de seguimiento específica para las acciones `FILL` y `SELECT`.
- Detección de bucles: responde a una pregunta sí/no sobre si el agente está repitiendo pasos sin progreso.
- Lectura de cambios de página: incorpora los efectos de las últimas acciones para mantener el estado del objetivo.
- Inferencia determinista: sin muestreo ni generación de texto, con probabilidades leídas directamente sobre las opciones.
- Integración como System 1: diseñado para combinarse con un modelo System 2 (por ejemplo, DeepSeek V4.1 Flash) en arquitecturas de agente de dos niveles.
- No soporta tool calling genérico, agentes multi-paso autónomos ni generación de texto libre: su función es la clasificación de acciones en un bucle de agente externo.

## Casos de uso

- Automatización de tareas de navegador de extremo a extremo: integrado en karpo-browser como System 1, permite completar tareas en sitios en vivo (reservas, compras, consultas) con un System 2 que planifica; el modelo decide cada acción concreta en unos 931 ms de mediana.
- Relleno automatizado de formularios web: la elección de seguimiento para `FILL` y `SELECT` permite seleccionar el valor correcto entre las opciones disponibles, útil en procesos de alta de usuarios o solicitudes.
- Testing de interfaces y QA automatizado: el modelo puede recorrer flujos de una aplicación web y decidir acciones paso a paso, detectando además cuándo el agente entra en un bucle.
- Agentes de atención al cliente en portales web: combinado con un System 2, puede gestionar la navegación por portales de soporte para resolver consultas que requieren interactuar con formularios y menús.
- Extracción de datos de sitios dinámicos: al interpretar la lista de elementos y la captura, puede decidir qué elementos interactivos usar para llegar a la información objetivo.
- Investigación en agentes de dos niveles: sirve como referencia open source (Apache-2.0) para estudiar arquitecturas System 1/System 2 en agentes de navegador, con un modelo de decisión determinista y de bajo coste por paso.
- Automatización de flujos internos con contexto largo: su ventana de 32.768 tokens y la entrada mediana de 7,3k a 7,7k tokens permiten manejar páginas complejas con muchos elementos y estado acumulado.

## Benchmarks y rendimiento

Datos declarados por el autor (automedidos, no verificados en el board de KBB):

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| Karpo BrowserBench (KBB) 1.0, split privado (1.794 instrucciones) | Tasa de finalización | 35,5% | Todos los pasos correctos; automedido |
| Karpo BrowserBench (KBB) 1.0, split privado | Precisión por paso | 78,5% | Automedido |
| Karpo BrowserBench (KBB) 1.0, total 2.748 instrucciones | Tasa de finalización | 35,3% | Automedido |
| Karpo BrowserBench (KBB) 1.0, total 2.748 instrucciones | Precisión por paso | 78,3% | Automedido |

Resultados del sistema completo (karpo-browser con DeepSeek V4.1 Flash como System 2), también según el autor:

| Conjunto de tareas | Precisión | Tiempo por tarea | Coste de modelo por tarea | Ejecuciones |
|---|---|---|---|---|
| 38 tareas core de Browserbase Benchmark v2 | 84% | 218 s | 0,096 USD | media de 8 |
| Las 102 tareas | 86% | 201 s | 0,096 USD | media de 3 (configuración final) |

El autor indica que, en el board de 19 de noviembre de 2026, ninguno de los 91 registros alcanza el 80% en menos de 250 s y 0,15 USD por tarea. La latencia mediana por decisión es de 931 ms en KBB (una petición a la vez, sin aceleración de inferencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 26,1B parámetros en bf16, el peso de los pesos ronda los 52 GB, por lo que se necesita al menos una GPU de 80 GB (A100/H100) para bf16 sin cuantizar.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16; no se especifican requisitos oficiales.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bf16 sin cuantización; no se han publicado cuantizaciones GGUF ni versiones de menor precisión.
- Opciones de despliegue: la model card menciona el código de inferencia propio (con contexto por defecto de 32.768 tokens) y la librería transformers; no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 931 ms por decisión en KBB con una petición a la vez y sin aceleración de inferencia; no se han publicado cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karpo Decision 27B Act | 26,1B | 32.768 tokens | Decisión de acciones web (System 1) | Apache-2.0 | Hugging Face (MachinePulseAI) |
| Karpo Decision 31B | no disponible | no disponible | Decisión de acciones web (System 1) | no disponible | Hugging Face (MachinePulseAI) |
| Qwen/Qwen3.8-27B | ~27B | no disponible | Modelo multimodal generativo (base) | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada. La comparación con agentes completos (por ejemplo, los registros del board de Browserbase Benchmark v2 citados por el autor) no es directa, ya que Karpo Decision 27B Act es solo el componente System 1 de un agente de dos niveles.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni razonamiento; solo elige entre opciones predefinidas.
- Dependencia de la lista de opciones: la calidad depende de que el entorno proporcione una lista numerada correcta de elementos y acciones de la página.
- Resultados automedidos: las cifras de KBB y de Browserbase Benchmark v2 no están verificadas en el board oficial; el autor lo indica explícitamente.
- Tasa de finalización baja en KBB: un 35,3-35,5% de instrucciones completadas con todos los pasos correctos, lo que limita su uso autónomo sin un System 2.
- Contexto limitado a 32.768 tokens: las peticiones que no caben se rechazan en lugar de truncarse, lo que puede requerir dividir la tarea.
- Idiomas soportados no disponibles: no se especifica el rendimiento multilingüe.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni de menor precisión, lo que dificulta el despliegue en hardware de consumo.
- Riesgo de bucles: aunque incluye una pregunta específica de detección de bucles, el agente puede quedar atascado en páginas ambiguas o con elementos cambiantes.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B.
- Sin datos sobre sesgos, alucinación o robustez frente a páginas adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MachinePulseAI/karpo-decision-27B-act
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo relacionado (Karpo Decision 31B): https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Benchmark KBB: https://karpo.ai/benchmarks/browserbench
- Browserbase Benchmark v2: https://stagehand.dev/evals
- Plataforma API: https://platform.karpo.ai
- Licencia: https://huggingface.co/MachinePulseAI/karpo-decision-27B-act/blob/main/LICENSE
