# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B-MLX-bf16 es la conversion a precision completa (bf16) en formato MLX del modelo AesCode-8B de Microsoft, una variante multimodal de Qwen3-VL-8B-Instruct especializada en generar artefactos visuales (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado y editable. El modelo combina una torre de vision Qwen3-VL con un decodificador de texto Qwen3-VL, con 8.767.123.696 parametros (8,8B) y una licencia Apache-2.0.

La relevancia de esta ficha concreta radica en que se distribuye como pesos MLX sin cuantizar, con la torre de vision intacta, lo que permite ejecutar inferencia image-text-to-text de forma nativa en Apple Silicon a traves de la libreria mlx-vlm. El repositorio ocupa 17,5 GB repartidos en cuatro shards y 750 tensores, y mantiene el mismo pipeline `image-text-to-text` que el checkpoint original.

El modelo resuelve un problema especifico: dada una captura de pantalla, un diseno o una imagen de referencia, producir codigo HTML/CSS que reproduzca o interprete ese contenido visual de forma verificable, en lugar de generar texto libre. El autor del repositorio (divinetribe) solo realiza la conversion de formato; toda la calidad del modelo corresponde a Microsoft y al equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision `qwen3_vl` + decodificador `qwen3_vl_text`) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; existen variantes 8-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 750 tensores, 17,5 GB en cuatro shards |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL: una torre de vision `qwen3_vl` que procesa las imagenes y alimenta un decodificador `qwen3_vl_text` de tipo transformer. El checkpoint base es `microsoft/AesCode-8B`, que a su vez parte de `Qwen/Qwen3-VL-8B-Instruct`. Segun la model card, el entrenamiento de AesCode consistio en un cold-start SFT seguido de GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa, con supervision estructurada en grafo y recompensas desacopladas entre modalidades para separar requisitos semanticos de senales visuales.

La innovacion tecnica destacable es el diseno de recompensas desacopladas cross-modales: el modelo aprende a distinguir entre lo que debe estar presente semanticamente (texto, limites, graficos) y lo que debe verse correctamente (contenido, layout, estilo). Esta conversion concreta no modifica los pesos: es un reempaquetado a bf16 MLX con la torre de vision preservada, pensado para ejecutarse con `mlx-vlm` en Apple Silicon.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes, capturas de pantalla o disenos de referencia.
- Generacion de artefactos visuales estructurados: slides, posters, dashboards e informes.
- Comprension de imagenes (image-text-to-text) con descripcion de contenido visual, incluida la generacion de alt-text.
- Razonamiento multimodal: la model card muestra un ejemplo de control de calidad de pose humana a partir de un fotograma real, con identificacion de articulaciones, extremidades y plausibilidad anatomica.
- Generacion de texto solo texto (modo sin imagen, `num_images=0`).
- Capacidad conversacional segun los tags del repositorio.
- Capacidad de generacion de codigo en general, segun los tags `code-generation`.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo recibe una screenshot de una UI y devuelve un unico archivo HTML con CSS que reproduce la estructura y el estilo, util para prototipado rapido y migracion de disenos legados.
- Generacion de dashboards e informes: a partir de una imagen de referencia o de una descripcion visual, produce HTML/CSS editable y verificable, adecuado para equipos que necesitan plantillas versionables en lugar de imagenes planas.
- Accesibilidad y alt-text: dado un fotograma o una imagen, genera descripciones textuales del contenido visual, aprovechando la torre de vision intacta.
- Control de calidad visual automatizado: el ejemplo documentado de verificacion de pose humana muestra su uso para validar si una figura dibujada o renderizada cumple requisitos anatomicos, aplicable a pipelines de QA de contenido generado.
- Creacion de material de marketing: posters y slides generados como HTML/CSS permiten edicion posterior sin herramientas de diseno y con control de versiones.
- Prototipado en local en Apple Silicon: al ejecutarse con mlx-vlm en bf16, sirve para experimentar con generacion visual-codigo en portatiles Mac sin depender de la nube.
- Educacion y demostraciones: la combinacion de vision y generacion de codigo permite construir ejemplos interactivos donde el alumno ve una imagen y obtiene el codigo que la representa.

## Benchmarks y rendimiento

La model card cita la evaluacion propia del paper de AesCode (arXiv:2610.18860): 300 prompts de infografia puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una lista `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin seleccion.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | Mejora Visual en 31,1 puntos sobre el backbone Qwen3-VL-8B con referencia |
| GPT-5.5 (con referencia) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (con referencia) | 80,39 | no disponible | Fila de la misma tabla del paper |

Las cifras proceden del paper y de la model card; no se han inventado. No hay datos de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB de pesos, por lo que se necesita memoria unificada o VRAM de al menos 20 GB para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: en el ecosistema MLX, Apple Silicon con memoria unificada de 24 GB o superior (M-series Pro/Max/Ultra). No es un formato pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en Mac con 24 GB o mas de memoria unificada. Para maquinas de 16 GB existe la variante 8-bit del mismo autor y para 8 GB la variante 4-bit.
- Opciones de despliegue: `mlx-vlm` (libreria declarada en el repo), con soporte de carga y generacion via Python. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-bf16 | 8,8B | no disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face (MLX bf16) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| AesCode-8B (original) | 8,8B | no disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face (formato original) |
| AesCode-8B-MLX-8bit / 4bit | 8,8B | no disponible | Misma tarea, cuantizado | Apache-2.0 | Hugging Face (MLX) |

El modelo se diferencia de Qwen3-VL-8B-Instruct por el entrenamiento especifico con recompensas desacopladas para generacion de artefactos visuales en HTML/CSS; frente al checkpoint original de Microsoft, esta version solo cambia el formato a MLX bf16 para ejecucion en Apple Silicon.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo de codigo y vision, puede producir HTML/CSS que no corresponda fielmente a la imagen de entrada; la evaluacion del paper se basa en 300 prompts de infografia, no en dominios generales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3-VL-8B-Instruct, cuya licencia no se detalla aqui.
- Caveat para produccion: este repositorio es una conversion de formato realizada por un tercero (divinetribe); la calidad del modelo no ha sido modificada, pero el soporte y las garantias dependen del autor de la conversion. El formato MLX limita el despliegue a Apple Silicon.
- El ejemplo de control de calidad de pose en la model card es imperfecto segun el propio autor (coloca las manos en la cintura en lugar de en guardia completa), lo que ilustra que el modelo puede cometer errores de interpretacion visual.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que lo requieran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Checkpoint original de Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Pagina del proyecto AesCode: https://microsoft.github.io/AesCode/
- Codigo de AesCode: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor de la conversion: https://github.com/nicedreamzapp/claude-code-local
