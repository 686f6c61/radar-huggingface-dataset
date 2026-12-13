# dyfo/suara-malay-voices

## Resumen

Suara Malay voices es una exportación a ONNX del modelo de síntesis de voz mesolitica/VITS-multispeaker-clean, publicada por el usuario dyfo bajo el identificador dyfo/suara-malay-voices. Se trata de un modelo text-to-speech (TTS) multihablante para bahasa melayu (malayo) que emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional que combina un codificador de texto, un prior variacional y un decodificador neuronal de audio en un único grafo entrenado de extremo a extremo.

La relevancia de esta ficha no está en la innovación del modelo base, desarrollado por Mesolitica y Malaysia-AI dentro del ecosistema malaya-speech, sino en el trabajo de empaquetado: el autor ha convertido los pesos de PyTorch a ONNX (opset 15), ha eliminado la normalización de pesos (weight norm) y ha almacenado los pesos en float16 reconvirtiéndolos a float32 dentro del grafo. El resultado es un artefacto de unos 61 MB (frente a los 121 MB originales) que puede ejecutarse directamente en el navegador, lo que lo convierte en la pieza de inferencia del sitio Suara (tts.space.fast).

El modelo cubre nueve voces identificadas por un parámetro `sid` (identificador de hablante) y genera audio a 22.050 Hz. Su ámbito es acotado: síntesis de voz en malayo para aplicaciones ligeras en cliente, sin capacidades de razonamiento, generación de texto ni visión. Esta ficha documenta sus especificaciones reales y advierte de que la información sobre entrenamiento, benchmarks y composición del dataset original no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, generativa condicional) |
| Parametros totales | no disponible (pesos float16 de 61 MB; el original en float32 ocupa 121 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; la entrada es una secuencia de símbolos fonéticos de longitud T variable) |
| Tipos de cuantizacion | float16 en almacenamiento, conversión interna a float32 en el grafo; exportación ONNX opset 15 |
| Idiomas soportados | malayo (ms, bahasa melayu) |
| Licencia | other, con licencia heredada mesolitica-vits-multispeaker-clean |
| Formato de pesos | ONNX (opset 15), sin weight norm |
| Frecuencia de muestreo de salida | 22.050 Hz |
| Numero de hablantes | 9 (sid 0-8) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo de síntesis de voz de extremo a extremo que integra en un solo grafo un codificador de texto, un prior variacional condicionado por el hablante, un decodificador de audio basado en flujos normales invertibles y un discriminador adversarial empleado durante el entrenamiento. La variante del modelo base es multihablante (multispeaker), con un embedding de hablante seleccionable mediante el tensor `sid`. La exportación a ONNX elimina la normalización de pesos y almacena los tensores en float16, reconvirtiéndolos a float32 dentro del grafo; según la model card, la salida mantiene una relación señal-ruido de 44,8 dB respecto al modelo original en PyTorch.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, el número de tokens de audio o texto, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). Tampoco se documenta la innovación técnica del modelo original más allá de lo que corresponde a la familia VITS. Los detalles de entrenamiento del modelo base deben consultarse en la model card de mesolitica/VITS-multispeaker-clean, que no forma parte de la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en bahasa melayu a partir de una secuencia de símbolos.
- Soporte multihablante con nueve voces: Yasmin (0), Osman (1), Orkid (2), Tuah (3), Bunga (4), Jebat (5), Haqkiem (6), Lelaki/masculino (7) y Perempuan/femenino (8).
- Control de velocidad mediante el parámetro `length scale` (inverso de la velocidad); el sitio Suara usa 1.0.
- Control de la variabilidad del muestreo mediante los parámetros `noise scale` y `noise scale w`; Suara usa 0.333 en ambos.
- Entrada de texto restringida a un alfabeto de símbolos concreto: `pad`, `start`, `eos`, guion, signos de exclamación, apóstrofo, paréntesis, coma, punto, dos puntos, punto y coma, interrogación, espacio y las letras A-Z y a-z. No admite dígitos, por lo que los números deben escribirse con palabras.
- Ejecución en navegador gracias al formato ONNX y al tamaño reducido del artefacto.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Lectura por voz de contenido web en malayo: el modelo puede integrarse en el navegador mediante ONNX Runtime Web para leer artículos o interfaces de usuario sin enviar texto a un servidor, lo que reduce la latencia y protege la privacidad del contenido.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en cliente, permite narrar texto de una aplicación o página en bahasa melayu con una de las nueve voces disponibles, sin depender de servicios TTS en la nube.
- Asistentes de voz para aplicaciones móviles o de escritorio: la inferencia local con un artefacto de 61 MB encaja en aplicaciones que necesitan respuestas habladas sin conexión permanente.
- Generación de audiolibros o pódcasts de bajo coste: la selección de hablante permite alternar voces masculinas y femeninas para distintos personajes o secciones, con control de velocidad para ajustar la duración.
- Prototipado de interfaces conversacionales en malayo: investigadores que desarrollan sistemas de diálogo pueden usar el modelo como capa de salida de voz sin depender de APIs comerciales.
- Avisos y notificaciones automatizadas: en entornos con conectividad limitada, el modelo puede generar mensajes hablados en el propio dispositivo a partir de plantillas de texto, siempre que los números se escriban con palabras.
- Demostraciones educativas de TTS: el tamaño reducido y el formato ONNX facilitan su uso en talleres o cuadernos de demostración sobre síntesis de voz y despliegue en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada por la model card es la fidelidad de la exportación: la salida del modelo ONNX coincide con la del modelo original en PyTorch con una relación señal-ruido de 44,8 dB. No se proporcionan datos de MOS, latencia, throughput ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un artefacto de 61 MB en float16 y conversión interna a float32, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU integrada o dedicada moderna es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en dispositivos móviles, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), así como cualquier runtime compatible con ONNX opset 15. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base mesolitica/VITS-multispeaker-clean es el punto de comparación directo, del que esta ficha es una exportación ONNX con pesos en float16. Otras alternativas de TTS multilingüe o multihablante (por ejemplo, familias como XTTS o VITS de otros autores) no se documentan aquí por falta de datos verificables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dyfo/suara-malay-voices | no disponible (61 MB float16) | no aplica | sin benchmarks publicados | other (heredada) | ONNX en Hugging Face |
| mesolitica/VITS-multispeaker-clean | no disponible (121 MB float32) | no aplica | sin benchmarks en esta ficha | mesolitica-vits-multispeaker-clean | PyTorch en Hugging Face |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo entrenado por Mesolitica y Malaysia-AI, podría reflejar sesgos de los datos de voz originales, pero no hay evidencia disponible.
- Riesgo de alucinación: en TTS se traduce en pronunciación incorrecta o artefactos de audio ante texto fuera del alfabeto admitido; el modelo no admite dígitos, por lo que los números deben escribirse con palabras o la síntesis fallará o sonará incorrecta.
- Limitaciones de idioma: solo soporta malayo (ms); no se documenta soporte para inglés ni otros idiomas, aunque el sitio Suara se presente como bilingüe malayo-inglés.
- Limitaciones de entrada: el alfabeto de símbolos es limitado (sin dígitos ni caracteres acentuados o de otros alfabetos), lo que restringe el texto de entrada.
- Restricciones de licencia: la licencia es "other" con nombre mesolitica-vits-multispeaker-clean y enlace a la model card del modelo base; deben consultarse los términos originales antes de cualquier uso comercial. El autor indica que los términos del modelo original se aplican a este archivo.
- Caveat para producción: el modelo está pensado para ejecución en navegador y no se documentan métricas de latencia, throughput ni calidad perceptual (MOS); conviene validar la calidad de audio y el comportamiento ante entradas largas antes de desplegarlo.
- Atribución: la model card señala que todo el crédito de las voces corresponde a Mesolitica y Malaysia-AI (malaya-speech, MIT), y que esta copia solo cambia el formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dyfo/suara-malay-voices
- Modelo base: https://huggingface.co/mesolitica/VITS-multispeaker-clean
- Sitio Suara: https://tts.space.fast
- Repositorio malaya-speech: https://github.com/malaysia-ai/malaya-speech
- Licencia del modelo base: https://huggingface.co/mesolitica/VITS-multispeaker-clean
