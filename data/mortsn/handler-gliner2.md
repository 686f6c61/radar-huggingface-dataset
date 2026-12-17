# mortsn/handler-gliner2

## Resumen

Handler GLiNER2 es un conjunto de dos modelos de extracción y clasificación de información de tipo zero-shot, desarrollados por el usuario mortsn sobre los modelos base GLiNER2.5 de Fastino. Están afinados específicamente para "Handler", un videojuego de comedia sigilosa controlado por voz en el que el jugador da órdenes a dos espías. El modelo principal, `decide-one`, realiza dos tareas simultáneas en una sola pasada del encoder: leer órdenes habladas (clasificando siete grupos: acción, objetivo, disparador, ritmo, negación, acuerdo y elección) y juzgar los desafíos del juego (responder sí/no a si la respuesta del jugador cumple un criterio dado).

El modelo se basa en la arquitectura DeBERTa-v3-large (486M parámetros) para la variante `decide-one` y en GLiNER2.5 base (194M) para la variante raíz `gcall`. La relevancia de este modelo radica en su enfoque de clasificación zero-shot multi-grupo en una única pasada del encoder, con un caso de uso muy concreto: interpretación de comandos de voz y evaluación de respuestas en un contexto de juego, lo que lo convierte en un ejemplo de fine-tuning especializado de modelos GLiNER2 para tareas de clasificación estructurada.

El repositorio incluye pesos en formato ONNX (fp16) y checkpoints PyTorch, con licencia Apache-2.0, y está pensado para ser integrado en el plugin VoiceCommand de Unreal Engine.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (variante `decide-one`) / GLiNER2.5 base (variante raíz) |
| Parámetros totales | 486M (`decide-one`) / 194M (variante raíz `gcall`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 (ONNX); fp32 durante entrenamiento |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder fp16 + classifier), tokenizer.json, calibration.json, checkpoints PyTorch (formato gliner2 2.0.0) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLiNER2, un enfoque de extracción de información zero-shot que utiliza un encoder transformer (DeBERTa-v3-large en el caso de `decide-one`, con anchura 1024; GLiNER2.5 base con anchura 768 en la variante raíz) seguido de una cabeza de clasificación. La innovación principal es que el modelo responde a múltiples grupos de clasificación en una única pasada del encoder: en `decide-one`, siete grupos para lectura de órdenes (`action`, `target`, `trigger`, `pace`, `negated`, `agrees`, `which`) más un grupo adicional `answer` (sí/no) para juzgar desafíos.

El entrenamiento de `decide-one` se realizó durante 3 épocas en fp32, con una división de validación por identificador de enunciado. Los datos de entrenamiento incluyeron los datos de órdenes GLiClass del juego web y aproximadamente 780 respuestas a desafíos escritas específicamente para la tarea, distribuidas en 16 escenas. Se aplicó una temperatura de softmax calibrada de 4,76 para los grupos de órdenes (2,55 en la variante raíz). El modelo se exportó a ONNX mediante los exportadores de gliner2-rs de codesoda y se convirtió a fp16 con ONNX Runtime.

## Capacidades

- Clasificación zero-shot multi-grupo en una sola pasada del encoder (siete grupos de órdenes más un grupo de juicio sí/no).
- Lectura e interpretación de órdenes habladas: acción, objetivo, disparador, ritmo, negación, acuerdo y elección.
- Evaluación de respuestas contra un criterio dado (juicio de desafíos del juego, respuesta sí/no).
- Procesamiento de texto en inglés exclusivamente.
- Integración con el plugin VoiceCommand de Unreal Engine mediante la clase `FGLiNER2`, que reproduce la codificación de entrada de gliner2 2.0.0.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think), según la información disponible.

## Casos de uso

- Interpretación de comandos de voz en videojuegos: el modelo clasifica en una sola pasada siete grupos semánticos de una orden hablada (acción, objetivo, disparador, etc.), lo que permite a un juego de espías reaccionar a instrucciones naturales del jugador con una latencia de aproximadamente 160 ms por orden en GPU.
- Juicio automático de respuestas en juegos de rol o comedia: el modelo evalúa si la respuesta del jugador a un guardia cumple un criterio (por ejemplo, "una excusa plausible para que los caterers lleguen tarde"), respondiendo sí o no con un esquema de prompt fijo (`is the answer <criterion>?`).
- Integración en Unreal Engine mediante el plugin VoiceCommand: los archivos ONNX (encoder fp16 + classifier) se cargan directamente en el motor, lo que permite desplegar el modelo en el cliente del juego sin dependencias de Python.
- Evaluación de calidad de respuestas generadas: el grupo `answer` puede reutilizarse para validar si una respuesta generada por otro modelo cumple un criterio definido, con un rendimiento de 76 aciertos sobre 80 en la evaluación blind del autor.
- Sistemas de diálogo con clasificación estructurada: el enfoque de múltiples grupos en una pasada del encoder es aplicable a cualquier tarea de extracción de intención y entidades en una sola inferencia, reduciendo el coste computacional frente a pipelines con múltiples modelos.
- Prototipado de clasificación zero-shot en dominios acotados: al estar basado en GLiNER2.5 y ser afinable con pocos datos (780 respuestas en 16 escenas), sirve como plantilla para fine-tuning de clasificadores zero-shot en tareas específicas con presupuesto de datos limitado.
- Investigación sobre calibración de modelos de clasificación: el repositorio incluye temperaturas de softmax calibradas (4,76 y 2,55) y archivos `calibration.json`, lo que facilita estudios de calibración y comparación de confianza en clasificación zero-shot.

## Benchmarks y rendimiento

| Tarea | Modelo | Resultado | Notas |
|---|---|---|---|
| Lectura de órdenes (126 órdenes verificadas manualmente) | `decide-one` | 0,842 de precisión conjunta | Igual que el modelo base; actúa sobre más órdenes con el mismo número de actos erróneos |
| Juicio de desafíos (80 respuestas escritas a ciegas) | `decide-one` | 76 aciertos, 0 respuestas incorrectas aceptadas | — |
| Juicio de desafíos (80 respuestas escritas a ciegas) | Gemma 4 E2B | 74 aciertos, 6 respuestas incorrectas aceptadas | Comparativa incluida en la model card |
| Latencia por orden | `decide-one` | ~160 ms en GPU | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Todas las evaluaciones de juicio se realizaron con respuestas escritas por un modelo, no por jugadores humanos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder de `decide-one` tiene anchura 1024 en fp16 y 486M parámetros, lo que estima aproximadamente 1 GB de pesos en fp16 más overhead de activaciones.
- GPU recomendadas: no especificadas en la información disponible; el autor menciona ejecución en GPU (DirectML o CPU para el encoder fp16) con ~160 ms por orden.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (486M en fp16), aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (con DirectML o CPU), plugin VoiceCommand de Unreal Engine (`FGLiNER2`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~160 ms por orden en GPU para `decide-one`; no se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (juicio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Handler GLiNER2 `decide-one` | 486M (DeBERTa-v3-large) | No disponible | 76/80 aciertos, 0 falsos positivos | Apache-2.0 | Hugging Face (mortsn/handler-gliner2) |
| Gemma 4 E2B | No disponible | No disponible | 74/80 aciertos, 6 falsos positivos | No disponible | No disponible |
| GLiNER2.5-Decide (base) | 486M | No disponible | 0,842 precisión conjunta en órdenes (igual que `decide-one`) | Apache-2.0 | Hugging Face (fastino/GLiNER2.5-Decide) |
| GLiNER2.5 base (194M) | 194M | No disponible | No disponible | Apache-2.0 | Hugging Face (fastino/gliner2.5-base-v1) |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay capacidades multilingües.
- Las evaluaciones de juicio se realizaron exclusivamente con respuestas escritas por un modelo, no por jugadores humanos, por lo que el rendimiento en producción con entrada real de usuarios no está validado.
- El modelo está altamente especializado en el dominio del juego Handler (órdenes de espías y desafíos); su uso fuera de ese dominio no está evaluado.
- La longitud de contexto no está especificada en la información disponible.
- Aunque la licencia es Apache-2.0 (permite uso comercial), el modelo base y los datos de entrenamiento provienen de Fastino y del juego web, por lo que conviene revisar las condiciones de los modelos base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es un modelo recién publicado y sin validación comunitaria.
- El tamaño del repositorio (6,8 GB) incluye checkpoints PyTorch además de los archivos ONNX, lo que puede ser relevante para el despliegue.
- No se han publicado benchmarks estándar, por lo que no es posible comparar su rendimiento general frente a otros modelos de clasificación zero-shot.

## Enlaces

- Hugging Face: https://huggingface.co/mortsn/handler-gliner2
- Modelo base GLiNER2.5-Decide: https://huggingface.co/fastino/GLiNER2.5-Decide
- Modelo base GLiNER2.5 base: https://huggingface.co/fastino/gliner2.5-base-v1
