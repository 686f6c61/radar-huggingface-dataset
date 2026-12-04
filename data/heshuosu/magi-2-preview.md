# HeShuoSu/MAGI-2-preview

## Resumen

MAGI-2 Preview es un modelo unificado de generación de audio y vídeo desarrollado por Sand.ai (publicado en Hugging Face bajo el espacio de nombres HeShuoSu). Se trata de un modelo de mezcla de expertos (MoE) con 114.000 millones de parámetros totales que activa únicamente 6.000 millones por token, construido sobre la arquitectura propietaria MagiMoE. El modelo genera clips de 10 segundos de duración a partir de un prompt de texto (T2V) o de un prompt más una imagen fija (I2V), produciendo simultáneamente la pista de audio sincronizada y mezclándola en el archivo de salida.

La relevancia del modelo reside en su enfoque de escalado eficiente: combina un diseño MoE de activación dispersa con un sistema de entrenamiento y un pipeline de datos co-diseñados, lo que permite explorar el escalado de la generación de vídeo con un coste computacional por token muy inferior al de un modelo denso equivalente. La generación se ejecuta en dos etapas: `magi2_preview` realiza el denoising del clip a baja resolución y `magi2_refiner` lo eleva hasta 1080p.

El repositorio de Hugging Face ocupa 306,7 GB e incluye pesos en formato safetensors junto con el código de inferencia. La licencia es Apache 2.0. En el momento de la consulta el modelo no registra descargas ni likes, lo que sugiere un lanzamiento muy reciente o de preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MagiMoE (mixture-of-experts, transformer de difusion para video) |
| Parametros totales | 114B |
| Parametros activos | 6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion audiovisual, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MAGI-2 Preview se basa en MagiMoE, una arquitectura de mezcla de expertos diseñada específicamente para generación de vídeo. Con 114.000 millones de parámetros totales y solo 6.000 millones activos por token, el modelo sigue la estela de los transformers dispersos aplicados a difusión: cada paso de denoising activa únicamente una fracción de los expertos, reduciendo el coste de cómputo por token frente a un modelo denso de tamaño comparable. La generación se estructura en dos etapas diferenciadas: un modelo base (`magi2_preview`) que hace denoising a baja resolución y un refinador (`magi2_refiner`) que escala el resultado hasta 1080p.

El entrenamiento se describe en el blog técnico "MAGI-2 Preview: Scaling Video Generation Models Efficiently", donde el equipo detalla el co-diseño de arquitectura, sistema de entrenamiento y pipeline de datos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo incorpora infraestructura propia: MagiAttention y MagiCompiler, bibliotecas del mismo equipo necesarias para ejecutar la inferencia.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con audio sincronizado generado de forma conjunta.
- Generación de vídeo a partir de imagen y texto (I2V), animando una imagen fija con un prompt.
- Generación de audio y vídeo simultáneos (text-to-audio-video, image-to-audio-video, image-text-to-audio-video).
- Salida de clips de 10 segundos de duración, única longitud soportada actualmente.
- Refinado a 1080p mediante la etapa `magi2_refiner`.
- Mezcla automática de la pista de audio en el archivo de salida mediante ffmpeg.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe de texto, al tratarse de un modelo generativo audiovisual y no de un LLM.

## Casos de uso

- Producción de vídeo publicitario de formato corto: el modelo genera clips de 10 segundos con audio sincronizado a 1080p a partir de un brief textual, adecuado para spots de redes sociales donde la duración breve es el formato nativo.
- Animación de imágenes de producto: a partir de una fotografía fija de un producto y un prompt descriptivo (I2V), se generan vídeos demostrativos con sonido ambiente, útil para catálogos de comercio electrónico.
- Previsualización de storyboards: guionistas y directores pueden convertir descripciones textuales de escenas en clips animados con audio para validar ritmo y composición antes de rodar.
- Generación de contenido para redes sociales: creación automatizada de clips verticales u horizontales de 10 segundos con banda sonora generada, reduciendo la dependencia de bancos de vídeo y audio de terceros.
- Prototipado de videojuegos y experiencias interactivas: generación de cinemáticas o transiciones animadas con audio a partir de prompts, para iterar rápidamente en fases de concepto.
- Investigación en generación audiovisual conjunta: el modelo sirve como referencia reproducible (licencia Apache 2.0, pesos abiertos) para estudiar la sincronización audio-vídeo en arquitecturas MoE de difusión.
- Educación y divulgación: creación de material audiovisual explicativo a partir de guiones textuales, con audio generado que evita la necesidad de grabación de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: se requieren 8 GPU NVIDIA Hopper (H100 o H200) para ejecutar la inferencia según la model card.
- VRAM estimada: no disponible de forma explícita; el repositorio de pesos ocupa 306,7 GB, lo que implica un despliegue multi-GPU obligatorio en el estado actual.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) con la configuración publicada.
- Despliegue: imagen Docker oficial `sandai/magi-2-preview` (con etiqueta por commit) o instalación desde código fuente con `pip install -r requirements.txt`.
- Dependencias: Python 3.12, toolkit CUDA reciente, ffmpeg en el PATH (sin él el vídeo se genera sin audio), MagiAttention y MagiCompiler.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Audio sincronizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Preview | 114B totales / 6B activos (MoE) | Clips de 10 s, hasta 1080p | Si | Apache 2.0 | Pesos en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Duración fija: solo genera clips de 10 segundos; no admite otras duraciones en la versión actual.
- Requisito de hardware muy elevado: 8 GPU Hopper, lo que excluye su uso en infraestructura de consumo o de gama media.
- Dependencia de bibliotecas propietarias del ecosistema Sand.ai (MagiAttention, MagiCompiler), lo que puede complicar la portabilidad.
- Sin datos publicados de benchmarks, sesgos o evaluación de calidad; no es posible verificar afirmaciones de rendimiento de forma independiente.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos generativos de difusión (inconsistencias temporales, anatomías incorrectas, sincronización audio-vídeo imperfecta en escenas complejas).
- Idiomas soportados no documentados; el comportamiento multilingüe de los prompts no está garantizado.
- Estado de preview: el modelo puede cambiar sin aviso y la etiqueta `latest` de Docker se mueve, por lo que conviene fijar commits para reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de las dependencias (MagiAttention, MagiCompiler) y de los datasets de entrenamiento no documentados.

## Enlaces

- Hugging Face (repo consultado): https://huggingface.co/HeShuoSu/MAGI-2-preview
- Hugging Face (repo oficial del autor): https://huggingface.co/sand-ai/MAGI-2-preview
- Blog tecnico: https://sand.ai/blog/magi-2-preview
- Web de Sand.ai: https://sand.ai
- Twitter/X de Sand.ai: https://x.com/SandAI_HQ
- Imagen Docker: https://hub.docker.com/r/sandai/magi-2-preview
- MagiAttention: https://github.com/SandAI-org/MagiAttention
- MagiCompiler: https://github.com/SandAI-org/MagiCom (enlace truncado en la model card)
- Repositorio MAGI-1 (logo y referencia): https://github.com/SandAI-org/MAGI-1
