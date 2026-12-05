# acvlab/ABot-World-0-5-5B-Iris-BiT

## Resumen

ABot-World 0.5 Iris-BiT es un modelo de mundo generativo desarrollado por el equipo ACVLab (AMAP-CVLab), orientado a la simulacion de interacciones fisicas mediante video. Se trata del profesor de difusion bidireccional (bidirectional diffusion teacher) del modelo Iris, construido sobre Wan-AI/Wan2.2-TI2V-5B como modelo base y afinado con el dataset ABot-World-Explorer-500h. El paquete publicado contiene unicamente los pesos del DiT (teacher.safetensors) y su configuracion, sin VAE, text encoder ni tokenizer.

El modelo se enmarca dentro de la familia ABot-World, que aborda la generacion de video condicionada por texto e imagen (ti2v) como sustrato para modelos de mundo: predice la evolucion de una escena a partir de acciones y condiciones fisicas. La innovacion central que declara la model card es la llamada Chain of Causation (CoC), donde el resultado fisico de una accion define las condiciones iniciales de la siguiente, lo que permite encadenar interacciones fisicas coherentes.

Con 5.500 millones de parametros y licencia Apache 2.0, el modelo esta pensado para investigadores que necesitan un componente de difusion bidireccional de alta calidad para destilacion o como base de un modelo de mundo interactivo, mas que como generador de video listo para produccion por si solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) bidireccional, derivado de Wan2.2-TI2V-5B |
| Parametros totales | 5,5 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (teacher.safetensors) + config.json |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) de 5.500 millones de parametros que hereda la arquitectura de Wan-AI/Wan2.2-TI2V-5B, un modelo de generacion de video texto-imagen-a-video. La variante Iris-BiT se entrena como profesor bidireccional: procesa la secuencia completa de frames de forma no causal, a diferencia de un modelo autorregresivo, lo que le permite capturar dependencias globales en la simulacion fisica. El paquete distribuido contiene solo los pesos del DiT y la configuracion, por lo que requiere componentes externos (VAE, text encoder, tokenizer) para inferencia completa.

El entrenamiento parte de los pesos de Wan2.2-TI2V-5B y se afina sobre el dataset acvlab/ABot-World-Explorer-500h, un corpus de aproximadamente 500 horas de video orientado a exploracion y modelado de mundo. La model card menciona el mecanismo Chain of Causation (CoC) como innovacion tecnica: el resultado fisico de una accion establece las condiciones iniciales de la accion siguiente, lo que permite generar cadenas de interacciones fisicamente consistentes. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por texto e imagen (pipeline ti2v).
- Simulacion de interacciones fisicas encadenadas mediante Chain of Causation.
- Modelado de mundo: prediccion de la evolucion de escenas a partir de acciones.
- Actua como profesor de difusion bidireccional para el modelo Iris, utilizable en destilacion.
- Soporte multilingue de prompts en chino e ingles.
- Capacidad de condicionamiento por imagen inicial (image-to-video).
- No incluye soporte de tool calling, function calling ni razonamiento multi-paso basado en texto.

## Casos de uso

- Investigacion en modelos de mundo: el modelo sirve como base para estudiar como un DiT bidireccional captura la causalidad fisica en secuencias de video, comparando su comportamiento con variantes autorregresivas.
- Destilacion de modelos de video: al ser el profesor de Iris, se puede usar para generar trayectorias de alta calidad que entrenen un estudiante mas eficiente para inferencia en produccion.
- Simulacion de escenas para robotica: generar videos de interacciones fisicas encadenadas permite crear datos sinteticos para entrenar politicas de manipulacion o navegacion.
- Prototipado de entornos interactivos: la capacidad CoC permite construir demostraciones donde cada accion modifica el estado fisico de la escena, util para videojuegos o simuladores.
- Generacion de video texto-a-video: partiendo de un prompt en chino o ingles y una imagen inicial, produce clips coherentes para previsualizacion creativa.
- Evaluacion de coherencia fisica: investigadores pueden usar el modelo como referencia para medir si otros generadores respetan leyes fisicas en cadenas de acciones.
- Aumento de datos para vision por computador: generar secuencias sinteticas de escenas fisicas para aumentar datasets de entrenamiento en tareas de percepcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.500 millones de parametros en precision fp16 se requieren aproximadamente 11 GB solo para pesos, mas memoria para activaciones y el VAE externo.
- GPU recomendadas: no especificadas por el autor; por tamano, una A100 40 GB o H100 son opciones seguras para inferencia en fp16 con lotes pequenos.
- GPU de consumo: una RTX 4090 (24 GB) podria alojar los pesos en fp16, aunque el margen para activaciones de video es ajustado; en cuantizacion de 8 bits cabria con mas holgura.
- Opciones de despliegue: no se documentan en la model card; al ser un DiT de difusion, requeriria un pipeline propio o adaptaciones de frameworks de difusion, no siendo compatible directamente con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ABot-World 0.5 Iris-BiT | 5,5 B | no disponible | Apache 2.0 | DiT bidireccional, profesor de mundo |
| Wan-AI/Wan2.2-TI2V-5B | 5 B (aprox.) | no disponible | no disponible en la informacion | Generacion de video ti2v |
| ABot-World 0.5B-LF | 0,5 B | no disponible | Apache 2.0 | Variante ligera de la familia ABot-World |

La comparativa con otros modelos de mundo de la misma categoria (por ejemplo, generadores de video condicionados por accion) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye VAE, text encoder ni tokenizer, por lo que no es utilizable de forma autonoma sin componentes adicionales.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion fisica: como modelo generativo, puede producir interacciones que violen leyes fisicas, especialmente en cadenas CoC largas.
- Idiomas limitados a chino e ingles; no se garantiza calidad en otros idiomas.
- No se especifican limites de longitud de contexto ni de duracion de video soportada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Wan2.2-TI2V-5B antes de uso comercial.
- Uso previsto principalmente como profesor para destilacion o investigacion; no esta optimizado para inferencia de baja latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris-BiT
- Variante Iris: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris
- Dataset 500H: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-500h
- Dataset 4D: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-4D
- Paper (arXiv): https://arxiv.org/abs/2612.05986
- Paper en Hugging Face: https://huggingface.co/papers/2612.05986
- Codigo: https://github.com/amap-cvlab/ABot-World
- Proyecto: https://amap-cvlab.github.io/ABot-World/
- ModelScope: https://modelscope.cn/models/amap_cvlab/ABot-World-0-5-5B-Iris-BiT
- Dataset en ModelScope: https://modelscope.cn/datasets/amap_cvlab/ABot-World-Explorer-500h
- Studio: https://abot-world.amap.com
