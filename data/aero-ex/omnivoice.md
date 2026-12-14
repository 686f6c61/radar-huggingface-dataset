# Aero-Ex/OmniVoice

## Resumen

OmniVoice es un modelo de síntesis de voz (text-to-speech) zero-shot con capacidad de clonación de voz, desarrollado originalmente por k2-fsa y empaquetado por el usuario Aero-Ex en checkpoints de archivo único para ComfyUI. El modelo combina un LLM Qwen3 como backbone con el códec de audio HiggsAudioV2, lo que permite generar voz a partir de texto con control fino sobre características vocales mediante prompts de diseño de voz y etiquetas de vocalización.

El repositorio Aero-Ex/OmniVoice no contiene pesos entrenados desde cero, sino un reempaquetado de k2-fsa/OmniVoice en ficheros safetensors autocontenidos (configuración, configuración del códec y tokenizador BPE embebidos como metadatos) pensados para el nodo personalizado ComfyUI-OmniVoice-Native. Se ofrecen dos variantes: una completa de 3,3 GB y una cuantizada INT8 de 1,1 GB con aproximadamente un 86 % de acuerdo top-1 respecto a la versión completa.

Es relevante ahora porque simplifica el despliegue de TTS zero-shot multilingüe en flujos de trabajo de ComfyUI sin dependencias externas ni ficheros auxiliares, y porque añade control expresivo mediante etiquetas de vocalización y diseño de voz por instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Qwen3 + codec de audio HiggsAudioV2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP completo (3,3 GB) e INT8-ConvRot (1,1 GB) |
| Idiomas soportados | multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (archivo unico con metadatos embebidos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida de dos componentes: un backbone LLM basado en Qwen3 que procesa el texto y las condiciones de control, y un códec de audio HiggsAudioV2 que convierte las representaciones latentes en波形 de audio. El repositorio de Aero-Ex no entrena el modelo, sino que repaqueta los pesos de k2-fsa/OmniVoice en checkpoints de archivo único para ComfyUI, embebiendo la configuración del modelo, la configuración del códec y el tokenizador BPE como metadatos de safetensors.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada y se remiten al repositorio upstream y al paper arXiv:2604.00688. La innovación destacable del empaquetado es la eliminación de ficheros sidecar, lo que simplifica la carga en ComfyUI, junto con la variante INT8-ConvRot que reduce el tamaño a un tercio manteniendo aproximadamente un 86 % de acuerdo top-1 con la versión completa.

## Capacidades

- Síntesis de voz zero-shot a partir de texto, con generación de audio de alta fidelidad.
- Clonación de voz mediante audio de referencia (`ref_audio`) y su transcripción (`ref_text`), sin ASR integrado.
- Diseño de voz por instrucciones en lenguaje natural: género, edad, tono, susurro, acento inglés o dialecto chino mediante el campo `instruct`.
- Etiquetas de vocalización habladas por el modelo: `[laughter]`, `[sigh]`, `[question-en]`, `[question-ah]`, `[question-oh]`, `[question-ei]`, `[question-yi]`, `[confirmation-en]`, `[surprise-ah]`, `[surprise-oh]`, `[surprise-wa]`, `[surprise-yo]`, `[dissatisfaction-hnn]`.
- Soporte multilingüe.
- Segmentación automática de textos largos: los textos de más de ~30 s se dividen en fragmentos de ~15 s con cross-fade.
- Integración nativa con ComfyUI mediante nodos `Load OmniVoice Model`, `OmniVoice Generate` y `OmniVoice Voice Design`.
- Control de generación con parámetros como `num_steps` (32 por defecto, 16 reduce a la mitad el tiempo), `guidance` (2,0 por defecto) y velocidad de 25 tok/s.

## Casos de uso

- Doblaje y locución automatizada: el modelo puede generar voces en múltiples idiomas y estilos a partir de texto, con control de género, edad y tono mediante el prompt de diseño de voz, lo que permite producir locuciones para vídeo o audiolibros sin grabación humana.
- Clonación de voz para accesibilidad: con `ref_audio` y `ref_text` se puede replicar la voz de un usuario para generar contenido personalizado, útil en herramientas de comunicación aumentativa.
- Producción de contenido en ComfyUI: al estar empaquetado como checkpoint de archivo único, se integra directamente en pipelines de generación de vídeo o audio dentro de ComfyUI, permitiendo sincronizar voz con otras modalidades en un mismo grafo.
- Generación de diálogos expresivos: las etiquetas de vocalización (`[laughter]`, `[sigh]`, `[surprise-ah]`, etc.) permiten introducir expresiones no verbales en el audio generado, adecuado para videojuegos, audiolibros o contenido interactivo.
- Prototipado rápido de asistentes de voz: la variante INT8 de 1,1 GB permite desplegar TTS en entornos con VRAM limitada para pruebas de concepto y demos interactivas.
- Localización de contenido multilingüe: el soporte multilingüe y el control de acento o dialecto facilitan adaptar un mismo guion a distintas variantes regionales sin regrabar.
- Generación de audio para formación y e-learning: la segmentación automática de textos largos en fragmentos con cross-fade permite narrar documentos extensos de forma continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint completo ocupa 3,3 GB en disco y el INT8 1,1 GB, por lo que la VRAM necesaria será al menos del orden del tamaño del checkpoint más el overhead del códec y del LLM Qwen3.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: la variante INT8 de 1,1 GB es la candidata para GPUs de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-OmniVoice-Native (instalación vía ComfyUI Manager o `git clone`, sin `pip install`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25 tok/s por defecto; `num_steps` 16 reduce aproximadamente a la mitad el tiempo de generación. No se dan cifras absolutas de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS zero-shot con clonación de voz) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; antes de uso comercial debe consultarse la licencia del modelo upstream k2-fsa/OmniVoice.
- La clonación de voz requiere la transcripción del audio de referencia (`ref_text`); no hay ASR integrado.
- Solo se genera una voz por llamada a `Generate`; los diálogos multi-hablante requieren una llamada por hablante y concatenar después.
- El espaciado de puntuación alrededor de las etiquetas de vocalización debe mantenerse normal (`! Ha`, `. Phew`); la puntuación pegada desestabiliza las tomas, especialmente en INT8.
- La misma semilla puede producir tomas distintas entre checkpoints; se recomienda probar semillas 1–3 por configuración y fijar la elegida.
- No hay post-procesado de salida; el ajuste de ganancia, fundidos y recorte debe hacerse con nodos de audio estándar de ComfyUI.
- La variante INT8 tiene aproximadamente un 86 % de acuerdo top-1 con la versión completa, por lo que puede degradar la calidad en prompts complejos.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible; solo se indica que es multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aero-Ex/OmniVoice
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Repositorio ComfyUI: https://github.com/Aero-Ex/ComfyUI-OmniVoice
- Repositorio upstream: https://github.com/k2-fsa/OmniVoice
- Paper: https://arxiv.org/abs/2604.00688
