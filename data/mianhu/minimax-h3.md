# MianHu/MiniMax-H3

## Resumen

MiniMax H3 es un sistema generativo omnicanal desarrollado por MiniMax que entiende y genera contenido multimodal combinando texto, imagen, vídeo y audio. A diferencia de un modelo de lenguaje al uso, H3 produce vídeo con audio estéreo nativo a resoluciones de hasta 2K y duraciones de 4 a 15 segundos, partiendo de instrucciones que pueden ser texto, imágenes, vídeos o audio de referencia. El sistema se distribuye como un conjunto de variantes (H3-Base-FL2VA para primer/último fotograma, H3-Base-Ref2VA para referencias multimodales y H3-Regenerate-2K para reescalado) junto con un módulo de procesamiento de instrucciones denominado H3-Context-IR.

La relevancia de H3 radica en su enfoque de generalización de tareas: el modelo se entrena desde la fase de preentrenamiento para manejar contextos multimodales complejos, lo que le permite seguir instrucciones que combinan varias modalidades de entrada en lugar de limitarse a un único modo. El repositorio público ocupa 353,9 GB y se distribuye con la licencia comunitaria MiniMax H3, lo que condiciona su uso comercial.

La información disponible no detalla el número de parámetros ni la arquitectura interna concreta (transformer, difusión, híbrida), por lo que esos datos se marcan como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (sistema omnicanal generativo; módulos H3-Context-IR, H3-Base y H3-Regenerate-2K) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | sv, en, fr, de, es, nl (etiquetas del repo); diálogo estable en 11 idiomas: árabe, chino, inglés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (repo con librería minimax-h3 y compatibilidad diffusers) |

## Arquitectura y entrenamiento

H3 se presenta como un sistema generativo omnicanal compuesto por tres módulos. H3-Context-IR interpreta y refina las instrucciones multimodales de entrada y las convierte en una representación intermedia (Context Intermediate Representation) que el generador comprende mejor. H3-Base produce audio y vídeo a 768p a partir de esa representación, y H3-Regenerate-2K reinyecta el resultado de 768p junto con el contexto original para regenerar la salida a 2K. El sistema admite dos modos de entrada: FL2VA (cero, una o dos imágenes para texto-a-vídeo, primer fotograma o primer y último fotograma) y Ref2VA (hasta 9 imágenes, 3 clips de vídeo y 3 clips de audio, con un máximo de 12 archivos mezclados).

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que el diseño está orientado a la generalización de tareas y que el modelo adquiere capacidades de comprensión y generación multimodal ya en la fase de preentrenamiento. No se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo con audio estéreo nativo sincronizado a 32 kHz.
- Resoluciones de salida con lado corto a 768 píxeles por defecto y hasta 2K mediante H3-Regenerate-2K.
- Duraciones de 4 a 15 segundos y frecuencia de 24 FPS.
- Relaciones de aspecto amplias: 21:9, 16:9, 4:3, 1:1, 3:4 y 9:16, entre otras.
- Modos texto-a-vídeo, imagen-a-vídeo, primer/último fotograma a vídeo, vídeo-a-vídeo y audio-a-vídeo.
- Generación con referencias multimodales (Ref2VA): imágenes, clips de vídeo y clips de audio combinados.
- Comprensión de contextos multimodales compuestos por texto, imagen, vídeo y audio.
- Diálogo hablado estable en 11 idiomas (árabe, chino, inglés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español).
- Seguimiento de instrucciones multimodales complejas gracias al módulo H3-Context-IR.
- No se documenta soporte de tool calling ni de razonamiento multi-paso orientado a agentes.

## Casos de uso

- Publicidad y contenido para redes sociales: generar clips de 4 a 15 segundos en formato vertical 9:16 o cuadrado 1:1 con audio sincronizado, adecuado para campañas que requieren múltiples relaciones de aspecto sin regrabar.
- Doblaje y localización de vídeo: usar el modo audio-a-vídeo o vídeo-a-vídeo con referencias de audio para producir diálogo hablado en los 11 idiomas soportados, manteniendo la sincronización labial y el audio estéreo.
- Previsualización de guiones: convertir un guion de texto y un par de fotogramas de referencia (FL2VA) en un vídeo de previsualización a 768p para validar ritmo y composición antes de la producción final.
- Creación de vídeo a partir de material existente: emplear Ref2VA con hasta 9 imágenes y 3 clips de vídeo de referencia para mantener consistencia de personajes o estética en una secuencia generada.
- Generación de audio y vídeo para formación: producir clips explicativos con voz en varios idiomas a partir de texto e imágenes de apoyo, con resolución 2K para proyección en pantalla grande mediante H3-Regenerate-2K.
- Prototipado de experiencias interactivas: integrar el modelo vía API de MiniMax (platform.minimax.io o platform.minimaxi.com) para generar respuestas de vídeo bajo demanda en aplicaciones web o de escritorio.
- Restauración y reescalado de contenido: usar H3-Regenerate-2K para elevar resultados de 768p a 2K reinyectando el contexto original, útil en pipelines de postproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 353,9 GB, por lo que el almacenamiento necesario para pesos completos es de al menos ese tamaño; no se detalla el desglose por variante.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card menciona la librería minimax-h3 y compatibilidad con diffusers; también se ofrece acceso mediante API oficial (platform.minimax.io y platform.minimaxi.com) y aplicaciones web/escritorio (hailuoai.video, hailuoai.com, hub.minimax.io, hub.minimaxi.com). No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parámetros de MiniMax H3 que permitan una comparación cuantitativa fiable con otros modelos de generación de vídeo con audio. La información proporcionada no incluye modelos comparables ni cifras de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 | no disponible | no disponible | no disponible | comunitaria MiniMax H3 | Hugging Face, API, apps |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es la MiniMax H3 Community License Agreement, no una licencia de código abierto estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- La model card advierte que H3-Context-IR es crítico para la calidad del resultado y recomienda incorporarlo al pipeline o seguir la guía de prompting; omitirlo puede degradar la salida.
- La generación está limitada a 4-15 segundos por clip, lo que restringe escenarios que requieran secuencias largas sin ensamblaje posterior.
- El audio estéreo se genera a 32 kHz; no se documentan formatos o códecs de salida adicionales.
- El diálogo estable se limita a 11 idiomas; otros idiomas se soportan "en diverso grado", sin garantías.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El tamaño del repositorio (353,9 GB) y la ausencia de datos de VRAM impiden planificar el despliegue local sin pruebas adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (repo consultado): https://huggingface.co/MianHu/MiniMax-H3
- Hugging Face (organización oficial): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- GitHub: https://github.com/MiniMax-AI/MiniMax-H3
- Skills de prompting: https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills
- Lista comunitaria H3: https://minimaxai-ecosystem.static.hf.space/index.html#/video
- API global: https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- API China: https://platform.minimaxi.com/docs/api-reference/video-generation-v2-create
- WebApp global: https://hailuoai.video/tools/minimax-h3
- WebApp China: https://hailuoai.com/
- Escritorio global: https://hub.minimax.io/
- Escritorio China: https://hub.minimaxi.com/
- Web oficial: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/dbMxutw7tP
