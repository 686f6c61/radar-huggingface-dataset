# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo AesCode-8B de Microsoft, un modelo vision-lenguaje de 8.8B parametros orientado a la generacion de codigo estetico: produce artefactos visuales (diapositivas, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. La conversion la firma el usuario divinetribe y mantiene intacta la torre de vision para que el modelo pueda leer un diseno o una captura de pantalla y devolver el codigo correspondiente en Apple Silicon.

El modelo parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, con supervision estructurada en grafo y recompensas desacopladas entre modalidades. Esta version ocupa 9.2 GB en dos shards con group size 64 y 8.993 bits por peso, pensada para equipos con 16 GB de memoria unificada; existe tambien una version bf16 de calidad completa y una de 4 bits.

Su relevancia actual radica en que cubre un nicho poco poblado: la generacion de codigo con calidad visual medible, evaluada con un benchmark propio de 300 prompts de infografia donde el modelo base reporta un Overall de 82.94.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.8B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group size 64, 8.993 bits por peso); existen variantes bf16 y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, 9.2 GB) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Qwen3-VL: una torre de vision que alimenta un decodificador de texto, empaquetada como `Qwen3VLForConditionalGeneration`. El checkpoint fuente, microsoft/AesCode-8B, parte de Qwen3-VL-8B-Instruct y se entrena en dos fases: SFT de arranque en frio y despues GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa. La innovacion destacable es la separacion entre requisitos semanticos y senales visuales mediante supervision estructurada en grafo y recompensas desacopladas entre modalidades, lo que permite optimizar por separado la fidelidad del contenido y la calidad del diseno.

La cuantizacion a 8 bits MLX es el unico trabajo realizado en este repositorio; el autor mantiene la torre de vision sin cuantizar y verifico con una prueba de lectura de pose que la version 8-bit conserva la misma capacidad de interpretacion visual que la bf16. No se dispone de datos sobre el numero de tokens de entrenamiento ni de la composicion del dataset.

## Capacidades

- Generacion de codigo HTML/CSS para artefactos visuales: diapositivas, posters, dashboards e informes.
- Comprension de imagenes: lectura de disenos, capturas de pantalla y fotogramas para reconstruirlos como codigo o generar alt-text.
- Razonamiento multimodal image-text-to-text con pipeline `image-text-to-text`.
- Generacion de texto solo con texto (modo `num_images=0`).
- Capacidad de evaluacion visual cualitativa, como comprobar la correccion anatomica de una pose en una imagen.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconstruccion de capturas de pantalla a HTML: el modelo recibe una imagen de interfaz y devuelve un unico archivo HTML con el marcado y los estilos, util para prototipado rapido en equipos de diseno.
- Generacion de infografias y posters: a partir de un prompt textual o de una referencia visual, produce HTML/CSS con contenido estructurado y verificable, evaluado en el benchmark propio del modelo.
- Dashboards y informes editables: el codigo generado es editable y verificable, lo que facilita su integracion en pipelines de reporting donde el resultado debe poder revisarse y versionarse.
- Control de calidad visual en aplicaciones: la prueba de pose-match del autor demuestra que puede validar si un avatar superpuesto en una escena de camara tiene una pose humana correcta y sin miembros extra.
- Generacion de alt-text accesible: el mismo camino de vision que lee un diseno puede producir descripciones textuales para accesibilidad.
- Prototipado local en Apple Silicon: con 9.2 GB en 8 bits cabe en equipos de 16 GB de memoria unificada, lo que permite ejecutar el flujo completo de imagen a codigo sin conexion ni GPU dedicada.

## Benchmarks y rendimiento

Los resultados proceden de la evaluacion del paper de AesCode (arXiv:2610.18860): 300 prompts de infografia puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una lista `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B | Referencia |
|---|---|---|
| Overall | 82.94 | GPT-5.5 con referencia: 81.28; Claude Opus 4.8 con referencia: 80.39 |
| Rule | 90.07 | no disponible |
| Visual | Mejora de 31.1 puntos sobre el backbone Qwen3-VL-8B con referencia | no disponible |

El autor advierte que la cuantizacion a 8 bits puede mover ligeramente las puntuaciones exactas respecto a la bf16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9.2 GB de pesos en 8 bits MLX (dos shards); el autor indica que esta pensado para equipos de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con MLX (memoria unificada); no se documenta soporte para GPU NVIDIA en este repositorio.
- Cabe en consumer GPU: si, en Mac con 16 GB o mas de memoria unificada; la variante 4-bit reduce aun mas el requisito.
- Opciones de despliegue: `mlx-vlm` (libreria declarada del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit | 8.8B | no disponible | Overall 82.94 (benchmark propio) | Apache-2.0 | Hugging Face, MLX 8-bit |
| AesCode-8B-MLX-bf16 | 8.8B | no disponible | Calidad completa (referencia) | Apache-2.0 | Hugging Face, MLX bf16 |
| AesCode-8B-MLX-4bit | 8.8B | no disponible | Menor precision que 8-bit | Apache-2.0 | Hugging Face, MLX 4-bit |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Backbone de referencia; AesCode mejora Visual en 31.1 puntos | no disponible | Hugging Face |

Las alternativas mas directas son las otras cuantizaciones del mismo modelo y el backbone Qwen3-VL-8B-Instruct del que deriva. No se dispone de datos de otros modelos comparables de generacion de codigo estetico.

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede reducir ligeramente la precision respecto a la version bf16; el autor recomienda bf16 cuando se busca calidad completa.
- El benchmark reportado es propio del modelo (300 prompts de infografia), no un benchmark estandar independiente; no hay datos de MMLU, HumanEval ni GSM8K.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla.
- Los pesos son MLX: no son directamente utilizables en ecosistemas CUDA/vLLM sin conversion.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros de Hugging Face esta marcado como no verificado; el dato de 8.8B procede de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-8B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
