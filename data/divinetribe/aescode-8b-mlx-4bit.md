# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es la cuantizacion en 4 bits para MLX del modelo multimodal AesCode-8B de Microsoft, un vision-language model especializado en generar artefactos visuales (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado y editable. El modelo parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO con siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervision estructurada en grafo y recompensas desacopladas entre modalidades.

Este repositorio concreto, publicado por divinetribe, es una conversion a MLX con cuantizacion mixta de 5,256 bits por peso de media (group size 64), manteniendo el vision tower intacto para que el modelo pueda leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente en Apple Silicon. Ocupa 5,4 GB en dos shards y esta pensado para maquinas de 8 GB de memoria unificada.

Su relevancia actual radica en que ofrece una via practica de ejecutar un modelo de generacion de codigo estetico multimodal en hardware de consumo Apple, con licencia Apache-2.0 y una evaluacion publicada en el paper de AesCode (arXiv:2610.18860) que situa al modelo base de 8B por encima de referencias como GPT-5.5 y Claude Opus 4.8 en su benchmark especifico de generacion de infografias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (vision tower qwen3_vl + decoder qwen3_vl_text) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX mixta (5,256 bits por peso de media, group size 64); existen builds bf16 y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards, 5,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer vision-language de tipo `Qwen3VLForConditionalGeneration`: un vision tower `qwen3_vl` que alimenta un decoder de texto `qwen3_vl_text`, con 8,8B parametros totales. Parte de Qwen3-VL-8B-Instruct (Qwen team, Alibaba) como backbone y Microsoft lo entrena en dos fases: un cold-start SFT seguido de GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa. La innovacion tecnica destacada es la separacion de requisitos semanticos y senales visuales mediante supervision estructurada en grafo y recompensas desacopladas entre modalidades, lo que permite optimizar por separado la correccion estructural del codigo (etiquetas, limites, graficos) y su calidad estetica (contenido, layout, estilo).

La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. Esta version concreta es una cuantizacion MLX de 4 bits con precision mixta: las capas sensibles se mantienen a mayor precision y el vision tower se conserva intacto, de modo que la capacidad de lectura de imagenes no se degrada de forma apreciable. El autor indica que esta build paso la misma prueba de vision que las versiones bf16 y 8-bit antes de publicarse.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: lee un diseno, captura de pantalla o mockup y devuelve el marcado estructurado correspondiente.
- Generacion de artefactos visuales ricos en informacion: slides, posters, dashboards e informes como HTML/CSS editable y verificable.
- Comprension de imagenes: descripcion de contenido visual, lectura de poses, generacion de alt-text.
- Razonamiento multimodal: responde preguntas de control de calidad sobre imagenes (por ejemplo, verificar si una figura dibujada corresponde a una pose humana correcta).
- Generacion de texto puro: funciona sin imagen pasando `num_images=0` y sin argumento `image=`.
- Capacidades de codigo en general, heredadas del backbone Qwen3-VL-8B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision, audio: vision confirmada; thinking y audio no disponibles.

## Casos de uso

- Reconstruccion de mockups a codigo: un disenador sube una captura de su mockup en Figma y el modelo devuelve un unico archivo HTML con el CSS embebido, listo para iterar. Es adecuado porque el modelo esta entrenado especificamente para mapear pixeles a marcado estructurado.
- Generacion de dashboards y paneles de datos: a partir de una imagen de referencia o una descripcion, produce HTML/CSS con estructura de rejilla, graficos y jerarquia visual, aprovechando la supervision en grafo del entrenamiento.
- Creacion de presentaciones y posters: dado un brief visual o una imagen de inspiracion, genera slides o posters como HTML editable, lo que permite exportar a PDF o incrustar en un CMS.
- Generacion de alt-text accesible: el modelo describe el contenido de una imagen en texto, util para pipelines de accesibilidad web que necesitan atributos `alt` significativos.
- Control de calidad visual automatizado: verificar si una imagen generada o capturada cumple criterios estructurales (poses correctas, ausencia de artefactos, coherencia de layout), como demuestra el ejemplo de pose-match QC de la model card.
- Prototipado rapido en local sobre Apple Silicon: con 5,4 GB y MLX, un desarrollador puede ejecutar el modelo en un Mac de 8 GB para iterar sobre disenos sin depender de APIs externas ni enviar imagenes a la nube.
- Educacion y demos interactivas: mostrar en tiempo real como una imagen se convierte en codigo, con latencia local y sin coste por token.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia de AesCode en el paper (300 prompts de infografia, pistas programaticas `Rule` y checklist `Visual`, media de tres generaciones sin seleccion). Corresponden al modelo base de 8B, no a esta cuantizacion de 4 bits.

| Metrica | AesCode-8B | GPT-5.5 (referencia) | Claude Opus 4.8 (referencia) |
|---|---|---|---|
| Overall | 82,94 | 81,28 | 80,39 |
| Rule | 90,07 | no disponible | no disponible |
| Visual (mejora vs Qwen3-VL-8B) | +31,1 puntos | no disponible | no disponible |

El autor advierte que la cuantizacion a 4 bits intercambia algo de precision por tamano, por lo que las puntuaciones exactas de esta build pueden diferir de las del modelo base. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,4 GB de pesos en 4 bits; con overhead de ejecucion, unos 6-7 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; el autor indica que esta build esta pensada para maquinas de 8 GB.
- GPU NVIDIA: no soportadas por esta build concreta (es MLX); para CUDA habria que usar el checkpoint original de Microsoft en otro runtime.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8 GB o mas; no aplica a GPUs discretas por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (libreria oficial de esta build); llama.cpp, vLLM, Ollama y TGI no estan indicados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit | 8,8B | no disponible | Vision + generacion de HTML/CSS estetico | Apache-2.0 | Hugging Face (MLX) |
| AesCode-8B (Microsoft) | 8,8B | no disponible | Vision + generacion de HTML/CSS estetico | Apache-2.0 | Hugging Face (safetensors) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-language general | no disponible | Hugging Face |
| AesCode-8B-MLX-bf16 / 8bit | 8,8B | no disponible | Misma tarea, mayor precision | Apache-2.0 | Hugging Face (MLX) |

La comparativa mas directa es con las otras builds del mismo modelo: la bf16 ofrece calidad completa a costa de mas memoria y la 8-bit es el punto intermedio. Frente a Qwen3-VL-8B-Instruct, AesCode mejora la calidad visual en su benchmark especifico en 31,1 puntos, segun el paper.

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la precision respecto a bf16; el autor recomienda bf16 o 8-bit si la calidad es prioritaria.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen3-VL-8B-Instruct, es previsible que arrastre sesgos del backbone y de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en generacion de HTML/CSS puede producir marcado que parece correcto pero no renderiza como se espera.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta ventana de contexto ni cobertura linguistica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Microsoft y de Qwen3-VL-8B-Instruct.
- Dependencia de plataforma: esta build solo funciona con MLX en Apple Silicon; no es portable a CUDA sin reconvertir.
- El modelo esta especializado en generacion de codigo estetico; para tareas generales de texto o razonamiento conviene un modelo de proposito general.
- La model card incluye estadisticas promocionales del autor (estrellas en GitHub, descargas) que no son indicadores de calidad tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base en Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo de Microsoft: https://github.com/microsoft/AesCode
- Backbone Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Build bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Build 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repo claude-code-local: https://github.com/nicedreamzapp/claude-code-local
