# Kirsko/krisko-purvi

## Resumen

Криско Първи (Krisko Purvi) es un modelo de lenguaje conversacional en búlgaro, desarrollado desde cero por el autor individual Kristiyan Zaynelov y publicado en Hugging Face el 12 de noviembre de 2026. Se trata de un transformer decoder escrito a mano en PyTorch, sin uso de modelos preentrenados ni arquitecturas de terceros, con 4 802 171 parámetros (aproximadamente 19 MB) y un tokenizador a nivel de carácter con un vocabulario de 123 símbolos.

El modelo es un proyecto educativo y de investigación cuyo objetivo explícito es demostrar que es posible entrenar un chatbot funcional en búlgaro partiendo únicamente de Python y PyTorch. No es un asistente de conocimiento general: reconoce un conjunto limitado de temas y responde con réplicas aprendidas. Su capacidad más destacada es la aritmética básica (sumas y restas hasta 999, multiplicaciones hasta 20×20, divisiones con y sin resto), que el propio modelo calcula en una "borrador oculto" escribiendo el resultado al revés dígito a dígito.

Su relevancia ahora reside en su carácter didáctico y en los resultados medidos sobre conjuntos de prueba no vistos durante el entrenamiento, que muestran una precisión notable en tareas aritméticas acotadas pese al reducido tamaño del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder escrito a mano (6 capas, 8 cabezas de atención, dimensión 256) |
| Parámetros totales | 4 802 171 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | research-and-education-only (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 6 capas con 8 cabezas de atención y dimensión de representación de 256, implementado íntegramente en `model.py` sin recurrir a bibliotecas de arquitecturas predefinidas. El tokenizador opera carácter a carácter con un vocabulario de 123 símbolos, lo que elimina la necesidad de un tokenizador BPE o SentencePiece externo.

El entrenamiento se realizó en una GPU NVIDIA A10G en Hugging Face Jobs: primero desde cero durante 100 minutos (aproximadamente 108 000 pasos), y después con dos fases de ajuste adicionales (`--continue`) de 45 y 20 minutos, con un coste total aproximado de 3,20 dólares. Los hiperparámetros indicados en la tarjeta del modelo son DIM=256, LAYERS=6, HEADS=8, BATCH=256 y LR=0,0008. No se detalla en la información disponible la composición del conjunto de datos de entrenamiento ni si se emplearon técnicas de alineación como RLHF o DPO. La innovación técnica destacable es el mecanismo de cálculo aritmético interno: el modelo produce una borrador oculta en la que escribe el resultado de atrás hacia adelante (por ejemplo, `[58]47 плюс 38 е 85.`), emulando la suma manual con acarreo, sin mostrar dicha borrador al usuario.

## Capacidades

- Saludos y conversación breve en búlgaro ("здрасти", "как си?", "благодаря", "чао").
- Autodescripción: nombre, creador, fecha de creación y tecnologías empleadas.
- Respuestas sobre sí mismo: conciencia, emociones, memoria, capacidad de aprendizaje, voluntad libre, comparación con modelos grandes.
- Temas cotidianos: aficiones, amigos, comida, familia, Bulgaria, consejos y motivación.
- Explicación de qué es la inteligencia artificial y un transformer, número de parámetros y ubicación del entrenamiento.
- Aritmética: sumas y restas con números hasta 999, multiplicación hasta 20×20 y de número de dos cifras por número hasta 12, división con y sin resto.
- Reconocimiento de múltiples notaciones aritméticas: "2 по 2", "2х2" (con la x cirílica), "2 × 2", "2 пъти 2", "2 умножено по 2", "12 ÷ 4", "kolko e 2 po 2".
- Reconocimiento de límites: declara que no puede con números mayores que 999, tres números a la vez, decimales, potencias, raíces, divisiones por cero o multiplicaciones demasiado grandes.
- Autoverificación ante la frase "грешно е": recalcula la última operación y corrige o mantiene su respuesta.
- Reconocimiento de incomprensión: ante "не това питах" o "не ме разбра" se disculpa y pide que se reformule.
- Repetición del nombre del usuario si está entre los nombres comunes ("казвам се Иван").
- Variabilidad: puede responder a una misma pregunta con distintas palabras.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: el repositorio incluye `train.py`, `model.py` y `job_runner.py`, lo que permite reproducir el pipeline completo de entrenamiento en una GPU A10G por menos de 4 dólares.
- Enseñanza de arquitecturas transformer: el código de `model.py` implementa a mano un decoder completo, útil para explicar atención, embeddings y decodificación en asignaturas de machine learning.
- Prototipado de chatbots con tokenizador a nivel de carácter: sirve como base para experimentar con tokenizadores alternativos y medir el efecto en el rendimiento de modelos pequeños.
- Evaluación de mecanismos de cálculo interno: el modo de borrador invertido es un caso de estudio reutilizable para investigar cómo modelos diminutos pueden resolver aritmética sin calculadora externa.
- Práctica de evaluación de modelos: las tablas de la tarjeta (sumas, restas, multiplicaciones, divisiones y autoverificación) ofrecen un protocolo reproducible de evaluación sobre datos no vistos.
- Chat de entretenimiento en búlgaro en el espacio de Hugging Face: el modelo se ejecuta en el navegador mediante el Space `Kirsko/krisko-purvi` para conversación breve y cálculo aritmético básico.
- Integración en aplicaciones de interfaz local: los scripts `app.py` (interfaz web en el puerto 7860) y `chat.py` (chat de terminal) permiten desplegar el modelo en local con Python 3.9 o superior.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre ejemplos no vistos durante el entrenamiento:

| Tarea | Resultado |
|---|---|
| Suma hasta 99 | 300 de 300 |
| Resta hasta 99 | 300 de 300 |
| Suma hasta 999 | 300 de 300 |
| Resta hasta 999 | 299 de 300 |
| Multiplicación hasta 20×20 | 441 de 441 |
| Número de dos cifras por número hasta 12 | 135 de 150 |
| División sin resto | 287 de 288 |
| División con resto | 191 de 200 |
| Multiplicación escrita con "х", "×", "·", "пъти" | 360 de 360 |
| Reconoce que la operación excede sus capacidades | 14 de 15 |

| Caso de autoverificación ante "грешно е" | Resultado |
|---|---|
| La operación era correcta y responde que no se equivocó | 145 de 145 |
| Error introducido a propósito y se disculpa con el resultado correcto | 154 de 155 |
| Error propio real y se corrige | 0 de 15 |
| Verificación en réplicas conversacionales (respuesta correcta) | 113 de 113 |
| Verificación en réplicas conversacionales (respuesta incorrecta) | 87 de 87 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 MB de pesos en precisión de entrenamiento; el consumo real de memoria de un transformer de 4,8 millones de parámetros es previsiblemente muy inferior a 1 GB, aunque no se publica una cifra concreta.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en NVIDIA A10G y el modelo cabe con holgura en RTX 4090, RTX 3090, RTX 3060 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y en la mayoría de CPU.
- Opciones de despliegue: los scripts propios `app.py` (interfaz web en el puerto 7860) y `chat.py` (terminal); no consta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirsko/krisko-purvi | 4,8 M | no disponible | Aritmética básica hasta 999 con más del 99 % en sumas y restas; sin benchmarks estándar | research-and-education-only | Hugging Face y GitHub |
| GSM8K u otros modelos pequeños de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformer decoder búlgaro entrenado desde cero a escala de millones de parámetros).

## Limitaciones y advertencias

- No comprende el lenguaje en sentido general: reconoce temas conocidos y formulaciones cercanas, y ante preguntas desconocidas o nombres no familiarizados puede responder de forma errónea o sin sentido.
- No mantiene memoria de la conversación: solo ve el intercambio anterior cuando se le indica que se ha equivocado; por lo demás, cada mensaje se procesa de forma aislada.
- No calcula con números mayores que 999, decimales ni más de dos números a la vez; en multiplicación de números de dos cifras comete errores con cierta frecuencia y no detecta sus propios fallos.
- La autoverificación de errores propios aritméticos es nula (0 de 15): si se equivoca, al recalcular suele volver a equivocarse.
- Las respuestas sobre conciencia y emociones son réplicas aprendidas, no reflejo de conciencia real.
- Licencia restringida a investigación y educación: no se autoriza el uso comercial.
- El modelo está orientado exclusivamente a un proyecto educativo; no es adecuado para producción, atención al cliente ni tareas de conocimiento general.
- Riesgo elevado de alucinación fuera de los temas entrenados.
- Solo soporta búlgaro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kirsko/krisko-purvi
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Kirsko/krisko-purvi
- Repositorio en GitHub: https://github.com/kristiqnzainleov/krisko-purvi
- Licencia: https://huggingface.co/Kirsko/krisko-purvi/blob/main/LICENSE
