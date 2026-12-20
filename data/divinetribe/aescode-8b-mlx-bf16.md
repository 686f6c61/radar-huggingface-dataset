# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B es un modelo multimodal vision-lenguaje de 8.800 millones de parametros desarrollado por Microsoft (autoria del checkpoint original `microsoft/AesCode-8B`) y convertido a formato MLX en bf16 por el usuario `divinetribe`. Su proposito es la generacion de artefactos visuales ricos en informacion —presentaciones, posters, dashboards e informes— como HTML/CSS estructurado, editable y verificable, partiendo de una imagen, un diseno o una captura de pantalla.

El modelo parte de `Qwen/Qwen3-VL-8B-Instruct` como backbone y se entrena mediante SFT con arranque en frio seguido de GDPO (un esquema de optimizacion por preferencias) sobre siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervision estructurada en grafo y recompensas multimodales desacopladas.

Esta ficha corresponde a la conversion MLX en bf16 completo (750 tensores, 17,5 GB en cuatro shards), que conserva la torre de vision intacta para ejecutarse en Apple Silicon con la libreria `mlx-vlm`. Existen tambien variantes cuantizadas de 8 y 4 bits del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3VLForConditionalGeneration` (torre de vision `qwen3_vl` + decodificador `qwen3_vl_text`, transformer multimodal) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo); existen variantes MLX 8-bit y 4-bit en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, 750 tensores, 4 shards, 17,5 GB) |

## Arquitectura y entrenamiento

AesCode-8B es un transformer multimodal de tipo vision-lenguaje: una torre de vision `qwen3_vl` que alimenta a un decodificador de texto `qwen3_vl_text`, todo bajo la clase `Qwen3VLForConditionalGeneration`. El backbone de partida es `Qwen/Qwen3-VL-8B-Instruct` de Alibaba.

El entrenamiento se describe en el articulo *AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards* (arXiv:2610.18860). El proceso combina un SFT de arranque en frio con una fase posterior de GDPO optimizada sobre siete canales de recompensa. La innovacion central es la separacion de requisitos semanticos y senales visuales mediante supervision estructurada en grafo y recompensas multimodales desacopladas, lo que permite puntuar por separado el cumplimiento de reglas programaticas (texto, limites, graficos) y la calidad visual (contenido, maquetacion, estilo).

La conversion alojada en este repositorio es unicamente un cambio de formato a MLX en precision bf16, sin cuantizacion, conservando la torre de vision. El autor declara que no ha modificado la calidad del modelo original.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes, disenos o capturas de pantalla.
- Generacion de artefactos visuales estructurados: presentaciones, posters, dashboards e informes.
- Comprension de imagen y texto (pipeline `image-text-to-text`).
- Generacion de texto solo-texto (con `num_images=0` y sin argumento de imagen).
- Generacion de texto alternativo (alt-text) a partir de imagenes.
- Razonamiento visual de calidad: el ejemplo de la model card muestra evaluacion de poses humanas sobre una superposicion translucida, detectando extremidades extra o articulaciones invertidas.
- Capacidad conversacional y de generacion de codigo, segun las etiquetas del repositorio.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo recibe una imagen de una pantalla y devuelve un unico archivo HTML/CSS equivalente, util para prototipado rapido y migracion de disenos a codigo.
- Generacion de dashboards e informes visuales: a partir de una especificacion textual o una referencia visual, produce HTML editable y verificable con estructura de datos y maquetacion.
- Control de calidad visual automatizado: el ejemplo de la model card demuestra evaluacion de poses en un juego de movimiento, detectando extremidades extra o articulaciones invertidas; el mismo patron sirve para validar renders o maquetas.
- Accesibilidad: generacion de alt-text descriptivo a partir de imagenes, integrable en pipelines de publicacion de contenido.
- Prototipado de posters y material grafico: conversion de bocetos o referencias en HTML/CSS editable sin depender de herramientas de diseno.
- Automatizacion de documentacion tecnica: a partir de diagramas o capturas de arquitectura, generar paginas HTML con texto y estructura.
- Ejecucion local en Apple Silicon: al estar en formato MLX, encaja en flujos de desarrollo en macOS que requieren inferencia sin conexion y sin GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia del articulo de AesCode: 300 prompts de infografia puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una lista de comprobacion `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B | GPT-5.5 (con referencia) | Claude Opus 4.8 (con referencia) |
|---|---|---|---|
| Overall | 82,94 | 81,28 | 80,39 |
| Rule | 90,07 | no disponible | no disponible |
| Visual | mejora de +31,1 puntos sobre el backbone Qwen3-VL-8B | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/peso en disco para esta variante bf16: 17,5 GB en cuatro shards; requiere memoria unificada suficiente para cargar los pesos completos mas el estado de inferencia.
- Destinado a Apple Silicon mediante `mlx-vlm`; no es un formato para GPU NVIDIA.
- Variantes recomendadas por el autor para equipos con menos memoria: 8-bit (aproximadamente la mitad de tamano, para maquinas de 16 GB) y 4-bit (la mas pequena, para maquinas de 8 GB).
- Opciones de despliegue: `mlx-vlm` (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (este repo, MLX bf16) | 8,8B | no disponible | Generacion de HTML/CSS visual a partir de imagen | Apache-2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-8B | 8,8B | no disponible | Checkpoint original | Apache-2.0 | Hugging Face (microsoft) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Backbone vision-lenguaje general | no disponible en la informacion | Hugging Face (Qwen) |

La comparativa con modelos de la misma categoria fuera de este linaje no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que el ejemplo de control de calidad de poses es una lectura "genuina e imperfecta": situo las manos en la cintura en lugar de en posicion de guardia completa.
- Los benchmarks reportados son de evaluacion propia del articulo y sobre un dominio especifico (infografias); no deben extrapolarse a tareas generales de codigo o razonamiento.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-VL-8B-Instruct hereda las caracteristicas de ese backbone.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados; la model card esta en ingles y no especifica cobertura multilingue.
- Esta variante es exclusiva de MLX/Apple Silicon; no es directamente desplegable en infraestructura NVIDIA sin reconversion.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion del checkpoint original de Microsoft y del backbone Qwen.
- El repositorio tiene 0 likes y 657 descargas en el momento de la consulta; es una conversion de terceros, no un lanzamiento oficial de Microsoft.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Checkpoint original: https://huggingface.co/microsoft/AesCode-8B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Articulo: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
