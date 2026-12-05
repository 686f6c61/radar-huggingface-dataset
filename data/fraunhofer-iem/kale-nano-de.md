# Fraunhofer-IEM/kale-nano-de

## Resumen

Kale Nano German (kale-nano-de) es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por Fraunhofer-IEM, un fine-tune del generador público KaleComputer/kale-tts-1-nano. Con solo 7.163.442 parámetros y 28,7 MB de pesos en safetensors, el modelo produce audio mono a 24 kHz sin vocoder externo, a partir de planes de fonemas (no de texto crudo ni de audio de referencia). Su propósito es ofrecer una adaptación alemana de cuatro voces fijas y ficticias sobre la arquitectura ligera de Kale, pensada para integrarse en aplicaciones donde el coste computacional y el tamaño del binario son críticos.

La relevancia de esta revisión reside en el frontend de texto: incorpora una versión más reciente del frontend fonético alemán Phony, con correcciones de pronunciación (er deletreada, n palatal, h aspirada por contexto, acentuación tras be-/ge-, extranjerismos con sufijos -isch, -iv, -ar, -aner, compuestos numéricos, verbos inseparables con über-/unter-, lectura sensible a ß y 140 correcciones de diccionario revisadas). En 110 de 200 frases de test retenidas el nuevo frontend genera un plan distinto al de la revisión anterior, y el modelo solo debe usarse con planes del frontend nuevo, ya que no fue entrenado con los antiguos.

El modelo está pensado para un conjunto cerrado de cuatro voces (fresh-de-f01, fresh-de-f14, fresh-de-m07, fresh-de-m08), sin clonación zero-shot ni control emocional fiable, y con licencia Apache 2.0. Su tamaño permite ejecución en CPU y exportación a ONNX/WebAssembly, como demuestra la demo pública en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador neuronal Kale (fine-tune de kale-tts-1-nano); sin vocoder preentrenado separado |
| Parametros totales | 7.163.442 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por plan de fonemas) |
| Tipos de cuantizacion | no disponible (pesos safetensors de 28.688.984 bytes; export ONNX para CPU/WebAssembly) |
| Idiomas soportados | alemán (de) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); export ONNX para la demo |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | 4 voces fijas: fresh-de-f01, fresh-de-f14, fresh-de-m07, fresh-de-m08 |
| Entrada de inferencia | plan de fonemas (atomic_phone_ids), no texto crudo ni audio de referencia |
| Semilla de ruido por defecto | 20261120 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del generador público Kale Nano (KaleComputer/kale-tts-1-nano), una arquitectura neuronal ligera de síntesis de voz que opera sobre planes de fonemas y produce directamente la forma de onda, sin vocoder preentrenado independiente. La adaptación alemana mantiene la arquitectura y las voces del modelo base, pero cambia los planes fonéticos con los que se entrena. El ABI alemán difiere del wrapper inglés estándar: 178 filas de tokens, marcadores de acentuación de tiempo cero, mínimos de duración de fonema real, saltos acústicos/prosódicos de 600/300 muestras y punto medio no sonoro fijo a 25 Hz. En inferencia no se usan acústicas del profesor, ni clamp final, ni reglas de género/tono, ni inicialización privada.

El entrenamiento consistió en una adaptación fija de 48.000 pasos sobre 32.201 tomas (35,79 horas), filtradas mediante read-back, alineamiento de fonemas y un filtro de tomas modelado según la receta de publicación de Kale. Las tomas son renders locales de un conjunto de texto alemán variado (10.000 transcripciones CC0 de Thorsten-Voice y unas 38.500 frases generadas para el proyecto con un modelo de lenguaje de pesos abiertos con licencia MIT) sintetizadas con Qwen3-TTS-12Hz-1.7B-Base. Los objetivos de tono provienen del extractor JDC de StyleTTS2 (MIT), usado solo para preparar los objetivos de entrenamiento, no en inferencia. Las tomas de esta revisión no están publicadas; el dataset designed-voices-de-varied contiene renders anteriores de los mismos textos.

## Capacidades

- Síntesis de voz en alemán a 24 kHz mono a partir de planes de fonemas, con cuatro voces ficticias fijas.
- Pronunciación alemana mejorada mediante el frontend Phony actualizado: er deletreada, n palatal, h por contexto, acentuación tras be-/ge-, extranjerismos (-isch, -iv, -ar, -aner), adverbios y conjunciones (zusammen, sofort, vielleicht, obwohl), numerales compuestos, verbos con über-/unter- inseparable, nombres de meses, weg/Weg según caso y lectura sensible a ß.
- Generación de duraciones de fonemas junto con la forma de onda (la API devuelve waveform y durations).
- Inferencia determinista con semilla de ruido configurable (por defecto 20261120).
- Exportación a ONNX para ejecución en CPU/WebAssembly, verificada contra la referencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente TTS.
- No soporta clonación zero-shot, inferencia con audio de referencia ni controles emocionales fiables.
- Capacidad multilingüe limitada al alemán; los IDs de token ingleses retenidos no constituyen cualificación de voz en inglés.

## Casos de uso

- Lectura de contenidos en alemán en aplicaciones de accesibilidad: el modelo convierte planes fonéticos de texto en audio a 24 kHz con un coste de 28,7 MB de pesos, adecuado para integrarse en lectores de pantalla o dispositivos con recursos limitados.
- Asistentes de voz embebidos en CPU: gracias a su tamaño y a la exportación ONNX/WebAssembly, puede ejecutarse en navegador o en hardware sin GPU, cubriendo respuestas habladas en alemán con latencia baja.
- Generación de avisos y locuciones pregrabadas: para sistemas de megafonía, transporte o atención telefónica que requieren voces consistentes y ficticias, las cuatro voces fijas garantizan uniformidad sin necesidad de clonación.
- Audiolibros y pódcast sintéticos de bajo coste: la síntesis por lotes de grandes volúmenes de texto alemán es viable en CPU, con la salvedad de que la naturalidad es sintética y requiere revisión del frontend en palabras ambiguas.
- Pruebas de integración en pipelines TTS: al devolver duraciones de fonema y waveform de forma determinista con semilla fija, facilita tests de regresión sample-a-sample en CI, como ya se hizo con los cuatro casos nativos de referencia.
- Prototipado de interfaces de voz en alemán: permite validar flujos conversacionales con cuatro timbres distintos antes de invertir en modelos mayores, usando la demo web o la API de referencia.
- Investigación en adaptación de voces: sirve como punto de partida para fine-tunes sobre Kale Nano en otros idiomas o con nuevos frontends fonéticos, dado que la receta y el modelo base son públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comparación de escucha ciega realizada por el propietario del proyecto: en frases con palabras corregidas, los pesos nuevos fueron preferidos 9 veces frente a 2 de los anteriores (13 empates); en otras frases retenidas, 6 frente a 5 (21 empates). Se trata de la comparación de un solo oyente, no de un test de escucha formal. También se verificó paridad software: los cuatro casos nativos de referencia (uno por voz) coinciden muestra a muestra con la forma de onda original, y la exportación ONNX coincide en duraciones y número de muestras, con forma de onda dentro del 0,6 % del pico (límite del 2 %) en 64 llamadas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 28,7 MB y el modelo puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 4090, RTX 3060) sobra para la inferencia, y en CPU es viable.
- Cabe en cualquier GPU consumer y en dispositivos de bajos recursos; la demo pública corre en CPU/WebAssembly.
- Opciones de despliegue: paquete de referencia designed-voices-tts (extra [kale]) con API load_release y synthesize; export ONNX; demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles. El comportamiento en streaming, con teléfonos físicos y con RAM mínima no está establecido según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kale-nano-de (este) | 7,16 M | Alemán | Plan de fonemas | Apache 2.0 | Hugging Face, ONNX, demo web |
| KaleComputer/kale-tts-1-nano (base) | no disponible | Inglés (wrapper original) | Plan de fonemas | no disponible en la información | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base (profesor) | 1,7 B | Multilingüe | Texto | no disponible en la información | Usado solo como profesor de entrenamiento |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a tamaño, idioma, formato de entrada y licencia.

## Limitaciones y advertencias

- Solo alemán: los IDs de token ingleses retenidos no habilitan voces en inglés.
- Sin clonación zero-shot, sin inferencia con audio de referencia y sin controles emocionales fiables.
- El frontend de texto puede leer mal algunas palabras; una lectura incorrecta se pronuncia tal cual se planifica.
- Las voces suenan sintéticas, según reconoce el propio autor.
- El modelo debe usarse con los planes del frontend nuevo; no fue entrenado con los planes de la revisión anterior.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de pronunciación errónea derivada del frontend.
- Sesgos conocidos: no documentados en la información disponible.
- Uso prohibido: imitar la voz o identidad de personas reales, presentar el audio como grabación real, engañar (llamadas fraudulentas, noticias falsas, desinformación) o producir contenido ilícito, acosador, difamatorio o discriminatorio. Las voces son ficticias y diseñadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las prohibiciones de uso anteriores y la legislación aplicable.
- Para producción: la paridad software no equivale a una evaluación de naturalidad; el comportamiento en streaming, con teléfonos físicos y con RAM mínima no está establecido, y el tamaño de los pesos excluye activos de frontend y runtime.
- Los WAV exportados por la demo incluyen metadatos que los marcan como voz generada por IA (comentario RIFF INFO y entrada XMP con tipo de fuente digital IPTC trainedAlgorithmicMedia), visibles con ffprobe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fraunhofer-IEM/kale-nano-de
- Modelo base: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Demo (ONNX en CPU/WebAssembly): https://huggingface.co/spaces/Fraunhofer-IEM/designed-voices-tts
- Repositorio de inferencia de referencia: https://github.com/fraunhofer-iem/designed-voices-tts
- Dataset de renders anteriores: https://huggingface.co/datasets/Fraunhofer-IEM/designed-voices-de-varied
- StyleTTS2 (extractor JDC, usado solo en entrenamiento): https://github.com/semidark/StyleTTS2
- StyleTTS2 original: https://github.com/yl4579/StyleTTS2
