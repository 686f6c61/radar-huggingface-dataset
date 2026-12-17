# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo multimodal AesCode-8B de Microsoft, publicada por el usuario divinetribe. El modelo original parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias con recompensas desacopladas entre modalidades), con el objetivo de generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable.

La relevancia de esta conversion concreta es practica: reduce el checkpoint a 8,993 bits por peso en dos shards que suman unos 9,2 GB, manteniendo intacta la torre de vision, de modo que el modelo puede leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente ejecutandose de forma nativa en Apple Silicon mediante mlx-vlm. La arquitectura es Qwen3VLForConditionalGeneration (torre de vision qwen3_vl alimentando un decodificador qwen3_vl_text) con 8,8B parametros.

El modelo esta pensado para un publico muy concreto: desarrolladores en macOS que quieren un asistente local de generacion de codigo visual sin depender de la nube. La licencia Apache-2.0 del checkpoint base facilita su uso comercial, aunque la cuantizacion introduce una perdida menor de precision frente a la version bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8,8B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX, group size 64 (8,993 bits por peso); existen variantes bf16 y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards, ~9,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso de la familia Qwen3-VL: una torre de vision qwen3_vl que procesa imagenes y las proyecta al decodificador de texto qwen3_vl_text. El checkpoint base microsoft/AesCode-8B se construye a partir de Qwen3-VL-8B-Instruct y se entrena en dos fases: un cold-start SFT y, a continuacion, GDPO (Grouped Direct Preference Optimization) sobre siete canales de recompensa. La innovacion destacada del metodo es la supervision estructurada en grafo y las recompensas desacopladas entre modalidades, que separan los requisitos semanticos (texto, limites, graficos) de las senales visuales (contenido, layout, estilo).

Esta conversion concreta no anade entrenamiento: solo aplica cuantizacion 8-bit MLX con group size 64 y conserva la torre de vision sin cuantizar. El autor indica que la version 8-bit paso la misma prueba de lectura de pose que la bf16 antes de publicarse, con una lectura equivalente de la escena. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: lee un diseno, una captura de pantalla o un mockup y devuelve marcado estructurado y editable.
- Generacion de artefactos visuales ricos en informacion: slides, posters, dashboards e informes.
- Comprension de imagen y texto (pipeline image-text-to-text): descripcion de escenas, lectura de figuras y control de calidad visual.
- Generacion de alt-text a partir de imagenes.
- Generacion de texto en modo solo texto (la model card indica usar `num_images=0` y omitir el argumento `image`).
- Razonamiento multimodal orientado a requisitos semanticos y visuales gracias al entrenamiento con recompensas desacopladas.
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: un desarrollador pasa una screenshot de una web o app y el modelo devuelve un unico archivo HTML con el CSS embebido, listo para iterar. Es el caso de uso central para el que se entreno AesCode.
- Generacion de dashboards e informes: a partir de una imagen de referencia o de una descripcion, el modelo produce el HTML/CSS del panel, con estructura verificable que se puede validar programaticamente.
- Creacion de slides y posters: el modelo genera presentaciones y material grafico como HTML editable, lo que permite versionar el resultado en Git y aplicar cambios con diffs.
- Control de calidad visual en pipelines de videojuegos o vision por computador: el ejemplo de la model card muestra al modelo evaluando si un avatar superpuesto a una camara tiene una pose humana correcta y si hay miembros extra, lo que sirve como filtro automatico de frames.
- Accesibilidad y alt-text: dado un catalogo de imagenes, el modelo genera descripciones alternativas para cada una, aprovechando su torre de vision intacta.
- Prototipado local en Apple Silicon: al ejecutarse con mlx-vlm en un equipo de 16 GB, permite iterar sobre disenos sin enviar capturas a servicios en la nube, lo que resulta util cuando el material es confidencial.
- Conversion de mockups a codigo en entornos de diseno: equipos que trabajan con Figma o similar pueden exportar una imagen y obtener una primera version funcional del marcado.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del paper de AesCode sobre 300 prompts de infografia, con una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style); `Overall` es la media de ambas, promediada sobre tres generaciones sin seleccion.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | Mejora Visual en 31,1 puntos sobre su backbone Qwen3-VL-8B condicionado por referencia |
| GPT-5.5 (referencia condicionada) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (referencia condicionada) | 80,39 | no disponible | Fila de la misma tabla del paper |

Estos numeros corresponden al checkpoint AesCode-8B original, no a esta conversion 8-bit; el autor advierte que la cuantizacion puede mover ligeramente las puntuaciones. No se han publicado resultados de benchmarks especificos para la version MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 9,9 GB y los pesos 8-bit suman unos 9,2 GB en dos shards; en Apple Silicon se recomienda un equipo con al menos 16 GB de memoria unificada, tal como indica el autor.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es un checkpoint para CUDA.
- Cabe en GPU consumer: si, en Macs con 16 GB o mas de memoria unificada. No aplica a GPUs NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: mlx-vlm (libreria principal, con `load` y `generate`), y en general el ecosistema MLX de Apple. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponible. La model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit (este) | 8,8B | no disponible | Vision + generacion de HTML/CSS, 8-bit MLX | Apache-2.0 | Hugging Face, solo Apple Silicon |
| AesCode-8B-MLX-bf16 | 8,8B | no disponible | Misma tarea, precision completa | Apache-2.0 | Hugging Face, ~mayor tamano |
| AesCode-8B-MLX-4bit | 8,8B | no disponible | Misma tarea, cuantizacion agresiva | Apache-2.0 | Hugging Face, menor tamano |
| microsoft/AesCode-8B | 8,8B | no disponible | Checkpoint original, sin cuantizar | Apache-2.0 | Hugging Face, formato original |
| Qwen3-VL-8B-Instruct | ~8B | no disponible | Backbone multimodal generalista | no disponible | Hugging Face |

La comparativa relevante es interna a la familia: la eleccion entre bf16, 8-bit y 4-bit depende de la memoria disponible y de la tolerancia a perdida de precision. Frente al backbone Qwen3-VL-8B-Instruct, AesCode anade el entrenamiento especifico para generacion de codigo visual, con una mejora reportada de 31,1 puntos en la pista Visual.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una perdida de precision frente a bf16; el autor recomienda bf16 cuando la calidad es prioritaria y reserva el 8-bit para equipos de 16 GB.
- El modelo esta especializado en generacion de HTML/CSS visual; su rendimiento en otras tareas de codigo o de texto general no esta documentado y no debe asumirse.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en produccion multilingue o con contextos largos.
- Riesgo de alucinacion en la reconstruccion de interfaces: el HTML generado puede incluir elementos, textos o estilos que no estaban en la imagen de entrada; conviene validar el resultado.
- Formato exclusivo MLX: no es desplegable en infraestructura CUDA sin reconvertir los pesos, lo que limita su uso en servidores Linux con GPU.
- La licencia Apache-2.0 del checkpoint base permite uso comercial, pero la model card no detalla condiciones adicionales del autor de la cuantizacion; conviene revisar el repositorio antes de un despliegue comercial.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; el dato de 8,8B procede de la model card.
- No hay soporte documentado de tool calling ni de agentes, por lo que no es adecuado como nucleo de un pipeline agentico sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Checkpoint base: https://huggingface.co/microsoft/AesCode-8B
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo de Microsoft: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
