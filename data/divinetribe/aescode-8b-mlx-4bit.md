# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal AesCode-8B de Microsoft, orientado a la generacion de codigo a partir de imagenes. El modelo base parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias con recompensas desacopladas) sobre siete canales de recompensa, con el objetivo de producir artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable.

Esta variante concreta, publicada por el usuario divinetribe, mantiene intacta la torre de vision mientras cuantiza el decodificador de texto a 4 bits con precision mixta (5,256 bits por peso de media, group size 64), reduciendo el peso a unos 5,4 GB repartidos en dos shards. El resultado es un modelo de 8,8B parametros ejecutable en maquinas Apple Silicon con 8 GB de memoria unificada mediante la libreria mlx-vlm, pensado para leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente.

Su relevancia actual radica en que demuestra que la generacion de codigo visual de alta calidad puede comprimirse a 4 bits sin perder la capacidad de lectura de imagen, y en que el modelo base reporta resultados competitivos frente a modelos propietarios de referencia en la evaluacion propia del paper (Overall 82,94 y Rule 90,07 sobre 300 prompts de infografia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8,8B (modelo base); cuantizacion de 4 bits con precision mixta |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con precision mixta (5,256 bits por peso de media, group size 64); existen variantes bf16 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, ~5,8 GB de repo) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3-VL de tipo vision-language, con una torre de vision qwen3_vl que alimenta un decodificador de texto qwen3_vl_text, bajo la clase `Qwen3VLForConditionalGeneration`. El checkpoint fuente es microsoft/AesCode-8B, que a su vez parte de Qwen/Qwen3-VL-8B-Instruct. El entrenamiento del modelo base combina una fase de SFT de arranque en frio con una fase de GDPO (optimizacion de preferencias con recompensas desacopladas) sobre siete canales de recompensa, separando los requisitos semanticos de las senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas.

La conversion a MLX cuantiza el decodificador a 4 bits manteniendo las capas sensibles a mayor precision y conservando la torre de vision sin cuantizar, de modo que la lectura de imagenes no se degrada. El autor indica que esta build de 4 bits supero la misma prueba de lectura de pose que las versiones bf16 y 8 bits antes de publicarse, y que el unico error observado (colocar los brazos abajo en lugar de arriba) es un rasgo del modelo, no de la cuantizacion.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: reconstruye disenos, capturas de pantalla e infografias como artefactos editables y verificables.
- Comprension de imagen y texto (image-text-to-text): lectura de figuras, poses, translucencias y elementos de diseno.
- Generacion de texto puro: funciona en modo solo texto pasando `num_images=0` y sin argumento `image`.
- Generacion de alt-text a partir de imagenes.
- Razonamiento visual con verificacion de requisitos (el ejemplo de QC de pose demuestra respuesta a preguntas compuestas sobre la imagen).
- Capacidad conversacional (etiqueta `conversational` en el repo).
- Capacidad de diseno grafico: slides, posters, dashboards e informes con estructura semantica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de disenos en HTML/CSS: a partir de una captura de pantalla o un mockup, el modelo devuelve un unico archivo HTML con estilos, util para prototipado rapido y para convertir disenos en codigo base en equipos de front-end.
- Generacion de infografias y dashboards: el modelo base esta entrenado especificamente para producir artefactos visuales ricos en informacion (slides, posters, informes) como HTML/CSS estructurado, lo que permite generar informes tecnicos o paneles de datos editables.
- Alt-text automatico para accesibilidad: la misma ruta de vision que lee un diseno puede generar texto alternativo descriptivo para imagenes en pipelines de publicacion web.
- Control de calidad visual en juegos de movimiento: el ejemplo documentado muestra al modelo evaluando si una figura translucida superpuesta a una camara en directo corresponde a una pose humana correcta (sin miembros extra, rodillas cruzadas ni articulaciones invertidas).
- Prototipado en local en Apple Silicon: con 5,4 GB de pesos y mlx-vlm, se puede ejecutar en portatiles con 8 GB de memoria unificada para iterar sobre disenos sin depender de la nube.
- Generacion de codigo de interfaz en pipelines de documentacion: convertir capturas de pantalla de componentes de UI en fragmentos HTML reutilizables para documentacion tecnica o guias de estilo.
- Extraccion de estructura de imagenes tecnicas: leer diagramas o figuras y devolver descripciones y marcado asociado, aprovechando la torre de vision intacta.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del paper del modelo base (AesCode-8B) y de la model card; corresponden al modelo sin cuantizar, no a esta build de 4 bits. La evaluacion usa 300 prompts de infografia puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediada sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B (base, sin cuantizar) |
|---|---|
| Overall | 82,94 |
| Rule | 90,07 |
| Mejora de Visual sobre Qwen3-VL-8B de referencia | +31,1 puntos |
| GPT-5.5 (referencia condicionada, misma tabla) | 81,28 |
| Claude Opus 4.8 (referencia condicionada, misma tabla) | 80,39 |

El autor advierte que la cuantizacion a 4 bits intercambia precision por tamano, por lo que los puntajes exactos de esta build pueden variar respecto a los del modelo base. No se han publicado resultados de benchmarks especificos para la version MLX-4bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~5,4 GB de pesos en dos shards (repo de 5,8 GB); con overhead de ejecucion, apto para maquinas Apple Silicon con 8 GB de memoria unificada segun el autor.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX; no se indica soporte para GPU NVIDIA/AMD en esta build.
- Cabe en GPU consumer: si, en equipos Apple Silicon de 8 GB o mas; no aplica a GPU consumer NVIDIA porque el formato es MLX.
- Opciones de despliegue: mlx-vlm (libreria nativa de esta build); para el modelo base en otros entornos se podria usar vLLM, TGI o llama.cpp, pero no esta documentado en la informacion disponible para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit (este) | 8,8B, 4 bits MLX | no disponible | Sin benchmark propio; base Overall 82,94 | apache-2.0 | Hugging Face, mlx-vlm |
| AesCode-8B-MLX-8bit | 8,8B, 8 bits MLX | no disponible | Calidad intermedia segun autor | apache-2.0 | Hugging Face, mlx-vlm |
| AesCode-8B-MLX-bf16 | 8,8B, bf16 | no disponible | Calidad completa | apache-2.0 | Hugging Face, mlx-vlm |
| microsoft/AesCode-8B | 8,8B | no disponible | Overall 82,94 / Rule 90,07 | apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8,8B | no disponible | Referencia del backbone; AesCode mejora Visual en +31,1 puntos | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la precision respecto al modelo base; el autor no publica puntajes de benchmark para esta build concreta.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-VL y de datos de entrenamiento no documentados, pueden heredarse sesgos del backbone.
- Riesgo de alucinacion: el modelo puede producir HTML/CSS plausible pero incorrecto o inventar elementos no presentes en la imagen; el ejemplo de QC muestra un error sistematico de interpretacion de pose (brazos abajo en lugar de arriba) presente en todas las precisiones.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3-VL-8B-Instruct y del checkpoint fuente microsoft/AesCode-8B.
- Solo ejecutable en Apple Silicon con mlx-vlm; no hay pesos GGUF ni safetensors estandar para otros runtimes en este repo.
- El modelo esta especializado en generacion de codigo visual; su rendimiento en tareas generales de texto, codigo no visual o razonamiento matematico no esta evaluado en la informacion disponible.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Repo Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-8B
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo del modelo base: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repo del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
