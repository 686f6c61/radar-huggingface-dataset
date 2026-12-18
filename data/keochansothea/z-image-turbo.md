# keochansothea/Z-Image-Turbo

## Resumen

Z-Image-Turbo es un modelo de generacion de imagenes texto-a-imagen de 6.154.908.736 parametros (aproximadamente 6,15 mil millones) desarrollado dentro del proyecto Z-Image (造相) del equipo Tongyi-MAI. Se trata de una version destilada del modelo base Z-Image, disenada para reducir el numero de evaluaciones de funcion (NFE) a 8 pasos, lo que permite inferencia en menos de un segundo en GPU de clase empresarial como la H800 y encajar en dispositivos de consumo con 16 GB de VRAM.

La arquitectura emplea un Diffusion Transformer de flujo unico (Single-Stream Diffusion Transformer), segun indica la propia model card. El modelo esta orientado a generacion fotorrealista, renderizado de texto bilingue (ingles y chino) y adherencia robusta a instrucciones. La ficha corresponde a un repositorio espejo publicado por el usuario keochansothea bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de 32,9 GB.

Su relevancia actual radica en que combina un tamano moderado (6B) con una latencia muy baja (8 pasos de muestreo), lo que lo posiciona como alternativa practica a modelos de difusion de mayor coste computacional para despliegues en produccion y entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo unico (Single-Stream Diffusion Transformer) |
| Parametros totales | 6.154.908.736 (aproximadamente 6,15B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles); la model card menciona renderizado de texto bilingue ingles-chino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers, pipeline ZImagePipeline) |

## Arquitectura y entrenamiento

Z-Image-Turbo se basa en un Diffusion Transformer de flujo unico, una variante de arquitectura transformer aplicada a difusion en la que las distintas modalidades (texto e imagen) se procesan en un unico flujo en lugar de en ramas separadas. La model card no detalla el numero de capas, dimensiones de atencion ni el esquema exacto de condicionamiento textual.

En cuanto al entrenamiento, la tabla del model zoo indica que Z-Image-Turbo ha pasado por tres fases: pre-entrenamiento, SFT (supervised fine-tuning) y RL (reinforcement learning), a diferencia de Z-Image (pre-entrenamiento y SFT) y Z-Image-Omni-Base (solo pre-entrenamiento). El modelo se destila para operar con 8 NFE y sin CFG (classifier-free guidance), lo que explica su baja latencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RL.

## Capacidades

- Generacion de imagenes texto-a-imagen fotorrealistas.
- Renderizado de texto en imagenes en ingles y chino (bilingue).
- Adherencia robusta a instrucciones (instruction adherence).
- Inferencia en 8 pasos (NFE) sin classifier-free guidance, lo que reduce el coste computacional.
- Generacion en menos de un segundo en GPU H800.
- No se documentan capacidades de edicion de imagen en esta variante (la edicion corresponde a Z-Image-Edit).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo texto-a-imagen).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion rapida de imagenes para prototipado de producto: con 8 NFE y latencia sub-segundo en H800, el modelo permite iterar sobre variaciones visuales en ciclos de diseno casi interactivos.
- Creacion de material grafico con texto integrado en ingles o chino: el renderizado bilingue lo hace adecuado para banners, carteles y mockups que requieren tipografia legible dentro de la imagen.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM, puede ejecutarse en equipos con RTX 4090 o similares para generacion local sin depender de la nube.
- Generacion de imagenes fotorrealistas para catalogos y comercio electronico: la orientacion a fotorrealismo permite producir imagenes de producto y escenas realistas a bajo coste por imagen.
- Pipelines de aumento de datos sinteticos: la baja latencia facilita generar grandes volumenes de imagenes etiquetadas por prompt para entrenar o evaluar otros modelos.
- Servicios de generacion de imagenes bajo demanda: el bajo numero de pasos reduce el coste por peticion en entornos de produccion con alta concurrencia.
- Integracion en aplicaciones creativas mediante la libreria diffusers y el pipeline ZImagePipeline, lo que simplifica la incorporacion en flujos Python existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Z-Image-Turbo iguala o supera a competidores lideres con solo 8 NFE, pero no incluye tablas con metricas concretas (FID, CLIP score, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que cabe en dispositivos de consumo con 16 GB de VRAM. El repositorio ocupa 32,9 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) que requeririan cuantizacion o descarga selectiva para ajustarse a 16 GB.
- GPU recomendadas: H800 para el rendimiento sub-segundo declarado; GPU de consumo con 16 GB o mas (por ejemplo, RTX 4090) segun la propia model card.
- Cabe en GPU de consumo: si, en GPU con al menos 16 GB de VRAM.
- Opciones de despliegue: libreria diffusers con el pipeline ZImagePipeline; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican o no estan disponibles para este modelo).
- Latencia y throughput estimados: latencia sub-segundo en H800 con 8 NFE; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables (por ejemplo, otros modelos texto-a-imagen de ~6B). La unica comparativa interna disponible es entre las variantes de la propia familia Z-Image:

| Modelo | Parametros | Pasos (NFE) | CFG | Tarea | Calidad visual | Diversidad | Fine-tuning |
|---|---|---|---|---|---|---|---|
| Z-Image-Omni-Base | 6B (familia) | 50 | Si | Generacion / edicion | Media | Alta | Facil |
| Z-Image | 6B (familia) | 50 | Si | Generacion | Alta | Media | Facil |
| Z-Image-Turbo | 6B (familia) | 8 | No | Generacion | Muy alta | Baja | No aplica |
| Z-Image-Edit | 6B (familia) | 50 | Si | Edicion | Alta | Media | Facil |

## Limitaciones y advertencias

- Diversidad baja: la propia tabla del model zoo califica la diversidad de Z-Image-Turbo como "Low", frente a "Medium" o "High" en las otras variantes.
- No apta para fine-tuning segun la model card (columna Fine-Tunability marcada como "N/A").
- Sin classifier-free guidance (CFG desactivado), lo que limita el control fino mediante prompting negativo.
- El renderizado de texto se declara bilingue (ingles y chino), pero el campo de idiomas del repositorio solo lista "en"; no hay garantia documentada de otros idiomas.
- La ficha corresponde a un repositorio espejo de terceros (keochansothea) con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial Tongyi-MAI/Z-Image-Turbo.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y aviso de licencia.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo generativo de imagenes, existe riesgo de contenido no fiel al prompt o de representaciones sesgadas segun los datos de entrenamiento, no detallados.
- El tamano del repositorio (32,9 GB) puede suponer un coste de almacenamiento y descarga considerable.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/keochansothea/Z-Image-Turbo
- Repositorio oficial en Hugging Face: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio GitHub: https://github.com/Tongyi-MAI/Z-Image
- Blog oficial: https://tongyi-mai.github.io/Z-Image-blog/
- Demo online (Hugging Face Space): https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo movil (Hugging Face Space): https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- Modelo en ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Demo en ModelScope: https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=469191&modelType=Checkpoint&sdVersion=Z_IMAGE_TURBO&modelUrl=modelscope%3A%2F%2FTongyi-MAI%2FZ-Image-Turbo%3Frevision%3Dmaster
- Galeria de arte (PDF): assets/Z-Image-Gallery.pdf
- Galeria web: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
- Paper (arXiv 2511.22699): https://arxiv.org/abs/2511.22699
- Papers adicionales referenciados en los tags: arXiv 2511.22677 y arXiv 2511.13649
