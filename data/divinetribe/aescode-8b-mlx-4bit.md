# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion de 4 bits (precision mixta, 5,256 bits por peso) del modelo multimodales AesCode-8B de Microsoft, realizada por el usuario divinetribe para la libreria mlx-vlm de Apple Silicon. El modelo base parte de Qwen3-VL-8B-Instruct y esta especializado en generar artefactos visuales ricos en informacion (diapositivas, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable, a partir de una captura de pantalla o un diseno de entrada.

La arquitectura es Qwen3VLForConditionalGeneration (torre de vision qwen3_vl alimentando un decodificador qwen3_vl_text) con 8,8B parametros totales. La cuantizacion conserva intacta la torre de vision y aplica grupo de tamano 64 con capas sensibles en mayor precision, lo que reduce el peso a unos 5,4 GB en dos shards. Es la variante mas pequena de la familia publicada (existen bf16 y 8-bit), pensada para equipos Apple con 8 GB de memoria unificada.

Su relevancia actual radica en que demuestra que un modelo de 8B cuantizado a 4 bits mantiene capacidad de lectura visual suficiente para tareas de control de calidad sobre imagenes (pose-matching, lectura de overlays) y generacion de codigo HTML/CSS, un nicho donde el modelo original reporta resultados competitivos frente a modelos mucho mayores en su evaluacion especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl vision tower + qwen3_vl_text decoder) |
| Parametros totales | 8,8B (segun model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, precision mixta 5,256 bits/peso, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards, ~5,4 GB |

## Arquitectura y entrenamiento

El modelo base AesCode-8B de Microsoft parte de Qwen3-VL-8B-Instruct y se entrena con cold-start SFT seguido de GDPO (Generalized Direct Preference Optimization segun la nomenclatura del paper) sobre siete canales de recompensa. La innovacion principal es la separacion de requisitos semanticos y senales visuales mediante supervision con estructura de grafo y recompensas desacopladas entre modalidades (decoupled cross-modal rewards). El objetivo declarado es generar HTML/CSS de alta fidelidad visual y semantica, no solo codigo sintacticamente correcto.

La version de divinetribe es una conversion a MLX con cuantizacion de 4 bits de precision mixta: las capas mas sensibles se mantienen a mayor precision y la torre de vision no se cuantiza. Segun la model card, el autor realizo una verificacion de lectura de pose sobre la version 4-bit (una imagen de juego de movimiento con avatar translucido) y el modelo respondio correctamente a la pregunta completa de control de calidad, lo que sugiere que la reduccion de precision no degrada criticamente la percepcion visual. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como RLHF o DPO mas alla del GDPO del modelo base.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: capturas de pantalla, disenos, posters, diapositivas e infografias.
- Generacion de texto y codigo solo texto (modo sin imagen con `num_images=0`).
- Comprension de imagenes: lectura de disenos, capturas, figuras y overlays translucidos.
- Generacion de alt-text descriptivo para imagenes.
- Razonamiento visual para control de calidad (deteccion de poses incorrectas, miembros extra, articulaciones invertidas).
- Modalidad conversacional image-text-to-text.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo lee una screenshot de una aplicacion o web y devuelve un unico archivo HTML con el CSS embebido, util para prototipado rapido y migracion de disenos legacy en equipos Apple.
- Generacion de dashboards e informes HTML: a partir de una imagen de referencia o una descripcion textual, produce estructuras HTML/CSS editables y verificables programaticamente, adecuadas para pipelines de reporting automatizado.
- Creacion de posters y diapositivas: genera artefactos visuales con contenido estructurado que pueden editarse y versionarse en Git, a diferencia de una imagen raster.
- Control de calidad visual en juegos de movimiento: la model card documenta un caso real de evaluacion de pose sobre un frame con avatar translucido; el modelo identifica miembros extra, rodillas cruzadas o articulaciones invertidas.
- Generacion de alt-text accesible: a partir de una imagen, produce descripciones textuales que pueden insertarse en atributos alt de paginas web para cumplimiento de accesibilidad.
- Prototipado en local sin conexion en macOS: al ejecutarse con mlx-vlm sobre Apple Silicon, permite iterar disenos en un portatil de 8 GB sin depender de APIs externas ni de GPUs dedicadas.
- Asistencia en pipelines de documentacion tecnica: dado un diagrama o captura de arquitectura, genera la seccion HTML correspondiente con texto y estilos, integrable en generadores de sitios estaticos.

## Benchmarks y rendimiento

La model card cita la evaluacion del paper de AesCode sobre 300 prompts de infografias, con una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style); `Overall` es la media de ambas, promediada sobre tres generaciones sin seleccion. Los numeros corresponden al modelo base AesCode-8B, no a esta cuantizacion 4-bit, cuyos resultados exactos no se han publicado.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B (base) | 82,94 | 90,07 | Mejora Visual +31,1 puntos sobre Qwen3-VL-8B de referencia |
| GPT-5.5 (reference-conditioned) | 81,28 | no disponible | Fila citada en el mismo cuadro del paper |
| Claude Opus 4.8 | 80,39 | no disponible | Fila citada en el mismo cuadro del paper |

No se han publicado resultados de benchmarks del modelo cuantizado a 4 bits en la informacion disponible. El autor advierte que la cuantizacion 4-bit intercambia precision por tamano y que las cifras exactas pueden variar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~5,4 GB de pesos en dos shards safetensors; con overhead de ejecucion, el autor indica que esta disenada para equipos de 8 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon via MLX; no se distribuyen pesos para CUDA ni otras plataformas.
- Cabe en GPU consumer: si, en Mac con 8 GB o mas de memoria unificada (M1 en adelante). No esta pensada para GPUs NVIDIA/AMD.
- Opciones de despliegue: mlx-vlm (libreria oficial del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/AesCode-8B-MLX-4bit | 8,8B (4-bit MLX) | no disponible | Vision + HTML/CSS | Apache-2.0 | Hugging Face, mlx-vlm |
| divinetribe/AesCode-8B-MLX-8bit | 8,8B (8-bit MLX) | no disponible | Vision + HTML/CSS | Apache-2.0 | Hugging Face, mlx-vlm |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B (bf16 MLX) | no disponible | Vision + HTML/CSS | Apache-2.0 | Hugging Face, mlx-vlm |
| microsoft/AesCode-8B | 8,8B | no disponible | Vision + HTML/CSS | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

La comparativa principal es dentro de la propia familia de cuantizaciones: 4-bit reduce tamano a ~5,4 GB frente a 8-bit y bf16, con posible perdida de precision en tareas de generacion HTML/CSS. Frente al modelo base microsoft/AesCode-8B, esta version esta adaptada a Apple Silicon y no a CUDA.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la precision en tareas de generacion de codigo y fidelidad visual; el autor recomienda bf16 o 8-bit si la calidad es prioritaria.
- Exclusiva de MLX y Apple Silicon: no es ejecutable directamente en entornos con CUDA o CPUs sin conversion adicional.
- No se han publicado benchmarks especificos de esta cuantizacion; los datos de rendimiento del paper corresponden al modelo base.
- Riesgo de alucinacion en la generacion de HTML/CSS y en la lectura de imagenes ambiguas, comun en modelos de este tamano.
- Idiomas soportados no especificados; la evaluacion del paper se centra en prompts de infografia en ingles.
- En la prueba de pose documentada en la model card, el modelo coloco los brazos en posicion baja en lugar de en guardia alta; el autor indica que es un rasgo del modelo, no de la cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base microsoft/AesCode-8B y de Qwen3-VL-8B-Instruct del que deriva.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 8,8B proviene de la model card.
- No hay datos disponibles sobre longitud de contexto efectiva, tool calling ni soporte multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base en Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Versiones alternativas: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16 y https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo de referencia: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto AesCode: https://microsoft.github.io/AesCode/
- Codigo de Microsoft AesCode: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
