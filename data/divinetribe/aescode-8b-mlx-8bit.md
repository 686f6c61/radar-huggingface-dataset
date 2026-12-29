# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal AesCode-8B de Microsoft, especializado en generar artefactos visuales (diapositivas, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. El autor de la conversion es divinetribe, y conserva intacta la torre de vision para que el modelo pueda leer un diseno o una captura de pantalla y devolver el marcado correspondiente en Apple Silicon.

La arquitectura subyacente es `Qwen3VLForConditionalGeneration`, compuesta por una torre de vision `qwen3_vl` que alimenta un decodificador `qwen3_vl_text`, con 8,8B de parametros. AesCode parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervisacion en grafo y recompensas multimodales desacopladas.

Es relevante porque la cuantizacion de 8 bits reduce el tamano a 9,2 GB en dos shards (8,993 bits por peso, group size 64), lo que permite ejecutar un modelo vision-language de casi 9B en equipos Apple con 16 GB de memoria unificada, manteniendo una lectura visual equivalente a la version bf16 segun las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8,8B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group size 64, 8,993 bits por peso); existen versiones bf16 y 4-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, dos shards, 9,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso de 8,8B de parametros. La torre de vision `qwen3_vl` procesa imagenes y las proyecta al espacio del decodificador de texto `qwen3_vl_text`. Esta cuantizado a 8 bits en formato MLX con group size 64, lo que produce 8,993 bits por peso efectivos y un total de 9,2 GB repartidos en dos shards.

El entrenamiento del modelo base AesCode-8B parte de Qwen3-VL-8B-Instruct y consta de una fase de SFT de arranque en frio seguida de GDPO (una variante de optimizacion por preferencias guiada) sobre siete canales de recompensa. La innovacion tecnica principal es la separacion entre requisitos semanticos y senales visuales mediante supervisacion con estructura de grafo y recompensas multimodales desacopladas. La cuantizacion MLX 8-bit es el unico trabajo realizado en este repositorio; el autor indica que las capacidades de vision se verificaron con la misma prueba que en la version bf16.

## Capacidades

- Generacion de artefactos visuales como HTML/CSS: diapositivas, posters, dashboards e informes estructurados y editables.
- Lectura de imagenes: interpreta disenos, capturas de pantalla y figuras, y puede devolver descripciones alt-text y codigo HTML/CSS asociado.
- Generacion de codigo y marcado web, con especial enfasis en diseno y estilos.
- Conversacion multimodal de tipo image-text-to-text.
- Funcionamiento en modo solo texto con `num_images=0` y sin argumento `image=`.
- Control de calidad visual: el autor documenta un caso de verificacion de pose sobre fotogramas de videojuegos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo lee una captura de pantalla de una UI y devuelve un archivo HTML unico con el marcado y los estilos correspondientes, lo que acelera prototipado y migraciones de diseno.
- Generacion de infografias e informes visuales: dado un conjunto de requisitos en texto, produce HTML/CSS estructurado y verificable, con bloques de texto, graficas y maquetacion jerarquica.
- Creacion de diapositivas y posters programaticos: convierte briefs en artefactos visuales exportables, editables en cualquier editor de codigo y versionables en git.
- Automatizacion de accesibilidad: analiza imagenes y genera alt-text descriptivo junto a fragmentos de codigo web, integrable en pipelines de publicacion de contenido.
- Control de calidad visual en videojuegos o vision por computador: el autor demuestra el uso del modelo para validar poses humanas en fotogramas con avatares translucidos, detectando miembros extra o articulaciones mal colocadas.
- Asistentes de diseno en local para Apple Silicon: despliegue en portatiles Mac con 16 GB de memoria unificada para iterar sobre disenos sin enviar datos a servicios en la nube.
- Generacion de dashboards HTML sin dependencias externas: el modelo produce un unico archivo con CSS incrustado, facil de servir desde un endpoint estatico.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode (arXiv:2610.18860), evaluado sobre 300 prompts de infografia con tres generaciones por prompt y sin seleccion posterior. Las puntuaciones corresponden al modelo base de 8 bits completo; el autor indica que la version 8-bit MLX puede desviarse ligeramente.

| Modelo | Overall | Rule | Visual |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | no disponible (mejora de +31,1 sobre Qwen3-VL-8B de referencia) |
| GPT-5.5 (con referencia) | 81,28 | no disponible | no disponible |
| Claude Opus 4.8 | 80,39 | no disponible | no disponible |
| Qwen3-VL-8B-Instruct (referencia) | no disponible | no disponible | -31,1 puntos respecto a AesCode-8B |

La pista `Rule` agrega las metricas programaticas Text, Bound y Chart; la pista `Visual` usa una lista de verificacion con Content, Layout y Style. `Overall` es la media de ambas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 9,2 GB de pesos en 8 bits mas overhead de inferencia. El autor indica que esta pensado para equipos de 16 GB de memoria unificada.
- GPU compatibles: el formato MLX requiere Apple Silicon (series M). No es directamente ejecutable en NVIDIA con MLX; para esas GPUs habria que usar el checkpoint original en otro formato.
- Modelos Mac recomendados: cualquier equipo Apple Silicon con 16 GB o mas (M1/M2/M3/M4 en configuraciones de 16 GB o superiores). En equipos de 8 GB no cabe con comodidad.
- Opciones de despliegue: `mlx-vlm` (libreria principal). `llama.cpp`, `vLLM`, `TGI` y `Ollama` no son compatibles con este repo MLX; para esos entornos seria necesario el checkpoint base en safetensors o convertir el modelo.
- Alternativas de tamano del mismo autor: bf16 (calidad completa, mayor tamano) y 4-bit (menor huella).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/AesCode-8B-MLX-8bit | 8,8B (8-bit) | no disponible | 82,94 (heredado del base) | Apache-2.0 | MLX, Apple Silicon |
| microsoft/AesCode-8B | 8,8B | no disponible | 82,94 | Apache-2.0 | Checkpoint original |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B (bf16) | no disponible | 82,94 | Apache-2.0 | MLX, calidad completa |
| Qwen/Qwen3-VL-8B-Instruct | 8,8B | no disponible | no disponible (referencia, -31,1 puntos Visual frente a AesCode) | Apache-2.0 | Multiplataforma |

## Limitaciones y advertencias

- Las puntuaciones de benchmarks provienen del modelo base AesCode-8B en 8 bits; la cuantizacion MLX 8-bit puede reducir ligeramente la precision respecto al checkpoint original en tareas de vision finas.
- El autor recomienda la version bf16 como referencia de calidad completa; la variante 4-bit es un compromiso adicional.
- No hay informacion publicada sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El campo de parametros de la Hugging Face metadata no esta verificado por el autor; los 8,8B se citan de la model card.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de copyright y el fichero de licencia.
- Restriccion de plataforma: los pesos en formato MLX no son directamente portables a CUDA. La ejecucion en Linux o Windows con GPU NVIDIA exige usar el checkpoint base o convertir el formato.
- El modelo esta orientado a generacion de HTML/CSS y artefactos visuales; para tareas de programacion general fuera de ese dominio su comportamiento no se ha documentado.
- No se han publicado datos de latencia, throughput ni consumo de memoria en inferencia mas alla de las recomendaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto AesCode: https://microsoft.github.io/AesCode/
- Codigo AesCode: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repo del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
