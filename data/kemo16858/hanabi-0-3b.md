# KEMO16858/Hanabi-0.3B

## Resumen

Hanabi-0.3B (nombre interno del componente de difusion: `HanabiDiT`) es un modelo de generacion texto-a-imagen de 256x256 pixeles desarrollado por el usuario KEMO16858 y publicado en Hugging Face bajo licencia Apache-2.0. Pertenece a la clase de modelos de aproximadamente 0,3B parametros (0,46B para el sistema de inferencia completo) y esta disenado como un paquete de inferencia portatil con un consumo de VRAM muy reducido: alrededor de 1,10 GB en `bfloat16`. El modelo trabaja exclusivamente con prompts en ingles.

El modelo cubre fotografia general, ilustracion y personajes anime estilo kemomimi (personajes con orejas de animal cuya tonalidad coincide con el del cabello), lo que sugiere un entrenamiento orientado a ese nicho estetico. La relevancia practica del modelo reside en su ligereza: cabe en GPUs de consumo y puede ejecutarse incluso en CPU, lo que lo hace util para prototipado rapido, entornos con recursos limitados y despliegues de bajo coste.

La publicacion incluye un pipeline de inferencia propio (`sim_t2i`) con interfaz de linea de comandos y API de Python, y depende de dos codificadores externos descargados en el primer uso: `google/flan-t5-base` como codificador de texto y el VAE de `Tongyi-MAI/Z-Image-Turbo` como decodificador de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), segun el nombre `HanabiDiT` |
| Parametros totales | 0,3B (0,46B para el sistema de inferencia completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible; inferencia en `bfloat16` (GPU) y `float32` (CPU) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0,6 GB; no se detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se presenta como un Diffusion Transformer (`HanabiDiT`), es decir, un modelo de difusion cuya red troncal es un transformer en lugar de una U-Net convolucional. La generacion de imagen se realiza en resolucion 256x256 y utiliza un codificador de texto congelado (`google/flan-t5-base`) para condicionar el prompt, junto con un VAE de decodificacion tomado de `Tongyi-MAI/Z-Image-Turbo`. El pipeline soporta dos muestreadores (samplers): `heun` con 30 pasos y `cfg=4.0` como configuracion recomendada, y `euler` con 20 pasos para modo rapido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). La model card no detalla el proceso de entrenamiento mas alla de la clase de modelo y el rango de resolucion.

## Capacidades

- Generacion de imagenes texto-a-imagen a 256x256 pixeles a partir de prompts en ingles.
- Fotografia general: vida salvaje, gastronomia, paisajes y escenas naturales (los ejemplos de la model card incluyen un zorro rojo en nieve y un leopardo de las nieves).
- Ilustracion y estilo anime moderno.
- Personajes kemomimi con coherencia cromatica entre orejas y cabello (capacidad destacada explicitamente por el autor).
- Generacion por lotes: multiples imagenes por prompt (`--num-images`) y salida en rejilla de contacto (`--grid`).
- Control de semilla (`--seed`) para reproducibilidad.
- Ajuste de escala de guiado sin clasificador (`cfg_scale`) y numero de pasos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Prototipado rapido de conceptos visuales: con ~1,10 GB de VRAM en `bfloat16` y 0,22 s/imagen en una RTX 6000 Ada en modo `euler`, permite iterar sobre ideas de diseno en estaciones de trabajo modestas.
- Generacion de avatares y personajes anime: el modelo esta ajustado para personajes kemomimi con orejas del color del cabello, util para comunidades de rol, videojuegos indie o ilustracion de fan art.
- Creacion de assets para juegos y prototipos: imagenes de 256x256 sirven como placeholders o como base para escalado posterior en pipelines de arte.
- Generacion de imagenes en entornos sin GPU: la ejecucion en CPU con `float32` permite desplegar el modelo en servidores sin acelerador, a costa de mayor latencia (no cuantificada).
- Generacion por lotes para exploracion de semillas: el modo `--num-images` con rejilla de contacto facilita la seleccion de variantes en una sola pasada.
- Educacion y experimentacion con modelos de difusion: al ser Apache-2.0 y tener un pipeline Python sencillo (`HanabiPipeline`), es adecuado para cursos y talleres sobre difusion y transformers.
- Contenido editorial de bajo coste: fotografia sintetica de alimentos, fauna o paisajes para mockups y borradores, con la advertencia de que la resolucion 256x256 limita el uso en produccion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado es una latencia aproximada de 0,22 s/imagen en una NVIDIA RTX 6000 Ada con el muestreador `euler` a 20 pasos y `cfg=4.0`. No se proporcionan valores de FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,10 GB en pico para inferencia en `bfloat16`.
- GPU: cualquier NVIDIA con al menos ~1,2 GB de VRAM libre; el autor cita la RTX 6000 Ada como referencia de rendimiento.
- Cabe en GPU de consumo: si, practicamente cualquier GPU NVIDIA moderna (serie GTX 16xx en adelante, RTX 20xx/30xx/40xx) por el reducido consumo de memoria.
- CPU: soportado en `float32`, sin GPU.
- Despliegue: pipeline propio `sim_t2i` con CLI (`generate.py`, `hanabi-gen`) y API Python (`HanabiPipeline.from_pretrained`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusion).
- Latencia: ~0,22 s/imagen en RTX 6000 Ada con `euler` a 20 pasos; el modo `heun` a 30 pasos sera mas lento (no cuantificado).
- Descargas en el primer uso: ~1,1 GB adicionales (codificador de texto `flan-t5-base` y VAE de `Z-Image-Turbo`).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos texto-a-imagen de la clase 0,3B, por lo que no es posible establecer una comparativa rigurosa con alternativas como SDXL-Turbo, SD-Turbo u otros modelos ligeros de difusion.

## Limitaciones y advertencias

- Resolucion fija de 256x256: insuficiente para la mayoria de usos de produccion sin un paso de escalado posterior.
- Solo admite prompts en ingles; no hay soporte multilingue declarado.
- Modelo de nicho: el ajuste hacia fotografia, ilustracion y personajes kemomimi puede reducir la calidad en otros dominios no representados en el entrenamiento.
- Riesgo de alucinacion visual y de artefactos propios de modelos de difusion pequenos: anatomias incorrectas, texto ilegible en la imagen y coherencia limitada en escenas complejas.
- Sesgos: no se documentan sesgos conocidos, pero al no publicarse la composicion del dataset no es posible evaluar sesgos demograficos o estilisticos.
- Licencia Apache-2.0: permite uso comercial, pero el autor menciona tambien componentes CC0, dominio publico y MIT; conviene verificar la licencia de los codificadores externos (`flan-t5-base` es Apache-2.0) antes de redistribuir.
- Dependencia de descargas externas en el primer uso, lo que puede complicar despliegues en entornos sin acceso a Hugging Face.
- Sin datos de benchmarks ni de calidad objetiva: la evaluacion debe hacerse empiricamente antes de adoptarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/KEMO16858/Hanabi-0.3B
- Codificador de texto: https://huggingface.co/google/flan-t5-base
- VAE: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo (subcarpeta `vae`)
