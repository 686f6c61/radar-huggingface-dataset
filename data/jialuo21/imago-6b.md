# Jialuo21/Imago-6B

## Resumen

Imago-6B es un transformer DiT (Diffusion Transformer) para generación de imágenes texto-a-imagen, desarrollado por Jialuo Li, Chieh-Yun Chen, Jiannan Huang, Min Shi, Fengzhe Zhou y Humphrey Shi (grupo SHI-Labs), y publicado bajo el identificador Jialuo21/Imago-6B en Hugging Face. Se trata de un ajuste fino completo (full-parameter) mediante aprendizaje por refuerzo (RL) sobre el modelo base Tongyi-MAI/Z-Image, con el objetivo de mejorar la generación visual composicional: la capacidad de respetar relaciones espaciales, atributos y múltiples objetos presentes en un prompt.

El modelo resuelve un problema concreto de los generadores texto-a-imagen: la dificultad para componer escenas complejas con varios elementos y restricciones relacionales. Para ello aplica un post-entrenamiento con RL usando una recompensa basada en ProbScore de Qwen3.5-9B en modo zero-shot, con un currículo de dos etapas (Imago-Short seguido de Imago-Long) y el algoritmo DiffusionNFT con Tree Sampling, DAVE y NormReg.

Con 6.154.908.736 parámetros y un repositorio de 25,9 GB, Imago-6B se distribuye como pesos del transformer DiT en formato safetensors más config.json, y debe cargarse dentro del pipeline ZImagePipeline del modelo base. Es relevante ahora porque demuestra que el RL sobre modelos de difusión puede mejorar de forma medible la fidelidad composicional sin cambiar la arquitectura ni el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), ajuste fino completo sobre Tongyi-MAI/Z-Image |
| Parametros totales | 6.154.908.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors) + config.json |
| Libreria | diffusers |
| Pipeline | text-to-image (ZImagePipeline) |
| Modelo base | Tongyi-MAI/Z-Image |
| Tamano del repositorio | 25,9 GB |
| Fecha de creacion | 2026-09-22 |
| Ultima actualizacion | 2026-12-11 |
| Descargas | 190 |

## Arquitectura y entrenamiento

Imago-6B es un transformer de difusión (DiT) de 6.154.908.736 parámetros inicializado desde Tongyi-MAI/Z-Image y sometido a un post-entrenamiento RL de parámetros completos. No se modifica la arquitectura base: el repositorio contiene únicamente los pesos del transformer DiT (config.json y diffusion_pytorch_model.safetensors), que se cargan en el ZImagePipeline del modelo original junto con el resto de componentes del base.

El entrenamiento sigue una receta de RL con recompensa zero-shot basada en ProbScore de Qwen3.5-9B y un currículo de dos etapas secuenciales: primero Imago-Short y después Imago-Long. El algoritmo es DiffusionNFT con Tree Sampling, DAVE y NormReg, sin CFG y sin penalización KL. Los hiperparámetros reportados son: learning rate 8e-6, 500 pasos sobre Imago-Short seguidos de 500 pasos sobre Imago-Long, Tree Sampling con t en [0.5, 1.0], DAVE en el bloque 24/30 y NormReg con beta=0.10. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de imágenes texto-a-imagen de alta resolución (ejemplo de uso a 1024x1024, con soporte de relaciones de aspecto desde 21:9 hasta 9:21 según las comparativas cualitativas).
- Generación composicional mejorada: relaciones espaciales, atributos de objetos y escenas con múltiples elementos, evaluada en T2I-CompBench, SpatialGenEval y T2I-CoReBench.
- Fidelidad a prompts largos y detallados, evaluada en LongBench-T2I y LPD-Bench.
- Generación en diversos estilos artísticos, según las comparativas cualitativas con el modelo base.
- Control mediante semilla (generator) y parámetros de muestreo (num_inference_steps, guidance_scale).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Ilustración editorial y conceptual: el modelo puede generar escenas complejas con varios objetos y relaciones espaciales bien definidas, adecuado para briefs detallados donde la composición importa tanto como el estilo.
- Generación de imágenes para marketing y publicidad: permite producir variantes de una escena manteniendo la estructura composicional solicitada, con control de semilla para reproducibilidad y relaciones de aspecto panorámicas o verticales.
- Diseño de personajes y entornos para videojuegos: la mejora en composición espacial (SpatialGenEval 83,0 frente a 77,9 del base) facilita generar escenas coherentes con descripciones de layout.
- Creación de material para storyboards y cómics: el soporte de formatos extremos (21:9 a 9:21) y la fidelidad a prompts largos lo hacen útil para viñetas y planos secuencia.
- Prototipado rápido de concept art: al cargarse en diffusers con ZImagePipeline, se integra en scripts Python para generar lotes de conceptos en pipelines de diseño iterativo.
- Investigación en RL para modelos generativos: sirve como referencia reproducible (código de entrenamiento y de evaluación publicados) para estudiar DiffusionNFT, Tree Sampling y recompensas basadas en modelos de lenguaje.
- Generación de datasets sintéticos de imágenes: útil para aumentar datos de entrenamiento en tareas de visión por computador donde se necesita control composicional fino.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados con Kimi-K2.6 Judge:

| Modelo | Mean | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-6B | 85,3 | 4,14 | 88,8 | 83,0 | 94,5 | 93,6 | 82,4 | 3,61 | 23,0 |
| Z-Image (Base) | 81,2 | 3,98 | 85,7 | 77,9 | 90,8 | 91,1 | 78,0 | 3,26 | 22,4 |

Imago-6B supera al modelo base en todas las métricas reportadas, con una mejora media de 4,1 puntos. Las mayores ganancias se observan en SpatialGenEval (+5,1), T2I-CoReBench (+3,7) y LongBench-T2I (+0,35). No se proporcionan resultados frente a otros modelos de la categoría distintos del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la información disponible. Con 6.154.908.736 parámetros en bfloat16, los pesos del transformer ocupan aproximadamente 12,3 GB; el pipeline completo requiere además los componentes del modelo base (VAE y codificador de texto), por lo que el consumo total será superior.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, una GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100) es un punto de partida razonable, aunque no está confirmado por el autor.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: diffusers con ZImagePipeline (único método documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles. El ejemplo de uso emplea 50 pasos de inferencia y guidance_scale 4.0 a 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Mean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-6B | 6.154.908.736 | no aplica | 85,3 | no disponible | Hugging Face (diffusers) |
| Z-Image (Base) | no disponible | no aplica | 81,2 | no disponible | Hugging Face (Tongyi-MAI) |
| Otros modelos texto-a-imagen de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base Z-Image. No se han publicado en la información disponible comparativas con otros generadores texto-a-imagen de tamaño o categoría similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste fino de Z-Image, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir elementos no solicitados o interpretar incorrectamente relaciones complejas, aunque el RL busca reducir estos fallos.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud máxima de prompt; la información disponible no permite confirmar el comportamiento multilingüe.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial. Es imprescindible verificar la licencia del modelo base Tongyi-MAI/Z-Image antes de desplegarlo en producción.
- Dependencia del modelo base: el repositorio solo contiene los pesos del transformer; requiere descargar el pipeline completo de Z-Image, lo que incrementa el espacio en disco y la complejidad del despliegue.
- Madurez: con 190 descargas, 0 likes y una fecha de creación reciente (2026-09-22), el modelo tiene poca validación por parte de la comunidad.
- Sin cuantizaciones publicadas: no se documentan versiones GGUF, FP8 ni INT8, lo que limita el despliegue en hardware con poca VRAM.
- Evaluación: los benchmarks reportados usan un juez automático (Kimi-K2.6) y provienen del propio autor; conviene tratarlos con cautela hasta que existan evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jialuo21/Imago-6B
- Paper (arXiv:2612.16496): https://arxiv.org/abs/2612.16496
- Página del proyecto: https://jialuo-li.github.io/Imago-Web/
- Código de entrenamiento: https://github.com/SHI-Labs/Imago
- Infraestructura de evaluación (ImgEval): https://github.com/SHI-Labs/ImgEval
- Colección en Hugging Face: https://huggingface.co/collections/shi-labs/imago
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
