# knyshukvova/Solod-TTS-CosyVoice3-UK-mlx

## Resumen

Solod-TTS-CosyVoice3-UK-mlx es un modelo de sintesis de voz (text-to-speech) en ucraniano, desarrollado por Volodymyr Knyshuk (knyshukvova), que parte del Fine-grained de CosyVoice3 0.5B de FunAudioLLM y lo adapta al ucraniano con soporte de etiquetas de emocion y clonacion de voz. Se distribuye en formato MLX, pensado para ejecutarse en local en Apple Silicon sin depender de API en la nube.

Esta version, identificada como Beta 2, fusiona en un unico conjunto de pesos los adaptadores LoRA, la cabeza de sintesis de habla y los once embeddings de etiquetas de estilo, de modo que el directorio se carga igual que el snapshot MLX base. El modelo ocupa 3.6 GB en el repositorio y declara 866.101.917 parametros en los metadatos del Hub, coherente con un backbone CosyVoice3 de 0.5B.

Su relevancia actual es doble: por un lado cubre una carencia de TTS emocional de calidad en ucraniano, un idioma con menos recursos que los mayoritarios; por otro, ofrece inferencia totalmente local en hardware de consumo Apple, con una referencia de audio de 3 segundos suficiente para clonar voz. La licencia Apache-2.0 y los pesos en safetensors facilitan su integracion y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice3 (Fine-grained, familia FunAudioLLM); runtime basado en Matcha-TTS (MIT) |
| Parametros totales | 866.101.917 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de audio de 3 segundos indicada por el autor) |
| Tipos de cuantizacion | Pesos MLX en el repositorio; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ucraniano (uk); referencias de voz de otros idiomas pueden usarse, pero la salida es en ucraniano |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX / safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CosyVoice3 de FunAudioLLM, un sistema de TTS y clonacion de voz que en esta variante de 0.5B usa un runtime derivado de Matcha-TTS (MIT). Sobre ese backbone se ha aplicado un ajuste fino en ucraniano con LoRA, que se ha fusionado en los pesos finales junto con la cabeza de sintesis de voz y once embeddings de etiquetas de estilo. La fusion permite cargar el directorio directamente con la pila MLX sin aplicar adaptadores en tiempo de inferencia.

El entrenamiento uso tres fuentes de audio en ucraniano. La primera, Solod-TTS-UK-OpenTTS-Voices-Emotions, aporta 4 voces (Lada, Mykyta, Oleksa y Tetiana), 8.000 clips emocionales y 8,06 horas. La segunda, Solod-TTS-UK-Synthetic-Voices-Emotions, aporta 24 voces sinteticas, 14.880 clips emocionales y 26,75 horas, de las cuales 12.158 clips (23,10 horas) entraron en el pool emocional. La tercera, Yehor/opentts-uk, aporta lecturas de estudio de esas mismas cuatro voces: 17.870 clips unicos y 18,38 horas. El mix final abarca 28 voces, con una lista de entrenamiento de 39.868 clips y 51,43 horas, repartidas en 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz en ucraniano a partir de texto, con control de emocion mediante etiquetas de estilo incrustadas en el texto.
- Once estilos disponibles: neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting.
- Varias etiquetas de estilo pueden coexistir en una misma peticion, permitiendo cambios de emocion dentro de una frase o de un dialogo.
- Clonacion de voz con una referencia corta: el autor indica que 3 segundos de audio son suficientes.
- `tokenizer.json` incluye las once etiquetas de estilo como tokens unicos, de forma que se procesan sin preprocesado adicional.
- Soporte de marcas de acento ucraniano (U+0301), relevante para nombres raros y palabras con estres ambiguo.
- Inferencia local en Apple Silicon mediante la libreria mlx, sin llamadas a API remota ni envio de datos fuera del dispositivo.
- Generacion de audio con marcas temporales a nivel de palabra: los wav de muestra incluyen archivos JSON auxiliares con texto hablado y tiempos de inicio y fin por palabra.
- Referencias de voz de otros idiomas (ingles y espanol, en las demos) pueden usarse como referencia mientras la salida sigue siendo en ucraniano.

## Casos de uso

- Asistentes de voz locales en macOS: el modelo se ejecuta sobre MLX en Apple Silicon sin conexion, por lo que puede integrarse en aplicaciones de escritorio o agentes personales que necesiten leer respuestas con una voz ucraniana natural y sin latencia de red.
- Audiolibros y narracion con emocion variable: las etiquetas de estilo permiten marcar cambios de tono en parrafos de dialogo, y la fusion de pesos simplifica el despliegue en pipelines de generacion por lotes.
- Locucion de noticias o boletines: el estilo calm, neutral o excited cubre registros informativos; la capacidad de alternar etiquetas dentro de una peticion permite modular el tono segun el bloque de la pieza.
- Contenido educativo para aprendizaje de ucraniano: la salida con marcas de acento (U+0301) y las marcas temporales por palabra de los JSON auxiliares sirven para alinear texto y audio en aplicaciones de estudio.
- Prototipado de personajes y dialogos de videojuegos independientes: la clonacion con referencias de 3 segundos permite asignar timbres distintos a varios personajes usando un mismo modelo, sin entrenar voces por personaje.
- Atencion al cliente automatizada en ucraniano: el modelo puede generar respuestas habladas en local dentro de un entorno controlado, evitando enviar transcripciones o datos de clientes a servicios de terceros.
- Generacion de contenido accesible: conversion de articulos, documentacion o avisos a audio con control de emocion para personas con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma explicita; el repositorio ocupa 3.6 GB, por lo que se espera un consumo de memoria unificado del orden de esa cifra mas el overhead del runtime MLX.
- GPU recomendadas: hardware Apple Silicon con soporte MLX. No se detallan modelos concretos en la informacion disponible.
- Compatibilidad con GPU de consumo: el formato MLX esta orientado a Apple Silicon (M-series); para GPU NVIDIA o AMD no se ofrece una ruta de despliegue en la informacion disponible.
- Opciones de despliegue: la via documentada es la libreria `mlx_audio` (funcion `generate_audio`), cargando el identificador del repositorio y un `ref_audio`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / referencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK-mlx | 866.101.917 | Referencia de 3 s (indicada por el autor) | Ucraniano | Apache-2.0 | Hugging Face, formato MLX |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | 0.5B (base) | No disponible | Multilingue segun modelo base | Apache-2.0 | Hugging Face |
| mlx-community/Fun-CosyVoice3-0.5B-2512-fp16 | 0.5B (base) | No disponible | Idiomas del modelo base | Apache-2.0 | Hugging Face, formato MLX |

Los dos modelos de la tabla son el backbone y su conversion a MLX; no se dispone en la informacion proporcionada de otros modelos de TTS ucraniano comparables con las mismas caracteristicas.

## Limitaciones y advertencias

- Prohibido clonar la voz de otra persona sin su consentimiento, suplantar a personas reales o generar habla que engane al oyente sobre quien habla.
- Prohibido el uso para fraude, acoso o grabaciones ilegales, segun las condiciones del autor.
- Las referencias cortas o con ruido degradan la identidad del hablante.
- Nombres raros y estres no marcado pueden leerse incorrectamente; el autor recomienda conservar las marcas de acento ucraniano (U+0301).
- Las demos incluidas en las tarjetas MLX fusionadas son voz sintetica generada por este ajuste fino, no grabaciones reales.
- El modelo es un lanzamiento Beta 2; no consta una version estable ni garantias de soporte.
- La salida de voz esta orientada al ucraniano aunque las referencias esten en otros idiomas; no se documenta sintesis en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el uso responsable de la clonacion de voz es responsabilidad del usuario.
- No se han publicado metricas objetivas (MOS, latencia, WER) en la informacion disponible, por lo que la calidad y el rendimiento deben validarse en el entorno de destino.

## Enlaces

- Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Conversion MLX base: https://huggingface.co/mlx-community/Fun-CosyVoice3-0.5B-2512-fp16
- Dataset de voces emocionales: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset de voces sinteticas emocionales: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de lecturas de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
