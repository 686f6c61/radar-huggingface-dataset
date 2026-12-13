# argomxx/MiniMax-H3-Pruned-GGUF

## Resumen

MiniMax-H3-Pruned-GGUF es una distribución de pesos cuantizados y podados en formato GGUF del modelo generativo omni-modal MiniMax H3, desarrollado originalmente por MiniMaxAI y redistribuido por el usuario argomxx. El modelo base está diseñado para el procesamiento unificado de contexto multimodal: acepta texto, imágenes, audio y vídeo como entrada, y genera de forma simultánea vídeo en alta definición y audio estéreo a 32 kHz perfectamente sincronizados. Esta versión podada y cuantizada reduce los requisitos de VRAM hasta un rango de 8,9 GB a 21,6 GB, lo que permite ejecutar el modelo en GPUs de gama consumidora.

El modelo cuenta con aproximadamente 20.111 millones de parámetros en sus pesos safetensors de referencia y se distribuye con dos variantes de pipeline diferenciadas: FL2VA (primer y último fotograma) y Ref2VA (referencia omni-modal). Ambas incluyen suites completas de cuantización K-quant (Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K y Q8_0), con recomendaciones explícitas de Q4_K_M para GPUs de 16 GB y Q5_K_M para GPUs de 24 GB.

Su relevancia actual radica en que traslada un modelo generativo de vídeo y audio de gran escala a flujos de trabajo locales mediante ComfyUI, con soporte nativo del backend MiniMax y compatibilidad con el nodo `UnetLoaderGGUF` del paquete ComfyUI-GGUF. La licencia es la MiniMax H3 Community License Agreement, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo omni-modal (vídeo + audio) basado en MiniMax H3; arquitectura nativa soportada en ComfyUI v0.30.0+ |
| Parametros totales | 20.111.438.744 (pesos safetensors de referencia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (contexto multimodal: hasta 12 activos de entrada por prompt en Ref2VA) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | 11 idiomas principales para diálogo multilingüe: inglés, chino, francés, alemán, japonés, coreano, español, ruso, portugués, italiano y árabe |
| Licencia | MiniMax H3 Community License Agreement |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

MiniMax H3 es un modelo generativo omni-modal concebido para procesar contexto multimodal unificado y producir salidas sincronizadas de vídeo y audio. La arquitectura concreta (transformer, difusión, híbrida, etc.) no se detalla en la información disponible; la model card solo especifica que la arquitectura nativa está integrada en ComfyUI a partir de la versión v0.30.0 y que el backend MiniMax gestiona la inferencia. Esta distribución concreta aplica una poda sobre el modelo original y posteriormente cuantiza los pesos a GGUF, manteniendo dos pipelines independientes (FL2VA y Ref2VA) con sus propias suites de cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas internas como decodificación especulativa o mecanismos de atención lineal. Lo que sí se detalla es el comportamiento de entrada: FL2VA admite cero, una o dos imágenes para condicionar primer y/o último fotograma, mientras que Ref2VA acepta hasta 9 imágenes de referencia, hasta 3 clips de vídeo (2-15 s cada uno, máximo 15 s combinados) y hasta 3 clips de audio (2-15 s, siempre acompañados de entrada visual), con un máximo de 12 activos multimodales por prompt.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) y de audio-vídeo a partir de texto (text-to-audio-video).
- Generación de vídeo condicionada por imagen inicial y/o final (image-to-video, first-and-last-frame).
- Generación de vídeo condicionada por referencias omni-modales (reference-to-audio-video): imágenes, clips de vídeo y clips de audio como contexto.
- Generación de audio estéreo nativo a 32 kHz sincronizado con el vídeo.
- Diálogo multilingüe estable en 11 idiomas principales.
- Salida de vídeo a 24 FPS con resolución base de 768p, escalable a 2K mediante H3-Regenerate-2K.
- Soporte de relaciones de aspecto flexibles: 16:9, 9:16, 4:3, 3:4, 1:1 y 21:9.
- Duración de salida configurable entre 4 y 15 segundos.
- Integración nativa con ComfyUI mediante el nodo `UnetLoaderGGUF` del paquete ComfyUI-GGUF.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es generativo audiovisual, no un LLM de propósito general.

## Casos de uso

- Producción de vídeo publicitario a partir de texto: el modelo genera clips de 4-15 s con audio sincronizado en relaciones de aspecto como 16:9 o 9:16, adecuado para anuncios cortos en redes sociales sin necesidad de pipeline separado de audio.
- Interpolación entre fotogramas clave en postproducción: la variante FL2VA permite introducir un primer y un último fotograma y generar la transición intermedia, útil para completar planos o crear transiciones fluidas.
- Doblaje y localización multilingüe: con soporte de diálogo en 11 idiomas, se puede generar vídeo con habla sincronizada en español, inglés, francés, etc., para adaptar contenido a mercados distintos.
- Creación de avatares y presentadores virtuales: la variante Ref2VA admite hasta 9 imágenes de referencia, lo que permite condicionar la apariencia del sujeto y generar clips con audio y diálogo coherentes.
- Prototipado rápido de storyboards animados: partiendo de un guion textual y unas imágenes de referencia, se generan clips de 768p a 24 FPS para validar ideas antes de una producción completa.
- Generación de contenido para redes sociales en local: con cuantizaciones Q4_K_M (11,6 GB) se puede ejecutar en una GPU de 16 GB dentro de ComfyUI, lo que permite iterar sin depender de servicios en la nube.
- Restauración o extensión de material audiovisual: la entrada de hasta 3 clips de vídeo de referencia (máximo 15 s combinados) permite generar continuaciones o variaciones coherentes con el material original.
- Escalado a 2K para entrega final: partiendo de la salida nativa de 768p, el pipeline H3-Regenerate-2K permite obtener versiones de mayor resolución para distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q3_K_M 8,9 GB (GPUs de ~12 GB); Q4_K_M y Q4_K_S 11,6 GB (GPUs de 16 GB, recomendado Q4_K_M); Q5_K_M y Q5_K_S 14,1 GB (GPUs de 24 GB, recomendado Q5_K_M); Q6_K 16,7 GB; Q8_0 21,6 GB (máxima fidelidad).
- GPUs recomendadas: RTX 4090 (24 GB) para Q5_K_M o Q6_K; RTX 4080 / 4070 Ti Super (16 GB) para Q4_K_M; GPUs de 12 GB para Q3_K_M.
- Cabe en GPUs de consumo: sí, desde 12 GB de VRAM con Q3_K_M y desde 16 GB con Q4_K_M.
- Opciones de despliegue: ComfyUI v0.30.0 o superior con el paquete ComfyUI-GGUF; el archivo `.gguf` se coloca en `ComfyUI/models/unet/` y se carga con el nodo `UnetLoaderGGUF`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación omni-modal de vídeo y audio) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un modelo generativo de vídeo y audio, existe riesgo de reproducir estereotipos presentes en los datos de entrenamiento.
- Riesgo de alucinación visual y auditiva: el modelo puede generar contenido incoherente, artefactos o audio desincronizado, especialmente en cuantizaciones agresivas como Q3_K_M.
- La poda aplicada puede degradar la calidad respecto al modelo original MiniMax H3; se recomienda validar con Q8_0 como referencia antes de producción.
- Duración de salida limitada a 4-15 segundos; no está pensado para vídeos largos en una sola pasada.
- En Ref2VA, el audio de entrada debe ir acompañado obligatoriamente de entrada visual, y el total combinado de clips de vídeo no puede superar los 15 segundos.
- La licencia MiniMax H3 Community License Agreement puede imponer restricciones al uso comercial; es obligatorio revisar el archivo LICENSE del repositorio base antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la calidad de las cuantizaciones.
- Requiere ComfyUI v0.30.0 o superior; versiones anteriores no soportan la arquitectura nativa MiniMax-H3.
- El tamaño total del repositorio es de 197 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/argomxx/MiniMax-H3-Pruned-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Vídeo de ejemplo: https://huggingface.co/Abiray/MiniMax-H3-Pruned-GGUF/resolve/main/video/MiniMax_H3_00002-audio.mp4
