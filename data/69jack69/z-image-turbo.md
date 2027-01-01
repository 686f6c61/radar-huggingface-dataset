# 69Jack69/Z-Image-Turbo

## Resumen

Z-Image-Turbo es la variante destilada de la familia Z-Image (tambien conocida como ZaoXiang), un modelo fundacional de generacion de imagenes a partir de texto desarrollado por Tongyi-MAI (Alibaba). La ficha corresponde a una copia subida por el usuario 69Jack69 del checkpoint oficial `Tongyi-MAI/Z-Image-Turbo`, con 6.154.908.736 parametros (aproximadamente 6B) y licencia Apache 2.0.

El modelo emplea un Diffusion Transformer de flujo unico (single-stream DiT) y se distingue por su eficiencia: solo necesita 8 evaluaciones de funcion (NFEs) para generar una imagen, frente a las 50 de la version base Z-Image. Segun la model card, esto permite latencias inferiores al segundo en GPUs H800 y encaja en dispositivos de consumo con 16 GB de VRAM, todo ello manteniendo una calidad fotorealista y un buen rendimiento en renderizado de texto bilingue (ingles y chino).

Su relevancia actual radica en que combina una calidad competitiva con requisitos de hardware y coste de inferencia muy reducidos, lo que lo hace atractivo para despliegues en produccion donde la latencia y el coste por imagen son criticos, y tambien como base para ajuste fino por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo unico (single-stream DiT) |
| Parametros totales | 6.154.908.736 (~6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles y chino (renderizado de texto bilingue segun la model card); metadatos: en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers, pipeline `ZImagePipeline`) |

## Arquitectura y entrenamiento

Z-Image-Turbo se basa en un Diffusion Transformer de flujo unico, una arquitectura en la que las condiciones de texto y las representaciones de imagen se procesan en un unico flujo en lugar de mantener ramas separadas. Segun la tabla del model zoo de la model card, el checkpoint ha pasado por tres etapas: pre-entrenamiento, ajuste supervisado (SFT) y aprendizaje por refuerzo (RL), siendo la unica variante de la familia que incorpora la etapa de RL. El resultado es una version destilada que opera con 8 NFEs y sin CFG (CFG desactivado, a diferencia de Z-Image y Z-Image-Omni-Base, que usan 50 pasos y CFG activado).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni los metodos concretos de RL empleados. Si se indica que el modelo destaca en generacion fotorealista, renderizado de texto bilingue (ingles y chino) y adherencia a instrucciones. La contrapartida de la destilacion es una diversidad baja (marcada como "Low" en el model zoo) y una capacidad de ajuste fino no aplicable (N/A), en contraste con la version base Z-Image, que ofrece diversidad media y facilidad de fine-tuning.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con calidad fotorealista.
- Renderizado de texto bilingue: ingles y chino.
- Alta adherencia a instrucciones (instruction following) segun la model card.
- Inferencia muy rapida: 8 NFEs, con latencia inferior al segundo en GPU H800.
- No soporta CFG (Classifier-Free Guidance desactivado en esta variante).
- No es un modelo de edicion de imagenes: esa tarea corresponde a Z-Image-Edit.
- No dispone de tool calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues limitadas a ingles y chino en el renderizado de texto.

## Casos de uso

- Generacion de imagenes en produccion con requisitos de baja latencia: con solo 8 NFEs, el modelo permite servir peticiones de text-to-image en menos de un segundo en hardware enterprise (H800), lo que lo hace adecuado para APIs interactivas y aplicaciones en tiempo real.
- Creacion de contenido para marketing y redes sociales: la calidad fotorealista y la adherencia a instrucciones permiten generar imagenes de producto o escenas promocionales a partir de descripciones en lenguaje natural.
- Generacion de carteles y material grafico con texto en ingles o chino: el soporte de renderizado de texto bilingue es util para disenos que integran titulos o rotulos en ambos idiomas.
- Despliegue en equipos de consumo: al caber en 16 GB de VRAM, puede ejecutarse en GPUs de gama alta para consumidores, lo que facilita prototipado local y aplicaciones de escritorio.
- Generacion masiva de imagenes a bajo coste: la reduccion de pasos de difusion (8 frente a 50) disminuye el coste computacional por imagen, adecuado para pipelines de generacion por lotes.
- Iteracion rapida en diseno y concept art: la velocidad de inferencia permite explorar muchas variaciones de un prompt en poco tiempo, aunque la diversidad baja del modelo limita la variedad de resultados.
- Integracion en pipelines de diffusers: al estar disponible como safetensors con `ZImagePipeline`, se integra directamente en flujos existentes basados en la libreria diffusers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun la model card, el modelo cabe en dispositivos de consumo con 16 GB de VRAM. No se proporcionan cifras de VRAM para cuantizaciones especificas.
- GPU recomendadas: H800 (latencia inferior al segundo segun la model card); no se detallan otras GPU concretas.
- GPU de consumo: el modelo cabe en GPUs de consumo con 16 GB de VRAM o mas, segun la model card.
- Opciones de despliegue: libreria diffusers con el pipeline `ZImagePipeline` (formato safetensors). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: latencia inferior al segundo en H800 con 8 NFEs; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos (NFEs) | CFG | Tarea | Diversidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Z-Image-Turbo | ~6B | 8 | No | Generacion | Baja | Apache 2.0 | Hugging Face y ModelScope |
| Z-Image | ~6B | 50 | Si | Generacion | Media | Apache 2.0 | Hugging Face y ModelScope |
| Z-Image-Omni-Base | ~6B | 50 | Si | Generacion y edicion | Alta | Apache 2.0 | Pendiente de publicacion |
| Z-Image-Edit | ~6B | 50 | Si | Edicion | Media | Apache 2.0 | Pendiente de publicacion |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros desarrolladores (parametros, contexto, rendimiento o licencia).

## Limitaciones y advertencias

- Diversidad baja: el model zoo de la model card califica la diversidad de Z-Image-Turbo como "Low", consecuencia de la destilacion y del RL; variaciones de un mismo prompt tienden a ser similares.
- No apto para ajuste fino: la tabla indica "N/A" en fine-tunability para esta variante; para fine-tuning se recomienda Z-Image o Z-Image-Omni-Base.
- Sin CFG: el modelo no soporta Classifier-Free Guidance, lo que limita el control fino sobre la generacion y el uso de prompting negativo.
- Alcance linguistico limitado: el renderizado de texto solo cubre ingles y chino; no hay soporte documentado para otros idiomas.
- No es un modelo de edicion: las tareas de edicion de imagen requieren Z-Image-Edit.
- Riesgo de alucinacion visual y sesgos: no se documentan en la informacion disponible evaluaciones de sesgo ni tasas de error; como modelo generativo de imagenes, puede producir contenido inexacto o no deseado.
- Ficha no oficial: el checkpoint consultado es una copia subida por el usuario 69Jack69 (0 descargas, 0 likes, creado el 2027-01-01); para uso en produccion conviene verificar el checkpoint oficial de Tongyi-MAI.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del proyecto original y las politicas de contenido aplicables.
- Datos de entrenamiento no disponibles: no se detalla la composicion del dataset, lo que dificulta evaluar riesgos de sesgo o de contenido.

## Enlaces

- Checkpoint consultado: https://huggingface.co/69Jack69/Z-Image-Turbo
- Checkpoint oficial: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Demo online oficial: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo movil: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- Repositorio GitHub: https://github.com/Tongyi-MAI/Z-Image
- Sitio oficial: https://tongyi-mai.github.io/Z-Image-blog/
- ModelScope (modelo): https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- ModelScope (demo): https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=469191&modelType=Checkpoint&sdVersion=Z_IMAGE_TURBO&modelUrl=modelscope%3A%2F%2FTongyi-MAI%2FZ-Image-Turbo%3Frevision%3Dmaster
- Informe tecnico (arXiv): https://arxiv.org/abs/2511.22699
- Otros articulos referenciados en los tags: https://arxiv.org/abs/2511.22677 y https://arxiv.org/abs/2511.13649
- Galeria de arte (PDF): assets/Z-Image-Gallery.pdf
- Galeria web: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
