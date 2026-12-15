# kjarni-ai/Kokoro-82M

## Resumen

Kokoro-82M (conversión de kjarni-ai) es un modelo de síntesis de voz (text-to-speech) en inglés basado en la arquitectura StyleTTS 2 con vocoder iSTFTNet, desarrollado originalmente por hexgrad y publicado el 27 de enero de 2025. Esta versión concreta, alojada por kjarni-ai, convierte los pesos originales a formato safetensors sin modificar su contenido, con el objetivo de ejecutar el modelo localmente mediante la librería nativa Kjarni (Rust) sin necesidad de Python, PyTorch, espeak-ng ni ONNX Runtime.

El modelo cuenta con 82 millones de parámetros (81.763.410 según los metadatos del Hub) y genera audio a 24 kHz a partir de fonemas IPA y un vector de estilo de voz. Es relevante porque demuestra que un TTS de calidad competitiva puede ejecutarse íntegramente en CPU con una huella de aproximadamente 355 MB, lo que lo hace adecuado para despliegues embebidos, aplicaciones de escritorio y entornos sin GPU.

Esta conversión añade los diccionarios ingleses de misaki (la G2P propia de Kokoro) y mantiene las 54 voces originales de hexgrad, con soporte de mezcla de voces y una ventana máxima de 510 fonemas por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con vocoder iSTFTNet |
| Parametros totales | 81.763.410 (82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; límite de 510 fonemas por inferencia (aproximadamente dos frases largas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente float32; la model card no detalla cuantizaciones) |
| Idiomas soportados | inglés (americano y británico); las voces de otros idiomas cargan pero requieren una G2P propia que Kjarni aún no incluye |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `voices.safetensors`) |

## Arquitectura y entrenamiento

Kokoro es un modelo StyleTTS 2 de 82 millones de parámetros con vocoder iSTFTNet. La entrada son fonemas IPA junto con una voz (un vector de estilo por cada recuento de fonemas); el modelo predice la duración de cada fonema, su tono (F0) y su energía, y sintetiza audio a 24 kHz. El modelo original fue entrenado por hexgrad con unos cientos de horas de audio con licencias permisivas y audio sintético.

Esta conversión de kjarni-ai no modifica los pesos: `model.safetensors` reproduce `kokoro-v1_0.pth` con cada tensor bajo el nombre que devuelve `torch.load`, conservando la normalización de pesos en `weight_g` y `weight_v`. `voices.safetensors` agrupa los 54 ficheros de voz originales en un tensor por voz, y `lexicon_en.json` recoge los cuatro diccionarios ingleses de misaki 0.9.4 (americano y británico, gold y silver). La conversión elimina el checkpoint `.pth` y el audio de muestra.

La implementación de Kjarni sustituye el etiquetado de partes de la oración que misaki realiza con spaCy por un conjunto de reglas, lo que provoca que algunos heterónimos ("bass", "bow") puedan pronunciarse en su otro sentido. Las pruebas indican que los fonemas de Kjarni coinciden con los de misaki en el 98 % de 208 frases de prueba en inglés americano y británico, y en el 95 % de 58 frases adicionales reservadas.

## Capacidades

- Síntesis de voz en inglés (americano y británico) a 24 kHz a partir de texto o de fonemas IPA.
- 54 voces de hexgrad; las que empiezan por `a` son inglés americano y las que empiezan por `b`, británico. `af_heart` es la mejor valorada y se pueden mezclar voces (por ejemplo, `"af_bella,af_sky"`).
- Conversión de texto a fonemas (G2P) con los diccionarios gold y silver de misaki, incluyendo lectura de números, precios, horas, fechas y unidades.
- Fallback a byt5-g2p (1,2 GB) para palabras ausentes de los diccionarios, como nombres propios.
- Ejecución offline sin Python, PyTorch, espeak-ng ni ONNX Runtime, mediante la librería nativa Kjarni.
- Soporte de inferencia en CPU.
- No dispone de tool calling, agentes, visión ni otras capacidades multimodales; es exclusivamente un modelo TTS.

## Casos de uso

- **Lectura de textos largos por lotes**: dividir el texto en frases (límite de 510 fonemas por inferencia) y sintetizar cada una con la misma voz para generar audiolibros o artículos narrados en inglés.
- **Asistentes de voz locales en escritorio o dispositivos embebidos**: al ejecutarse en CPU con una huella de ~355 MB y sin dependencias de Python, encaja en aplicaciones Rust que necesiten TTS offline.
- **Sistemas de accesibilidad**: convertir notificaciones, mensajes o contenido de pantalla en voz para usuarios con discapacidad visual, sin conexión a internet.
- **Locución para vídeos y podcasts**: generar narración en inglés americano o británico con una de las 54 voces, o mezclar voces para crear un timbre propio.
- **Avisos y anuncios en aplicaciones**: leer en voz alta horas, precios, fechas y unidades gracias a la G2P de misaki, útil en sistemas de transporte, comercio o domótica.
- **Generación de datos de audio sintético**: producir muestras de voz controladas para pruebas de reconocimiento de voz o evaluación de pipelines de audio, con la ventaja de que los pesos y la licencia Apache 2.0 permiten uso comercial.
- **Integración en pipelines de CI/CD de aplicaciones de voz**: verificar de forma reproducible la salida de audio frente a la implementación de referencia de PyTorch, dado que la conversión reproduce los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (como MMLU o HumanEval) en la información disponible, al no tratarse de un modelo de lenguaje. La model card sí aporta métricas de fidelidad frente a la implementación de referencia en PyTorch (kokoro 0.9.4, float32 en CPU), evaluadas sobre 5 frases en voz americana y británica con el mismo ruido en la fuente armónica:

| Metrica | Resultado |
|---|---|
| Duración por fonema | idéntica a PyTorch |
| Diferencia en F0 | dentro de 0,0022 Hz |
| Diferencia en forma de onda del decoder (a partir de duraciones y F0 de PyTorch) | dentro de 0,000006 |
| Distancia de audio extremo a extremo frente a PyTorch | 34 a 50 dB (PyTorch en un hilo frente a varios hilos: 35 a 59 dB) |
| Coincidencia de fonemas con misaki | 98 % en 208 frases de prueba; 95 % en 58 frases reservadas |
| Velocidad | 66 segundos de habla en 14 segundos en un Intel Core i7-13700 (CPU) |

## Requisitos de hardware

- **VRAM**: el modelo se ejecuta en CPU; no requiere VRAM. El repositorio ocupa 0,4 GB y el modelo descargado, aproximadamente 355 MB.
- **GPU recomendadas**: no se especifican; el modelo está diseñado para CPU y la model card no documenta ejecución en GPU.
- **Consumer GPU**: no aplica, ya que la inferencia se realiza en CPU.
- **Opciones de despliegue**: librería nativa Kjarni (Rust, con bindings previstos para Python, C#, C++ y Go a partir de kjarni-ai/kjarni#397) y línea de comandos `kjarni speak`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- **Latencia y throughput**: 66 segundos de habla en 14 segundos en un Intel Core i7-13700 (aproximadamente 4,7 veces más rápido que tiempo real), equivalente a la implementación de PyTorch en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M (kjarni-ai, esta ficha) | 82M | 510 fonemas por inferencia | Coincidencia del 98 % con misaki en fonemas; ~4,7x tiempo real en CPU | Apache 2.0 | Hugging Face y librería Kjarni (Rust) |
| Kokoro-82M (hexgrad, original) | 82M | 510 fonemas por inferencia | Implementación de referencia en PyTorch | Apache 2.0 | Hugging Face y repositorio kokoro |
| byt5-g2p (kjarni-ai) | no disponible | no disponible | Fallback de G2P para palabras fuera de diccionario | no disponible en la información | Hugging Face (1,2 GB) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: solo inglés. Las voces de otros idiomas cargan pero requieren una G2P propia que Kjarni aún no implementa.
- **Longitud**: máximo de 510 fonemas por inferencia (aproximadamente dos frases largas); los textos más largos deben sintetizarse frase a frase.
- **Heterónimos**: al sustituir el etiquetado con spaCy de misaki por reglas, palabras como "bass" o "bow" pueden pronunciarse en su acepción equivocada.
- **Palabras fuera de diccionario**: requieren el fallback byt5-g2p (1,2 GB adicionales), lo que aumenta el espacio en disco y la dependencia.
- **Dependencia de versión**: requiere Kjarni 0.9.1 o posterior; los bindings para Python, C#, C++ y Go están pendientes de kjarni-ai/kjarni#397.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene verificar las licencias de los datos de entrenamiento originales de hexgrad y de byt5-g2p si se usa el fallback.
- **Alucinación**: no aplica como en modelos de lenguaje, pero la calidad de la pronunciación depende de la G2P y puede degradarse en texto con nombres propios o terminología especializada.
- **Sin GPU documentada**: no hay datos de rendimiento en GPU ni de cuantizaciones alternativas.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/kjarni-ai/Kokoro-82M
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio kokoro: https://github.com/hexgrad/kokoro
- Repositorio misaki: https://github.com/hexgrad/misaki
- Librería Kjarni: https://kjarni.ai
- Issue de bindings y CLI: https://github.com/kjarni-ai/kjarni/issues/397
- Ejemplos ejecutables: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo rust-text-to-speech: https://github.com/kjarni-ai/kjarni-examples/tree/main/rust-text-to-speech
- Pruebas de fidelidad de Kokoro: https://github.com/kjarni-ai/kjarni/blob/main/crates/kjarni-models/tests/kokoro.rs
- Pruebas de G2P: https://github.com/kjarni-ai/kjarni/blob/main/crates/kjarni-models/src/tts/g2p/tests.rs
- Fallback byt5-g2p: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Referencia StyleTTS 2 (arXiv:2306.07691): https://arxiv.org/abs/2306.07691
- Referencia iSTFTNet (arXiv:2203.02395): https://arxiv.org/abs/2203.02395
