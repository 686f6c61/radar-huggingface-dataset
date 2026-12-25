# DewTechAI/Cosmos3-Super-Image2Video

## Resumen

Cosmos3-Super-Image2Video es una variante postentrenada del modelo base Cosmos3-Super de NVIDIA, especializada en la generación de vídeo a partir de una imagen y una instrucción de texto (image-to-video). Pertenece a la plataforma Cosmos de modelos del mundo (world foundation models) orientada a Physical AI: robótica, conducción autónoma y entornos industriales o de fábrica a gran escala. El repositorio en Hugging Face pertenece a la cuenta DewTechAI y replica la model card de NVIDIA.

El modelo emplea una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una autorregresiva para generar tokens discretos y una de difusión para generación multimodal continua. Con 64.000 millones de parámetros, la variante Super es el checkpoint grande de la familia. El modelo acepta entradas multimodales (texto, imagen, vídeo con o sin audio y trayectorias de acción) y genera vídeo MP4 con audio AAC opcional, además de imagen, acción y texto, lo que lo convierte en una pieza central para simulación y aprendizaje de políticas encarnadas.

Su relevancia actual radica en que unifica comprensión y generación multimodal en un único marco y se publica con cargadores y librerías específicas (cosmos, vllm-omni, sglang-diffusion, diffusers) bajo la licencia OpenMDW 1.1, que permite uso comercial y no comercial. La ventana de texto de entrada es de 4096 tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, Mixture-of-Transformers (MoT): una torre autorregresiva y una torre de difusión |
| Parametros totales | 64B |
| Parametros activos | No aplica (MoT, no MoE convencional) |
| Longitud de contexto | 4096 tokens de texto; hasta 5 fotogramas para vídeo de entrada; audio de entrada hasta 0,5 s; acción de 16 a 400 fotogramas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (uso comercial y no comercial) |
| Formato de pesos | Safetensors (repositorio de 130,6 GB) |

## Arquitectura y entrenamiento

Cosmos3-Super-Image2Video se apoya en el modelo base Cosmos3-Super, un modelo fundacional omni-modal construido sobre una arquitectura Mixture-of-Transformers (MoT). Esta consta de dos torres: una torre transformer autorregresiva que genera tokens discretos mediante decodificación estándar de siguiente token, y una torre transformer de difusión que sintetiza modalidades continuas (imagen, vídeo, audio y acción) mediante denoising iterativo. Así, cada modalidad usa el mecanismo de generación que le resulta más adecuado dentro de un mismo marco unificado.

El checkpoint Image2Video es una versión postentrenada del base que, dada una imagen y una instrucción de texto, produce secuencias de vídeo temporalmente coherentes y consistentes con el contenido visual de entrada. Acepta también vídeo (con o sin audio muxado), audio y trayectorias de acción con dimensionalidades específicas por embodiment (movimiento de cámara 9D, vehículo autónomo 9D, movimiento egocéntrico 57D, Franka Panda simple 10D, doble Franka Panda 20D, Agibot 29D, UR 10D, Google Robot 10D, WidowX 250 10D, UMI 9D). No se dispone de información detallada sobre el número de tokens de entrenamiento, composición del dataset ni presencia de RLHF o DPO.

## Capacidades

- Generación de vídeo image-to-video: produce un MP4 con resolución, tasa de fotogramas y duración especificadas en la entrada.
- Generación multimodal: imagen (JPG), vídeo (MP4), audio (flujo AAC muxado en el MP4), acción (lista 1D en JSON) y texto.
- Acepta entradas de texto, imagen (jpg, png, jpeg, webp), vídeo (mp4) y trayectorias de acción (json) con dimensionalidad dependiente del embodiment.
- Resoluciones soportadas: 256p, 480p y 720p, con relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16.
- Audio de entrada: estéreo a 48 kHz, máximo 0,5 s, muxado en MP4.
- Entrada de vídeo: máximo 5 fotogramas.
- Compatibilidad con cargadores y servidores de inferencia: vllm-omni, sglang, sglang-diffusion y diffusers.
- Diseñado para Physical AI: robótica, conducción autónoma y entornos smart space o industriales.

## Casos de uso

- Simulación de maniobras en conducción autónoma: partiendo de una imagen de la escena y una trayectoria de vehículo en formato 9D, el modelo genera vídeo coherente con la maniobra, útil para entrenar o evaluar políticas.
- Cinemática de robot manipulador: con trayectorias de acción de Franka Panda (10D o 20D) el modelo sintetiza rollouts visuales de la tarea, que sirven para aumentar datos de entrenamiento en robótica de manipulación.
- Generación de datos sintéticos para entrenamiento de visión en robótica: ante una imagen de escena industrial, produce variantes en vídeo con condiciones 256p/480p/720p para robustecer modelos de percepción.
- Prototipado de entornos "smart space" de fábrica: se parte de una captura y se piden secuencias con eventos o movimientos específicos para validar diseños de layout y operaciones antes de construir un gemelo digital.
- Aprendizaje por imitación en robótica egocéntrica: con trayectorias de movimiento egocéntrico (57D), el modelo genera demostraciones animadas que alimentan políticas de visión-lenguaje-acción.
- Creación de clips de producto o contenidos publicitarios: con una imagen inicial y una instrucción textual, se generan vídeos MP4 con audio AAC para demos de producto en 720p.
- Investigación en modelos del mundo: usar el checkpoint para studiar coherencia temporal y condicionamiento físico en generación de vídeo bajo trayectorias de acción conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un white paper técnico de Cosmos3 (enlace en la sección Enlaces), pero no incluye métricas cuantitativas en la información proporcionada.

## Requisitos de hardware

- El repositorio de pesos ocupa 130,6 GB, lo que sugiere que la inferencia en precisión nativa requiere múltiples GPU de alta memoria (un único A100/H100 de 80 GB no es suficiente para alojar todos los pesos). No se dispone de datos oficiales de VRAM por cuantización.
- GPU recomendadas: NVIDIA H100/A100 de 80 GB en configuración multi-GPU, o hardware equivalente que permita repartir 64B parámetros. No se especifican configuraciones oficiales.
- En consumer GPU (RTX 4090 24 GB) no cabe en precisión nativa; se requeriría cuantización agresiva, no documentada en la información disponible.
- Opciones de despliegue: vllm-omni, sglang y sglang-diffusion, además de diffusers como librería; tag de librería "cosmos".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Modalidades de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Super-Image2Video | 64B | Texto 4096 tokens; vídeo hasta 5 fotogramas; audio hasta 0,5 s | Vídeo, imagen, audio, acción, texto | OpenMDW 1.1 (comercial y no comercial) | Hugging Face (DewTechAI/Cosmos3-Super-Image2Video), referencia a colección NVIDIA Cosmos3 |
| Cosmos3-Super (base) | 64B | Similar al variante Image2Video | Vídeo, imagen, audio, acción, texto | OpenMDW 1.1 | Colección NVIDIA Cosmos3 en Hugging Face |
| Cosmos3 (otras variantes de la familia) | No disponible | No disponible | Multimodal (colección omni-modal) | OpenMDW 1.1 | Hugging Face |

No se dispone de información sobre otros modelos de image-to-video comparables (por ejemplo, otros world models open source) dentro de la información proporcionada.

## Limitaciones y advertencias

- Repositorio alojado por un tercero (DewTechAI) con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad y procedencia de los pesos frente a los repositorios oficiales de NVIDIA.
- No se han publicado tipos de cuantización soportados ni requisitos de VRAM oficiales, lo que dificulta planificar despliegues.
- La model card no ofrece datos sobre sesgos, alucinaciones o degradación en dominios fuera de Physical AI.
- Entrada de vídeo limitada a un máximo de 5 fotogramas y audio de entrada limitado a 0,5 s: restringe aplicaciones que requieran contexto audiovisual largo.
- Resoluciones de entrada limitadas a 256p/480p/720p con cinco relaciones de aspecto; no se admiten entradas en escala de grises.
- Aunque la licencia OpenMDW 1.1 permite uso comercial y no comercial, hay que revisar sus términos completos para obligaciones de atribución y redistribución.
- El modelo es sensible a la dimensionalidad de las trayectorias de acción: usar una embodiment no soportada producirá resultados inválidos. La lista de embodiments admitidas es cerrada (9D–57D según el caso).
- Idiomas soportados no disponibles en la información: no se garantiza calidad multilingüe de las instrucciones de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DewTechAI/Cosmos3-Super-Image2Video
- Colección Cosmos3 (NVIDIA): https://huggingface.co/collections/nvidia/cosmos3
- Colección de ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- White paper técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Página del proyecto: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Framework Cosmos: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
