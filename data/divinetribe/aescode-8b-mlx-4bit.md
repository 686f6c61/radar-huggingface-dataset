# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion 4-bit en MLX del checkpoint multimodal microsoft/AesCode-8B, publicada por el usuario divinetribe. El modelo original parte de Qwen3-VL-8B-Instruct y se ha entrenado para generar artefactos visuales ricos en informacion (presentaciones, carteles, paneles, informes) como HTML/CSS estructurado, editable y verificable. Esta conversion mantiene intacta la torre de vision y cuantiza el resto de los pesos en precision mixta (5,256 bits por peso de media, tamano de grupo 64), con dos fragmentos y un total de 5,8 GB en el repositorio.

La arquitectura es `Qwen3VLForConditionalGeneration` (torre de vision `qwen3_vl` mas decodificador `qwen3_vl_text`), con aproximadamente 8,8 mil millones de parametros: el modelo lee un diseno o una captura de pantalla y devuelve el HTML/CSS correspondiente, ademas de soportar generacion de texto puro. El objetivo de esta variante 4-bit es poder ejecutar el modelo en equipos Apple Silicon de 8 GB de memoria unificada mediante la libreria mlx-vlm, siendo la version bf16 la de maxima calidad y la 8-bit la intermedia de la familia de conversiones.

Su relevancia actual radica en que el modelo base demuestra que la generacion de codigo estetico puede entrenarse con recompensas multimodales desacopladas (GDPO sobre siete canales) y alcanzar en la evaluacion del paper un resultado global de 82,94 en 300 prompts de infografias, por encima de filas de referencia de GPT-5.5 y Claude Opus 4.8 en la misma tabla. Esta version cuantizada permite probar ese flujo completo en portatiles Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8,8 mil millones (modelo base); recuento del repo sin verificar |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX en precision mixta (5,256 bits/peso de media, group size 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, dos fragmentos, 5,8 GB en el repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3VLForConditionalGeneration`: una torre de vision `qwen3_vl` que codifica las imagenes de entrada y las proyecta hacia el decodificador de texto `qwen3_vl_text`, de tipo transformer. El punto de partida es Qwen3-VL-8B-Instruct, del equipo Qwen, y el checkpoint de referencia es microsoft/AesCode-8B. El entrenamiento de AesCode consiste en un SFT de arranque en frio seguido de GDPO (politica de optimizacion con recompensas desacopladas) sobre siete canales de recompensa, con supervision en forma de grafo que separa los requisitos semanticos de las senales visuales. Segun la model card, uno de los aportes es el desacople de recompensas entre modalidades.

En esta publicacion concreta, la innovacion tecnica esta en la cuantizacion: los pesos se comprimen a 4 bits de media con precision mixta, manteniendo las capas sensibles a mayor precision y la torre de vision sin cuantizar, con tamano de grupo 64. El autor indica que paso una comprobacion de lectura de poses con imagenes antes de publicarla y que el modelo leyo correctamente la figura; la conclusion de la prueba (lectura de transparencias, articulaciones y extremidades) se atribuye al modelo base y no al proceso de cuantizacion.

## Capacidades

- Generacion de HTML y CSS estructurado, editable y verificable a partir de una imagen o de una instruccion de texto.
- Generacion de artefactos visuales ricos en informacion como presentaciones, carteles, paneles e informes.
- Comprension de imagenes (image-text-to-text): lectura de capturas de pantalla, disenos y fotogramas, con preguntas de control de calidad sobre lo visto.
- Generacion de texto puro cuando se invoca con `num_images=0` y sin argumento `image`.
- Generacion de alt-text para imagenes.
- Razonamiento multimodal de un solo paso centrado en la correspondencia entre requisitos semanticos y apariencia visual.
- Conversacion: la model card la etiqueta como conversacional y la libreria `mlx-vlm` aplica plantilla de chat.
- Capacidades de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: se pasa una captura de pantalla o un mockup y el modelo devuelve un unico archivo HTML con el marcado y los estilos, util para prototipado rapido y migraciones de diseno sin rediseno manual.
- Generacion de infografias y paneles para documentacion tecnica: el modelo convierte descripciones de datos y requisitos en HTML/CSS con estructura, graficos y texto, lo que permite versionar los artefactos en el repositorio.
- Auditoria visual automatizada en aplicaciones de vision por ordenador: la model card documenta una prueba de control de calidad de poses en la que el modelo responde a preguntas sobre extremidades extra, rodillas cruzadas o articulaciones invertidas a partir de un fotograma.
- Accesibilidad web: a partir de una imagen o captura se generan descripciones alt-text, utiles para pipelines de revision de accesibilidad.
- Desarrollo local en Apple Silicon sin GPU: con 5,8 GB en dos fragmentos y soporte en `mlx-vlm`, el modelo cabe en equipos de 8 GB de memoria unificada para experimentar con generacion de HTML/CSS en local.
- Prototipado de slides y posters a partir de bocetos o referencias: con una imagen de referencia se obtiene una primera version del artefacto, despues revisable como codigo.
- Evaluacion de capacidades de lectura de imagenes en investigacion: el modelo permite repetir el protocolo de evaluacion del paper (300 prompts de infografias con rejilla Rule y lista Visual) como punto de partida para pruebas comparativas propias.

## Benchmarks y rendimiento

Los unicos datos publicados que aplican corresponden al modelo base AesCode-8B en la evaluacion del paper arXiv:2610.18860, no especificamente a esta conversion 4-bit. El propio autor advierte de que las puntuaciones exactas de la version cuantizada pueden variar.

| Benchmark | Metrica | AesCode-8B | GPT-5.5 (referencia condicionada) | Claude Opus 4.8 |
|---|---|---|---|---|
| Evaluacion AesCode (300 prompts de infografias) | Overall | 82,94 | 81,28 | 80,39 |
| Evaluacion AesCode | Rule (Text, Bound, Chart) | 90,07 | No disponible | No disponible |
| Evaluacion AesCode | Visual (Content, Layout, Style) | Mejora de 31,1 puntos sobre Qwen3-VL-8B | No disponible | No disponible |

En la prueba cualitativa de lectura de poses documentada en la model card, la respuesta del modelo 4-bit leyo correctamente la transparencia de la superposicion, la postura de rodillas y pies y respondio a la pregunta completa; al igual que en las versiones bf16 y 8-bit, situo los brazos bajos en lugar de levantados, lo que el autor atribuye al modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 5,8 GB en safetensors con dos fragmentos, lo que establece un limite inferior de memoria en torno a esa cifra mas el overhead de ejecucion.
- La model card indica que la version 4-bit es la adecuada para equipos de 8 GB de memoria unificada, tipicamente Mac con Apple Silicon, dado que la libreria es `mlx-vlm`.
- No se dispone de requisitos para GPU dedicadas (A100, H100, RTX 4090) en la informacion proporcionada: las conversiones MLX estan pensadas para el framework MLX de Apple.
- Opciones de despliegue: `mlx-vlm` (libreria principal, con ejemplo de carga y generacion en la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/AesCode-8B-MLX-4bit | 8,8B (base) | MLX 4-bit, 5,8 GB | Si, torre intacta | Apache 2.0 | Hugging Face, libreria mlx-vlm |
| divinetribe/AesCode-8B-MLX-8bit | 8,8B (base) | MLX 8-bit | Si | Apache 2.0 | Hugging Face |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B (base) | MLX bf16 | Si | Apache 2.0 | Hugging Face |
| microsoft/AesCode-8B | 8,8B | safetensors (original) | Si | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | safetensors (original) | Si | No indicada en la informacion disponible | Hugging Face |

La diferencia entre las variantes MLX es unicamente de precision y tamano: la 4-bit es la mas pequena (5,8 GB en el repo) y degrada ligeramente la calidad, la 8-bit es intermedia y la bf16 conserva la calidad completa. Frente al Qwen3-VL-8B-Instruct base de referencia, AesCode-8B mejora la metrica Visual en 31,1 puntos segun el paper. El contexto y los idiomas de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit reduce la precision respecto a las versiones 8-bit y bf16; la propia model card advierte de que las puntuaciones exactas de benchmarks pueden moverse.
- El modelo situo los brazos bajos en lugar de levantados en la prueba de lectura de poses, comportamiento atribuido al modelo base y presente tambien en las versiones sin cuantizar.
- El recuento de parametros del repositorio esta sin verificar, por lo que la inferencia de tamano de pesos y VRAM debe hacerse desde el tamano de safetensors (5,8 GB) y no desde ese recuento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, aunque no se documentan restricciones adicionales del autor original ni avisos sobre las politicas de uso del modelo base Qwen.
- Al ser una conversion MLX, el despliegue en produccion esta limitado al ecosistema Apple Silicon y a la libreria `mlx-vlm`; no hay evidencia en la informacion proporcionada de soporte para servidores Linux con GPU.
- Las cifras de benchmark citadas corresponden al modelo base AesCode-8B, no a esta version cuantizada, y no se han comprobado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-8B
- Modelo preentrenado de referencia: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo de AesCode: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
