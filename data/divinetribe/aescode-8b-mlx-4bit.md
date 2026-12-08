# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal AesCode-8B desarrollado por Microsoft. El modelo original parte de Qwen3-VL-8B-Instruct y se entrena especificamente para generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. Esta version concreta, publicada por el usuario divinetribe, mantiene el torre de vision intacta para que el modelo pueda leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente, todo ello ejecutandose en Apple Silicon mediante la libreria mlx-vlm.

La arquitectura subyacente es Qwen3VLForConditionalGeneration, con un torre de vision qwen3_vl alimentando un decodificador qwen3_vl_text. El modelo cuenta con 8.767.123.696 parametros totales (8,8B) y se distribuye en dos shards que ocupan 5,8 GB en el repositorio. La cuantizacion es mixta, con 5,256 bits por peso de media y tamano de grupo 64, manteniendo las capas sensibles en mayor precision. Esta pensada para maquinas con 8 GB de memoria unificada, mientras que existen versiones bf16 y 8-bit para quienes necesiten mayor fidelidad.

El modelo es relevante porque aborda la generacion de codigo estetico con recompensas multimodales desacopladas, un problema donde los modelos genericos suelen fallar al separar los requisitos semanticos de las senales visuales. Su entrenamiento combina SFT con arranque en frio y GDPO sobre siete canales de recompensa, lo que le permite superar en evaluacion visual a modelos de referencia mucho mayores segun el paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX mixta (5,256 bits por peso de media, group size 64); existen versiones bf16 y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards, 5,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language. La torre de vision qwen3_vl procesa imagenes y las proyecta al decodificador de texto qwen3_vl_text, que genera la salida. El checkpoint base es microsoft/AesCode-8B, que a su vez parte de Qwen/Qwen3-VL-8B-Instruct. El entrenamiento del modelo original combina un arranque en frio con SFT seguido de GDPO (una variante de optimizacion de politica con recompensas) sobre siete canales de recompensa distintos, con supervision estructurada en grafo que separa los requisitos semanticos de las senales visuales y recompensas multimodales desacopladas. Esta es la innovacion tecnica central: en lugar de una unica senal de recompensa, el modelo aprende a optimizar por separado la correccion semantica (texto, limites, graficos) y la calidad visual (contenido, layout, estilo).

La version aqui descrita es una cuantizacion de 4 bits realizada con MLX, con precision mixta y tamano de grupo 64, que preserva la torre de vision sin cuantizar de forma agresiva. Segun la model card, esta build paso la misma prueba de lectura de pose que las versiones bf16 y 8-bit antes de publicarse, lo que sugiere que la cuantizacion no degrada gravemente la percepcion visual. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: lee capturas de pantalla, disenos o mockups y devuelve el marcado y los estilos correspondientes.
- Generacion de artefactos visuales estructurados: presentaciones, posters, dashboards e informes en formato editable y verificable.
- Comprension de imagenes y respuesta a preguntas visuales (image-text-to-text), incluyendo evaluacion de poses, deteccion de elementos y descripcion de contenido visual.
- Generacion de texto solo: funciona con `num_images=0` y sin argumento de imagen.
- Generacion de alt-text a partir de imagenes.
- Capacidades de code-generation en el contexto de HTML y diseno.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo thinking en la informacion proporcionada.

## Casos de uso

- Reconstruccion de disenos en HTML/CSS: un disenador sube una captura de un mockup y el modelo devuelve un unico archivo HTML con los estilos, listo para iterar. Es adecuado porque el modelo fue entrenado especificamente para esta tarea con recompensas visuales desacopladas.
- Generacion de dashboards y paneles de datos: a partir de una imagen de referencia o una descripcion, el modelo produce el HTML/CSS del panel con estructura y layout coherentes, verificable programaticamente.
- Creacion de presentaciones y posters: el modelo genera artefactos visuales ricos en informacion como HTML estructurado, lo que permite editarlos y renderizarlos en cualquier navegador.
- Generacion de alt-text accesible: se le pasa una imagen y devuelve una descripcion textual util para atributos alt, aprovechando su torre de vision intacta incluso en 4 bits.
- Control de calidad visual en aplicaciones de movimiento o juegos: como muestra la model card, puede evaluar si una pose dibujada es correcta, si hay miembros extra o articulaciones invertidas, lo que sirve para validacion automatica de frames.
- Prototipado rapido en local sobre Apple Silicon: desarrolladores con Mac de 8 GB pueden ejecutar el modelo con mlx-vlm para iterar sobre disenos sin depender de la nube, gracias a los 5,8 GB del repo y la cuantizacion de 4 bits.
- Educacion y demostraciones de generacion de codigo multimodal: util para ensenar como un modelo lee una imagen y produce codigo, con ejemplos reproducibles en portatiles.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del paper original de AesCode (arXiv:2610.18860) sobre 300 prompts de infografia, con una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style), promediadas en `Overall` sobre tres generaciones sin seleccion. La model card advierte que la version 4-bit puede mover los resultados exactos respecto al modelo original.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B (original) | 82,94 | 90,07 | Mejora Visual +31,1 puntos sobre Qwen3-VL-8B de referencia |
| GPT-5.5 (referencia) | 81,28 | no disponible | Fila de referencia en la misma tabla |
| Claude Opus 4.8 (referencia) | 80,39 | no disponible | Fila de referencia en la misma tabla |

No se han publicado resultados de benchmarks especificos para esta cuantizacion 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,8 GB para los pesos en 4 bits, mas overhead de ejecucion; apto para maquinas con 8 GB de memoria unificada segun la model card.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el modelo esta empaquetado para MLX, no para CUDA.
- Cabe en consumer GPU: si, en equipos Apple con 8 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer en este formato.
- Opciones de despliegue: mlx-vlm (libreria oficial del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit (este) | 8,8B | no disponible | Vision + generacion de HTML/CSS, cuantizado 4-bit MLX | Apache-2.0 | Hugging Face, mlx-vlm |
| microsoft/AesCode-8B | 8,8B | no disponible | Vision + generacion de HTML/CSS, precision original | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-language generalista | no disponible | Hugging Face |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B | no disponible | Misma tarea, maxima fidelidad | Apache-2.0 | Hugging Face, mlx-vlm |

La comparativa con alternativas de la misma categoria (generacion de codigo estetico multimodal) no esta disponible mas alla de las versiones del propio AesCode y su base Qwen3-VL.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de precision; la propia model card indica que los resultados exactos de benchmarks pueden variar respecto al modelo original.
- La model card senala un rasgo del modelo (no de la cuantizacion): tiende a colocar los brazos bajos en lugar de en guardia alta al leer poses, lo que puede afectar a evaluaciones de pose concretas.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo de generacion de codigo, existe riesgo de producir HTML/CSS incorrecto o no renderizable.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/AesCode-8B y de Qwen3-VL-8B-Instruct.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en entornos CUDA sin conversion.
- No se dispone de informacion sobre longitud de contexto, tool calling ni modo thinking, lo que limita la planificacion de casos de uso que dependan de estas capacidades.
- La fecha de creacion del repositorio (2026-10-28) y los benchmarks citados deben tratarse con cautela y verificarse contra el paper original.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-8B
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Project page: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
