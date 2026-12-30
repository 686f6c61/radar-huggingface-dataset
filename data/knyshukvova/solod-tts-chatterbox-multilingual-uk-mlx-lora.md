# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora es un adaptador LoRA en formato MLX para el modelo de sintesis de voz Chatterbox Multilingual v3 de Resemble AI, especializado en ucraniano. Lo publica el autor individual Volodymyr Knyshuk (knyshukvova) como primera version beta de su proyecto Solod-TTS, orientado a sintesis de voz local en hardware Apple con soporte de etiquetas de emocion. El adaptador tiene rango 16 y alpha 16, y anade embeddings de texto para el codigo de idioma `uk` y once etiquetas de estilo emocional.

El modelo resuelve la sintesis de voz en ucraniano con control emocional sin depender de API en la nube: la inferencia se ejecuta localmente via MLX, que es el framework de Apple Silicon. Su relevancia radica en que cubre un idioma con poca oferta en TTS neuronal open source y aporta clonacion de voz con un clip de referencia corto, con 28 voces y 51,43 horas de audio de entrenamiento en ucraniano.

No es un modelo completo sino un adaptador: requiere cargar `mlx-community/chatterbox-multilingual-v3`, ampliar el embedding y la cabeza de texto a 2466 filas, aplicar el LoRA y cargar `adapter.safetensors`. El repo pesa 0,0 GB segun Hugging Face, lo que confirma que solo contiene los pesos del adaptador y archivos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 16) sobre Chatterbox Multilingual v3 convertido a MLX; el modelo base es un TTS neuronal de Resemble AI (arquitectura interna no detallada en la model card) |
| Parametros totales | No disponible en la model card (modelo base no cuantificado; el repo del adaptador ocupa 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los modelos TTS no operan con ventana de contexto de tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Apache-2.0 para el adaptador; los pesos upstream de Chatterbox son MIT, Copyright (c) 2025 Resemble AI |
| Formato de pesos | safetensors (`adapter.safetensors`) + `tokenizer.json` |
| Libreria | mlx |
| Pipeline | text-to-speech |
| Modelos base | ResembleAI/chatterbox, mlx-community/chatterbox-multilingual-v3 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Chatterbox Multilingual v3 en su version MLX (mlx-community). Es un LoRA de rango 16 y alpha 16 que, segun la model card, almacena ademas `text_emb.extra` para el idioma `uk` y para las once etiquetas de estilo: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`. Para usarlo hay que ampliar el embedding de texto y la cabeza de texto a 2466 filas antes de cargar `adapter.safetensors`, y se debe emplear el `tokenizer.json` incluido. La generacion se hace con `lang_code="uk"` y un prefijo de estilo como `[happy]`.

El fine-tune empleo tres fuentes de audio en ucraniano: `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces: Lada, Mykyta, Oleksa y Tetiana; 8000 clips emocionales; 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sinteticas, 14 880 clips emocionales, 26,75 horas, de las cuales el pool emocional uso 12 158 clips y 23,10 horas) y lecturas de estudio de las cuatro voces citadas procedentes de `Yehor/opentts-uk` (17 870 clips unicos, 18,38 horas). El conjunto total abarca 28 voces, con una lista de entrenamiento de 39 868 clips y 51,43 horas: 19 934 clips emocionales (30,78 horas) y 19 934 clips de estudio (20,65 horas). No se informa sobre fases de RLHF o DPO.

## Capacidades

- Sintesis de voz en ucraniano con clonacion mediante un clip de referencia corto.
- Control emocional por etiquetas en el texto: once estilos (`neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`).
- Combinacion de varias etiquetas de estilo en una misma peticion, de modo que la emocion puede cambiar durante el enunciado.
- 28 voces en la mezcla de entrenamiento y clonacion de cualquier voz propia o autorizada.
- Ejecucion 100% local sobre Apple Silicon via MLX, sin API en la nube ni envio de datos fuera del dispositivo.
- No se documentan capacidades de traduccion, vision, tool calling ni razonamiento multi-paso; el adaptador es exclusivamente TTS.

## Casos de uso

- Audiolibros en ucraniano: el modelo permite narrar capitulos largos con una voz de referencia consistente y alternar etiquetas como `calm`, `sad` o `happy` segun el dialogo, ejecutandose en local sin coste por caracter.
- Asistentes de voz locales en macOS: integrado en apps nativas sobre MLX, el modelo sintetiza respuestas en ucraniano sin salida a red, lo que sirve para aplicaciones con requisitos de privacidad.
- Doblaje y locucion de video: con un clip de referencia de un actor con permiso y etiquetas de estilo por frase, se generan pistas de voz para contenido divulgativo o educativo.
- Sistemas de accesibilidad: lectores de pantalla o interfaces para personas con discapacidad visual que necesitan voces ucranianas de timbre natural y control de enfasis emocional.
- Prototipado de videojuegos y personajes: varios personajes con voces distintas y emociones variables en dialogos, generados sin servicio externo y con coste de computo nulo por sintesis adicional.
- Generacion de material de aprendizaje de idiomas: frases en ucraniano con marcas de estilo y acento prosodico correcto (se recomienda conservar las marcas de estres U+0301) para ejercicios de pronunciacion.
- Locucion de notificaciones y anuncios por voz en automatizaciones personales o flujos de empresa, ejecutadas localmente cuando no se quiere enviar texto a proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX (la model card no especifica chip ni memoria minima). El adaptador en si ocupa 0,0 GB; la memoria necesaria viene determinada por el modelo base Chatterbox Multilingual v3 en MLX mas el adaptador.
- No se dispone de datos de VRAM, latencia ni throughput en la model card.
- No se documenta compatibilidad con GPUs NVIDIA ni CUDA, ni despliegue con vLLM, llama.cpp, Ollama o TGI: la libreria indicada es MLX.
- El modelo base como lo indica la card es `mlx-community/chatterbox-multilingual-v3`, lo que implica que la inferencia se ejecuta en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Control emocional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora | LoRA MLX sobre Chatterbox Multilingual v3 | uk | 11 etiquetas | Apache-2.0 (adaptador), MIT (base) | Hugging Face, uso local en Apple Silicon |
| ResembleAI/chatterbox (Multilingual v3) | Modelo base TTS | multilingue (incluye uk) | No especificado en la informacion disponible | MIT | Hugging Face |
| mlx-community/chatterbox-multilingual-v3 | Conversion MLX del base | multilingue | No especificado | MIT | Hugging Face |

No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion y errores de pronunciacion: la model card advierte de que los nombres raros y el estres no marcado pueden leerse mal; se recomienda conservar las marcas de estres ucranianas (U+0301).
- Identidad del hablante: un clip de referencia corto o con ruido puede debilitar la coherencia de la voz clonada.
- Licencia: el adaptador es Apache-2.0 y el modelo base es MIT, pero el uso de voces clonadas requiere consentimiento del hablante; no se permite clonar sin consentimiento, suplantar personas reales, ni emplear el modelo para fraude, acoso o grabaciones ilegales.
- Ambito de idioma limitado a ucraniano (`uk`).
- Es una version Beta 1 publicada el 27 de diciembre de 2026, con 0 descargas en el momento de la consulta: no hay evidencia publica de estabilidad en produccion.
- Los clips de demostracion de las tarjetas MLX fusionadas son sinteticos, generados por este propio fine-tune.
- No hay datos de benchmarks ni de rendimiento de hardware.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora
- Modelo fusionado con ejemplos de audio: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Dataset de voces y emociones OpenTTS: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset de voces sinteticas y emociones: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de referencia de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Conversion MLX del base: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
