# lazarenkod/fluent-books-voices-es

## Resumen

Fluent Books: small Spanish voices (ONNX) es una colección de doce modelos ligeros de síntesis de voz (text-to-speech) en castellano, publicados por el desarrollador lazarenkod para la aplicación de lectura Fluent Books. Cada archivo contiene una única voz "horneada" en los pesos: la entrada es una secuencia de identificadores de fonemas del vocabulario de Kokoro más un parámetro de velocidad, y la salida es una forma de onda a 24 kHz junto con la duración de cada token. El objetivo es leer un libro en español en voz alta directamente en el procesador del teléfono, sin depender de la nube.

Técnicamente son estudiantes destilados a partir de las voces españolas de Kokoro-82M (`ef_dora`, `ef_carmen`, `em_alex`, `em_santa`), con un estudiante por voz. Se ofrecen dos recetas: la receta A (8,6 MB) y la receta L60 (12,5 MB, 60 armónicos, solo voces masculinas). Todos los pesos están cuantizados a int8 y empaquetados en formato ONNX, lo que permite inferencia en CPU móvil con un tamaño de repositorio total de 0,5 GB.

La relevancia actual reside en su extrema ligereza (menos de 13 MB por voz) y en su licencia Apache 2.0, que facilita la integración comercial en aplicaciones móviles. No obstante, se trata de un modelo de nicho con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados más allá de las métricas internas del autor (UTMOS, WER y similitud de voz), por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz destilada de Kokoro-82M (arquitectura base no detallada en la información disponible; salida con 60 armónicos en la receta L) |
| Parámetros totales | No disponible (el tamaño del archivo es de 8,58-12,53 MB en int8; el número de parámetros no se indica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es una secuencia de fonemas de longitud variable; no se especifica un límite) |
| Tipos de cuantización | int8 (todos los archivos llevan el sufijo `_int8`) |
| Idiomas soportados | Español (`es`), con mezcla de fonemas castellanos y latinoamericanos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos son estudiantes destilados de las voces españolas de Kokoro-82M. Cada estudiante se entrena por separado para una voz concreta, de modo que la identidad vocal queda fijada en los pesos y no se selecciona en tiempo de inferencia. La entrada es una secuencia de identificadores de fonemas del vocabulario de Kokoro (114 símbolos, `vocab.json`), con la forma `[0] + ids + [0]` en int64 y un tensor `speed` float32 de forma `[1]`. La salida es una forma de onda a 24 kHz (`waveform [1,S]`) y las duraciones por token (`durations [1,T]`), con la relación `S = 600 * sum(durations)`.

El entrenamiento se realizó sobre una mezcla de fonemas castellanos y latinoamericanos: el dialecto se determina por los fonemas de entrada (theta y ll para castellano; seseo y yeísmo para latinoamericano). Existen dos recetas: A (8,6 MB) y L60 (12,5 MB, 60 armónicos, solo voces masculinas). El nombre de cada archivo termina con el peso del crítico de fase en la última etapa de entrenamiento (`ph3`, `ph10`); según el autor, las métricas no distinguen ambos pesos, por lo que la elección debe hacerse por escucha. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en español a partir de fonemas, con salida de forma de onda a 24 kHz.
- Doce voces predefinidas: cuatro identidades (`ef_dora`, `ef_carmen`, `em_alex`, `em_santa`) con dos variantes de crítico de fase (`ph3`, `ph10`) y, en las voces masculinas, dos recetas (A y L60).
- Control de velocidad mediante el tensor `speed` (por defecto `[1.0]`).
- Soporte de dialectos castellano y latinoamericano según los fonemas proporcionados.
- Generación de duraciones por token, útil para alineación y sincronización.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, visión ni audio de entrada.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Lectura en voz alta de libros en una aplicación móvil: el modelo convierte fonemas de un texto español en audio a 24 kHz directamente en el procesador del teléfono, gracias a su tamaño de 8,6-12,5 MB y su formato ONNX int8.
- Audiolibros offline: al no requerir conexión ni GPU, puede empaquetarse en la app y generar capítulos completos sin enviar texto a servidores externos.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten una voz española ligera y de baja latencia en dispositivos de gama baja.
- Aprendizaje de idiomas: reproducción de frases en castellano o en variante latinoamericana eligiendo los fonemas adecuados (theta/ll frente a seseo/yeísmo) para practicar la pronunciación.
- Sistemas de navegación o avisos por voz en vehículos: generación de instrucciones cortas en tiempo real con un consumo de memoria mínimo.
- Prototipado de asistentes conversacionales en español: combinación con un modelo de lenguaje y un fonemizador (por ejemplo, el puerto Swift `SpanishPhonemizer` o `es_g2p_rules.py`) para producir respuestas habladas en dispositivos sin GPU.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor medidas sobre 60 frases reservadas, con Whisper large-v3 en español para el WER y un detector de artefactos con umbrales de voces inglesas. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

| Modelo (archivo) | MB | UTMOS (profesor) | WER % | Similitud de voz |
|---|---|---|---|---|
| ef_dora A w10 | 8,57 | 3,37 (3,67) | 2,1 | 0,973 |
| ef_dora A w3 | 8,57 | 3,36 (3,67) | 1,9 | 0,976 |
| em_alex A w10 | 8,57 | 3,08 (3,41) | 2,1 | 0,968 |
| em_alex A w3 | 8,57 | 3,13 (3,41) | 2,0 | 0,970 |
| em_santa A w10 | 8,57 | 2,47 (2,89) | 2,1 | 0,975 |
| em_santa A w3 | 8,57 | 2,54 (2,89) | 2,1 | 0,976 |
| em_alex L w10 | 12,52 | 3,09 (3,41) | 2,0 | 0,973 |
| em_alex L w3 | 12,52 | 3,13 (3,41) | 2,0 | 0,975 |
| em_santa L w10 | 12,52 | 2,56 (2,90) | 2,0 | 0,977 |
| em_santa L w3 | 12,52 | 2,65 (2,90) | 1,8 | 0,978 |

El autor indica además que una segunda comprobación con 20 frases por modelo (10 por dialecto, fonemas del puerto Swift a través de onnxruntime) dio un WER de 3,0-3,9 %, del cual un 3,0 % corresponde a tres artefactos de referencia (`Vd.`, `mas`, un nombre) y a una alucinación de Whisper al final de un clip. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para CPU. El peso en memoria es de aproximadamente 8,6-12,5 MB por voz en int8, más el runtime de ONNX.
- GPU recomendadas: no son necesarias; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero el diseño apunta a procesadores móviles.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de teléfonos de gama media; el tamaño es inferior a 13 MB por archivo.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime móvil), con integración directa en aplicaciones iOS/Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluent Books: small Spanish voices (ONNX) | No disponible (8,6-12,5 MB int8) | No disponible | ONNX int8 | Apache 2.0 | Hugging Face (0 descargas) |
| Kokoro-82M (profesor) | 82 M | No disponible | Safetensors/ONNX según distribución | Apache 2.0 (según el proyecto Kokoro) | Hugging Face |
| Alternativas TTS en español de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con Kokoro-82M es la más pertinente: estos estudiantes destilados reducen el tamaño de 82 M de parámetros a archivos de 8,6-12,5 MB, a costa de fijar una sola voz por modelo y de una calidad algo inferior (UTMOS 2,47-3,37 frente a 2,89-3,67 del profesor). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada: el UTMOS de los estudiantes es inferior al del profesor en todos los casos (por ejemplo, 2,47 frente a 2,89 en `em_santa`), y el autor advierte que el detector de artefactos usa umbrales de voces inglesas, por lo que las métricas pueden ser engañosas.
- La voz `em_santa` tiene un profesor débil (UTMOS 2,89) y sus sigmas son pequeñas "por la razón equivocada", según el propio autor.
- Riesgo de alucinación de Whisper en la evaluación, no del modelo, pero que afecta a la fiabilidad de los WER reportados.
- El dialecto depende por completo de los fonemas de entrada; un fonemizador incorrecto produce pronunciación inadecuada.
- No es un modelo de lenguaje: no razona, no conversa ni soporta tool calling; su uso está restringido a TTS.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo tiene cero descargas, sin validación externa.
- El repositorio tiene 0,5 GB y contiene doce archivos; la selección de la voz y del crítico de fase debe hacerse por escucha, ya que las métricas no distinguen `ph3` de `ph10`.
- No se especifican limitaciones de longitud de entrada ni de idioma más allá del español.

## Enlaces

- Hugging Face: https://huggingface.co/lazarenkod/fluent-books-voices-es
- Repositorio Fluent Books (mencionado en la model card, ruta `es_g2p_rules.py`): no disponible como URL en la información proporcionada
- Proyecto Kokoro-82M (profesor): no disponible como URL en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
