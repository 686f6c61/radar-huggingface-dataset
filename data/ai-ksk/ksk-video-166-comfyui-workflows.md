# AI-KSK/ksk-video-166-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-166-comfyui-workflows` no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como episodio 166 de la serie AI-KSK. Los grafos orquestan Qwen3-TTS para síntesis de voz con voces predefinidas, diseño de voz y clonación de voz zero-shot a partir de referencias de 3 a 10 segundos, y encadenan la salida con una pasada de lip-sync mediante LTX-2 para convertir audio y una imagen fija en un plano hablado. El repositorio incluye separación vocal previa con MelBandRoFormer en todas las rutas de clonación.

El interés del material es de integración más que de investigación: documenta cómo montar escenas multi-hablante con asignación de líneas por rol, separar los modos de fallo en grafos independientes y medir tiempos de generación en una máquina concreta. El autor no entrena ni redistribuye pesos; los modelos subyacentes (Qwen3-TTS, MelBandRoFormer, LTX-2, Gemma-3) son releases de terceros con sus propias condiciones.

El dato de rendimiento que aporta el episodio es 167 segundos de audio generados en 145 segundos en modo normal, es decir, ligeramente más rápido que tiempo real en el equipo de grabación. El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows de ComfyUI; el TTS subyacente es Qwen3-TTS, arquitectura no detallada en la información) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para Qwen3-TTS; los grafos de lip-sync cargan LTX-2 y Gemma-3 en fp8 (`ltx-2-19b-dev-fp8.safetensors`, `gemma_3_12B_it_fp8_e4m3fn.safetensors`) y MelBandRoFormer en fp16 (`MelBandRoformer_fp16.safetensors`) |
| Idiomas soportados | Inglés (en) y chino (zh), según las etiquetas de la model card |
| Licencia | Apache-2.0 (para los archivos del repositorio; los pesos de terceros se rigen por sus propias condiciones) |
| Formato de pesos | No redistribuye pesos; los grafos referencian checkpoints safetensors de terceros y archivos JSON de workflow |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento ni pesos propios. Su contenido son cuatro grafos JSON de ComfyUI con distinto número de nodos: `Qwen3 TTS&预设声音&自定义声音设计.json` (11 nodos, voces predefinidas y voz diseñada con salida única), `Qwen3 TTS克隆音色.json` (40 nodos, cuatro rutas de clonación, cada una con su separador y su nodo de guardado), `Qwen3 TTS多人对话.json` (21 nodos, banco de roles e inferencia de diálogo con separadores por rol) y `ltx 2对口型.json` (83 nodos, audio más imagen fija a vídeo con lip-sync).

Qwen3-TTS se describe como un modelo TTS zero-shot: un clip de referencia corto junto con su transcripción define una voz, y el mismo modelo puede aceptar una descripción de voz diseñada en lugar de una referencia. La salida multi-hablante no es una única llamada: el nodo de banco de roles almacena prompts por hablante y el nodo de inferencia de diálogo renderiza las líneas en orden. El grafo de diálogo es deliberadamente redundante, con tres `MelBandRoFormerSampler`, tres `FB_Qwen3TTSVoiceClonePrompt`, tres `LoadAudio` y tres `PurgeVRAM`, uno por hablante, para evitar quedarse sin VRAM a mitad de renderizado.

Todas las rutas de TTS ejecutan MelBandRoFormer antes de la clonación, porque las referencias extraídas de vídeo suelen arrastrar música o ruido de sala y la contaminación se copia al timbre de la voz clonada.

## Capacidades

- Síntesis de voz con voces predefinidas y con voces diseñadas por descripción, en grafos separados.
- Clonación de voz zero-shot a partir de un clip de referencia de 3 a 10 segundos más su transcripción exacta.
- Diálogo multi-hablante con asignación de líneas por rol y audio de referencia por rol.
- Separación vocal previa obligatoria mediante MelBandRoFormer en todas las rutas de clonación.
- Generación de vídeo con lip-sync a partir de audio y una imagen fija mediante LTX-2, con codificador de texto Gemma-3.
- Nodos de previsualización de audio en los grafos, de modo que nada se renderiza a ciegas.
- Idiomas: inglés y chino según las etiquetas del repositorio.
- Utilidades de subtítulos (`merge_segments*.json`) incluidas en el repositorio, que no son grafos.

## Casos de uso

- Doblaje de escenas multi-personaje sin cabina de grabación: el grafo de diálogo asigna cada línea a un rol con su propia referencia y produce una mezcla WAV, lo que permite generar conversaciones de varios hablantes con una sola máquina.
- Producción de vídeo corto con personaje hablante: el WAV resultante y un retrato se introducen en `ltx 2对口型.json` para obtener un MP4 con la boca sincronizada, reutilizando el mismo audio ya validado en TTS.
- Prototipado de voces de producto: el grafo de voz diseñada permite iterar descripciones de voz sin necesidad de grabar referencias, útil para pruebas de concepto de asistentes o narradores.
- Clonación de voz para contenido formativo: con referencias limpias de 3 a 10 segundos y transcripción exacta, se puede reproducir la voz de un locutor para guiones nuevos, siempre que la licencia y el consentimiento lo permitan.
- Limpieza de material de archivo: el paso de MelBandRoFormer sirve por sí solo para obtener referencias secas a partir de vídeos con música o ruido de sala antes de cualquier clonación.
- Automatización de audiolibros o podcast con varios personajes: el banco de roles permite mantener un timbre consistente por personaje a lo largo de varias líneas, renderizando secuencialmente cuando no hay solapamiento.
- Integración en pipelines de ComfyUI para equipos de contenido: los grafos son archivos JSON versionables, lo que facilita reproducir la misma configuración de nodos entre máquinas y revisar cambios en control de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato medido es una prueba de existencia en una máquina concreta: 167 segundos de audio generados en 145 segundos en modo normal, sin detalles de GPU ni de lote registrados junto al número. El autor indica explícitamente que no debe tratarse como benchmark general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica. El grafo de diálogo incluye tres nodos `PurgeVRAM` (uno por hablante) precisamente para no agotar la VRAM durante el renderizado, lo que indica que el consumo es sensible al número de roles activos.
- GPU recomendadas: no disponibles en la información. Los grafos de lip-sync cargan LTX-2 de 19B en fp8 y Gemma-3 de 12B en fp8 e4m3fn, lo que exige GPU con soporte de fp8 para ese tramo.
- Cabe en GPU consumer: no disponible; el autor no registra el hardware usado en la medición de 145 segundos.
- Opciones de despliegue: ComfyUI con el pack de nodos de Qwen3-TTS (`Qwen3TTSModelLoader`, `Qwen3TTSVoiceClone`, nodos de diálogo), nodos de MelBandRoFormer y nodos de LTX-2 para el acabado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 167 segundos de audio en 145 segundos en modo normal, ligeramente por encima de tiempo real, en la máquina del autor y para ese texto concreto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros repositorios de workflows ni con otros modelos TTS.

## Limitaciones y advertencias

- Clonar desde una referencia contaminada con música copia la música en el timbre; la separación con MelBandRoFormer es obligatoria, no opcional.
- Las referencias largas degradan la estabilidad de la clonación: 3 a 10 segundos funcionan mejor que 30.
- El nodo de diálogo es secuencial; el habla solapada debe renderizarse por hablante y mezclarse después.
- El lip-sync de LTX-2 anima fielmente una línea mal pronunciada; la pronunciación debe corregirse en TTS, no en el grafo de vídeo.
- Una transcripción parafraseada de la referencia desplaza la prosodia más que cambiar de referencia; hay que escribirla exactamente.
- Un rol vacío en el banco de roles cae silenciosamente en la primera voz.
- Los archivos `merge_segments*.json` son utilidades de subtítulos, no grafos.
- Los pesos de Qwen3-TTS, MelBandRoFormer, LTX-2 y Gemma-3 son de terceros y se rigen por sus propias licencias; la Apache-2.0 del repositorio cubre los archivos de workflow y notas, no los pesos.
- No se redistribuyen pesos y el autor no reclama autoría sobre los modelos subyacentes.
- El repositorio no incluye datos de entrenamiento, arquitectura ni parámetros del TTS, por lo que no permite evaluar el modelo subyacente por sí mismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-166-comfyui-workflows
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
