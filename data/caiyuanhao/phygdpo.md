# CaiYuanhao/PhyGDPO

## Resumen

PhyGDPO es un conjunto de modelos de generacion de video texto-a-video (T2V) desarrollado por CaiYuanhao, presentado en el articulo arXiv 2512.24551 y aceptado en ECCV 2026. El proyecto aplica un algoritmo de post-entrenamiento denominado Physics-Aware Groupwise Direct Preference Optimization (PhyGDPO) sobre los modelos base Wan2.1-T2V-1.3B y Wan2.1-T2V-14B de Wan-AI, con el objetivo de mejorar la consistencia fisica de los videos generados (trayectorias de objetos, contacto, gravedad, movimiento de cuerpos).

El repositorio incluye dos checkpoints T2V derivados de Wan2.1 (1.3B y 14B) y, ademas, adaptadores image-to-video para Wan2.2-Fast-TI2V-14B y LTX2.5-Fast-TI2V-22B. El modelo se distribuye bajo licencia Apache 2.0 (con excepcion del directorio LTX2.5, sujeto a la LTX-2.x Community License Agreement). El repositorio ocupa 259.5 GB, lo que refleja la inclusion de multiples variantes y pesos en formato safetensors compatibles con la libreria diffusers.

La relevancia actual reside en que la consistencia fisica es una de las principales debilidades de los modelos T2V: PhyGDPO propone una optimizacion por preferencias a nivel de grupo que penaliza explicitamente violaciones fisicas, y el autor publica comparativas cualitativas frente a OpenAI Sora 2 y Google Veo 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-video (base Wan2.1-T2V); detalles internos no disponibles |
| Parametros totales | 1.3B (variante Wan2.1-1.3B) y 14B (variante Wan2.1-14B); no disponible para los adaptadores TI2V |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (el directorio LTX2.5-Fast-TI2V-22B se rige por LTX-2.x Community License Agreement) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Los modelos se basan en la familia Wan2.1 de generacion de video texto-a-video, en concreto las variantes Wan2.1-T2V-1.3B y Wan2.1-T2V-14B. Sobre estos modelos base se aplica un post-entrenamiento con el algoritmo PhyGDPO, una variante de Direct Preference Optimization (DPO) que opera a nivel de grupo y que incorpora senales de fisica para penalizar videos fisicamente inconsistentes. El autor indica que el post-entrenamiento se realizo sobre conjuntos de datos publicos mediante una reimplementacion propia del algoritmo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas adicionales como RLHF, DPO clasico o decodificacion especulativa. El repositorio tambien incluye adaptadores para variantes image-to-video: Wan2.2-Fast-TI2V-14B (adaptadores step 8 para los expertos high-noise y low-noise de WAMU v3) y LTX2.5-Fast-TI2V-22B (adaptador audio-video step 22).

## Capacidades

- Generacion de video a partir de texto (text-to-video) en las variantes Wan2.1-1.3B y Wan2.1-14B.
- Generacion de video a partir de imagen (image-to-video) mediante los adaptadores Wan2.2-Fast-TI2V-14B y LTX2.5-Fast-TI2V-22B.
- Generacion audio-video en la variante LTX2.5-Fast-TI2V-22B.
- Mejora de consistencia fisica en las trayectorias y movimientos generados gracias al post-entrenamiento PhyGDPO.
- Soporte multilingue limitado al ingles (idioma declarado: en).
- No se dispone de informacion sobre soporte de tool calling, agentes, modo thinking ni otras capacidades conversacionales, al tratarse de un modelo generativo de video y no de un modelo de lenguaje.

## Casos de uso

- Generacion de clips deportivos fisicamente plausibles: el modelo puede producir secuencias de gimnasia, futbol o squash con trayectorias de balon y contacto corporal mas realistas, adecuado para prototipado de contenido deportivo o simulacion visual.
- Creacion de material audiovisual para publicidad y redes sociales: la variante 14B permite generar clips de mayor calidad a partir de descripciones textuales, y los adaptadores TI2V permiten animar imagenes fijas de producto.
- Animacion de storyboards: a partir de imagenes clave generadas por otros modelos, los adaptadores image-to-video producen transiciones animadas para previsualizacion de escenas.
- Investigacion en generacion de video: el modelo sirve como referencia reproducible para estudiar el efecto de la optimizacion por preferencias sobre la consistencia fisica en modelos de difusion.
- Simulacion de escenas fisicas para educacion: la mejora en gravedad y contacto permite generar demostraciones visuales de fenomenos fisicos basicos.
- Generacion de video con audio sincronizado: la variante LTX2.5-Fast-TI2V-22B permite producir clips con pista de audio asociada, util para prototipos de contenido multimedia.
- Evaluacion comparativa de modelos T2V: el repositorio publica comparativas cualitativas frente a Sora 2 y Veo 3.1, por lo que puede utilizarse como punto de referencia en estudios de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente comparativas cualitativas mediante GIFs frente a OpenAI Sora 2 y Google Veo 3.1, sin metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de difusion de video de 1.3B suele requerir del orden de 8-16 GB en cuantizacion, y uno de 14B del orden de 24-48 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Para la variante 14B y los adaptadores de 22B se preve el uso de GPU de datacenter (A100, H100) por el tamano del repositorio (259.5 GB) y el coste de inferencia tipico de modelos de difusion de video.
- Cabe en GPU consumer: no disponible; probablemente la variante 1.3B pueda ejecutarse en GPU consumer de gama alta, pero no hay confirmacion.
- Opciones de despliegue: la libreria declarada es diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyGDPO (Wan2.1-1.3B / 14B) | 1.3B / 14B | no disponible | comparativa cualitativa frente a Sora 2 y Veo 3.1 | Apache 2.0 (LTX2.5 bajo licencia propia) | Hugging Face |
| Wan2.1-T2V (modelo base) | 1.3B / 14B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OpenAI Sora 2 | no disponible | no disponible | referencia cualitativa en la model card | propietaria | API |
| Google Veo 3.1 | no disponible | no disponible | referencia cualitativa en la model card | propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir contenido fisicamente incoherente pese al post-entrenamiento PhyGDPO.
- Limitaciones de idioma: solo se declara soporte para ingles.
- Restricciones de licencia: el repositorio principal es Apache 2.0, pero el directorio LTX2.5-Fast-TI2V-22B esta sujeto a la LTX-2.x Community License Agreement (secciones 4 y Attachment A), con terminos especificos de transferencia y uso en la seccion 3.5. Es necesario revisar dicha licencia antes de un uso comercial de esa variante.
- Caveat de produccion: el repositorio ocupa 259.5 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables; ademas, no se publican benchmarks cuantitativos que permitan validar el rendimiento frente a alternativas.
- La model card no detalla el dataset de entrenamiento ni el proceso de filtrado, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/PhyGDPO
- Articulo arXiv: https://arxiv.org/abs/2512.24551
- Pagina del proyecto: https://caiyuanhao1998.github.io/project/PhyGDPO/
- Dataset: https://huggingface.co/datasets/CaiYuanhao/PhyGDPO
- Demo online: https://huggingface.co/spaces/CaiYuanhao/PhyGDPO-Wan
- Informe de Meta AI: https://ai.meta.com/research/publications/phygdpo-physics-aware-groupwise-direct-preference-optimization-for-physically-consistent-text-to-video-generation/
- Repositorio GitHub (Open-PhyGDPO, referenciado en las imagenes): https://github.com/caiyuanhao1998/Open-PhyGDPO
- Adaptadores Wan2.2-Fast-TI2V-14B: https://huggingface.co/CaiYuanhao/PhyGDPO/tree/main/Wan2.2-Fast-TI2V-14B_PhyGDPO
- Adaptadores LTX2.5-Fast-TI2V-22B: https://huggingface.co/CaiYuanhao/PhyGDPO/tree/main/LTX2.5-Fast-TI2V-22B
- Licencia LTX2.5: https://huggingface.co/CaiYuanhao/PhyGDPO/blob/main/LTX2.5-Fast-TI2V-22B/LICENSE
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Modelo base Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
