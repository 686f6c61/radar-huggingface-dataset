# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B-MLX-bf16 es la conversion a formato MLX en precision completa (bf16) del modelo AesCode-8B de Microsoft, un modelo multimodal de vision y lenguaje orientado a la generacion de codigo estetico. El modelo original parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, con el objetivo de producir artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable.

La relevancia de esta version concreta es practica: conserva el vision tower intacto y todos los pesos en bf16 original, sin cuantizacion, para ejecutarse de forma nativa en Apple Silicon mediante la libreria mlx-vlm. Con 8.767.123.696 parametros, 750 tensores y 17,5 GB repartidos en cuatro shards, es la variante de mayor calidad de la familia de conversiones MLX publicadas por el mismo autor, que incluye versiones de 8 bits y 4 bits para equipos con menos memoria.

El modelo resuelve un problema especifico: leer una captura de pantalla o un diseno y devolver el HTML/CSS correspondiente, ademas de generar alt-text y otros artefactos visuales estructurados. Su evaluacion propia reporta un Overall de 82,94 en el benchmark de la publicacion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (vision tower qwen3_vl + decoder qwen3_vl_text) |
| Parametros totales | 8.767.123.696 (aproximadamente 8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; existen variantes 8-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 750 tensores, 4 shards, 17,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL: un vision tower `qwen3_vl` que alimenta un decoder de texto `qwen3_vl_text`, empaquetado bajo la clase `Qwen3VLForConditionalGeneration`. El checkpoint base es Qwen3-VL-8B-Instruct del equipo Qwen, sobre el que Microsoft entreno AesCode-8B. El entrenamiento combina una fase de SFT de arranque en frio con una fase de optimizacion GDPO sobre siete canales de recompensa, disenada para separar requisitos semanticos de senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas.

La innovacion tecnica destacable es ese desacoplamiento de recompensas entre modalidades, que permite optimizar simultaneamente la correccion estructural del codigo generado (reglas de texto, limites y graficos) y su calidad visual percibida (contenido, layout y estilo). La conversion a MLX bf16 es el unico trabajo realizado en este repositorio: no hay cuantizacion ni modificacion de pesos, y el vision tower se mantiene completo.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes, capturas de pantalla o disenos.
- Generacion de artefactos visuales estructurados: slides, posters, dashboards e informes.
- Comprension de imagen y texto (pipeline image-text-to-text) con salida conversacional.
- Generacion de alt-text a partir de imagenes.
- Inspeccion visual y control de calidad sobre imagenes, incluyendo lectura de detalles finos como translucidez, posturas y composicion.
- Modo solo texto disponible (con `num_images=0` y sin argumento `image=`).
- Capacidades de razonamiento y generacion de codigo heredadas del backbone Qwen3-VL-8B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: se introduce una screenshot de una web o app y el modelo devuelve un unico archivo HTML con el marcado y los estilos, lo que acelera prototipado y migraciones de UI.
- Generacion de dashboards e informes: el modelo produce HTML/CSS editable y verificable para paneles de datos, aprovechando su entrenamiento especifico en artefactos visuales ricos en informacion.
- Creacion de posters y presentaciones: a partir de una descripcion textual o una imagen de referencia, genera composiciones estructuradas que pueden editarse y versionarse como codigo.
- Accesibilidad y alt-text automatizado: dado un conjunto de imagenes, genera descripciones textuales para atributos alt, usando la misma ruta de vision que emplea para leer disenos.
- Control de calidad visual en pipelines de medios: el ejemplo documentado de pose-match QC muestra que puede evaluar si una figura dibujada sobre una escena de camara es anatomicamente plausible, lo que sirve para validacion automatica de contenido.
- Prototipado local en Apple Silicon: al ejecutarse con mlx-vlm en bf16, permite iterar sobre disenos sin enviar imagenes a servicios en la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo front-end asistida por imagen en flujos de desarrollo: integrable en herramientas locales tipo asistente de codigo para convertir mockups en maquetacion.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia de AesCode en la publicacion arXiv:2610.18860: 300 prompts de infografia puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B |
|---|---|
| Overall | 82,94 |
| Rule | 90,07 |
| Mejora de Visual sobre el backbone Qwen3-VL-8B con referencia | +31,1 puntos |

La publicacion reporta ademas que este resultado de 8B supera en la misma tabla a GPT-5.5 (81,28) y Claude Opus 4.8 (80,39) en configuracion condicionada por referencia. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo ocupa 17,5 GB en pesos, por lo que se necesita memoria unificada o VRAM por encima de esa cifra mas margen para el contexto y las imagenes.
- Las variantes del mismo autor reducen el requisito: 8-bit ocupa aproximadamente la mitad y esta pensada para equipos de 16 GB; 4-bit es la mas pequena y apunta a equipos de 8 GB.
- GPU recomendadas: no disponible para CUDA; esta build esta orientada a Apple Silicon mediante MLX.
- Cabe en consumer GPU: no aplica a esta build MLX; para GPUs NVIDIA habria que usar el checkpoint original microsoft/AesCode-8B en safetensors.
- Opciones de despliegue: mlx-vlm (libreria declarada en el repo); vLLM, llama.cpp, Ollama o TGI no estan documentados para esta conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-bf16 | 8,8B | no disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-8B | 8,8B | no disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face, checkpoint original |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| AesCode-8B-MLX-8bit / 4bit | 8,8B | no disponible | Misma tarea, cuantizado | Apache-2.0 | Hugging Face, formato MLX |

La diferencia clave frente al checkpoint original es el formato: esta build solo anade la conversion a MLX bf16 para ejecucion en Apple Silicon, sin cambios de calidad. Frente al backbone Qwen3-VL-8B-Instruct, AesCode incorpora el entrenamiento especifico con GDPO que mejora la calidad visual en 31,1 puntos segun la publicacion.

## Limitaciones y advertencias

- La evaluacion disponible es la propia del autor del modelo original (300 prompts de infografia), no una evaluacion independiente.
- El ejemplo de QC visual documentado muestra un acierto genuino pero imperfecto: situo las manos en la cintura en lugar de en posicion de guardia completa, lo que indica que la lectura de detalles finos puede fallar.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- Riesgo de alucinacion en la reconstruccion de interfaces: el HTML/CSS generado puede no corresponder exactamente al diseno de entrada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3-VL-8B-Instruct, cuya licencia no se detalla en la informacion disponible.
- Esta build esta atada al ecosistema MLX y Apple Silicon; no es directamente desplegable en infraestructura CUDA sin recurrir al checkpoint original.
- El modelo esta especializado en generacion de codigo estetico; para tareas generales de texto o razonamiento conviene evaluar el backbone Qwen3-VL-8B-Instruct.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Checkpoint original: https://huggingface.co/microsoft/AesCode-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
