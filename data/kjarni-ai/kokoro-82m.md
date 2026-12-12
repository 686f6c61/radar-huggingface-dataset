# kjarni-ai/Kokoro-82M

## Resumen

Kokoro-82M es un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad y publicado el 27 de enero de 2025. Esta ficha concreta, alojada por kjarni-ai, es una conversión del checkpoint original a formato safetensors sin modificar los pesos, pensada para ejecutarse localmente con la librería Kjarni, escrita en Rust. El modelo convierte texto en inglés a audio de 24 kHz sin necesidad de Python, PyTorch, espeak-ng ni ONNX Runtime.

La arquitectura es un StyleTTS 2 con vocoder iSTFTNet: recibe fonemas IPA junto con un vector de estilo asociado a la voz seleccionada, predice la duración, el tono (F0) y la energía de cada fonema, y genera la forma de onda final. El modelo incluye 54 voces (americanas e inglesas) y diccionarios de pronunciación de misaki, el G2P propio de Kokoro, con soporte para números, precios, horas, fechas y unidades.

Su relevancia radica en que ofrece síntesis de voz de calidad competitiva en un tamaño muy reducido (unos 355 MB), ejecutable en CPU con un rendimiento comparable al código PyTorch original. Es una opción atractiva para aplicaciones de TTS offline, embebidas o de borde donde no se quiere depender de un runtime de Python ni de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con vocoder iSTFTNet |
| Parámetros totales | 81.763.410 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 fonemas por pasada (unas dos frases largas) |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo es pequeño y se ejecuta en CPU) |
| Idiomas soportados | inglés (americano y británico); otras voces cargan pero requieren G2P propio, no incluido en Kjarni |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, voices.safetensors) |
| Frecuencia de muestreo | 24 kHz |
| Voces incluidas | 54 (hexgrad) |
| Tamaño del repo | 0,4 GB (modelo ~355 MB) |
| Modelo base | hexgrad/Kokoro-82M (revisión f3ff357) |

## Arquitectura y entrenamiento

Kokoro es un modelo StyleTTS 2 con vocoder iSTFTNet. El pipeline es el siguiente: el texto se convierte en fonemas IPA mediante misaki (G2P con diccionarios gold y silver para inglés americano y británico), y el modelo recibe esos fonemas junto con un vector de estilo derivado de la voz elegida. A partir de ahí predice la duración de cada fonema, su contorno de F0 y su energía, y el vocoder iSTFTNet sintetiza la forma de onda a 24 kHz. El modelo original fue entrenado por hexgrad sobre unos cientos de horas de audio con licencias permisivas y audio sintético. No se detalla en la información disponible la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica habitualmente a TTS).

La conversión de kjarni-ai no altera los pesos: `model.safetensors` reproduce cada tensor de `kokoro-v1_0.pth` con los nombres que devuelve `torch.load`, manteniendo la normalización de pesos en `weight_g` y `weight_v`. `voices.safetensors` empaqueta los 54 ficheros de voz originales, uno por tensor. El `config.json` es el de hexgrad, ampliado con los campos `voices_name` y `lexicon_name`. Se incluye `lexicon_en.json` con los cuatro diccionarios ingleses de misaki 0.9.4 (americano y británico, gold y silver), sin modificar. La innovación principal de esta conversión es la portabilidad: elimina la dependencia de PyTorch y ONNX Runtime, permitiendo inferencia nativa en Rust sobre CPU.

## Capacidades

- Síntesis de voz en inglés (americano y británico) a 24 kHz.
- Fonemización mediante diccionarios misaki con soporte de números, precios, horas, fechas y unidades.
- Fallback de pronunciación para palabras fuera de diccionario (nombres propios, principalmente) mediante byt5-g2p (modelo auxiliar de 1,2 GB).
- 54 voces preentrenadas; las que empiezan por `a` son americanas y las que empiezan por `b` británicas.
- Mezcla de voces (por ejemplo, `af_bella,af_sky`) para crear timbres combinados.
- Ejecución completamente offline en CPU, sin Python, PyTorch, espeak-ng ni ONNX Runtime.
- Generación de audio en formato WAV de 16 bits mono.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingüe limitada: solo inglés funcional; otras voces cargan pero sin G2P asociado en Kjarni.

## Casos de uso

- Lectura de textos largos offline: dividiendo el texto en fragmentos de hasta 510 fonemas (unas dos frases), se puede sintetizar un documento completo frase a frase y concatenar los WAV resultantes. Adecuado para aplicaciones de accesibilidad o lectura de artículos sin conexión.
- Asistentes de voz embebidos en dispositivos de borde: al ejecutarse en CPU y ocupar unos 355 MB, cabe en mini-PC, Raspberry Pi de gama alta o portátiles modestos, permitiendo respuestas habladas en local sin enviar texto a la nube.
- Generación de audiolibros y pódcast: las 54 voces y la mezcla de timbres permiten asignar voces distintas a narradores o personajes, con control de velocidad mediante el parámetro de velocidad de síntesis.
- Sistemas de navegación o anuncios por voz: la fonemización de horas, fechas y números facilita leer indicaciones como "salida 4 a las 6:45" con pronunciación correcta.
- Pruebas automatizadas de interfaces de voz: al ser determinista con la misma semilla de ruido y reproducible respecto a PyTorch, sirve para generar corpus de audio de referencia en CI para validar pipelines de ASR o de diálogo.
- Integración en aplicaciones Rust nativas: mediante las crates `kjarni-models` y `kjarni-transformers`, se puede incorporar TTS a un servicio o herramienta de escritorio sin añadir un runtime de Python.
- Prototipado de doblaje o locución para vídeos cortos: la generación rápida en CPU (66 segundos de audio en 14 segundos en un i7-13700) permite iterar sobre guiones sin esperar a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, ya que no aplican a un modelo TTS. Sí se documentan métricas de fidelidad frente a la implementación original de PyTorch:

| Métrica | Resultado |
|---|---|
| Duración por fonema frente a PyTorch | idéntica en las 5 frases de prueba (voz americana y británica) |
| F0 frente a PyTorch | diferencia máxima de 0,0022 Hz |
| Forma de onda del decodificador | diferencia máxima de 0,000006 |
| Audio final frente a PyTorch | 34 a 50 dB de distancia (PyTorch consigo mismo: 35 a 59 dB) |
| Coincidencia de fonemas con misaki | 98% en 208 frases de test; 95% en 58 frases reservadas |
| Velocidad en CPU (Intel Core i7-13700) | 66 s de audio en 14 s (igual que PyTorch en la misma máquina) |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo (~355 MB) se ejecuta en CPU.
- RAM estimada: unos 355 MB para el modelo más el overhead del runtime de Rust; el fallback byt5-g2p añade 1,2 GB si se usa.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU moderna podría ejecutarlo, pero no es el objetivo de esta conversión.
- Cabe en cualquier equipo consumer: portátiles, mini-PC y placas de un solo board con suficiente RAM.
- Opciones de despliegue: crates de Rust de Kjarni (`kjarni-models`, `kjarni-transformers`); línea de comandos `kjarni speak`, Python, C#, C++ y Go previstos en kjarni-ai/kjarni#397.
- Latencia y throughput: 66 segundos de audio sintetizados en 14 segundos en un Intel Core i7-13700, es decir, aproximadamente 4,7 veces más rápido que tiempo real en esa CPU.
- Almacenamiento: ~355 MB para el modelo; el repo completo ocupa 0,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M (esta conversión) | 82 M | 510 fonemas | inglés | Apache 2.0 | safetensors |
| hexgrad/Kokoro-82M (original) | 82 M | 510 fonemas | inglés | Apache 2.0 | PyTorch (.pth) |
| StyleTTS 2 (referencia) | variable | no disponible | inglés | MIT (código) / variable (pesos) | PyTorch |
| Piper (TTS ligero) | variable | no disponible | múltiples | MIT | ONNX |

La diferencia principal frente al Kokoro original es el formato y el runtime: esta versión elimina PyTorch y ONNX Runtime y ofrece inferencia nativa en Rust con fidelidad verificada. Frente a Piper, Kokoro suele ofrecer mayor naturalidad prosódica a costa de un tamaño algo mayor y menor variedad de idiomas. Los datos de rendimiento comparativo con StyleTTS 2 y Piper no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés funcional: las voces de otros idiomas cargan pero no tienen G2P asociado en Kjarni, por lo que no producen fonemas correctos.
- Límite de 510 fonemas por pasada: textos más largos deben dividirse frase a frase y concatenarse, lo que puede introducir discontinuidades en la prosodia entre fragmentos.
- Diferencias de pronunciación en heterónimos: Kjarni sustituye el etiquetado de partes de la oración de spaCy por reglas, por lo que palabras como "bass" o "bow" pueden pronunciarse con el sentido equivocado.
- Dependencia opcional de byt5-g2p (1,2 GB) para palabras fuera de diccionario, lo que aumenta el consumo de disco y memoria.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en entradas atípicas.
- Sesgos de las voces: las 54 voces provienen de los datos de entrenamiento de hexgrad; pueden presentar sesgos de acento, género o registro no documentados en detalle.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los diccionarios de misaki incluidos.
- El modelo está en la rama principal de Kjarni y llegará en la próxima release; hasta entonces las crates deben instalarse desde GitHub, lo que implica menor estabilidad de API.
- No apto para clonación de voz ni para síntesis multilingüe sin trabajo adicional de G2P.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Kokoro-82M
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Issue de integración (CLI, Python, C#, C++, Go): https://github.com/kjarni-ai/kjarni/issues/397
- Ejemplos ejecutables: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Rust TTS: https://github.com/kjarni-ai/kjarni-examples/tree/main/rust-text-to-speech
- Tests de fidelidad Kokoro: https://github.com/kjarni-ai/kjarni/blob/main/crates/kjarni-models/tests/kokoro.rs
- Tests de G2P: https://github.com/kjarni-ai/kjarni/blob/main/crates/kjarni-models/src/tts/g2p/tests.rs
- Fallback byt5-g2p: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Paper StyleTTS 2: https://arxiv.org/abs/2306.07691
- Paper iSTFTNet: https://arxiv.org/abs/2203.02395
- Sitio de Kjarni: https://kjarni.ai
