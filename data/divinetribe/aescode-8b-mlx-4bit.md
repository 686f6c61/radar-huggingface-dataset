# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal AesCode-8B de Microsoft, publicada por el usuario divinetribe en formato MLX para su uso en hardware de Apple Silicon. El modelo original parte de Qwen3-VL-8B-Instruct y esta entrenado para generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como codigo HTML/CSS estructurado, editable y verificable. La torre de vision se mantiene intacta en esta conversion.

La relevancia de esta version concreta es que reduce el peso a 5,256 bits por parametro en precision mixta (5,4 GB repartidos en dos shards, con tamano de grupo 64), pensada para equipos con 8 GB de memoria. Se trata de la variante mas pequena de la familia de conversiones MLX del autor, que tambien ofrece versiones de 8 bits y bf16. El modelo cuenta con 8,8B parametros y pipeline image-text-to-text.

El lanzamiento resulta de interes para desarrolladores que quieran ejecutar localmente en un Mac un modelo capaz de leer una captura de pantalla o un diseno y devolver el HTML/CSS correspondiente, generacion de alt-text o tareas de control de calidad visual, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, precision mixta (5,256 bits por peso de media), tamano de grupo 64; torre de vision sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 5,4 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion de cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es `Qwen3VLForConditionalGeneration`, con una torre de vision `qwen3_vl` que alimenta a un decodificador de texto `qwen3_vl_text`. El checkpoint fuente es `microsoft/AesCode-8B`, a su vez derivado de `Qwen/Qwen3-VL-8B-Instruct` mediante cold-start SFT seguido de GDPO (una variante de optimizacion por preferencias) con siete canales de recompensa que separan requisitos semanticos de senales visuales, usando supervision de estructura de grafo y recompensas cross-modales desacopladas.

La cuantizacion aplicada por divinetribe mantiene la torre de vision en mayor precision, de modo que las capas sensibles a la percepcion visual conservan calidad. El autor indica que esta build de 4 bits paso la misma prueba de lectura de pose que las versiones de 8 bits y bf16 antes de publicarse. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del corpus ni si hubo RLHF/DPO adicional).

## Capacidades

- Generacion de codigo HTML/CSS a partir de texto o de una imagen (disenos, capturas de pantalla, wireframes).
- Generacion de artefactos visuales estructurados: presentaciones, posters, dashboards e informes editables y verificables.
- Comprension visual multimodal: lectura de imagenes y descripcion de escenas, incluyendo razonamiento sobre detalles como transparencias, articulaciones y poses.
- Generacion de alt-text a partir de imagenes.
- Generacion de texto puro (modo solo texto con `num_images=0`).
- Conversacion multiturno.
- Control de calidad visual (QC): por ejemplo, verificar si una figura dibujada corresponde a una pose humana correcta y detectar extremidades extra o articulaciones invertidas.
- Capacidades multilingues y soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces desde capturas: proporcionar una imagen de un diseno o screenshot y obtener un archivo HTML unico con el CSS correspondiente, gracias a la torre de vision sin cuantizar y al entrenamiento en generacion de codigo estetico.
- Generacion de infografias y posters: el modelo fue entrenado y evaluado sobre prompts de infografia con criterios programaticos (Text, Bound, Chart) y checklist visual (Content, Layout, Style), lo que lo hace adecuado para generar piezas verificables por reglas.
- Creacion de dashboards y plantillas para clientes: se puede pedir un marcado HTML editable que un equipo pueda integrar luego en un pipeline web propio, ya que el formato de salida es codigo fuente verificable.
- Accesibilidad y alt-text a escala: subir imagenes y generar descripciones textuales para generar atributos alt, aprovechando la ruta de vision.
- Control de calidad visual en aplicaciones interactivas: verificar poses o elementos graficos en juegos de movimiento o interfaces de camara, como demuestra el ejemplo de QC de pose incluido en la model card.
- Prototipado local en portatiles Apple Silicon de 8 GB: al ocupar 5,4 GB en formato 4 bits, permite ejecutar un modelo multimodal de 8,8B sin GPU dedicada.
- Generacion asistida de maquetas en agentes de diseno: el modelo lee una referencia visual y produce el HTML, sirviendo de eslabon en un flujo de diseno a codigo.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base AesCode-8B segun el paper arXiv:2610.18860, evaluado sobre 300 prompts de infografia, promediando tres generaciones sin seleccion. Los resultados de esta build cuantizada a 4 bits no se han publicado por separado; el autor advierte de que las puntuaciones exactas pueden variar.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B (base, sin cuantizar) | 82,94 | 90,07 | Mejora de +31,1 puntos en Visual sobre su backbone Qwen3-VL-8B condicionado por referencia |
| GPT-5.5 (condicionado por referencia) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (condicionado por referencia) | 80,39 | no disponible | Fila de la misma tabla del paper |
| AesCode-8B-MLX-4bit | no disponible | no disponible | Sin evaluacion publicada especifica de esta cuantizacion |

En la prueba cualitativa de QC de pose incluida en la model card, esta build 4 bits respondio correctamente identificando una figura humanoide sin extremidades extra, rodillas cruzadas ni articulaciones invertidas; el autor senala que, al igual que en bf16 y 8 bits, situo los brazos abajo en lugar de arriba, indicando que es una caracteristica del modelo y no del proceso de cuantizacion.

## Requisitos de hardware

- Memoria: 5,4 GB de pesos en disco; con overhead de MLX se recomienda entorno a 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M). Requiere el framework MLX, por lo que no esta pensado para GPUs NVIDIA ni CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, este repositorio solo contiene pesos en formato MLX.
- Consumer: si, en equipos Apple con 8 GB de memoria unificada o mas, segun el propio autor.
- Despliegue: `mlx-vlm` mediante `load()` y `generate()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| divinetribe/AesCode-8B-MLX-4bit | 8,8B | no disponible | MLX safetensors 4 bits, Apache-2.0 | Hugging Face, ~700 descargas |
| divinetribe/AesCode-8B-MLX-8bit | 8,8B | no disponible | MLX safetensors 8 bits, Apache-2.0 | Hugging Face (misma familia del autor) |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B | no disponible | MLX bf16 a precision completa, Apache-2.0 | Hugging Face (misma familia del autor) |
| microsoft/AesCode-8B | 8,8B | no disponible | Checkpoint original, Apache-2.0 | Hugging Face (Microsoft) |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible | Checkpoint backbone, licencia Qwen | Hugging Face |

La diferencia principal entre la build 4 bits y sus hermanas 8 bits y bf16 es el equilibrio entre memoria y calidad: 5,4 GB frente a mayor huella en las otras dos, con el aviso del autor de que a 4 bits se sacrifica algo de precision. Frente al base `microsoft/AesCode-8B` y a `Qwen3-VL-8B-Instruct`, la version MLX esta lista para ejecutarse en Apple Silicon sin conversion adicional.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo de codigo, puede producir HTML/CSS visualmente plausible pero no funcional; se aconseja validar la salida en los pipelines.
- Degradacion por cuantizacion: esta build de 4 bits prioriza tamano sobre precision; las puntuaciones del benchmark del modelo base no son extrapolables sin re-evaluar.
- Sesgos en percepcion visual: en la propia documentacion se detecta que el modelo situa los brazos en posicion baja de forma consistente, trait atribuido al modelo base.
- Idiomas: no se han publicado datos sobre el conjunto de idiomas soportados; se desconoce el rendimiento en castellano u otros idiomas.
- Licencia: Apache-2.0 permite uso comercial con atribucion y avisos de licencia; no obstante, la model card no incluye documentacion de terceros sobre terminos de la base Qwen3-VL mas alla de los creditos.
- Portabilidad: al ser pesos MLX, no son cargables en frameworks como transformers con CUDA, vLLM o llama.cpp; requiere Apple Silicon y `mlx-vlm`.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la de Qwen3-VL sin verificacion.
- Es una conversion de terceros: no es el repositorio oficial de Microsoft ni de Qwen; cualquier correccion de errores debera contrastarse con el checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo original: https://huggingface.co/microsoft/AesCode-8B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina de proyecto: https://microsoft.github.io/AesCode/
- Codigo oficial: https://github.com/microsoft/AesCode
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- GitHub del autor: https://github.com/nicedreamzapp
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
