# knyshukvova/Solod-TTS-CosyVoice3-UK

## Resumen

Solod-TTS-CosyVoice3-UK es un ajuste fino (fine-tune) en ucraniano del modelo de síntesis de voz CosyVoice3 de FunAudioLLM, publicado por Volodymyr Knyshuk (knyshukvova) en su primera version Beta 1. El modelo se especializa en síntesis de voz emocional en ucraniano con clonación de voz zero-shot a partir de una referencia corta de unos 3 segundos, y añade once estilos de habla etiquetables (neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting). Su relevancia reside en que se distribuye como modelo local para Windows y Linux, sin APIs en la nube, con licencia Apache-2.0 y una adaptación específica a la fonética ucraniana con marcas de acento combinadas (U+0301).

El modelo parte de la base Fun-CosyVoice3-0.5B-2512, de aproximadamente 0,5 mil millones de parámetros, y redistribuye el repositorio en el layout oficial de CosyVoice3: el modelo de lenguaje de voz fine-tuneado (`llm.pt`) se acompaña del resto de componentes sin modificar (Flow, HiFT, CampPlus y el tokenizador de voz del base). Adicionalmente el autor publica variantes cuantizadas y de ajuste eficiente: MLX fusionado, MLX LoRA y PEFT LoRA.

Su relevancia práctica radica en que un fine-tune de TTS de este tamaño puede ejecutarse en hardware de consumo, permite integrar voces ucranianas con emoción de forma local sin dependencias de nube y cubre un idioma habitualmente poco representado en los modelos TTS comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice3: modelo de lenguaje de voz (VLM de tokens de habla) con Flow matching, HiFT (vocoder) y tokenizador de voz CampPlus; `llm.pt` fine-tuneado sobre Fun-CosyVoice3-0.5B-2512 |
| Parametros totales | ~0,5B (según nomenclatura del base model Fun-CosyVoice3-0.5B-2512) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuyen variantes MLX (fused y LoRA) y PEFT LoRA; no se confirma cuantizacion GGUF/INT4/INT8 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`llm.pt` + resto de componentes CosyVoice3), ONNX y safetensors (según tags del repositorio); variantes MLX y PEFT LoRA |

## Arquitectura y entrenamiento

Solod-TTS-CosyVoice3-UK se construye sobre la pila CosyVoice3 de FunAudioLLM, que combina un modelo de lenguaje de voz (en este caso el LLM de `llm.pt`) con un Flow matching para modelado acústico, un vocoder HiFT para convertirlo a forma de onda y un tokenizador de voz CampPlus. El fine-tune solo modifica el modelo de lenguaje de tokens de habla (`llm.pt`), manteniendo el resto de módulos fijos en los pesos del base Fun-CosyVoice3-0.5B-2512. Se adaptó el texto ucraniano para incorporar marcas de acento combinadas (U+0301) y once estilos de habla que se activan mediante instrucciones en lenguaje natural.

El entrenamiento utiliza tres fuentes de audio en ucraniano: el dataset `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces —Lada, Mykyta, Oleksa, Tetiana—, 8.000 clips emocionales, 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14.880 clips emocionales, 26,75 horas, de las que 12.158 clips y 23,10 horas entraron en el pool emocional) y lecturas de estudio de las mismas cuatro voces provenientes de `Yehor/opentts-uk` (17.870 clips únicos, 18,38 horas). En total, la mezcla cubre 28 voces y una lista de entrenamiento de 39.868 clips con 51,43 horas: 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se detalla si hubo etapas de RLHF, DPO ni una composición adicional de tokens.

## Capacidades

- Generación de voz en ucraniano a partir de texto con marcas de acento combinadas (U+0301).
- Clonación de voz zero-shot a partir de una referencia corta de unos 3 segundos.
- Control de estilo emocional mediante instrucciones en texto, con once estilos: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`.
- Separación entre la línea hablada y la instrucción de estilo, permitiendo mantener control sobre la pronunciación y la emoción.
- Inferencia en streaming (`stream=False` o streaming activado según la llamada de CosyVoice).
- Funcionamiento completamente local sin llamadas a APIs en la nube.
- Soporte de plataformas Windows y Linux mediante el runtime oficial de CosyVoice.
- Variantes para Apple Silicon/MLX y para ajuste de bajo rango (PEFT LoRA y MLX LoRA).

## Casos de uso

- Audiolibros y narración en ucraniano con control emocional: el modelo permite asignar un estilo (calm, excited, whispering) por fragmento y clonar la voz del narrador a partir de una referencia de 3 segundos, lo que encaja con producciones de larga duración sin costes de nube.
- Locución y doblaje de vídeos cortos: las once etiquetas emocionales permiten ajustar el tono de frases concretas en guiones de publicidad, vídeo corporativo o contenido divulgativo sin reeditar el audio manualmente.
- Asistentes locales de escritorio o embebidos: al ejecutarse en Windows y Linux sin salida a Internet, es adecuado para aplicaciones de asistente personal que priorizan privacidad, con una referencia de voz propia del usuario para mantener identidad.
- Lectura accesible para personas con discapacidad visual: el TTS ucraniano con marcas de acento (U+0301) mejora la inteligibilidad de nombres propios y palabras poco frecuentes que los TTS genéricos leen mal.
- Contenido educativo y locuciones interactivas para e-learning: el ajuste emocional y estilos como `surprised` o `happy` resultan útiles en guiones formativos, y la latencia propia de un modelo de 0,5B en local lo hace viable como servicio de backend.
- Generación de voces sintéticas para pruebas y prototipado de productos: las voces sintéticas usadas en entrenamiento y la licencia Apache-2.0 permiten construir bancos de audio de prueba sin depender de servicios externos.
- Investigación sobre TTS ucraniano y transferencia entre idiomas: al redistribuirse el layout completo del base y las variantes MLX/PEFT LoRA, sirve como base para experimentos de adaptación de低声fonética y emoción en lenguas con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo base de ~0,5B con vocoder y tokenizador, la inferencia en precisión FP16/BF16 suele situarse en el rango de 1,5 a 3 GB de VRAM (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: no especificadas por el autor; con el tamaño del modelo cabe en GPUs de consumo (por ejemplo, RTX 3060/4060 en adelante), y puede ejecutarse en Apple Silicon via las variantes MLX.
- Despliegue: el autor indica el uso del runtime oficial de CosyVoice (Python, `AutoModel(model_dir=...)`, `inference_instruct2`) y proporciona variantes MLX y PEFT LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor únicamente menciona ejecución local "sin latencia remota" y la posibilidad de streaming (`stream=False` en el ejemplo o activación de streaming).

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables de TTS ucraniano con características equivalentes.

## Limitaciones y advertencias

- Uso prohibido de clonación de voz sin consentimiento del hablante y de suplantación de personas reales.
- Uso prohibido para fraude, acoso o grabaciones ilegales.
- Una referencia corta o ruidosa puede degradar la identidad del hablante.
- Nombres poco frecuentes y palabras sin marca de acento (U+0301) pueden leerse de forma incorrecta; conviene mantener las marcas en el texto hablado.
- El modelo es un Beta 1; el autor no publica benchmarks ni validaciones formales de calidad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el NOTICE y las condiciones de atribución de datos base y voces (Yehor/opentts-uk, copyright 2022 Yehor Smoliakov) deben respetarse.
- Limitado al idioma ucraniano; no se documenta soporte multilingüe adicional.
- No hay información sobre cuantizaciones estándar (GGUF/INT8/INT4) ni sobre rendimiento en GPUs de gama baja; conviene validar en el hardware objetivo antes de llevar el modelo a producción.

## Enlaces

- Modelo (Hugging Face): https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset emocional de voces OpenTTS: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset emocional sintético: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset base de lecturas ucranianas: https://huggingface.co/datasets/Yehor/opentts-uk
- Variante MLX fusionada: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
- Variante MLX LoRA: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx-lora
- Variante PEFT LoRA: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-lora
