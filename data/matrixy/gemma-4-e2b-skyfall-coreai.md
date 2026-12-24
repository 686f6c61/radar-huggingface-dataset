# matrixy/gemma-4-E2B-skyfall-coreai

## Resumen

`matrixy/gemma-4-E2B-skyfall-coreai` es un ajuste fino comunitario de `google/gemma-4-E2B-it-qat-mobile-transformers` orientado a Skyfall, un asistente local para macOS que actúa sobre el árbol de accesibilidad de las aplicaciones. El modelo resuelve un problema muy concreto: convertir una petición del usuario y el estado de la pantalla (árbol AX linealizado) en decisiones estructuradas de un solo paso (router, selección de elemento, verificación y respuesta de seguimiento).

Se distribuye como bundle LiteRT-LM Core AI de 15 secciones, de 3.0 GB, con el decodificador de texto ejecutándose en la Apple Neural Engine, la visión en GPU y el audio en CPU, de modo que no sale ningún dato del Mac. El paquete reutiliza el grafo oficial de Google y solo reemplaza los valores de los pesos, re-cuantizados sobre las escalas originales (4-bit de atención, 4-bit en capas 0-14, 2-bit en capas 15-34).

Es relevante ahora porque demuestra un flujo completo de ajuste con cuantización consciente (QAT-LoRA) que mantiene las ventajas del despliegue mobile de Gemma 4 E2B (4.096 tokens de contexto, NPU de Apple) y mejora de forma marcada las decisiones de computer use frente al modelo base: 98,1% de acierto global en router frente a 53,1% en el conjunto de test de UiPad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E2B (decodificador de texto + visión + audio), empaquetado LiteRT-LM Core AI; no disponible el detalle de MoE/parámetros activos en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Atención 4-bit; MLP 4-bit en capas 0-14 y 2-bit en capas 15-34; proyecciones por capa 8-bit; redondeo estático 8-bit en entradas y salidas de cada linear; escalas por fila en fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, bundle de 15 secciones, 3.0 GB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos QAT mobile oficiales de Google, cuyo decodificador es numéricamente idéntico al bundle Core AI oficial. El ajuste se realizó con LoRA consciente de cuantización (rango 16, alpha 32) sobre las lineales de atención y MLP del decodificador de texto. El forward reproduce la aritmética del dispositivo: códigos enteros de peso multiplicados por escalas por fila en fp16, con redondeo de rango estático de 8 bits en la entrada y salida de cada linear, y paso por cuantización falsa con gradientes rectos. Una única época a learning rate 2e-4 tardó aproximadamente 4,5 h en un M4 Pro (MPS).

Tras el ajuste, cada peso adaptado se re-cuantizó sobre la rejilla y las escalas del modelo base: cambió el 0,87% de los códigos de 4 bits y el 0,04% de los de 2 bits. Los nuevos códigos se escribieron in-place en el grafo decodificador Core AI oficial; el grafo de la Neural Engine, las escalas por fila, visión, audio, embedders, normalizaciones y el drafter MTP son byte a byte idénticos a los de `gemma-4-E2B-it_coreai_4k.litertlm`.

Los datos de entrenamiento son 17.729 filas de entrenamiento y 874 de validación, todos con licencias permisivas: Screen2AX-Tree y UiPad (15.380 filas de router, decide y verify sobre 1.365 árboles de accesibilidad de macOS), UiPad QA (638), pantallas de desarrollo del bench de Skyfall (711 × 3) y 1.195 filas de replay generadas con el modelo oficial sobre prompts en inglés de oasst1 para conservar el chat general. No se documenta RLHF ni DPO en la información disponible.

## Capacidades

- Computer use sobre el árbol de accesibilidad de macOS: decisiones de router (click, press, type, scroll, open, answer, decline, ask), selección de elemento (`none` si nada encaja), verificación yes/no y respuesta de seguimiento.
- Razonamiento por pasos: una decisión por paso a partir de la app en primer plano, la petición y el árbol AX linealizado.
- Generación de texto y chat general preservados mediante datos de replay (responde correctamente a preguntas como la capital de Francia o 17 × 3).
- Capacidades multimodales heredadas del modelo base: visión (en GPU) y audio (en CPU), según la configuración del bundle.
- Inferencia completamente local en Mac con Apple silicon: el decodificador se ejecuta en la Apple Neural Engine, sin salida de datos.
- Formato de prompt específico de Skyfall; el modelo rinde mejor con esas cadenas exactas.
- No se documenta tool calling genérico, agentes multi-paso fuera del bucle de Skyfall ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de escritorio para macOS: Skyfall usa el modelo para decidir en cada paso la acción sobre la interfaz desde una petición hablada o escrita, con toda la inferencia en la Neural Engine y sin enviar pantalla ni texto a la nube.
- Automatización de tareas repetitivas de oficina: clics, formularios y desplazamientos guiados por la petición del usuario, aprovechando el 100% medido en las categorías decide y verify del conjunto de test.
- Respuesta a preguntas sobre la pantalla: el modo answer responde consultas a partir del contenido visible (98,4% de acierto en router en el test de UiPad).
- Atención al cliente con soporte interno o de escritorio: como componente de un asistente local que contesta dudas frecuentes y rechaza peticiones que afectan a otra ventana o pantalla (modo decline, 100% en test), reduciendo acciones erróneas.
- Prototipado de agentes de accesibilidad: base para construir asistentes que operan sobre árboles AX en dispositivos de usuario final con un presupuesto de cómputo reducido (decodificador 4-bit/2-bit).
- Evaluación de técnicas de QAT-LoRA sobre LiteRT-LM: referencia reproducible de cómo escribir pesos re-cuantizados in-place en un bundle Core AI sin alterar el resto del grafo.
- Privacidad y cumplimiento: despliegue en equipos con datos sensibles en pantalla donde no se puede usar un asistente en la nube, al ejecutarse por completo de forma local.

## Benchmarks y rendimiento

Resultados medidos ejecutando el archivo `.litertlm` en la Neural Engine sobre el split de test de UiPad (660 decisiones sobre pantallas de macOS no vistas en entrenamiento), comparados con el modelo base oficial:

| Paso | Base oficial | Este modelo |
|---|---|---|
| Router global (n=324) | 53,1% | 98,1% |
| decline (n=52) | 15,4% | 100% |
| answer (n=124) | 46,0% | 98,4% |
| ask (n=10) | 0% | 80,0% |
| press (n=9) | 0% | 100% |
| click (n=97) | 78,4% | 99,0% |
| scroll (n=7) | 85,7% | 100% |
| open (n=11) | 100% | 90,9% |
| type (n=14) | 100% | 100% |
| Decide global (n=149) | 89,3% | 100% |
| Decide elige `none` cuando nada encaja (n=52) | 69,2% | 100% |
| Verify global (n=187) | 98,9% | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Requiere un Mac con Apple silicon y macOS 27 o posterior.
- Inferencia mediante LiteRT-LM nightly con el Apple Core AI SDK (`litert-lm-nightly`, `ai-edge-litert-sdk-apple-coreai-nightly`); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- El bundle ocupa 3,0 GB en disco; el decodificador corre en la Apple Neural Engine, la visión en GPU y el audio en CPU (`--backend=npu --vision-backend=gpu --audio-backend=cpu`).
- La primera carga compila el grafo para la Neural Engine (unos 30 s en un M4 Pro) y lo cachea.
- No cabe en GPUs de consumidor convencionales (NVIDIA/AMD) porque el formato es específico de Core AI; tampoco está documentada la VRAM o memoria unificada necesaria.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matrixy/gemma-4-E2B-skyfall-coreai | no disponible | 4.096 | Router 98,1%; Decide 100%; Verify 100% (test UiPad) | Apache-2.0 | Bundle `.litertlm`, 3,0 GB |
| google/gemma-4-E2B-it-qat-mobile-transformers | no disponible | no disponible | Router 53,1%; Decide 89,3%; Verify 98,9% (mismo test) | no disponible | Pesos mobile transformador de Google |
| google/gemma-4-E2B-it Core AI oficial | no disponible | 4.096 | no disponible (base con decoder idéntico) | no disponible | Bundle `.litertlm` oficial |
| Otros modelos de computer use locales para macOS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un ajuste comunitario, no una versión oficial de Google; conviene validarlo en el flujo de Skyfall antes de usarlo en producción.
- Varias rutas del router tienen muy pocas muestras en test (ask 10, press 9, scroll 7, open 11), así que esos porcentajes son poco precisos; open bajó de 11/11 a 10/11.
- El modelo está entrenado para las cadenas de prompt exactas de Skyfall; fuera de ellas el rendimiento puede degradarse y no es fiable como asistente general extenso.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El chat general se conserva mediante datos de replay, pero no se han publicado métricas aparte de respuestas de ejemplo (p. ej. capital de Francia, 17 × 3).
- Riesgo de alucinación en respuestas del modo answer al depender del contenido del árbol de accesibilidad; conviene verificar acciones antes de ejecutarlas.
- Dependencia de macOS 27 o posterior, Apple silicon y versiones nightly del SDK Core AI, lo que implica inestabilidad potencial y lock-in de plataforma.
- La licencia del repositorio es Apache-2.0; no se documentan restricciones adicionales del modelo base de Google en la información disponible, pero deben comprobarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matrixy/gemma-4-E2B-skyfall-coreai
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Skyfall (proyecto que consume el modelo): https://github.com/PycKamil/skyfall
- Dataset Screen2AX-Tree: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
- Dataset UiPad: https://huggingface.co/datasets/macpaw-research/UiPad
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
