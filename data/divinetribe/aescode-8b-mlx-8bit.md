# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B es un modelo multimodal vision-lenguaje desarrollado por Microsoft, disenado especificamente para generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. Parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias) a traves de siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas.

La ficha que nos ocupa, `divinetribe/AesCode-8B-MLX-8bit`, es una cuantizacion a 8 bits en formato MLX del checkpoint original de Microsoft, con la torre de vision intacta para que el modelo pueda leer un diseno o una captura de pantalla y escribir el HTML/CSS correspondiente en Apple Silicon. El autor de la conversion es el usuario de Hugging Face `divinetribe`, que solo ha realizado la cuantizacion; toda la calidad del modelo es atribuible a Microsoft y al equipo de Qwen.

El modelo tiene 8.767.123.696 parametros (8,8B), se distribuye bajo licencia Apache-2.0 y esta pensado para ejecutarse en maquinas Apple con 16 GB de memoria unificada, ya que la version de 8 bits ocupa aproximadamente la mitad que la de bf16. Es relevante ahora porque aborda una tarea concreta y demandada: convertir imagenes de diseno en codigo HTML/CSS funcional, con un rendimiento reportado que supera a modelos propietarios de referencia en la evaluacion del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (8,993 bits por peso, group size 64); tambien existen bf16 y 4 bits en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, ~9,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3VLForConditionalGeneration`, compuesta por una torre de vision `qwen3_vl` que alimenta un decodificador de texto `qwen3_vl_text`. Es, por tanto, un transformer multimodal estandar de la familia Qwen3-VL, no un modelo MoE ni hibrido SSM. La cuantizacion a 8 bits en MLX conserva la torre de vision intacta, lo que permite que el modelo siga leyendo imagenes con precision tras la compresion.

El entrenamiento original de Microsoft parte de Qwen3-VL-8B-Instruct y aplica SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa. La innovacion clave es la supervision estructurada en grafo, que separa los requisitos semanticos (contenido textual, graficos, limites) de las senales visuales (layout, estilo), junto con recompensas cross-modales desacopladas. El paper asociado es *AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards* (arXiv:2610.18860). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: lee un diseno, captura de pantalla o poster y produce el marcado y los estilos correspondientes.
- Generacion de artefactos visuales ricos en informacion: presentaciones, posters, dashboards e informes como HTML/CSS estructurado, editable y verificable.
- Comprension visual: interpreta figuras humanas, poses, overlays y escenas, incluyendo la deteccion de extremidades extra o articulaciones mal colocadas (ejemplo de control de calidad de pose en la model card).
- Generacion de texto a partir de imagenes (alt-text, descripciones).
- Generacion de texto puro: funciona con `num_images=0` y sin argumento `image=`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Conversion de disenos a HTML/CSS: un disenador sube una captura de Figma o un mockup y el modelo devuelve un unico archivo HTML con estilos embebidos, listo para revisar o integrar en un prototipo. Es el caso central para el que fue entrenado.
- Generacion de dashboards e informes: a partir de una imagen de referencia o una descripcion, el modelo produce un dashboard HTML con estructura de datos y estilos, adecuado para equipos que necesitan entregables rapidos y editables.
- Creacion de posters y presentaciones: el modelo genera artefactos visuales con contenido textual y graficos organizados, utiles para marketing o documentacion interna.
- Control de calidad visual automatizado: como muestra la model card, puede evaluar si una figura humana en una imagen tiene una pose correcta, detectar extremidades extra o articulaciones mal colocadas; aplicable a videojuegos de movimiento, entrenamiento deportivo o revision de renders.
- Generacion de alt-text accesible: dado un diseno o una imagen, produce descripciones textuales para accesibilidad web, aprovechando su ruta de vision.
- Prototipado rapido en Apple Silicon: al ejecutarse con mlx-vlm en maquinas de 16 GB, permite a desarrolladores individuales iterar sobre disenos sin depender de GPUs dedicadas ni servicios en la nube.
- Educacion y demostraciones: util para ensenar generacion de codigo asistida por vision o para demostrar pipelines multimodales en entornos con hardware Apple.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del paper original de AesCode, no de esta cuantizacion concreta. La evaluacion usa 300 prompts de infografia, puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una lista de verificacion `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin seleccion.

| Modelo | Overall | Rule |
|---|---|---|
| AesCode-8B | 82,94 | 90,07 |
| GPT-5.5 (reference-conditioned) | 81,28 | no disponible |
| Claude Opus 4.8 (reference-conditioned) | 80,39 | no disponible |
| Qwen3-VL-8B backbone (reference-conditioned) | mejora Visual de +31,1 puntos respecto a AesCode-8B | no disponible |

Nota: la model card indica que la cuantizacion a 8 bits puede mover ligeramente las puntuaciones exactas. No se han publicado resultados de benchmarks especificos para esta version de 8 bits en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~9,2 GB para los pesos en 8 bits (dos shards), mas overhead de ejecucion; la model card indica que esta pensada para maquinas de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 en configuraciones de 16 GB o mas). No esta pensada para GPUs NVIDIA ni CUDA.
- Cabe en consumer GPU: si, en Apple Silicon de 16 GB; en GPUs NVIDIA consumer no es el formato objetivo (MLX es exclusivo de Apple).
- Opciones de despliegue: `mlx-vlm` (libreria oficial del repo), con soporte de `load`, `generate` y `apply_chat_template`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (este, 8-bit MLX) | 8,8B | no disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face, mlx-vlm |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| AesCode-8B bf16 (mismo autor) | 8,8B | no disponible | Vision + generacion de HTML/CSS, calidad completa | Apache-2.0 | Hugging Face, mlx-vlm |
| AesCode-8B 4-bit (mismo autor) | 8,8B | no disponible | Vision + generacion de HTML/CSS, menor tamano | Apache-2.0 | Hugging Face, mlx-vlm |

La comparativa con modelos de la misma categoria (generacion de codigo a partir de vision) no esta disponible en la informacion proporcionada mas alla de las referencias del paper a GPT-5.5 y Claude Opus 4.8 en la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede reducir ligeramente la precision respecto a la version bf16; la model card indica que las puntuaciones exactas pueden moverse.
- El modelo esta disenado especificamente para generacion de artefactos HTML/CSS; su rendimiento en otras tareas de codigo o razonamiento general no esta documentado.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del checkpoint base de Microsoft y de Qwen3-VL-8B-Instruct.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o entornos CUDA sin conversion.
- El ejemplo de control de calidad de pose es una demostracion cualitativa, no una validacion sistematica; no debe tomarse como garantia de precision en produccion.
- No se han publicado datos sobre tool calling, agentes ni modo thinking, por lo que no deben asumirse estas capacidades.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 4 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base de Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Project page: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- GitHub del autor de la conversion: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
