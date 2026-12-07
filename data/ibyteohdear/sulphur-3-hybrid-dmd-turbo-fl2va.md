# ibyteohdear/Sulphur-3-hybrid-dmd-turbo-fl2va

## Resumen

Sulphur-3-hybrid-dmd-turbo-fl2va es un modelo de generación de vídeo (texto a vídeo, imagen a vídeo y audio-vídeo) publicado por el usuario ibyteohdear en Hugging Face. Se trata de un fine-tune del modelo podado multimodalart/MiniMax-H3-Pruned, que a su vez deriva de la familia MiniMax-H3. El modelo se distribuye en formato diffusers y emplea un pipeline modular específico de MiniMax H3, con codificadores de texto basados en Qwen3-VL (versiones de 4B, 8B o 32B en cuantización NF4 según la configuración del código de ejemplo).

El modelo tiene 20.111.462.920 parámetros reales según los pesos en safetensors y un repositorio de 120,7 GB. Incorpora las etiquetas "dmd" y "turbo", que sugieren destilación por matching de distribución (DMD) y un modo de inferencia acelerado con pocos pasos. El pipeline declarado es image-to-video, aunque las etiquetas indican también soporte de text-to-video y audio-video.

Es relevante por su enfoque híbrido: combina un modelo de difusión de vídeo con un codificador de lenguaje de gran tamaño (Qwen3-VL) y componentes de audio, lo que permite generación condicionada por texto e imagen con salida de vídeo y audio. La licencia no está declarada y el modelo lleva la etiqueta "not-for-all-audiences", lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (pipeline modular MiniMax H3) con codificador de texto Qwen3-VL y autoencoder KL de vídeo y audio |
| Parametros totales | 20.111.462.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 weight-only (torchao), NF4 (bnb) para el codificador de texto de 32B en el ejemplo de código |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio diffusers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MiniMax H3, un sistema de difusión para generación de vídeo con pipeline modular. El código de ejemplo emplea componentes específicos: AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio para la codificación y decodificación de vídeo y audio, y un conjunto de pasos modulares (MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep, MiniMaxH3SetTimestepsStep, MiniMaxH3DenoiseStep, MiniMaxH3TextEncoderStep, MiniMaxH3AutoKeyframeVaeEncoderStep, MiniMaxH3DecodeStep). El codificador de texto es un Qwen3-VL (Qwen3VLForConditionalGeneration) con procesador y tokenizador propios, lo que aporta comprensión multimodal de imagen y texto.

El sufijo "hybrid-dmd-turbo" indica que el modelo ha sido destilado mediante DMD (Distribution Matching Distillation) para reducir el número de pasos de muestreo, y "turbo" apunta a un modo de inferencia rápida. El código incluye además un mecanismo ClipProj (proyección lineal con normalización y posible MLP) que adapta las representaciones del codificador de texto al espacio del modelo de difusión, con pesos específicos para variantes de 4B y 8B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) según las etiquetas del modelo.
- Generación de vídeo a partir de imagen (image-to-video), pipeline declarado principal.
- Generación de audio-vídeo conjunto, gracias al autoencoder de audio incluido.
- Condicionamiento multimodal mediante Qwen3-VL, que permite usar imágenes y texto como entrada.
- Inferencia acelerada con destilación DMD y modo turbo, orientada a pocos pasos de muestreo.
- Soporte de cuantización Int8 y NF4 para reducir requisitos de memoria.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Generación de clips publicitarios a partir de una imagen de producto: el pipeline image-to-video permite animar una fotografía fija con movimiento coherente, adecuado para prototipos rápidos de campañas.
- Creación de vídeo con audio sincronizado para redes sociales: la variante audio-vídeo permite producir piezas cortas con banda sonora generada, útil para contenido de formato corto.
- Previsualización de storyboards en producción audiovisual: a partir de fotogramas clave se generan animaciones de referencia para validar decisiones de dirección antes del rodaje.
- Generación de material didáctico animado: convertir diagramas o ilustraciones estáticas en vídeos explicativos breves para cursos y tutoriales.
- Prototipado de videojuegos: generar animaciones de introducción o cinemáticas preliminares a partir de arte conceptual, reduciendo el coste de iteración.
- Investigación en difusión de vídeo: el modelo sirve como base para estudiar destilación DMD, cuantización y pipelines modulares en generación audiovisual.
- Experimentación con codificadores de lenguaje grandes en difusión: permite evaluar el impacto de Qwen3-VL de 4B, 8B o 32B en la calidad de la generación condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 20.111 millones de parámetros, en bf16 se requieren aproximadamente 40 GB solo para los pesos del modelo de difusión, a los que se suman los autoencoders y el codificador de texto.
- El codificador de texto Qwen3-VL de 32B en NF4 añade varios GB adicionales; las variantes de 4B y 8B reducen considerablemente ese requisito.
- GPU recomendadas: A100 80 GB o H100 para la configuración completa en bf16; RTX 4090 (24 GB) solo viable con cuantización agresiva y offloading.
- El código de ejemplo incluye apply_group_offloading y gestión de memoria (expandable_segments, liberación de heap con ctypes), lo que indica que el modelo está pensado para ejecutarse con offloading en GPUs de menor capacidad.
- Opciones de despliegue: diffusers con pipelines modulares MiniMax H3; el ejemplo usa Gradio y soporta Hugging Face Spaces con GPU Zero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sulphur-3-hybrid-dmd-turbo-fl2va | 20.111 M | no disponible | no disponible | Hugging Face (diffusers) |
| MiniMax-H3-Pruned (base) | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax H3 (original) | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de emplearlo en producción.
- La etiqueta "not-for-all-audiences" indica contenido potencialmente sensible; no es adecuado para aplicaciones dirigidas a público general sin filtrado previo.
- El modelo es un fine-tune de un modelo podado, lo que puede implicar pérdida de calidad frente al MiniMax H3 original.
- Riesgo de alucinación visual y de artefactos en vídeo, habitual en modelos de difusión de vídeo, especialmente en escenas complejas o movimientos rápidos.
- No hay información sobre sesgos, idiomas soportados ni cobertura multilingüe.
- El repositorio es grande (120,7 GB) y requiere planificación de almacenamiento y ancho de banda.
- El código de ejemplo depende de versiones concretas de diffusers con pipelines modulares MiniMax H3, lo que puede limitar la compatibilidad con versiones estables.
- No se documentan garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-hybrid-dmd-turbo-fl2va
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Codificador de texto (32B NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificador de texto alternativo 8B: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador de texto alternativo 4B: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Pesos ClipProj: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
