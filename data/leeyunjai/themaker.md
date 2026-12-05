# leeyunjai/themaker

## Resumen

themaker es un paquete de modelos empaquetados para un robot educativo de sobremesa (denominado "paivo" / "paibrain" en la model card) que funciona de forma totalmente offline. Lo publica el usuario leeyunjai en Hugging Face y no es un modelo único, sino una colección de artefactos: dos LLM conversacionales en formato GGUF (coreano e inglés), un modelo de texto a voz, un modelo de voz a texto, y varios modelos de visión para detección de objetos, caras, manos y mascarillas. El conjunto está pensado para copiarse tal cual en el directorio `/home/pi/.model` de un Raspberry Pi y ejecutarse con llama.cpp.

El componente central es `themaker-ko` / `themaker-en` v3.1, un ajuste fino de Qwen3.5-0.8B (aproximadamente 1.000 millones de parámetros) orientado a diálogo breve y a invocar herramientas físicas del robot (luces, movimiento). El paquete incluye además `general.gguf`, que es Gemma 3 1B IT sin modificar y sirve como modelo de conversación general de referencia.

La relevancia de este lanzamiento es práctica más que de investigación: demuestra un patrón de despliegue completo en hardware de bajo coste, con cuantización Q4_K_M, ventana de contexto de 2.048 tokens y verificación de integridad por sha256. No hay información publicada sobre arquitectura interna propia, datos de entrenamiento ni benchmarks estándar; las únicas métricas son pruebas internas hechas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B para themaker-ko/en; base Gemma 3 1B IT para general.gguf) |
| Parametros totales | 999.885.952 (dato de safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (configurado en llama.cpp con `--ctx-size 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo incluye además artefactos ONNX e int8 para los modelos auxiliares |
| Idiomas soportados | Coreano (themaker-ko) e inglés (themaker-en); el resto no disponible |
| Licencia | other (compuesta: Apache-2.0 para el ajuste sobre Qwen3.5-0.8B, Gemma Terms of Use para general.gguf, OpenRAIL-M para TTS, FunASR/MIT para STT) |
| Formato de pesos | GGUF, ONNX, task (MediaPipe), safetensors en el repo |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del ajuste. Por la información disponible, `themaker-ko` y `themaker-en` son ajustes finos de Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros, mientras que `general.gguf` es Gemma 3 1B IT sin modificar. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento.

La innovación documentada es de producto y de evaluación: el ajuste v3.1 reduce las llamadas espurias a herramientas (de 18/20 a 20/20 en coreano y de 19/20 a 20/20 en inglés en la categoría de "no invocar"), mejora la memoria conversacional multi-turno (pasa del 42% al 87% en la prueba de continuidad en coreano) y acorta las respuestas (de 42 a 36 caracteres de media en coreano, de 88 a 70 en inglés). El despliegue usa llama.cpp build b11889 con `llama-server` y una ventana fija de 2.048 tokens.

## Capacidades

- Generación de texto conversacional breve en coreano e inglés, orientada a diálogos de pocos turnos.
- Memoria de conversación a corto plazo: el modelo recupera información de turnos anteriores para responder preguntas posteriores (probado con 60 diálogos de continuidad).
- Llamada a herramientas (tool calling) para acciones físicas del robot: luces y movimiento, con umbral de decisión aprendido para no invocar herramientas en conversación ordinaria.
- Comprensión y generación limitada a los dos idiomas del ajuste; no hay soporte multilingüe declarado.
- Capacidades auxiliares empaquetadas en el mismo repo: texto a voz (Supertonic 3 int8 con voces F1-F5 y M1-M5), voz a texto (SenseVoiceSmall int8 más silero_vad), detección de objetos COCO-80 (easydetect ed-s), detección y reconocimiento de caras (OpenVINO: detección, edad/género, emociones, reidentificación), reconocimiento de gestos y piedra-papel-tijera (MediaPipe) y detección de mascarillas (mask.onnx).
- No se declara soporte de visión dentro del LLM, ni modo de razonamiento extendido, ni capacidades matemáticas o de código destacadas.

## Casos de uso

- Robot educativo de sobremesa offline: el paquete se copia en `/home/pi/.model` y el robot conversa y ejecuta acciones físicas sin conexión a internet, usando `themaker-ko` o `themaker-en` según el idioma del usuario.
- Tutor de conversación para niños: las respuestas cortas (36 caracteres de media en coreano) y el control de invocación de herramientas encajan en interacciones breves de aula o hogar.
- Control por voz de un dispositivo físico: la cadena STT (SenseVoiceSmall + VAD) transcribe la orden, el LLM decide si invoca una herramienta y el TTS responde, todo en local.
- Demostración de despliegue en hardware de bajo consumo: sirve como referencia de pipeline completo (LLM + STT + TTS + visión) con cuantización Q4_K_M y verificación sha256 de artefactos.
- Prototipado de asistentes con tool calling restringido: el ajuste v3.1 está entrenado para no invocar herramientas en conversación ordinaria (100% de acierto en la prueba de "no invocar"), lo que reduce falsos positivos en automatizaciones simples.
- Reconocimiento visual en el borde: los modelos de cara, gesto y objeto del repo permiten construir interacciones reactivas (saludar al detectar una cara, jugar a piedra-papel-tijera) sin GPU dedicada.
- Evaluación de memoria conversacional en modelos pequeños: los conjuntos de prueba internos (60 diálogos de continuidad, 60 preguntas de herramientas) pueden reutilizarse como banco de pruebas para ajustes de modelos de menos de 1B.

## Benchmarks y rendimiento

Los únicos datos disponibles son pruebas internas del autor, con preguntas propias y corrección por reglas; el propio autor advierte que no miden rendimiento absoluto y que la prueba de continuidad puede favorecer a v3.1 por compartir formato con sus datos de entrenamiento.

| Modelo | General (global) | Continuidad (prueba general) | Continuidad (prueba específica) | Herramientas correctas | No invocar cuando no toca | Longitud media (caracteres) |
|---|---|---|---|---|---|---|
| gemma-3-1b-it (coreano) | 46 | 54% | - | 0% | 100% | 99 |
| themaker-ko v2 | 88 | 75% | 42% | 80% | 90% | 42 |
| themaker-ko v3.1 | 91 | 71% | 87% | 85% | 100% | 36 |
| gemma-3-1b-it (inglés) | 59 | 54% | - | 0% | 100% | 182 |
| themaker-en v2 | 90 | 71% | 60% | 80% | 95% | 88 |
| themaker-en v3.1 | 90 | 64% | 75% | 80% | 100% | 70 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de aproximadamente 1.000 millones de parámetros en Q4_K_M ocupa del orden de 0,6-0,8 GB de pesos; con contexto de 2.048 tokens y overhead de llama.cpp, la inferencia cabe holgadamente en 2 GB de memoria.
- El destino declarado es un Raspberry Pi (ruta `/home/pi/.model`), es decir, CPU ARM sin GPU dedicada; el rendimiento en ese hardware no está cuantificado en la información disponible.
- GPU recomendadas: no disponibles. Cualquier GPU consumer con 4 GB o más (por ejemplo, RTX 3050 en adelante) puede alojar el modelo, pero el autor no publica cifras.
- Cabe en GPU consumer: sí, por tamaño; no hay lista de modelos probados.
- Opciones de despliegue: llama.cpp (`llama-server`, build b11889) es el método documentado; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. Los modelos auxiliares usan ONNX Runtime, sherpa-onnx y MediaPipe Tasks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| themaker v3.1 (ko/en) | ~0,8B (base Qwen3.5-0.8B) | 2.048 | Apache-2.0 (base) / other (paquete) | Hugging Face, GGUF | Ajuste para robot educativo con tool calling físico |
| Qwen3.5-0.8B | ~0,8B | no disponible | Apache-2.0 | Hugging Face | Modelo base; sin ajuste específico de herramientas ni diálogo breve |
| Gemma 3 1B IT | ~1B | no disponible | Gemma Terms of Use | Hugging Face, incluido en el repo como general.gguf | Conversación general; 0% en la prueba de herramientas del autor |
| themaker v2 | ~0,8B | 2.048 | Apache-2.0 (base) / other | Hugging Face (commit a67c83b1) | Versión anterior; peor continuidad y más invocaciones espurias |

La comparación se limita a los modelos que aparecen en la model card; no hay datos de benchmarks estándar que permitan contrastar con otras familias de tamaño similar.

## Limitaciones y advertencias

- Las métricas publicadas son pruebas internas del autor, con corrección por reglas y posible sesgo hacia v3.1; no son comparables con benchmarks estándar.
- El autor reconoce que el modelo se muestra excesivamente precavido (aconseja descansar ante heridas leves), mezcla información de turnos anteriores produciendo frases torpes y comete errores factuales.
- Los nombres de colores expresados con objetos ("color mandarina", "color césped") se fallan con frecuencia.
- Contexto muy corto (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo coreano e inglés; no hay soporte declarado de castellano.
- Licencia compuesta y restrictiva en parte: el ajuste sobre Qwen3.5-0.8B es Apache-2.0, pero `general.gguf` queda bajo Gemma Terms of Use, el TTS bajo OpenRAIL-M y el STT bajo la licencia FunASR; el uso comercial exige revisar cada componente por separado.
- El paquete está diseñado para un robot concreto y una ruta fija (`/home/pi/.model`); reutilizarlo fuera de ese contexto requiere adaptar la integración.
- Riesgo de alucinación relevante en un modelo de menos de 1B orientado a conversación infantil; no se recomienda su uso en dominios donde la exactitud factual sea crítica.
- No hay información sobre sesgos demográficos ni sobre evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeyunjai/themaker
- Términos de uso de Gemma 3: https://ai.google.dev/gemma/terms
- Repositorio de llama.cpp (runtime documentado, build b11889): https://github.com/ggml-org/llama.cpp
- Qwen3.5-0.8B (modelo base del ajuste): no disponible en la información proporcionada
- Paper, blog o demo del modelo: no disponibles
