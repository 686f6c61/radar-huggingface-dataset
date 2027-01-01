# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B-MLX-bf16 es la conversion a bf16 del checkpoint original microsoft/AesCode-8B para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. AesCode-8B es un modelo multimodal (imagen-texto-a-texto) de 8,77 mil millones de parametros desarrollado por Microsoft sobre la base de Qwen3-VL-8B-Instruct, orientado a la generacion de artefactos visuales (diapositivas, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable.

El interés del modelo radica en que combina percepcion visual con generacion de codigo de maquetacion: recibe una captura de pantalla o diseno grafico y devuelve el HTML y CSS correspondientes. Se entreno con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa con supervisión grafada y recompensas multimodales desacopladas. Esta variante bf16 mantiene intacto el tower de vision y conserva todos los pesos en precision original, sin cuantizacion.

El repositorio ocupa 17,5 GB en cuatro shards con 750 tensores y se publica bajo licencia Apache-2.0. Es relevante para desarrolladores que trabajan en macOS que necesitan ejecutar localmente un modelo de vision-codigo sin recurrir a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (vision tower qwen3_vl + decoder qwen3_vl_text) |
| Parametros totales | 8.767.123.696 (aprox. 8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar (esta variante); disponibles versiones 8-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16, 4 shards, 750 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL: un tower de vision `qwen3_vl` que alimenta un decoder de texto `qwen3_vl_text`, empaquetado como `Qwen3VLForConditionalGeneration`. El modelo base original es Qwen/Qwen3-VL-8B-Instruct, sobre el que Microsoft entreno AesCode-8B. En esta conversion a MLX se ha conservado el tower de vision completo y todos los pesos en bf16.

El entrenamiento del AesCode-8B original consistio en cold-start SFT seguido de GDPO (Group Direct Preference Optimization) sobre siete canales de recompensa. La supervision se estructuro en forma de grafo para separar requisitos semanticos de señales visuales, con recompensas multimodales desacopladas entre el track programatico (Text, Bound, Chart) y la checklist visual (Content, Layout, Style). La innovacion principal es ese desacople de recompensas que permite optimizar por separado correccion estructural del HTML y fidelidad visual respecto al diseno de entrada.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: reconstruye capturas de pantalla o disenos graphic como ficheros HTML/CSS.
- Razonamiento visual: lectura de imagenes con detalle (incluyendo translucencias, poses y elementos superpuestos).
- Generacion de texto a partir de imagen: descripcion, alt-text y analisis de contenido visual.
- Generacion de codigo en general dentro del ambito de maquetacion web.
- Soporte multimodal imagen-texto-a-texto segun el pipeline declarado.
- Modo solo texto operativo (ejecutando con `num_images=0`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de disenos a HTML/CSS: el modelo recibe una captura de pantalla o mockup y devuelve un fichero HTML unico con los estilos. Adecuado porque su entrenamiento se optimiza explicitamente para fidelidad visual y correccion estructural del codigo generado.
- Generacion de alt-text accesible: dada una imagen, el modelo produce descripciones textuales utiles para accesibilidad web, aprovechando la ruta de vision que ya se usa para maquetacion.
- Control de calidad por vision: el model card documenta un caso real de QC sobre un frame de videojuego de movimiento, verificando si la pose de un avatar translucido corresponde a una postura humana sin miembros extra ni articulaciones invertidas.
- Prototipado rapido de dashboards e informes: generar artefactos HTML editables a partir de bocetos o referencias visuales, utiles para equipos de producto que necesitan artefactos modificables y verificables.
- Automatizacion de documentacion visual: transformar capturas en fragmentos HTML con estilos reutilizables para documentacion tecnica o wikis internas.
- Generacion local en macOS: desarrolladores con Apple Silicon que necesiten ejecutar un modelo multimodal de 8,8B sin enviar imagenes a servicios externos.
- Aplicaciones interactivas on-device: pipelines de diseño asistido donde un usuario carga una imagen y obtiene codigo HTML/CSS sin latencia de red, aprovechando la ejecucion nativa en MLX.

## Benchmarks y rendimiento

Resultados publicados en el paper de AesCode (arXiv:2610.18860) sobre 300 prompts de infografias, con evaluacion programatica (Rule: Text, Bound, Chart) y checklist visual (Content, Layout, Style), promediados sobre tres generaciones sin seleccion:

| Modelo | Rule | Overall | Notas |
|---|---|---|---|
| AesCode-8B | 90,07 | 82,94 | Mejora Visual en 31,1 puntos respecto al backbone Qwen3-VL-8B reference-conditioned |
| GPT-5.5 (reference-conditioned) | no disponible | 81,28 | Fila de la misma tabla del paper |
| Claude Opus 4.8 (reference-conditioned) | no disponible | 80,39 | Fila de la misma tabla del paper |

El paper reporta que AesCode-8B supera en Overall a las filas reference-conditioned de GPT-5.5 y Claude Opus 4.8 en dicha evaluacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta variante bf16: en torno a 17,5 GB solo de pesos, mas overhead de activaciones; se recomienda al menos 24 GB de memoria unificada en Apple Silicon para ejecucion comoda.
- El autor indica que la version 8-bit esta pensada para maquinas de 16 GB y la 4-bit para maquinas de 8 GB.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no aplica a GPUs NVIDIA en esta variante concreta porque los pesos son MLX.
- No cabe en GPUs consumer NVIDIA sin conversion previa a formatos soportados (no disponible en la informacion proporcionada).
- Opciones de despliegue: mlx-vlm (libreria oficial del repo); otros runtimes como vLLM, llama.cpp, Ollama o TGI no estan documentados para esta variante MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall AesCode eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (microsoft/AesCode-8B) | 8,8B | no disponible | 82,94 | Apache-2.0 | Hugging Face (microsoft/AesCode-8B) |
| Qwen3-VL-8B-Instruct (backbone) | 8,8B aprox. | no disponible | 31,1 puntos por debajo en Visual | Apache-2.0 (segun model card del autor) | Hugging Face (Qwen/Qwen3-VL-8B-Instruct) |
| GPT-5.5 (reference-conditioned) | no disponible | no disponible | 81,28 | propietaria | API |
| Claude Opus 4.8 (reference-conditioned) | no disponible | no disponible | 80,39 | propietaria | API |

Esta variante (divinetribe/AesCode-8B-MLX-bf16) ofrece los mismos pesos que AesCode-8B pero en formato MLX bf16 con el tower de vision intacto, orientada a Apple Silicon. Existen tambien AesCode-8B-MLX-8bit y AesCode-8B-MLX-4bit del mismo autor para maquinas con menos memoria.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo entrenado por el autor del repo: toda la calidad proviene del AesCode-8B original de Microsoft.
- Orientado principalmente a generacion de HTML/CSS y artefactos visuales; su rendimiento fuera de ese dominio (razonamiento general, matematicas, codigo no web) no esta documentado.
- Longitud de contexto no especificada en la informacion disponible: no se debe asumir un valor concreto en produccion.
- Idiomas soportados no especificados; no asumir cobertura multilingue.
- Riesgo de alucinacion en descripciones visuales y en codigo generado: el propio model card describe la salida en el ejemplo de QC como "una lectura genuina e imperfecta", lo que sugiere que el modelo puede cometer errores sutiles de percepcion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y manteniendo avisos de licencia; verificar el cumplimiento al redistribuir.
- Requiere entorno Apple Silicon con MLX: no es directamente usable en GPUs NVIDIA sin convertir pesos a otro formato.
- El tamaño de 17,5 GB exige maquinas con suficiente memoria unificada; en equipos de 16 GB o menos es necesario recurrir a las variantes 8-bit o 4-bit.
- Este modelo forma parte de un proyecto mayor ("Claude Code Local") del mismo autor; revisar el alcance y dependencias si se integra en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Version 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base original: https://huggingface.co/microsoft/AesCode-8B
- Backbone Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper AesCode (arXiv:2610.18860): https://arxiv.org/abs/2610.18860
- Project page AesCode: https://microsoft.github.io/AesCode/
- Codigo AesCode: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
