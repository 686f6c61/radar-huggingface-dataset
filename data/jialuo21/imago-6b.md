# Jialuo21/Imago-6B

## Resumen

Imago-6B es un modelo de generación de imágenes texto-a-imagen desarrollado por Jialuo21, consistente en un transformer DiT (Diffusion Transformer) afinado con aprendizaje por refuerzo sobre el modelo base Tongyi-MAI/Z-Image. Con 6.154.908.736 parámetros, el modelo se distribuye como pesos del transformer para integrarse en el pipeline `ZImagePipeline` de la librería diffusers. Su propuesta central es mejorar la fidelidad prompt-imagen y la composición espacial mediante post-entrenamiento con RL, sin recurrir a CFG ni a penalización KL durante ese proceso.

El modelo resulta relevante porque aplica una receta de RL de dos etapas con recompensas zero-shot (Qwen3.5-9B ProbScore) sobre un DiT de escala media, un enfoque poco común en modelos de difusión open source. Según la model card, supera a su base Z-Image en todos los benchmarks reportados, con una media de 85,3 frente a 81,2 bajo un juez Kimi-K2.6. El repositorio ocupa 25,9 GB y se publicó en septiembre de 2026, con actualización en noviembre del mismo año.

La información disponible es limitada en varios aspectos clave: no se especifica la licencia, no se detallan los idiomas soportados ni la longitud de contexto textual del codificador, y no hay datos sobre composición del dataset de entrenamiento más allá de la receta de RL. La ficha refleja únicamente lo publicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), afinado completo sobre Tongyi-MAI/Z-Image |
| Parametros totales | 6.154.908.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors` + `config.json`) |
| Tamano del repositorio | 25,9 GB |
| Pipeline | text-to-image (`ZImagePipeline`) |
| Libreria | diffusers |

## Arquitectura y entrenamiento

Imago-6B es un transformer de difusión (DiT) de 6,15 mil millones de parámetros que sustituye el transformer del pipeline Z-Image. No se trata de un modelo completo con codificador de texto y VAE propios: el repositorio contiene únicamente los pesos del DiT, y el uso requiere cargar el pipeline base `Tongyi-MAI/Z-Image` y reemplazar su transformer. La model card no detalla la profundidad, el número de bloques de atención ni la arquitectura interna del DiT más allá de referencias a bloques (se menciona el bloque 24/30 en la configuración de DAVE).

El entrenamiento consiste en un post-entrenamiento de RL con actualización de todos los parámetros, en dos etapas secuenciales: primero `Jialuo21/Imago-Short` y después `Jialuo21/Imago-Long`, con 500 pasos en cada una. La recompensa es un ProbScore zero-shot de Qwen3.5-9B. El algoritmo es DiffusionNFT con Tree Sampling (muestreo en el rango t de 0,5 a 1,0), DAVE (aplicado en el bloque 24 de 30) y NormReg con beta de 0,10, sin CFG y sin penalización KL. La tasa de aprendizaje es 8e-6. No se documentan el número de tokens de entrenamiento, la composición del dataset de imágenes ni si hubo etapas previas de preentrenamiento supervisado más allá del modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución configurable (el ejemplo de la model card usa 1024x1024).
- Soporte de relaciones de aspecto extremas, de 21:9 a 9:21, según las comparaciones cualitativas publicadas.
- Composición espacial mejorada respecto al base, medida en SpatialGenEval (83,0 frente a 77,9).
- Fidelidad prompt-imagen reforzada, medida en T2I-CompBench (4,14) y T2I-CoReBench (94,5).
- Generación de texto largo en imagen, evaluada en LongBench-T2I (3,61) y LPD-Bench (93,6).
- Estilos artísticos diversos, según las comparaciones cualitativas frente a Z-Image.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito: es un modelo puramente generativo de imagen.

## Casos de uso

- Generación de ilustraciones editoriales: el modelo maneja relaciones de aspecto desde 21:9 hasta 9:21, lo que permite producir cabeceras panorámicas y portadas verticales para revistas o webs sin recortes posteriores.
- Creación de arte conceptual para videojuegos: la mejora en composición espacial (SpatialGenEval 83,0) facilita generar escenas con múltiples objetos correctamente ubicados a partir de descripciones detalladas.
- Diseño de carteles con texto integrado: su rendimiento en LongBench-T2I y LPD-Bench indica capacidad para renderizar texto legible dentro de la imagen, útil en pósters, banners y mockups publicitarios.
- Prototipado rápido de assets para marketing: al integrarse en diffusers con `ZImagePipeline`, se puede desplegar en un servicio interno que genere variantes de una misma campaña con semillas controladas.
- Generación de fondos y texturas para pipelines 3D: las resoluciones configurables y el control de aspect ratio permiten producir panoramas equirectangulares o texturas base para entornos.
- Investigación en RL para modelos de difusión: la receta publicada (DiffusionNFT, Tree Sampling, DAVE, NormReg, sin CFG ni KL) sirve como referencia reproducible para experimentos de alineamiento de generadores visuales.
- Ilustración de contenido educativo: la fidelidad prompt-imagen medida en T2I-CompBench permite generar diagramas conceptuales y escenas explicativas con menor necesidad de reintentos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con juez Kimi-K2.6:

| Modelo | Media | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-6B | 85,3 | 4,14 | 88,8 | 83,0 | 94,5 | 93,6 | 82,4 | 3,61 | 23,0 |
| Z-Image (Base) | 81,2 | 3,98 | 85,7 | 77,9 | 90,8 | 91,1 | 78,0 | 3,26 | 22,4 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos fuera de su base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 suman aproximadamente 12,3 GB (6,15 mil millones de parámetros a 2 bytes), a lo que hay que añadir el codificador de texto, el VAE y las activaciones del pipeline Z-Image; en la práctica se requiere una GPU con al menos 24 GB para 1024x1024 con pasos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para uso individual; RTX 3090 como mínimo práctico en consumer.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con bfloat16; en GPUs de 16 GB requeriría cuantización u offloading, no documentados por el autor.
- Opciones de despliegue: diffusers con `ZImagePipeline` (ruta oficial documentada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en general no cubren pipelines de difusión de este tipo.
- Latencia y throughput: no disponibles. El ejemplo oficial usa 50 pasos de inferencia y guidance_scale de 4,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-6B | 6,15 B (DiT) | no disponible | Media 85,3 (juez Kimi-K2.6) | no disponible | Hugging Face, diffusers |
| Tongyi-MAI/Z-Image (base) | no disponible | no disponible | Media 81,2 (mismo juez) | no disponible | Hugging Face, diffusers |
| Otros modelos texto-a-imagen de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra su modelo base Z-Image, sobre el que mejora en las nueve métricas reportadas. No se dispone de datos para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base Tongyi-MAI/Z-Image antes de cualquier despliegue en producción.
- No se documentan sesgos demográficos, culturales ni estilísticos; al ser un modelo afinado por RL con una recompensa automática (Qwen3.5-9B ProbScore), puede heredar los sesgos del juez utilizado.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir elementos plausibles pero incorrectos en escenas con requisitos factuales estrictos (texto, anatomía, señalética).
- No se especifican los idiomas soportados en los prompts; el pipeline base Z-Image determina esta capacidad y no está documentada aquí.
- El repositorio contiene solo el transformer: no es un modelo autónomo y requiere descargar el pipeline base completo, lo que aumenta los requisitos de almacenamiento y VRAM.
- El entrenamiento de RL se limita a 1000 pasos totales sobre el base; no se documenta una evaluación de robustez ante prompts adversarios ni de degradación en dominios fuera de distribución.
- No hay información sobre latencia, throughput ni comportamiento en cuantización, lo que dificulta planificar un despliegue con restricciones de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jialuo21/Imago-6B
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Checkpoint intermedio de la etapa corta: https://huggingface.co/Jialuo21/Imago-Short
- Checkpoint intermedio de la etapa larga: https://huggingface.co/Jialuo21/Imago-Long
- Paper de referencia citado en la model card: "Imago: Maturing Visual Generation with RL" (no se proporciona URL en la información disponible)
