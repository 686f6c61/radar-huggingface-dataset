# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal AesCode-8B de Microsoft, orientado a la generacion de codigo estetico: produce artefactos visuales (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable a partir de una imagen o de una instruccion textual. La cuantizacion la publica el usuario divinetribe y mantiene intacta la torre de vision, de modo que el modelo sigue leyendo disenos o capturas de pantalla y devolviendo el marcado correspondiente en Apple Silicon.

El modelo base parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, con supervision estructurada en grafo y recompensas desacopladas entre modalidades. La arquitectura es `Qwen3VLForConditionalGeneration` (`qwen3_vl` vision tower + `qwen3_vl_text` decoder) con 8,8 mil millones de parametros.

Esta variante concreta ocupa 5,4 GB en dos shards, con grupo de cuantizacion de 64 y precision mixta de 5,256 bits por peso de media, pensada para equipos Apple de 8 GB de memoria unificada. Es la build mas pequena de la familia MLX que publica el mismo autor, por debajo de las versiones de 8 bits y bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (vision tower `qwen3_vl` + decoder `qwen3_vl_text`) |
| Parametros totales | 8,8B (modelo base); recuento de parametros del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, precision mixta, 5,256 bits por peso de media, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, 5,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language: una torre de vision `qwen3_vl` alimenta un decoder de texto `qwen3_vl_text`, con 8,8B de parametros totales. El checkpoint original de Microsoft se entrena en dos fases: SFT de arranque en frio y, a continuacion, GDPO (optimizacion de politica con recompensas desacopladas) sobre siete canales de recompensa. La supervision es estructurada en grafo y separa los requisitos semanticos de las senales visuales mediante recompensas desacopladas entre modalidades.

La cuantizacion de este repositorio es una conversion MLX de 4 bits con grupo de 64 y precision mixta, en la que las capas sensibles se mantienen a mayor precision y la torre de vision no se cuantiza. El autor indica que la build paso la misma prueba de lectura de pose que las versiones bf16 y 8-bit antes de publicarse. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: reconstruye capturas de pantalla o disenos como un unico archivo HTML.
- Generacion de artefactos visuales ricos en informacion: slides, posters, dashboards e informes en marcado estructurado, editable y verificable.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con lectura de detalles finos como translucidez, posturas y articulaciones en una figura humana.
- Generacion de texto solo con texto, usando `num_images=0` y sin argumento `image`.
- Generacion de texto alternativo (alt-text) a partir de imagenes.
- Razonamiento visual y control de calidad sobre imagenes, con respuestas a preguntas de verificacion completas.
- Conversacional, con plantilla de chat aplicada mediante `apply_chat_template` de `mlx-vlm`.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: se introduce una captura de pantalla o un mockup y el modelo devuelve un unico archivo HTML/CSS; es adecuado porque la torre de vision se mantiene intacta en la cuantizacion y el modelo esta entrenado especificamente para esta tarea.
- Generacion de dashboards e informes en HTML: a partir de una descripcion textual o de una imagen de referencia, produce marcado editable y verificable que puede versionarse en un repositorio.
- Creacion de posters y material grafico: el modelo genera artefactos visuales ricos en informacion con estructura HTML/CSS, lo que permite iterar sobre el resultado editando el marcado en lugar de la imagen.
- Prototipado rapido de paginas en equipos Apple: con 5,4 GB de pesos y MLX, se puede ejecutar en un Mac de 8 GB de memoria unificada para probar ideas de diseno sin depender de la nube.
- Generacion de alt-text accesible: se pasa una imagen y el modelo devuelve una descripcion textual; el mismo camino de vision que lee una captura de diseno sirve para describir contenido.
- Control de calidad visual automatizado: el ejemplo publicado muestra la verificacion de una pose humana en un fotograma de juego de movimiento, respondiendo si hay extremidades extra, rodillas cruzadas o articulaciones invertidas; es aplicable a validacion de contenido grafico en pipelines.
- Asistente de diseno conversacional: con la plantilla de chat de `mlx-vlm`, se pueden encadenar turnos para refinar el HTML/CSS generado.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base AesCode-8B, no a esta cuantizacion de 4 bits. La evaluacion del paper usa 300 prompts de infografias, con una pista programatica `Rule` (Text, Bound, Chart) y una lista `Visual` (Content, Layout, Style), promediando `Overall` sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B | Referencia en el paper |
|---|---|---|
| Overall | 82,94 | GPT-5.5 (reference-conditioned) 81,28; Claude Opus 4.8 80,39 |
| Rule | 90,07 | no disponible |
| Visual | mejora de 31,1 puntos sobre Qwen3-VL-8B de referencia | no disponible |

El autor advierte de que la cuantizacion de 4 bits intercambia precision por tamano, por lo que las puntuaciones exactas pueden variar respecto a las del modelo base.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 5,4 GB en dos shards; el autor la indica como la build para equipos de 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con MLX; no se indican modelos concretos de GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: si, en equipos Apple de 8 GB de memoria unificada segun el autor; no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: `mlx-vlm` (libreria declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit (este) | 8,8B (base) | no disponible | no medido en 4-bit; base Overall 82,94 | Apache-2.0 | Hugging Face, MLX |
| AesCode-8B-MLX-8bit | 8,8B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face, MLX |
| AesCode-8B-MLX-bf16 | 8,8B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-8B | 8,8B | no disponible | Overall 82,94; Rule 90,07 | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | no disponible | referencia del paper; AesCode mejora Visual en 31,1 puntos | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Alucinacion: no hay datos especificos; como modelo generativo de codigo y texto, el HTML/CSS producido debe validarse antes de usarse en produccion.
- Precision: la cuantizacion de 4 bits reduce la precision frente a las builds de 8 bits y bf16; el autor recomienda bf16 para calidad completa.
- Sesgos: no disponible.
- Idiomas: no se declaran idiomas soportados en el repositorio.
- Contexto: no se publica la longitud de contexto.
- Trait del modelo: en la prueba de pose, las builds bf16, 8-bit y 4-bit colocaron los brazos en posicion baja en lugar de en guardia alta; es un comportamiento del modelo, no de la cuantizacion.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo deriva de Qwen3-VL-8B-Instruct; conviene revisar las condiciones de la licencia de la base.
- Plataforma: la build es MLX y esta pensada para Apple Silicon; no se documenta soporte para otros backends.
- Recuento de parametros del repositorio sin verificar; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-8B
- Base original de Qwen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
