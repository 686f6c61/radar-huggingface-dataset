# blackorbs/whisper-hindi-ggml

## Resumen

`blackorbs/whisper-hindi-ggml` es un paquete de conversión y cuantización a 8 bits (formato `q8_0`) de dos modelos de reconocimiento automático del habla (ASR) de OpenAI Whisper afinados para hindi por Collabora: `collabora/whisper-base-hindi` y `collabora/whisper-small-hindi`. El autor, blackorbs, no entrena ni ajusta los pesos: únicamente convierte los `model.safetensors` originales al formato ggml de whisper.cpp y los cuantiza con la herramienta `whisper-quantize` de whisper.cpp.

El propósito declarado es servir de motor de subtitulado para la aplicación AI Subtitle Video Player, que procesa vídeos en hindi en dispositivos con recursos limitados. Al estar en formato ggml, los modelos se ejecutan con whisper.cpp en CPU, sin necesidad de GPU ni de frameworks de deep learning pesados, lo que permite desplegarlos en móviles y equipos modestos.

La relevancia práctica de esta ficha radica en que los modelos originales de Whisper tienen un rendimiento pobre en hindi (104 % de WER en base y 73,8 % en small según las mediciones del autor), mientras que estas variantes afinadas reducen el WER hasta el 24,8 % (base) y el 17,4 % (small) en condiciones de decodificación sin prompt. Es, por tanto, una alternativa lista para usar en producción de subtítulos en hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (variantes base y small) |
| Parametros totales | No disponible de forma explícita; el fichero base q8_0 ocupa 81.768.602 bytes y el small q8_0, 264.464.624 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s (característica estándar de Whisper) |
| Tipos de cuantizacion | q8_0 (8 bits) |
| Idiomas soportados | Hindi (hi) únicamente |
| Licencia | CC BY 4.0 |
| Formato de pesos | ggml (ficheros `.bin` para whisper.cpp) |

## Arquitectura y entrenamiento

Los modelos subyacentes son las variantes `base` y `small` de Whisper, una arquitectura transformer encoder-decoder entrenada originalmente por OpenAI para transcripción y traducción de voz. Collabora realizó un ajuste adicional sobre hindi, y este repositorio únicamente empaqueta esos pesos en ggml: la conversión se hizo con el script `models/convert-h5-to-ggml.py` de whisper.cpp (copiando los filtros mel de los ficheros ggml propios de whisper.cpp) y la cuantización con `whisper-quantize ... q8_0`. No hubo entrenamiento ni ajuste posterior por parte de blackorbs.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el ajuste de Collabora; la model card remite a las fichas de los modelos originales para esos detalles. La innovación técnica destacable es la cuantización q8_0, que reduce el peso del modelo small a unos 264 MB, permitiendo inferencia en CPU y en dispositivos móviles. El autor señala además que los modelos no fueron entrenados con prompt de contexto previo, por lo que el texto anterior a cada ventana degrada la precisión.

## Capacidades

- Transcripción de voz a texto en hindi (ASR) a partir de audio en ventanas de 30 s.
- Generación de subtítulos con marcas de tiempo por segmento.
- Ejecución en CPU mediante whisper.cpp, sin GPU.
- Detección de actividad de voz compatible con Silero VAD (usada en las mediciones del autor).
- No soporta traducción: el autor indica que, aunque se le pida traducir, sigue escribiendo en hindi.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Subtitulado automático de vídeos en hindi: la aplicación AI Subtitle Video Player usa estos modelos para generar subtítulos sincronizados; el small q8_0 logra un 17,4 % de WER sin prompt, adecuado para contenido hablado en hindi.
- Transcripción en dispositivos móviles de gama baja: el autor reporta que en un teléfono con Helio G85, Small Hindi procesó 150 s de audio en 148-169 s sin fallback de temperatura, lo que lo hace viable en hardware modesto.
- Archivado y búsqueda de audio en hindi: transcripción en lote de grabaciones (reuniones, entrevistas, podcasts) para indexación textual, aprovechando el formato ggml y la ejecución en CPU de servidores sin GPU.
- Generación de subtítulos para plataformas de vídeo: integración en pipelines de procesamiento de vídeo donde se requiere un modelo ligero y con licencia permisiva (CC BY 4.0) para uso comercial con atribución.
- Accesibilidad en contenidos en hindi: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones de vídeo, con la advertencia de que las marcas de tiempo fallan en aproximadamente un segmento de cada diez.
- Prototipado rápido de ASR en hindi: para desarrolladores que quieren evaluar Whisper afinado en hindi sin montar infraestructura de PyTorch, usando directamente `whisper-cli` y los ficheros `.bin`.
- Transcripción offline en entornos sin conectividad: al ser un modelo local en ggml, funciona sin servicios en la nube, útil en aplicaciones de campo o privacidad estricta.

## Benchmarks y rendimiento

El autor publica el WER sobre 30 frases de test de FLEURS en hindi (no vistas en entrenamiento), con idioma indicado y detección de voz Silero. "whisper-cli" es whisper.cpp v1.9.4 con beam de 5 y contexto previo; "la app" es el generador de subtítulos de AI Subtitle Video Player con decodificación greedy en ventanas de 30 s, con y sin prompt de contexto.

| Modelo | whisper-cli | la app, con prompt | la app, sin prompt |
|---|---|---|---|
| Whisper Base (q8_0) | 104 % | no disponible | no disponible |
| Whisper Small (q8_0) | 73,8 % | 76,5 % | 75,1 % |
| Base Hindi (este, q8_0) | 52,7 % | 40,5 % | 24,8 % |
| Small Hindi (este, q8_0) | 44,6 % | 30,5 % | 17,4 % |

El autor advierte que el prompt de contexto previo perjudica a estos modelos (no fueron entrenados con él) y que el fallback de temperatura de Whisper multiplica el tiempo de cómputo sin mejorar apenas la precisión: en un Helio G85, Small Hindi tardó 890 y 2675 s sobre 150 s de audio con fallback, frente a 148 y 169 s sin él.

## Requisitos de hardware

- VRAM para inferencia: no se requiere GPU; la ejecución es en CPU con whisper.cpp. El fichero base q8_0 ocupa unos 82 MB y el small q8_0 unos 264 MB, por lo que la memoria RAM necesaria es del orden de unos pocos cientos de MB.
- GPU recomendadas: no aplica; no se mencionan requisitos de GPU. Cualquier CPU moderna puede ejecutarlos.
- Cabe en GPU consumer: sí, pero el formato ggml está orientado a CPU; no se reportan despliegues en GPU.
- Opciones de despliegue: whisper.cpp (`whisper-cli`), integración en AI Subtitle Video Player, y cualquier aplicación que consuma ficheros ggml de whisper.cpp. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput estimados: en un Helio G85, Small Hindi procesó 150 s de audio en 148-169 s sin fallback de temperatura (aproximadamente tiempo real o algo más lento); con fallback, entre 890 y 2675 s. No se dan cifras para el modelo base ni para CPUs de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER hindi (sin prompt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Small original (q8_0) | ~244 M (small) | 30 s | 75,1 % (la app) | MIT (Whisper original) | whisper.cpp, Hugging Face |
| Whisper Base original (q8_0) | ~74 M (base) | 30 s | 104 % (whisper-cli) | MIT (Whisper original) | whisper.cpp, Hugging Face |
| Base Hindi (este, q8_0) | ~74 M (base) | 30 s | 24,8 % | CC BY 4.0 | Este repositorio |
| Small Hindi (este, q8_0) | ~244 M (small) | 30 s | 17,4 % | CC BY 4.0 | Este repositorio |

Los modelos afinados de Collabora reducen drásticamente el WER en hindi respecto a los Whisper originales del mismo tamaño, a costa de una licencia CC BY 4.0 (con atribución) en lugar de MIT y de perder la capacidad de traducción y multilingüismo.

## Limitaciones y advertencias

- Solo escriben en hindi: aunque se les pida traducir, siguen generando texto en hindi.
- El prompt de contexto previo degrada la precisión (no fueron entrenados con él); se recomienda desactivarlo (`-mc 0` en whisper-cli).
- El fallback de temperatura de Whisper multiplica el tiempo de cómputo (hasta 10-18 veces en el Helio G85) sin mejorar apenas la precisión; se recomienda desactivarlo (`-nf`).
- Las marcas de tiempo fallan con más frecuencia que en Whisper: aproximadamente un segmento de cada diez se marca con una décima de segundo, normalmente un primer intento corrupto de la frase siguiente. La app los corrige con el segmento posterior, pero un programa que muestre segmentos en tiempo real los mostrará fugazmente.
- Licencia CC BY 4.0: permite uso comercial con atribución a Collabora y a blackorbs; hay que cumplir la condición de atribución.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo ASR, el riesgo principal es la transcripción errónea en audio ruidoso o con acentos no representados en el ajuste.
- No se ha publicado información sobre sesgos demográficos ni sobre el dataset de ajuste de Collabora.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blackorbs/whisper-hindi-ggml
- Modelo base (base): https://huggingface.co/collabora/whisper-base-hindi
- Modelo base (small): https://huggingface.co/collabora/whisper-small-hindi
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Collabora: https://www.collabora.com/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
