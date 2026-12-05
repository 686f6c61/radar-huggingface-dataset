# insertmike/BotPsy-0.8B-q4f16_1-MLC

## Resumen

BotPsy-0.8B-q4f16_1-MLC es una conversión no oficial del modelo BotPsy-0.8B (desarrollado por Tether AI Research) al formato MLC-LLM con cuantización `q4f16_1`, empaquetada por el usuario insertmike. El objetivo es permitir la ejecución del modelo directamente en el navegador mediante WebLLM sobre WebGPU, sin necesidad de servidor ni instalación local. El modelo base es un fine-tune de Qwen3.5-0.8B, por lo que comparte su arquitectura y puede reutilizar la configuración de WebGPU que WebLLM ya distribuye para `Qwen3.5-0.8B-q4f16_1-MLC`.

Con 0,8 mil millones de parámetros, se trata de un modelo pequeño orientado a generación de texto y tool calling en entornos de cómputo limitado. La conversión conserva únicamente la torre de texto: la torre de visión del checkpoint original no está incluida. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en su carácter práctico: demuestra cómo desplegar un modelo conversacional con soporte de function calling íntegramente en el cliente (navegador), lo que habilita aplicaciones web con inferencia local, privacidad por diseño y sin costes de servidor. No obstante, al ser una conversión comunitaria sin benchmarks publicados, su evaluación debe basarse en el modelo original y en pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 0,8 mil millones (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits con activaciones en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (artefacto compilado para MLC-LLM / WebLLM) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `qvac/BotPsy-0.8B`, que a su vez es un fine-tune de Qwen3.5-0.8B. Por tanto, hereda la arquitectura transformer de Qwen3.5-0.8B, aunque la model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. La conversión a MLC no modifica los pesos: solo los transforma al formato compilado que WebLLM puede cargar en WebGPU, con cuantización `q4f16_1` (pesos en 4 bits, activaciones en fp16).

La innovación técnica relevante aquí no está en el modelo en sí, sino en el pipeline de despliegue: la conversión reutiliza la configuración de WebGPU ya existente para `Qwen3.5-0.8B-q4f16_1-MLC`, lo que simplifica la integración en WebLLM (versión 0.2.89 o superior). El resultado es un artefacto de 0,4 GB ejecutable en el navegador. No se dispone de información sobre técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en el navegador mediante WebLLM y WebGPU.
- Soporte de tool calling / function calling siguiendo la plantilla de chat de Qwen3.5 (bloques con etiquetas de llamada a función).
- Razonamiento multi-turno dentro de los límites de contexto del modelo base (no documentados en esta conversión).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión: no incluidas (la torre de visión del checkpoint original se ha eliminado).
- Ejecución local en el cliente, sin servidor, lo que permite privacidad de los datos de entrada.

## Casos de uso

- Asistentes conversacionales en aplicaciones web: el modelo puede gestionar diálogos multi-turno directamente en el navegador del usuario, sin enviar datos a un servidor, gracias a la integración con WebLLM sobre WebGPU.
- Herramientas de productividad con function calling: integrado en una web app, puede invocar funciones JavaScript del propio cliente (por ejemplo, crear recordatorios, consultar una API local o manipular el DOM) usando el formato de tool calling de Qwen3.5.
- Demos y prototipos de IA sin backend: útil para validar ideas de producto con inferencia local en cuestión de minutos, simplemente cargando el modelo desde Hugging Face en una página con WebLLM.
- Educación y experimentación: permite a desarrolladores e investigadores estudiar el comportamiento de un modelo de 0,8B cuantizado a 4 bits en un entorno controlado y reproducible en el navegador.
- Procesamiento de texto sensible en el cliente: al no requerir servidor, es adecuado para tareas donde la privacidad es prioritaria, como resumir notas personales o clasificar textos sin salir del dispositivo.
- Chatbots embebidos en documentación técnica: se puede integrar un asistente que responda preguntas sobre una API o manual, con tool calling para navegar a secciones concretas de la página.
- Pruebas de agentes ligeros: sirve como banco de pruebas para flujos de agente de un solo paso o pocos pasos, dado su tamaño reducido y su soporte de llamadas a funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de una ejecución en navegador vía WebGPU, no aplica VRAM de GPU dedicada en el sentido tradicional; el modelo se carga en memoria de GPU compartida o dedicada según el navegador. El repositorio pesa 0,4 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: cualquier GPU compatible con WebGPU (por ejemplo, GPUs integradas modernas, Apple Silicon, NVIDIA RTX serie 30/40, AMD RDNA 2 o superior). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por su tamaño (0,8B y cuantización de 4 bits); se espera que funcione en la mayoría de GPUs de consumo con soporte WebGPU.
- Opciones de despliegue: WebLLM (versión 0.2.89 o superior) sobre WebGPU; también podría ejecutarse con MLC-LLM en entornos nativos, aunque la model card se centra en WebLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BotPsy-0.8B-q4f16_1-MLC | 0,8B | no disponible | Apache 2.0 | Hugging Face (conversión comunitaria) | Ejecución en navegador vía WebLLM |
| Qwen3.5-0.8B-q4f16_1-MLC | 0,8B | no disponible | Apache 2.0 (según modelo base) | Hugging Face / WebLLM | Modelo base de referencia, misma arquitectura |
| qvac/BotPsy-0.8B | 0,8B | no disponible | Apache 2.0 | Hugging Face | Checkpoint original, incluye torre de visión |

## Limitaciones y advertencias

- Conversión no oficial: el autor indica explícitamente que es una conversión comunitaria; los pesos no están modificados, pero no hay garantía de soporte ni mantenimiento.
- Sin benchmarks publicados: no se dispone de métricas de rendimiento para esta conversión, por lo que su calidad debe validarse empíricamente.
- Pérdida de capacidades de visión: la torre de visión del modelo original no está incluida; solo admite texto.
- Contexto e idiomas no documentados: se desconoce la longitud de contexto efectiva y los idiomas soportados en esta conversión.
- Riesgo de alucinación: inherente a modelos de 0,8B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Dependencia de WebGPU: requiere un navegador compatible y una GPU con soporte WebGPU; el rendimiento puede variar significativamente entre dispositivos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `ATTRIBUTIONS.md` del repositorio para cumplir con las atribuciones del modelo original.
- Formato MLC: no es directamente compatible con otros runtimes (llama.cpp, vLLM, TGI); para esos entornos habría que usar el checkpoint original o convertirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/insertmike/BotPsy-0.8B-q4f16_1-MLC
- Modelo base: https://huggingface.co/qvac/BotPsy-0.8B
- WebLLM (GitHub): https://github.com/mlc-ai/web-llm
- MLC LLM: https://llm.mlc.ai
