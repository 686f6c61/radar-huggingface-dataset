# alexever/Litho-Qwen4-Drama

## Resumen
Litho-Qwen4-Drama es un experimento de investigación de text-to-speech publicado por el autor independiente "alexever" (AC @ Pulseweave Lab) el 28 de diciembre de 2026. No es un modelo completo: es un conjunto de dos pesos (conector autoregresivo de 286.886.402 parámetros y torre acústica adaptada) que se usan junto con el backbone congelado Qwen4-35B-A3B-FP8 y los componentes de Drama 3 de Fish Audio. El conector lee cuatro flujos de características de Qwen4 y códigos de audio previos para predecir los hidden states que consume el backend de habla Drama 3.

Su relevancia es la demostración de una hipótesis de arquitectura: que un backbone de lenguaje congelado puede ser puenteado hacia un modelo de síntesis de voz de otro proveedor mediante un conector entrenado aparte. El repo ocupa 3,6 GB, el sample rate declarado es 44,1 kHz y el entrenamiento se hizo sobre LJSpeech (un único hablante en inglés) con hidden states del profesor, un término KL y feedback acústico. Los resultados publicados muestran que el sistema oficial Drama 3 comete menos errores que el puente Qwen4, por lo que debe considerarse un checkpoint de investigación y no un sistema listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conector causal autoregresivo (286.886.402 parámetros) sobre backbone Qwen4-35B-A3B-FP8 congelado, acoplado a un backend TTS Drama 3 |
| Parámetros totales | 286.886.402 (conector) + parámetros de la torre acústica adaptada (no disponible); no incluye el backbone Qwen4 congelado |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (el entrenamiento usó LJSpeech, que es inglés) |
| Licencia | fish-audio-community ("other"), con Notice.txt y LICENSE incluidos |
| Formato de pesos | safetensors (connector.safetensors y tower.safetensors) |

## Arquitectura y entrenamiento
La pieza central es un conector causal que recibe cuatro flujos de características del backbone Qwen4 y los códigos de audio previos para predecir los hidden states que el backend Drama 3 necesita para sintetizar voz. El conector tiene 286.886.402 parámetros y se publica en el paso 4.500. En paralelo se adaptó la torre acústica de Drama 3 (tower.safetensors, paso 2.000), en una segunda etapa de entrenamiento. Ambos ficheros deben usarse junto con el backbone Qwen4 congelado y los componentes upstream de Drama 3.

El entrenamiento empleó LJSpeech, hidden states del profesor, un término de divergencia KL y feedback acústico. El objetivo declarado de la publicación es validar la hipótesis del "backbone congelado": comprobar si un modelo de lenguaje congelado puede servir de sustrato para un TTS sin reentrenar sus pesos. No se documenta el número de tokens de entrenamiento, la composición del dataset más allá de LJSpeech, ni si hubo etapas de RLHF o DPO.

## Capacidades
- Síntesis de voz (text-to-speech) en inglés a 44,1 kHz, condicionada por el backbone Qwen4.
- Generación autoregresiva de códigos de audio en segmentos, con marcas de fin de secuencia.
- Ejecución con el backbone Qwen4-35B-A3B-FP8 congelado sin modificar sus pesos.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No se documentan capacidades de visión ni de audio como entrada (speech-to-speech).
- Multilingüe: no disponible; el único corpus de entrenamiento declarado es inglés.
- Clonación de voz: no disponible; el propio autor advierte que un solo corpus de un hablante no permite establecer rendimiento en clonación.

## Casos de uso
- Estudio de arquitectura de acoplamiento entre LLM y TTS: el repo está etiquetado como "architecture-study" y sirve para reproducir el experimento de puentear un backbone congelado con un conector de ~287 M de parámetros, usando los scripts de training/drama en GitHub.
- Comparable frente al sistema nativo: permite medir, con las mismas semillas y configuraciones de muestreo, cuánta calidad se pierde al sustituir los pesos nativos de Drama 3 por el puente Qwen4 (el autor aporta WER y CER por conjunto de entrada).
- Investigación de evaluación de TTS: los ficheros de reproduction.json, metrics.json y comparison.json permiten reproducir el pipeline de evaluación con transcripción Wav2Vec2 y auditar el impacto del reconocedor.
- Prototipado de lectura en voz alta en inglés: soporta pasajes de 527 palabras segmentados en 33 fragmentos, con WER del 11,01% en el checkpoint publicado; útil como línea base de investigación, no para producto.
- Pruebas de robustez en prompts cortos: el modelo completó las 36 ítems de síntesis del conjunto de evaluación, lo que permite estudiar fallos en cadenas cortas (26,09% de WER publicado).
- Experimentos académicos de destilación con hidden states del profesor y términos KL, como referencia para quienes diseñan conectores entre modelos de distinta familia.

## Benchmarks y rendimiento
Los datos publicados separan la evaluación histórica del puente y la del checkpoint liberado. Tasas de error más bajas son mejores.

Lectura larga histórica (mismo pasaje inglés de 527 palabras, 23 segmentos):

| Sistema | Segmentos | Errores de palabra | WER | CER |
|---|---:|---:|---:|---:|
| Drama 3 oficial | 23 | 23 | 4,36% | 3,49% |
| Puente Qwen4 | 23 | 129 | 24,48% | 18,07% |
| Puente Qwen4 con fragmentos más cortos | 33 | 57 | 10,82% | 4,64% |

Evaluación del checkpoint liberado (puente reentrenado y torre adaptada):

| Conjunto de entrada | WER Drama 3 nativo | WER puente anterior | WER puente reentrenado |
|---|---:|---:|---:|
| 20 ítems de LJSpeech | no ejecutado | 7,88% (26/330) | 9,70% (32/330) |
| 8 prompts cortos | 8,70% (2/23) | 8,70% (2/23) | 26,09% (6/23) |
| 8 prompts largos | 3,85% (4/104) | 4,81% (5/104) | 3,85% (4/104) |
| Lectura de 527 palabras | 4,36% (23/527) | 10,82% (57/527) | 11,01% (58/527) |

Las 20 grabaciones de referencia de LJSpeech obtuvieron un 3,03% de WER con el mismo reconocedor. En la lectura larga, Drama 3 nativo usó 23 segmentos a temperatura 0,5 y ambos puentes 33 segmentos a temperatura 0,4. Las muestras son pequeñas y los errores del transcripción Wav2Vec2 pueden introducir misreconocimientos.

## Requisitos de hardware
- VRAM para el conector y la torre: no disponible de forma explícita; el repo pesa 3,6 GB en safetensors.
- Requisito dominante: el backbone Qwen4-35B-A3B-FP8 congelado debe cargarse en memoria junto con los componentes upstream de Drama 3; no se documenta la VRAM total resultante.
- GPU recomendadas: no disponible. Por el perfil MoE de 35B en FP8 se requiere hardware de centro de datos (A100/H100), pero el autor no lo indica.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 ni tarjetas de gama inferior.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; solo se ofrecen los scripts de síntesis y evaluación en GitHub (github.com/ac1982/Apparatus/tree/main/training/drama).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER, lectura de 527 palabras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litho-Qwen4-Drama | 286,9 M (conector) + torre adaptada; backbone Qwen4-35B-A3B-FP8 aparte | no disponible | 11,01% (puente reentrenado) | fish-audio-community | Hugging Face, 0 descargas, 0 likes |
| Drama 3 (Fish Audio) | no disponible | no disponible | 4,36% | Fish Audio (enlace en la model card) | Upstream en Hugging Face (fishaudio/drama-3) |
| Litho-Qwen4-Wan | no disponible | no disponible | no disponible | no disponible | Colección Litho Apparatus (alexever) |
| Litho-Qwen4-H3 | no disponible | no disponible | no disponible | no disponible | Colección Litho Apparatus (alexever) |

## Limitaciones y advertencias
- Calidad inferior al sistema nativo: en todos los conjuntos evaluados el WER del puente es igual o peor que el de Drama 3; en prompts cortos el puente reentrenado empeora hasta el 26,09% frente al 8,70% nativo.
- Artefactos audibles: el autor reporta sonidos repetidos en dos enunciados cortos, incluido "See you tomorrow"; llegar a la marca de fin de secuencia no garantiza habla correcta.
- Corpus de entrenamiento único y pequeña muestra: LJSpeech (un hablante, inglés) y conjuntos de evaluación de 8 y 20 ítems impiden extraer conclusiones sobre multilingüismo o clonación de voz.
- Idiomas: no se documentan idiomas soportados; el único idioma con datos es inglés.
- Sesgos: no disponibles; no hay evaluación de sesgo de hablante, acento o género.
- Riesgo de alucinación y mala pronunciación: WER de dos dígitos en lecturas largas implica errores de contenido audibles en producción.
- Licencia: fish-audio-community regula derivados, entrenamiento y uso alojado; los servicios hosted requieren permiso escrito separado y no se otorgan derechos sobre activos upstream.
- Dependencia de componentes externos: sin Qwen4-35B-A3B-FP8 y el backend Drama 3 los pesos publicados no son funcionales por sí solos.
- Madurez: checkpoint publicado hace días (28-12-2026), con 0 descargas y 0 likes; no hay garantía de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alexever/Litho-Qwen4-Drama
- Connector: https://huggingface.co/alexever/Litho-Qwen4-Drama/resolve/main/connector.safetensors
- Tower: https://huggingface.co/alexever/Litho-Qwen4-Drama/resolve/main/tower.safetensors
- Licencia: https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE
- Backbone Qwen4 congelado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Drama 3 (Fish Audio): https://huggingface.co/fishaudio/drama-3
- Repositorio GitHub: https://github.com/ac1982/Apparatus
- Código de entrenamiento y evaluación: https://github.com/ac1982/Apparatus/tree/main/training/drama
- Código del conector: https://github.com/ac1982/Apparatus/blob/main/apparatus/drama.py
- Colección Litho Apparatus: https://huggingface.co/collections/alexever/litho-apparatus-6b31b0bad558bc54c065b72d
- Litho-Qwen4-Wan: https://huggingface.co/alexever/Litho-Qwen4-Wan
- Litho-Qwen4-H3: https://huggingface.co/alexever/Litho-Qwen4-H3
- Métricas y checksums: https://huggingface.co/alexever/Litho-Qwen4-Drama/blob/main/reproduction.json
- Métricas de lectura larga: https://huggingface.co/alexever/Litho-Qwen4-Drama/blob/main/metrics.json
- Comparativa agregada: https://huggingface.co/alexever/Litho-Qwen4-Drama/blob/main/comparison.json
