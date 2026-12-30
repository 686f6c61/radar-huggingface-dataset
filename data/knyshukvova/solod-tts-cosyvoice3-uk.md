# knyshukvova/Solod-TTS-CosyVoice3-UK

## Resumen

Solod-TTS-CosyVoice3-UK es un ajuste fino (fine-tune) en ucraniano del modelo CosyVoice3 de FunAudioLLM, orientado a síntesis de voz con clonación de hablante y control de emociones. Lo desarrolla de forma individual Volodymyr Knyshuk (usuario `knyshukvova`) y se publica en fase Beta 2 (27 de diciembre de 2026). El objetivo es ofrecer TTS en ucraniano que se ejecute íntegramente en local en Windows y Linux, sin APIs en la nube, con etiquetas de estilo insertadas en el texto.

El modelo hereda la arquitectura CosyVoice3 de 0,5B parámetros aproximadamente y sustituye el componente `llm.pt` por uno ajustado sobre corpus en ucraniano con marcas de acento (U+0301) y once estilos emocionales. Flow, HiFT, CampPlus y el tokenizer de voz permanecen iguales a la base Fun-CosyVoice3-0.5B-2512. Soporta clonación de voz con clips de referencia desde 3 segundos.

Es relevante para desarrolladores que necesiten TTS en ucraniano con control emocional y privacidad de datos, y también para el análisis de modelos abiertos de tamaño pequeño (0,5B) que caben en hardware de consumidor. La licencia Apache-2.0 del proyecto original se mantiene en el fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice3 (LLM + Flow Matching + HiFT vocoder + tokenizer de voz CampPlus) |
| Parametros totales | ~0,5B (según la base Fun-CosyVoice3-0.5B-2512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo usa un clip de referencia desde 3 s) |
| Tipos de cuantizacion | no disponible (existen variantes MLX y LoRA) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, safetensors), ONNX, MLX (variante separada) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CosyVoice3: un LLM que genera tokens de voz a partir del texto, seguido de un módulo de Flow Matching y un vocoder HiFT. El tokenizer de voz es CampPlus. Respecto a la base Fun-CosyVoice3-0.5B-2512, solo se ha reentrenado el LLM (`llm.pt`), que absorbe los once estilos emocionales como tokens únicos dentro de `CosyVoice-BlankEN`. El resto de componentes se conserva sin cambios.

El ajuste fino se entrenó sobre tres fuentes de audio en ucraniano: un corpus emocional con 4 voces reales (Lada, Mykyta, Oleksa, Tetiana) de 8.000 clips y 8,06 horas; un corpus sintético con 24 voces y 14.880 clips (26,75 horas, de las que 12.158 clips y 23,10 horas se usaron en el pool emocional); y lecturas de estudio de las mismas cuatro voces a partir de `Yehor/opentts-uk` (17.870 clips, 18,38 horas). El listado de entrenamiento final reúne 39.868 clips y 51,43 horas, repartidas en partes iguales entre 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se indica uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en ucraniano que se ejecuta en local, sin envío de datos a servicios externos.
- Clonación de hablante a partir de un clip de referencia, con clips de 3 segundos considerados suficientes.
- Control emocional mediante etiquetas de estilo insertadas en el texto: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`.
- Combinación de varias etiquetas en una misma petición para que la emoción cambie durante la locución.
- Soporte de marcas de acento combinadas (U+0301) en el texto, que el modelo tiene integradas para el ucraniano.
- Modo streaming (la API `inference_instruct2` acepta `stream=True/False`).
- Formatos adicionales: MLX, LoRA (PEFT) y ONNX; etiquetas `windows` y runtime oficial de CosyVoice para Windows y Linux.

## Casos de uso

- Atención al cliente en ucraniano con voz corporativa clonada: se registra un clip de referencia con la voz propia de la empresa y se usa el modelo localmente, manteniendo los datos del hogar y de los usuarios en el hardware propio.
- Locución de audiolibros con cambios de emoción: la inserción de varias etiquetas en un mismo párrafo permite pasar de `calm` a `excited` o `whispering` según el diálogo, sin separar el texto en peticiones independientes.
- Subtitulado y doblaje de vídeo en ucraniano: el modelo clona la voz del narrador con 3 segundos de referencia y respeta la prosodia marcada con acentos, lo que encaja en flujos de doblaje locales que no pueden subir audio a la nube.
- Asistentes y accesibilidad en escritorio Windows/Linux: la etiqueta `windows` y la librería CosyVoice permiten integrarlo en aplicaciones de escritorio con audio local, con latencia determinada por el hardware y no por la red.
- Generación de material didáctico para idioma ucraniano: uso de las marcas de acento U+0301 para leer palabras con estrés y de las etiquetas `calm` o `neutral` en ejercicios, con voces del dataset OpenTTS.
- Prototipado de productos de voz en fase de prueba: las variantes LoRA (PEFT) y MLX permiten adaptar el modelo a nuevos hablantes o estilos sin retrenar el backbone y con requisitos de memoria reducidos.
- Investigación sobre control emocional en TTS de bajo tamaño: el modelo sirve como referencia para comparar el efecto de once estilos en un LLM de 0,5B frente a modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la documentación. Con la base de 0,5B, una carga en FP16 ocupa aproximadamente 1 GB de pesos más activaciones y componentes auxiliares; estas cifras son estimaciones derivadas del tamaño, no datos del autor.
- GPU recomendadas: no disponible. El runtime oficial CosyVoice se ejecuta en Windows y Linux, y el tamaño de 0,5B incluye como objetivo las GPU de consumidor; no se indica qué tarjetas han sido validadas.
- Variantes MLX (`knyshukvova/Solod-TTS-CosyVoice3-UK-mlx` y `-mlx-lora`) para Apple Silicon; no se especifica el consumo de memoria.
- Opciones de despliegue: runtime oficial de CosyVoice (`AutoModel` + `inference_instruct2`), librería CosyVoice, y variantes PEFT LoRA. El repositorio incluye pesos ONNX.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 8,5 GB (incluye varias variantes de peso).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Control emocional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK | ~0,5B | ucraniano | 11 estilos por etiqueta | Apache-2.0 | HF (PyTorch, ONNX, MLX, LoRA) |
| Fun-CosyVoice3-0.5B-2512 | ~0,5B | multilingüe (no detallado) | no detallado | Apache-2.0 | HF, base de este modelo |
| Yehor/opentts-uk (dataset) | no aplica | ucraniano | 1 (voz de estudio) | Apache-2.0 | HF (solo dataset) |

No se dispone de información sobre modelos alternativos de TTS en ucraniano con control emocional editables en la información proporcionada. La comparativa se limita a la base y a la fuente de datos utilizada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan.
- Riesgo de alucinación: el modelo genera voz, no texto; el riesgo se reduce a lecturas erróneas de nombres poco frecuentes y de palabras sin marca de acento.
- Limitaciones de contexto e idioma: solo ucraniano. El clip de referencia debe ser limpio; un clip corto o con ruido degrada la identidad del hablante.
- Los nombres poco frecuentes o el estrés no marcado pueden leerse mal; el autor recomienda conservar las marcas U+0301.
- Restricciones de licencia: Apache-2.0 permite el uso comercial, pero el autor prohíbe explícitamente clonar voces sin consentimiento, suplantar personas reales, fraude, acoso y grabaciones ilegales.
- Caveat de producción: se trata de una Beta 2, sin benchmarks publicados; el tamaño del repo (8,5 GB) incluye varias variantes de peso y conviene descargar solo la que se use.
- El documento advierte de que las demos del repositorio MLX son voz sintética de este mismo fine-tune; no son grabaciones humanas.

## Enlaces

- Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK
- Variante MLX: `knyshukvova/Solod-TTS-CosyVoice3-UK-mlx` (repositorio en Hugging Face)
- Variante MLX LoRA: `knyshukvova/Solod-TTS-CosyVoice3-UK-mlx-lora` (repositorio en Hugging Face)
- Variante PEFT LoRA: `knyshukvova/Solod-TTS-CosyVoice3-UK-lora` (repositorio en Hugging Face)
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset emocional (voces reales): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset emocional (voces sintéticas): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de referencia (OpenTTS ucraniano): https://huggingface.co/datasets/Yehor/opentts-uk
- Licencia y aviso: ficheros `LICENSE` y `NOTICE` del repositorio
