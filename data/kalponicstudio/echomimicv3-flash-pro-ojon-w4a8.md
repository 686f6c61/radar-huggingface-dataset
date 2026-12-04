# KalponicStudio/EchoMimicV3-Flash-Pro-Ojon-W4A8

## Resumen

EchoMimicV3 Flash Pro — Ojon W4A8 es una cuantización experimental del transformer de EchoMimicV3 Flash Pro, un modelo de generación de vídeo guiado por audio (audio-driven video, tarea i2v) desarrollado originalmente por el equipo de EchoMimicV3 (Ant Group) sobre la base Wan2.1-Fun-V1.1-1.3B-InP de Alibaba. Esta versión concreta la publica KalponicStudio y no introduce ningún entrenamiento nuevo ni fusión de pesos: se limita a recomprimir el transformer original mediante un esquema de cuantización asimétrica por grupos denominado Ojon, en formato W4A8 (pesos de 4 bits, activaciones de 8 bits).

El resultado es una reducción del 59,05 % en el tamaño del transformer (de 3.727.671.120 a 1.526.492.328 bytes), aplicada a 360 matrices de atención y feed-forward. Las proyecciones específicas de audio, las normas y otros tensores no seleccionados permanecen en BF16. El pipeline completo sigue necesitando los activos base de Wan, los codificadores T5/CLIP, el VAE y el codificador de audio, por lo que la reducción citada afecta solo al transformer Flash y no al conjunto de la instalación ni a la memoria GPU pico.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización de nicho, con cero descargas y cero likes en el momento de la consulta, validado únicamente con una prueba corta de 33 fotogramas a 320 × 512 y 25 FPS en una RTX 4060 Ti de 16 GB. No es un modelo autónomo ni una pipeline Diffusers independiente, y su paridad visual frente al original permanece sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para generación de vídeo guiado por audio (base Wan2.1-Fun-V1.1-1.3B-InP), con cuantización Ojon grouped asymmetric W4A8 |
| Parametros totales | No disponible (el transformer original ocupa 3.727.671.120 bytes en BF16; el empaquetado, 1.526.492.328 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits) en 360 matrices de atención y feed-forward; BF16 en proyecciones de audio, normas y tensores no seleccionados |
| Idiomas soportados | No disponible (el prompt de ejemplo está en inglés; el codificador de audio es chinese-wav2vec2-base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diseño empaquetado propietario, requiere el bridge `torch_bridge.py` y `comfy-kitchen`; no compatible con `load_state_dict` estándar) |

## Arquitectura y entrenamiento

El modelo subyacente es EchoMimicV3, un sistema de generación de vídeo a partir de una imagen de referencia y una pista de audio, construido sobre el transformer de difusión de Wan2.1-Fun-V1.1-1.3B-InP. Esta publicación no entrena ni ajusta nada: es una conversión de pesos realizada con la herramienta nativa en Rust Ojon (commit `f4501394a2c6243ce42f6a217d11409a180e2f69`), que reempaqueta 360 matrices de atención y feed-forward en un layout asimétrico por grupos de 4 bits para pesos y 8 bits para activaciones. Las proyecciones específicas de audio, las capas de normalización y el resto de tensores se conservan en BF16.

La innovación técnica se limita al esquema de compresión y al cargador de pesos en streaming incluido, que permite cargar el checkpoint empaquetado sin materializar simultáneamente el transformer original en memoria. No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base; esa información correspondería a la model card de EchoMimicV3 y no se incluye en esta ficha.

## Capacidades

- Generación de vídeo guiado por audio: produce un clip donde un sujeto de una imagen de referencia habla o gesticula sincronizado con la pista de audio de entrada.
- Condicionamiento por imagen de referencia: la identidad y apariencia del sujeto provienen de una imagen estática (`--image_path`).
- Condicionamiento por prompt de texto: acepta una descripción en lenguaje natural del movimiento o la escena (por ejemplo, "A person speaks naturally to the camera.").
- Control de parámetros de muestreo: pasos de inferencia, guidance scale, audio guidance scale, FPS, longitud de vídeo y resolución son configurables por CLI.
- Carga en streaming del checkpoint cuantizado: el bridge permite alimentar el transformer empaquetado sin cargar los pesos BF16 completos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio general ni modo thinking; el modelo es específico de la tarea i2v con audio.

## Casos de uso

- Avisos y locuciones personalizadas: generar un clip de un presentador o personaje a partir de una imagen fija y un audio pregrabado, útil para comunicación interna o marketing de bajo presupuesto.
- Doblaje y localización de vídeo: sustituir la pista de audio de un clip por una versión en otro idioma manteniendo la sincronización labial del sujeto de referencia.
- Prototipado rápido de avatares: validar la estética y el movimiento de un avatar antes de invertir en un pipeline de producción más pesado, aprovechando que el transformer cuantizado ocupa un 59 % menos.
- Demos interactivas en GPU de consumo: desplegar una demo de talking head en una RTX 4060 Ti de 16 GB, hardware validado por el autor para un clip de 33 fotogramas a 320 × 512.
- Contenido educativo y formativo: producir píldoras de vídeo con un instructor virtual a partir de una foto y un guion locutado.
- Pruebas de concepto de sincronización labial: evaluar la calidad del audio-driven video en un entorno controlado antes de adoptar el modelo completo en BF16.
- Investigación sobre cuantización: estudiar el impacto del esquema Ojon W4A8 en la calidad visual de un transformer de difusión de vídeo, comparando contra el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es una prueba funcional: un clip de 33 fotogramas a 320 × 512 y 25 FPS con 8 pasos de inferencia, completado en una RTX 4060 Ti de 16 GB con CUDA y decodificado sin errores por FFmpeg. El propio autor advierte que esta prueba no constituye un benchmark de calidad, preservación de identidad, tiempo real ni aceleración.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; el transformer empaquetado ocupa 1,53 GB, pero el pipeline completo requiere además los activos base de Wan, los codificadores T5/CLIP, el VAE y el codificador de audio, por lo que el pico de memoria no está cuantificado.
- GPU recomendadas: RTX 4060 Ti 16 GB es la única configuración validada por el autor (single-device CUDA). Otras GPU y otros backends quedan sin verificar.
- ¿Cabe en GPU de consumo? Sí, al menos en una RTX 4060 Ti de 16 GB según la prueba del autor para el clip de 33 fotogramas.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Requiere el repositorio oficial de EchoMimicV3 (commit `7e89489ca51c0d008fc1963ec6c03fc5bd0b9397`), el parche `echo-ojon.patch`, el wrapper `run_flash_ojon.py`, el bridge `torch_bridge.py` y la dependencia `comfy-kitchen`.
- Latencia y throughput: no disponibles; no se han publicado mediciones de velocidad más allá de la finalización correcta de la prueba corta.

## Comparativa con modelos similares

| Modelo | Tipo | Transformer | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMimicV3 Flash Pro — Ojon W4A8 (esta ficha) | Cuantización W4A8 de i2v | 1,53 GB empaquetado (59,05 % menos que BF16) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| EchoMimicV3 Flash Pro (original, BadToBest) | i2v en BF16 | 3,73 GB | No disponible | No disponible en la información | Hugging Face |
| EchoMimicV3 (Ant Group) | i2v completo | No disponible | No disponible | No disponible en la información | Repositorio GitHub oficial |
| Wan2.1-Fun-V1.1-1.3B-InP (Alibaba) | Base de difusión de vídeo | 1,3B parámetros | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización experimental, no un modelo nuevo: la calidad visual, la preservación de identidad y la sincronización labial frente al original BF16 no han sido verificadas por el autor.
- No es una pipeline Diffusers independiente: sin los activos base de Wan, los codificadores T5/CLIP, el VAE y el codificador de audio, el checkpoint no produce vídeo.
- El layout empaquetado no se puede cargar con un `load_state_dict` estándar; requiere el bridge y `comfy-kitchen`, lo que complica la integración en producción.
- Solo se ha probado en single-device CUDA con una RTX 4060 Ti 16 GB; otros hardware y backends quedan sin validar.
- La prueba reportada es un clip muy corto (33 fotogramas, 320 × 512, 25 FPS, 8 pasos); no hay evidencia de comportamiento en clips largos o resoluciones mayores.
- Riesgo de alucinación visual y artefactos: no se documentan métricas de fidelidad ni de estabilidad temporal.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Idiomas: no se especifican; el codificador de audio es chinese-wav2vec2-base y el prompt de ejemplo está en inglés, lo que sugiere un sesgo hacia esos idiomas.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los activos base (Wan, EchoMimicV3, wav2vec2) deben respetarse por separado.
- Repositorio con 0 descargas y 0 likes: sin comunidad ni soporte; el mantenimiento futuro no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KalponicStudio/EchoMimicV3-Flash-Pro-Ojon-W4A8
- Modelo base: https://huggingface.co/BadToBest/EchoMimicV3
- Transformer Flash Pro original: https://huggingface.co/BadToBest/EchoMimicV3/tree/311e176905a8c4c24b240b530488fe636ce4d249/echomimicv3-flash-pro
- Repositorio Ojon (Rust): https://github.com/jony100200/Ojon
- Repositorio oficial EchoMimicV3: https://github.com/antgroup/echomimic_v3
- Wan2.1-Fun-V1.1-1.3B-InP: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP/tree/fc913c34361f4ec879e2f9c78b4f11ae50a937d1
- Codificador de audio chinese-wav2vec2-base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-base/tree/3991242c806928916fff4a8c0e4f76acf661b743
