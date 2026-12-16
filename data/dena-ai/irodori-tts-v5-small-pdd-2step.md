# dena-ai/Irodori-TTS-v5-Small-PDD-2step

## Resumen

Irodori-TTS-v5-Small-PDD-2step es un modelo de sintesis de voz (text-to-speech) en japones desarrollado por dena-ai, que consiste en una version destilada para generar audio en solo 2 pasos de muestreo a partir del modelo base Aratako/Irodori-TTS-v5-Small. La destilacion se realiza en dos fases: primero se parte de la version PDD de 4 pasos (destilada con Parallel Decoding Distillation) y despues se entrena para seguir las trayectorias de generacion de esa version en 2 pasos, siguiendo el enfoque de pi-cuadrado-Flow con una perdida adversarial adicional.

El modelo conserva intactos los encoders, el predictor de duracion y el codec del modelo original; unicamente se destila el DiT (Diffusion Transformer). Por ello acepta las mismas entradas que el original: texto con etiquetas, audio de referencia y captions de voz y estilo. Con 1.187 millones de parametros y un repositorio de 4,7 GB, su relevancia radica en reducir el coste computacional de inferencia (de 40 pasos del original a 2) manteniendo una calidad de lectura y similitud de hablante cercanas al modelo sin destilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flow matching; encoders, predictor de duracion y codec heredados del modelo base |
| Parametros totales | 1.187.078.737 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una destilacion del DiT de Aratako/Irodori-TTS-v5-Small, un modelo de texto a latente basado en flow matching (clase TextToLatentRFDiT). La destilacion parte de la version PDD de 4 pasos, entrenada con Parallel Decoding Distillation (PDD), y aplica un segundo proceso de destilacion para seguir las trayectorias de generacion de esa version en 2 pasos, siguiendo el esquema de pi-cuadrado-Flow con una perdida adversarial anadida. La capa de salida se modifica para tener una cabeza de velocidad por paso de muestreo (STEPS * out_features), y el muestreo utiliza una rejilla temporal coseno desde ruido (t=1) hasta dato (t=0). La guia (guidance) queda destilada en los pesos, de modo que cada paso es una unica pasada forward condicional.

En cuanto a los datos de entrenamiento, no se utilizo voz real como objetivo de entrenamiento. La version de 4 pasos se entreno con el procedimiento data-free del paper de PDD (Algorithm 3) sobre 40.000 ejemplos de condicionamiento construidos a partir de textos en japones, audio de referencia y captions de voz y estilo. El modelo base emplea 40 pasos de muestreo; esta version reduce ese coste a 2 pasos.

## Capacidades

- Sintesis de voz en japones a partir de texto, con soporte de etiquetas en el texto de entrada.
- Clonacion de voz (voice cloning) a partir de audio de referencia.
- Diseno de voz (voice design) mediante captions descriptivos de voz y estilo (por ejemplo, "voz masculina grave y calmada").
- Generacion en 2 pasos de muestreo, con guia destilada en los pesos (una pasada forward condicional por paso).
- Inferencia con cache de contexto KV (use_context_kv_cache) para acelerar el muestreo.
- Control de reproducibilidad mediante semilla (seed).
- No soporta tool calling, agentes, vision ni audio de entrada mas alla del audio de referencia para clonacion.

## Casos de uso

- Clonacion de voz para audiolibros y narracion: el modelo puede generar locuciones en japones con la voz de un hablante de referencia usando el audio de referencia como condicionamiento, con solo 2 pasos de muestreo, lo que abarata la generacion de grandes volumenes de texto.
- Diseno de voces para personajes: mediante captions de voz y estilo se pueden crear voces sinteticas para videojuegos, animacion o contenido interactivo sin necesidad de grabaciones reales.
- Sistemas de atencion al cliente en japones: integrado en un pipeline de TTS para respuestas habladas, aprovechando la baja latencia de 2 pasos frente a los 40 del modelo original.
- Accesibilidad y lectura de textos: conversion de contenido escrito en japones (noticias, documentacion, correos) a audio para usuarios con discapacidad visual o para consumo en movilidad.
- Prototipado rapido de interfaces de voz: al requerir solo 2 pasos y aceptar captions de estilo, es adecuado para iterar rapidamente en diseno de experiencias conversacionales antes de fijar una voz definitiva.
- Generacion de contenido para medios y publicidad: produccion de locuciones en japones con control de estilo y voz, reduciendo el coste frente a grabaciones con locutores.
- Evaluacion de modelos TTS y benchmarking: al ser una version destilada de un modelo base conocido, sirve como referencia para estudiar el compromiso entre numero de pasos y calidad (CER, similitud de hablante, UTMOS, DNSMOS).

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron leyendo las 13.536 frases del Joyo Kanji Yomi Benchmark: Parakeet Edition 5 veces, usando audio de referencia para la voz. CER en porcentaje (menor es mejor); el resto de metricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 0,76 | 4,53 | 0,680 | 3,579 | 3,233 |
| MeanFlow | 4 | 0,89 | 4,97 | 0,670 | 3,517 | 3,234 |
| PDD 4-step | 4 | 0,73 | 4,57 | 0,668 | 3,642 | 3,220 |
| PDD 2-step (este modelo) | 2 | 0,79 | 4,70 | 0,660 | 3,526 | 3,207 |

Segun la model card, la version de 2 pasos comete ligeramente mas errores de lectura que el original, su similitud de hablante es algo inferior a la de la version de 4 pasos y su UTMOS es inferior a ambas. Las metricas de CER se midieron transcribiendo con sbintuitions/kana-whisper; la similitud de hablante es la similitud coseno de embeddings ECAPA entre cada clip y las grabaciones del hablante de referencia; UTMOS y DNSMOS son predicciones automaticas con UTMOS22 strong y DNSMOS P.835 OVRL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,7 GB en safetensors y el ejemplo de la model card usa model_device="cuda" y codec_device="cuda".
- GPU recomendadas: no disponible; el codigo de ejemplo esta pensado para CUDA.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos minimos.
- Opciones de despliegue: runtime oficial irodori-tts (instalado desde el repositorio GitHub de Aratako/Irodori-TTS en la revision probada 671c62b078acc6477662488d12da8e5814029e45), con sustitucion obligatoria de la clase PDDModel y del sampler sample_pdd antes de cargar el modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la reduccion de 40 pasos a 2 implica menor coste de muestreo, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Pasos | Parametros | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS | Licencia |
|---|---|---|---|---|---|---|---|---|
| Aratako/Irodori-TTS-v5-Small (original) | 40 | no disponible | 0,76 | 4,53 | 0,680 | 3,579 | 3,233 | no disponible en la informacion |
| Aratako/Irodori-TTS-v5-Small-MF (MeanFlow) | 4 | no disponible | 0,89 | 4,97 | 0,670 | 3,517 | 3,234 | no disponible en la informacion |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | 4 | no disponible | 0,73 | 4,57 | 0,668 | 3,642 | 3,220 | MIT |
| dena-ai/Irodori-TTS-v5-Small-PDD-2step (este modelo) | 2 | 1.187.078.737 | 0,79 | 4,70 | 0,660 | 3,526 | 3,207 | MIT |

## Limitaciones y advertencias

- Solo soporta japones; no se declaran otros idiomas.
- La version de 2 pasos comete ligeramente mas errores de lectura que el original (Sentence CER 0,79 frente a 0,76) y su similitud de hablante (0,660) es inferior a la del original (0,680) y a la de la version PDD de 4 pasos (0,668).
- UTMOS inferior al original y a la version PDD de 4 pasos (3,526 frente a 3,579 y 3,642), lo que sugiere una calidad percibida algo menor.
- El runtime oficial no soporta de serie la capa de salida con una cabeza por paso ni el sampler PDD; es obligatorio sustituir PDDModel y sample_pdd antes de cargar el modelo, y las opciones de muestreo del modelo original (numero de pasos, escalas de guia) se ignoran.
- La guia esta destilada en los pesos, por lo que no se puede ajustar el guidance scale en inferencia.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en la lectura de kanjis (los CER reportados cuantifican errores de lectura) ni sobre licencias de terceros mas alla de la licencia MIT declarada.
- No se dispone de informacion sobre cuantizaciones ni sobre requisitos minimos de VRAM, lo que dificulta planificar despliegues en hardware limitado.
- El modelo se creo el 11 de diciembre de 2026 y se actualizo el 16 de diciembre de 2026; no consta aun validacion externa ni adopcion (0 descargas y 0 likes en el Hub en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- README en japones: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step/blob/main/README_JA.md
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Version PDD de 4 pasos: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Version MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Paper PDD: https://arxiv.org/abs/2607.26004
- Paper pi-cuadrado-Flow: https://arxiv.org/abs/2612.15428
- Benchmark Joyo Kanji Yomi (Parakeet Edition): https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Transcripcion kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS22 strong): https://github.com/tarepan/SpeechMOS
