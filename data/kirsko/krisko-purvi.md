# Kirsko/krisko-purvi

## Resumen

Krisko Purvi (Криско Първи) es un modelo de lenguaje de tipo chatbot para búlgaro, desarrollado desde cero por Kristiyan Zaynelov (Kirsko). Se trata de un proyecto didáctico de escala muy reducida: un transformer decoder escrito a mano en PyTorch, sin uso de arquitecturas ni pesos preentrenados, con 4.802.171 parámetros (unos 19 MB) y un tokenizador a nivel de carácter con un vocabulario de 123 símbolos.

El modelo no pretende ser un asistente de conocimiento general. Su alcance es deliberadamente acotado: mantiene conversaciones breves de saludo y cortesía, responde sobre sí mismo (nombre, creador, fecha, limitaciones, conciencia, memoria), opina sobre temas cotidianos (aficiones, amigos, comida, familia, Bulgaria), ofrece consejos y motivación, y —lo más destacable— resuelve operaciones aritméticas sencillas (suma y resta hasta 999, multiplicación hasta 20×20, división con y sin resto) mediante cálculo interno en la propia red, sin calculadora.

Su relevancia es fundamentalmente pedagógica y de investigación sobre modelos pequeños: demuestra que una red de 4,8 M de parámetros puede aprender rutinas aritméticas con alta precisión en dominios acotados y reconocer cuándo una petición queda fuera de su alcance, en lugar de alucinar. No es un modelo apto para producción ni para uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder propio, escrito a mano en PyTorch (6 capas, 8 cabezas de atención, dimensión 256) |
| Parámetros totales | 4.802.171 (aproximadamente 19 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors) más config.json |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder implementado desde cero en `model.py`, sin recurrir a bibliotecas de modelos preentrenados. Consta de 6 capas, 8 cabezas de atención y una dimensión de modelo de 256, con un tokenizador carácter a carácter de 123 símbolos. El modelo se entrenó en una GPU NVIDIA A10G mediante HuggingFace Jobs: un entrenamiento inicial de 100 minutos (unas 108.000 pasos) seguido de ajustes finos con `--continue` de 45 y 20 minutos, con un coste total aproximado de 3,20 dólares. Los hiperparámetros principales fueron DIM=256, LAYERS=6, HEADS=8, BATCH=256 y LR=0,0008.

La innovación técnica más interesante es el mecanismo de cálculo aritmético: antes de responder, el modelo escribe el resultado en un borrador oculto en orden inverso (por ejemplo, `[58]47 плюс 38 е 85.`), operando primero las unidades y luego las decenas con acarreo, como se haría en papel. Ese borrador no se muestra al usuario. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional breve en búlgaro (saludos, despedidas, agradecimientos, preguntas de cortesía).
- Autodescripción: nombre, creador, fecha de creación y herramientas empleadas.
- Respuestas sobre sí mismo: conciencia, sentimientos, memoria, percepción visual, capacidad de aprendizaje, libre albedrío, comparación con modelos grandes.
- Conversación sobre temas cotidianos: aficiones, amigos, comida, familia y Bulgaria.
- Consejos y mensajes de motivación.
- Explicación de conceptos básicos: qué es la inteligencia artificial, qué es un transformer, cuántos parámetros tiene y dónde se entrenó.
- Aritmética: suma y resta hasta 999, multiplicación hasta 20×20 y de dos cifras por números hasta 12, división con y sin resto.
- Reconocimiento de múltiples notaciones aritméticas: «2 по 2», «2х2» (con x cirílica), «2 × 2», «2 пъти 2», «2 умножено по 2», «12 ÷ 4», «kolko e 2 po 2».
- Declaración explícita de límites: números superiores a 999, tres operandos simultáneos, decimales, potencias, raíces, multiplicaciones grandes y división por cero.
- Autoverificación ante la indicación «грешно е» (es incorrecto): recalcula la última operación y corrige o mantiene su respuesta.
- Reconocimiento de incomprensión ante fórmulas como «не това питах» o «не ме разбра».
- Repetición del nombre del usuario si es un nombre común («казвам се Иван»).
- Variabilidad de respuestas: una misma pregunta puede recibir formulaciones distintas.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia sobre transformers desde cero: el repositorio incluye `model.py`, `train.py` y `job_runner.py`, lo que permite reproducir el entrenamiento completo en una GPU A10G por unos pocos dólares y estudiar cada componente de la arquitectura.
- Demostración de aritmética en redes neuronales pequeñas: sirve para ilustrar cómo un modelo de 4,8 M de parámetros puede aprender a sumar, restar, multiplicar y dividir con acarreo mediante un borrador interno oculto, sin calculadora externa.
- Chatbot de escaparate o demo interactiva en búlgaro: el Space de Hugging Face permite probar el modelo en el navegador para presentar proyectos educativos de IA en charlas o talleres.
- Investigación sobre calibración y abstención: el modelo declara explícitamente cuándo una operación queda fuera de su alcance (14 de 15 casos), lo que lo convierte en un caso de estudio sobre cómo enseñar a un modelo pequeño a decir «no lo sé».
- Estudio de autoverificación: ante la corrección del usuario, el modelo distingue entre respuestas correctas (145 de 145) y errores introducidos deliberadamente (154 de 155), útil para analizar mecanismos de revisión en modelos reducidos.
- Base para experimentos de ampliación: al estar escrito a mano y ser reproducible, sirve como punto de partida para probar variaciones de dimensión, capas o cabezas y medir su efecto en tareas acotadas.
- Prototipo de asistente de dominio cerrado: ejemplifica cómo acotar el alcance de un chatbot a temas y operaciones concretas para evitar alucinaciones fuera de dominio.

## Benchmarks y rendimiento

El autor publica evaluaciones sobre ejemplos no vistos durante el entrenamiento para las tareas aritméticas y de autoverificación:

| Tarea | Resultado |
|---|---|
| Suma hasta 99 | 300 de 300 |
| Resta hasta 99 | 300 de 300 |
| Suma hasta 999 | 300 de 300 |
| Resta hasta 999 | 299 de 300 |
| Multiplicación hasta 20×20 | 441 de 441 |
| Dos cifras por número hasta 12 | 135 de 150 |
| División sin resto | 287 de 288 |
| División con resto | 191 de 200 |
| Multiplicación con notaciones «х», «×», «·», «пъти» | 360 de 360 |
| Reconoce que la operación excede sus capacidades | 14 de 15 |
| Verificación: operación correcta, dice que no se equivocó | 145 de 145 |
| Verificación: error introducido, se disculpa y corrige | 154 de 155 |
| Verificación: error propio real, se corrige | 0 de 15 |
| Verificación conversacional: respuesta correcta | 113 de 113 |
| Verificación conversacional: respuesta incorrecta | 87 de 87 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa unos 19 MB en safetensors y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; se entrenó en una NVIDIA A10G, pero la inferencia funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi.
- Opciones de despliegue: el repositorio proporciona `app.py` (interfaz web Gradio en el puerto 7860) y `chat.py` (chat de terminal), ejecutables con Python 3.9 o superior y PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamaño del modelo, la latencia esperada es de milisegundos en hardware moderno.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (chatbots desde cero en búlgaro con aritmética integrada y ~5 M de parámetros). Como referencia cualitativa, los modelos multilingües pequeños de uso general (por ejemplo, variantes de menos de 1.000 M de parámetros de familias como Qwen o Gemma) superan ampliamente su cobertura lingüística y de conocimiento, pero no están entrenados específicamente para aritmética con acarreo ni para la autoverificación en búlgaro que este modelo implementa.

## Limitaciones y advertencias

- No comprende el lenguaje en sentido general: reconoce temas conocidos y formulaciones cercanas a las del entrenamiento.
- No mantiene memoria de la conversación; cada mensaje se procesa de forma aislada, salvo cuando se le indica explícitamente que la respuesta anterior era incorrecta.
- No opera con números superiores a 999, decimales ni más de dos operandos a la vez; en multiplicaciones de dos cifras puede equivocarse.
- No detecta sus propios errores aritméticos reales: al recalcular suele volver a fallar (0 de 15 casos corregidos).
- Ante preguntas o nombres desconocidos puede responder de forma incorrecta o sin sentido.
- Las respuestas sobre conciencia y sentimientos son réplicas aprendidas, no una cognición real.
- Licencia no disponible: se desconoce si permite uso comercial; conviene contactar con el autor antes de cualquier uso productivo.
- Proyecto educativo sin mantenimiento garantizado ni evaluación estándar; no apto para producción.
- Riesgo de alucinación fuera de su dominio acotado, aunque el modelo declara límites en las operaciones aritméticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kirsko/krisko-purvi
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Kirsko/krisko-purvi
- Repositorio en GitHub: https://github.com/kristiqnzainleov/krisko-purvi
