# loom-ai-org/kokoro-82m-loom

## Resumen

Kokoro-82M es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por hexgrad. Con 81,3 millones de parámetros, es un modelo compacto de tipo StyleTTS2 que convierte fonemas en audio a 24 kHz. Su relevancia radica en que ofrece calidad de voz competitiva con un coste computacional muy bajo, lo que lo hace apto para inferencia en CPU y en GPU de consumo. El checkpoint aquí descrito es un export al formato GGUF de loom.cpp, una reempaquetación de los pesos originales sin modificaciones.

Este export, publicado por loom-ai-org, no es un modelo nuevo: es el mismo Kokoro-82M empaquetado en un único fichero GGUF autodescriptivo que incluye las topologías de grafo, la tabla de símbolos de fonemas y el script de control (driver). El modelo consume identificadores de fonemas, no texto, por lo que la conversión grafema-a-fonema (G2P) queda fuera del checkpoint y debe aportarla el usuario o el fonemizador incluido en la librería loom-py.

El modelo soporta inglés como idioma declarado en la etiqueta, aunque la documentación upstream menciona 8 idiomas y 54 voces. Su licencia Apache 2.0 y su tamaño reducido lo convierten en una opción atractiva para despliegues de TTS en producción con requisitos de latencia y recursos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS basado en difusión de estilo, no transformer autoregresivo) |
| Parametros totales | 81.278.476 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa secuencias de fonemas) |
| Tipos de cuantizacion | no disponible (el repo distribuye GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | en (etiqueta oficial); la model card upstream documenta 8 idiomas y 54 voces |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (export de loom.cpp); pesos originales en safetensors en el repo base |
| Frecuencia de muestreo | 24.000 Hz (debe pasarse explícitamente; el checkpoint no la declara) |
| Entrada | Identificadores de fonemas (IPA), no texto |
| Voces incluidas | 1 embebida (`af_heart`) + 54 packs en `voices/` |
| Tamano del repo | 2,6 GB |

## Arquitectura y entrenamiento

Kokoro-82M emplea la arquitectura StyleTTS2, un sistema de TTS no autoregresivo que combina un encoder de fonemas, un predictor de duración y un decoder basado en difusión de estilo. La voz se controla mediante un vector de estilo (`ref_s`) de 256 floats que se divide en dos mitades de 128: la primera para el decoder y la segunda para el predictor de duración. Este vector se selecciona de un pack de formas (510, 1, 256) indexando por la longitud de la cadena de fonemas (`pack[len(ps)-1]`), lo que significa que cada voz es un conjunto de estilos, no un único vector.

El modelo se entrena sobre fonemas, no sobre texto, de ahí que el export GGUF incluya la tabla de símbolos pero no el fonemizador. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El export de loom.cpp preserva los pesos sin modificar y añade metadatos de grafo y driver para su ejecución en el runtime loom.cpp.

## Capacidades

- Síntesis de voz a partir de fonemas IPA, con salida de audio a 24 kHz.
- Fonemización integrada mediante un G2P basado en reglas (orthography2ipa), con soporte para léxicos de referencia en formato TSV para mejorar la precisión en idiomas de ortografía profunda como el inglés.
- Selección de voz entre 54 packs incluidos, con una voz embebida por defecto (`af_heart`).
- Streaming por frases: el stream procesa el texto una frase por llamada a `infer`, con `stream.exact` en falso (las uniones difieren de una llamada única sobre todo el texto).
- Soporte de léxicos externos vía ruta local, URL http(s) o `hf://<dataset repo>/<path>`.
- Control de la duración y el timbre mediante el vector de estilo `ref_s`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de TTS.
- Capacidades multilingües limitadas por el fonemizador instalado; los fonemas deben coincidir con el idioma de la voz.

## Casos de uso

- **Atención al cliente automatizada con voz**: integrado en un pipeline de IVR o chatbot, el modelo genera respuestas habladas en inglés con latencia baja gracias a sus 82M de parámetros. La selección de voz permite adaptar el timbre al contexto de marca.
- **Lectura de artículos y accesibilidad**: conversión de texto a audio para lectores de pantalla o aplicaciones de accesibilidad, con streaming por frases para empezar a reproducir antes de procesar el texto completo.
- **Generación de audiolibros y pódcast**: el control de duración mediante `ref_s` permite ajustar el ritmo de narración, y los 54 packs de voz ofrecen variedad de timbres para distintos personajes o secciones.
- **Sistemas de navegación y avisos por voz**: anuncios cortos generados en tiempo real en dispositivos con recursos limitados, incluida CPU, gracias al reducido tamaño del modelo.
- **Pruebas de integración continua de pipelines de audio**: el modelo sirve como componente determinista para validar cadenas de TTS en CI/CD, con la posibilidad de fijar fonemas y voz para reproducir exactamente la misma salida.
- **Prototipado de asistentes conversacionales**: combinado con un LLM para generar el texto y este modelo para la síntesis, permite construir un asistente de voz completo en local sin depender de APIs externas.
- **Localización de contenido en 8 idiomas**: usando los packs de voz correspondientes y un fonemizador adecuado, se puede generar audio en los idiomas documentados upstream, siempre que los fonemas coincidan con el idioma de la voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 82M de parámetros, los pesos ocupan aproximadamente 330 MB en fp32 y unos 165 MB en fp16. La VRAM adicional para buffers de inferencia es reducida, por lo que cabe holgadamente en cualquier GPU moderna.
- **GPU recomendadas**: funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores; también en A100 o H100, aunque el modelo no aprovecha su capacidad. Es viable en CPU.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo con al menos 1-2 GB de VRAM libre, e incluso en inferencia solo CPU.
- **Opciones de despliegue**: el runtime nativo es loom.cpp a través de la librería `loom-py-rt` (PyPI). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: no disponibles. El streaming por frases permite reducir la latencia percibida al reproducir cada pieza conforme se genera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M (este export) | 81,3M | no disponible | en (8 upstream) | Apache 2.0 | GGUF |
| hexgrad/Kokoro-82M (original) | 82M | no disponible | en (8 upstream) | Apache 2.0 | safetensors |
| Otros modelos TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos comparables (por ejemplo, VITS, Piper o StyleTTS2 original) que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- **Entrada por fonemas**: el modelo no acepta texto directamente; requiere fonemas IPA. La calidad depende del fonemizador empleado. En inglés, sin un léxico de referencia, palabras como "time" se fonemizan incorrectamente (/tɪm/).
- **Frecuencia de muestreo no declarada**: el checkpoint no incluye la tasa de muestreo; si se pasa un valor incorrecto, el audio se reproduce a velocidad errónea sin generar error.
- **Streaming no exacto**: `stream.exact` es falso, por lo que las uniones entre frases difieren de una inferencia única sobre todo el texto.
- **Idiomas**: la etiqueta oficial es `en`; aunque upstream documenta 8 idiomas, los fonemas deben coincidir con el idioma de la voz para que el resultado sea inteligible.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero el modelo puede producir prosodia o duraciones incorrectas en fonemas ambiguos o mal formados.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado con voces humanas, puede heredar sesgos de los datos de entrenamiento originales.
- **Licencia**: Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de los packs de voz y del léxico ipa-dict (MIT) incluidos.
- **Estado del export**: la model card lo describe como trabajo en curso; el fonemizador incluido es una solución provisional ("swiss-knife") y la ruta de máxima calidad exige aportar los fonemas manualmente.
- **Dependencia de torch**: el ejemplo de selección de voz usa torch únicamente para leer el formato `.pt` de upstream; loom-py no tiene dependencias de runtime, pero el flujo documentado lo requiere.

## Enlaces

- Hugging Face: https://huggingface.co/loom-ai-org/kokoro-82m-loom
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Librería loom-py: https://github.com/loom-ai-org/loom-py
- Léxico ipa-dict (British English): https://huggingface.co/loom-ai-org/kokoro-82m-loom/resolve/main/lexicons/en_UK.tsv
- Licencia del léxico: https://huggingface.co/loom-ai-org/kokoro-82m-loom/resolve/main/lexicons/LICENSE.ipa-dict
- Documentación de voces (VOICES.md): incluida en el repositorio del modelo
