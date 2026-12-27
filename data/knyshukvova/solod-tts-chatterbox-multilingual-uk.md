# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK es un ajuste fino (fine-tune) en ucraniano del modelo Chatterbox Multilingual v3 de ResembleAI, orientado a síntesis de voz con clonación de hablante y control emocional. Lo desarrolla Volodymyr Knyshuk (usuario knyshukvova) como proyecto individual, y corresponde a la Beta 1 de la línea Solod-TTS. El problema que aborda es disponer de TTS ucraniano de calidad que funcione íntegramente en local, sin APIs en la nube ni envío de datos a terceros.

El modelo hereda la arquitectura chatterbox (pipeline TTS con codificador de voz y generador S3Gen) y sustituye el checkpoint `t3_mtl23ls_v3.safetensors` por una versión con las actualizaciones LoRA fusionadas y una tabla de texto ampliada: 2466 filas frente a las 2454 del modelo base, para cubrir `[uk]` y once etiquetas de estilo emocional. El repositorio pesa 3,2 GB y se publica bajo Apache-2.0, con los pesos de origen de Chatterbox sujetos a su aviso MIT original.

Su relevancia inmediata es acotada pero concreta: es uno de los pocos ajustes finos públicos de Chatterbox específicamente entrenados para ucraniano con marcas de estrés y etiquetas emocionales, y su licencia permisiva facilita la integración en aplicaciones locales para Windows y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | chatterbox (familia TTS de ResembleAI, checkpoint v3 `t3_mtl23ls_v3`; codificador de voz y S3Gen heredados del base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-voz, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible en la información proporcionada (repo 3,2 GB; variantes MLX fusionadas y LoRA) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Apache-2.0 (repositorio); pesos base bajo aviso MIT original en `NOTICE` |
| Formato de pesos | safetensors (`t3_mtl23ls_v3.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint multilingüe v3 de Chatterbox y aplica un ajuste fino con LoRA cuyas actualizaciones ya están fusionadas en el safetensors principal. La principal innovación técnica es la ampliación de la tabla de tokens de texto: frente a las 2454 filas del base, admite 2466 para el idioma `uk` y once etiquetas de estilo. Además, requiere preservar el uso de mayúsculas en el tokenizador (el predeterminado las elimina) y mantener las marcas de estrés ucranianas (U+0301). El codificador de voz y S3Gen no se modifican respecto de ResembleAI.

Los datos de entrenamiento proceden de tres fuentes ucranianas: `Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces —Lada, Mykyta, Oleksa, Tetiana—, 8000 clips emocionales, 8,06 horas); `Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sintéticas, 14 880 clips, 26,75 horas, de las cuales 12 158 clips/23,10 horas entran en el grupo emocional); y lecturas de estudio de `Yehor/opentts-uk` (17 870 clips únicos, 18,38 horas). En total, 28 voces, 39 868 clips y 51,43 horas, repartidas entre 19 934 clips emocionales (30,78 horas) y 19 934 clips de estudio (20,65 horas).

## Capacidades

- Texto-a-voz en ucraniano con clonación de hablante a partir de un clip de referencia corto (`audio_prompt_path`).
- Control emocional mediante once etiquetas de estilo: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering`, `shouting`.
- Ejecución local en Windows y Linux, sin dependencias de APIs en la nube.
- Manejo de marcas de estrés (U+0301) y sensibilidad a mayúsculas/minúsculas en el tokenizador.
- Compatible con la librería chatterbox oficial; variantes publicadas en MLX fusionado, MLX LoRA y PEFT LoRA.
- No dispone de tool calling, soporte de agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Audiolibros y narración literaria en ucraniano: el modelo produce voz natural con control emocional (p. ej. `calm`, `happy`) a partir de un clip de referencia, adecuado para relatos con cambios de tono entre escenas.
- Accesibilidad y lectores de pantalla: síntesis local en Windows/Linux sin enviar contenido del usuario a servidores, útil en entornos con requisitos de privacidad estrictos.
- Doblaje y locución de contenido corto: generación por lotes de clips con distintos estilos emocionales y voces de referencia propias, para podcasts y vídeos.
- Asistentes y agentes de voz locales: integración en aplicaciones que necesiten TTS offline con voces personalizadas, evitando latencia de red.
- Prototipado de productos de voz en ucraniano: gracias a Apache-2.0, se puede evaluar y adaptar en desarrollos comerciales tempranos sin coste de licencia.
- Investigación en fonética y emoción en ucraniano: el modelo sirve como punto de partida para estudiar la influencia del estrés léxico (U+0301) y de las etiquetas de emoción en la salida sintetizada.
- Pruebas en dispositivos Apple Silicon: la variante MLX fusionada permite ejecución local nativa en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; el repositorio ocupa 3,2 GB, lo que sugiere requisitos moderados para inferencia cuantizada, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles. La documentación menciona ejecución en Windows y Linux, y existe una variante MLX orientada a Apple Silicon.
- GPU de consumo: no se confirma ni se descarta compatibilidad con RTX 4090 u otras GPU domésticas; el código detecta `cuda` o `cpu`.
- Despliegue: funciona con la librería `chatterbox` oficial (cargando el checkpoint con la configuración ampliada de `T3Config`); también hay variantes MLX fusionada, MLX LoRA y PEFT LoRA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK | TTS fine-tune (Chatterbox v3) | ucraniano | Apache-2.0 | Hugging Face, Beta 1 |
| ResembleAI/chatterbox (base) | TTS multilingüe | multilingüe | MIT (según aviso del autor) | Hugging Face |
| knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx | Variante MLX | ucraniano | Apache-2.0 | Hugging Face |
| knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora | Adapter LoRA (PEFT) | ucraniano | Apache-2.0 | Hugging Face |

No se dispone de comparativas de rendimiento frente a otros TTS ucranianos publicados (p. ej. variantes de VITS o FastSpeech); no disponible.

## Limitaciones y advertencias

- Uso previsto: solo con voces propias o con permiso explícito del hablante; prohibida la clonación sin consentimiento, la suplantación de personas reales, el fraude y el acoso.
- Un clip de referencia corto o ruidoso debilita la identidad del hablante.
- Los nombres raros y los acentos no marcados pueden leerse mal; se recomienda conservar las marcas de estrés ucranianas (U+0301).
- El tokenizador predeterminado convierte a minúsculas: hay que parchearlo para preservar las mayúsculas en ucraniano.
- El pipeline requiere ampliar `T3Config.multilingual` y registrar `uk` en `SUPPORTED_LANGUAGES` antes de cargar el checkpoint, algo que no es estándar en la librería chatterbox.
- Es una Beta 1; puede contener inestabilidades o voces sintéticas heredadas de los datos de entrenamiento (24 voces sintéticas en el corpus), con posibles sesgos de calidad o timbre.
- Aunque la licencia es Apache-2.0, los pesos base de Chatterbox mantienen su aviso MIT; conviene revisar `LICENSE` y `NOTICE` antes de redistribuir.
- El modelo solo cubre ucraniano; no es multilingüe ni admite otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK
- Dataset `Solod-TTS-UK-OpenTTS-Voices-Emotions`: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset `Solod-TTS-UK-Synthetic-Voices-Emotions`: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset `Yehor/opentts-uk`: https://huggingface.co/datasets/Yehor/opentts-uk
- Modelo base `ResembleAI/chatterbox`: https://huggingface.co/ResembleAI/chatterbox
- Variante MLX fusionada: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Variante MLX LoRA: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx-lora
- Variante PEFT LoRA: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora
- Página de demo y escucha (solo en MLX fusionado): https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
