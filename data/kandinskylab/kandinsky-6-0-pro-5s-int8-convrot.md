# kandinskylab/Kandinsky-6.0-Pro-5s-INT8-ConvRot

## Resumen

Kandinsky-6.0-Pro-5s-INT8-ConvRot es una versión cuantizada a 8 bits del modelo de generación de vídeo Kandinsky 6.0 Pro, desarrollado por el laboratorio kandinskylab. A diferencia de las entregas anteriores de la familia Kandinsky, esta versión Pro incorpora generación conjunta de vídeo y audio a partir de texto o de una imagen de referencia, con una duración objetivo de 5 segundos por clip. El modelo base del que deriva es kandinskylab/Kandinsky-6.0-Pro-5s-Diffusers, y esta variante aplica una cuantización INT8 con una técnica denominada ConvRot, orientada a reducir el peso en memoria y acelerar la inferencia sin reentrenar el modelo.

El checkpoint contiene 30.142.873.192 parámetros (aproximadamente 30,1 mil millones) y el repositorio ocupa 64,6 GB, lo que refleja el ahorro respecto a los pesos en precisión nativa del modelo base. La arquitectura subyacente es de tipo difusión (diffusers), publicada bajo licencia MIT, lo que la hace atractiva para uso comercial. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha reside en que combina tres factores poco habituales en un mismo paquete: generación de vídeo con audio sincronizado, un tamaño de 30B gestionable mediante cuantización INT8 y una licencia permisiva. Para equipos que evalúan modelos de vídeo open source, esta variante permite desplegar el modelo Pro en hardware más modesto que el requerido por los pesos completos, a costa de una posible pérdida de calidad que no está documentada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (diffusers), variante Pro de la familia Kandinsky 6.0 |
| Parametros totales | 30.142.873.192 (~30,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (técnica ConvRot); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pytorch, diffusers) |
| Duracion de clip | 5 segundos |
| Modalidades de entrada | Texto (text-to-video), imagen (image-to-video) |
| Modalidades de salida | Vídeo con audio generado |
| Tamano del repo | 64,6 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo se distribuye a través de la librería diffusers, lo que indica una arquitectura de difusión para la generación de vídeo. La variante Pro añade generación de audio conjunta con el vídeo, una capacidad que en la familia Kandinsky se ha ido incorporando de forma progresiva. El checkpoint cuantizado aplica INT8 con ConvRot, una técnica de cuantización post-entrenamiento que transforma las convoluciones (o capas equivalentes) para reducir el error de cuantización; no se dispone de detalles técnicos del método en la información proporcionada.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La información pública del repositorio se limita a metadatos y a la referencia al paper arXiv:2610.05608, que presumiblemente describe el modelo base o el método de cuantización, pero cuyo contenido no está incluido en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con clips de 5 segundos.
- Generación de vídeo a partir de una imagen de referencia (image-to-video).
- Generación de audio asociado al vídeo, según la etiqueta audio-generation del repositorio.
- Cuantización INT8 que reduce el peso en memoria respecto al modelo base.
- Integración con el ecosistema diffusers y PyTorch.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modo de pensamiento (thinking).
- No se documentan capacidades de visión general más allá de la imagen de referencia para image-to-video.

## Casos de uso

- Prototipado rápido de vídeo publicitario: generar clips de 5 segundos con audio a partir de un brief textual para validar conceptos creativos antes de producir con herramientas profesionales; la cuantización INT8 permite iterar en una sola GPU.
- Animación de imágenes fijas para redes sociales: usar image-to-video para dar movimiento y audio a fotografías de producto o ilustraciones, aprovechando la licencia MIT para uso comercial.
- Generación de material de previsualización en pipelines de postproducción: producir clips de referencia con audio sincronizado para que el equipo de montaje valide ritmo y duración antes del render final.
- Creación de contenido educativo breve: generar secuencias de 5 segundos con narración o ambiente sonoro para ilustrar conceptos en cursos online, integrándolo en un flujo automatizado con diffusers.
- Investigación en generación multimodal vídeo-audio: servir como checkpoint de referencia cuantizado para comparar calidad frente al modelo base en experimentos académicos, dado su menor requisito de memoria.
- Despliegue en infraestructura con VRAM limitada: al estar cuantizado a INT8, permite ejecutar un modelo de 30B en GPUs que no admitirían los pesos completos, facilitando demos internas y entornos de staging.
- Generación de loops cortos para instalaciones o pantallas digitales: clips de 5 segundos con audio que se pueden concatenar o repetir en señalización digital, con licencia MIT que evita restricciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,1 B de parámetros en INT8, el peso de los pesos ronda los 30 GB; hay que sumar memoria para activaciones, latentes de vídeo y audio, por lo que se estima un mínimo práctico de 40-48 GB de VRAM (estimación, no dato oficial).
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para inferencia cómoda; en GPUs de 24 GB no cabe sin técnicas adicionales de offloading.
- ¿Cabe en GPU de consumo? No de forma directa en RTX 4090 (24 GB) sin offloading a CPU o cuantización adicional; podría intentarse con diffusers y offload secuencial, con latencia muy alta.
- Opciones de despliegue: diffusers con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM, no a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kandinsky-6.0-Pro-5s-INT8-ConvRot | ~30,1 B | Clips de 5 s, texto/imagen a vídeo con audio | MIT | Gated en Hugging Face |
| Kandinsky-6.0-Pro-5s-Diffusers (base) | ~30,1 B (precision nativa) | Clips de 5 s, texto/imagen a vídeo con audio | MIT | Gated en Hugging Face |
| Otras variantes Kandinsky de la familia | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Al ser una cuantización INT8 post-entrenamiento, es previsible una degradación de calidad frente al modelo base; no se documenta la magnitud de esa pérdida.
- Duración fija de 5 segundos por clip: no apto para vídeos largos sin concatenación externa.
- No se documentan los idiomas soportados para los prompts; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión: coherencia temporal limitada, deformaciones en manos y objetos, y desincronización entre audio y vídeo.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos presentes en los datos de entrenamiento del modelo base.
- Licencia MIT permite uso comercial, pero el acceso es gated: es necesario aceptar las condiciones en Hugging Face, que pueden incluir restricciones adicionales de uso aceptable.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.
- No se documenta soporte para motores de inferencia de alto rendimiento orientados a difusión (por ejemplo, TensorRT); el despliegue estándar es diffusers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-5s-INT8-ConvRot
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-5s-Diffusers
- Paper referenciado: https://arxiv.org/abs/2610.05608
- Repositorio de diffusers: https://github.com/huggingface/diffusers
