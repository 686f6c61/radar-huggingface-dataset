# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B es un modelo multimodal de generación de código visual desarrollado por Microsoft, diseñado para producir artefactos visuales ricos en información (presentaciones, pósters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. Parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frío seguido de GDPO (un refinamiento de RL) sobre siete canales de recompensa, separando requisitos semánticos de señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas.

La ficha que nos ocupa, `divinetribe/AesCode-8B-MLX-8bit`, es una cuantización a 8 bits en formato MLX del checkpoint oficial `microsoft/AesCode-8B`, con la torre de visión intacta, pensada para ejecutarse de forma nativa en Apple Silicon mediante `mlx-vlm`. Ocupa 9,2 GB en dos shards con tamaño de grupo 64 y 8,993 bits por peso, lo que la hace apta para máquinas de 16 GB de memoria unificada.

Es relevante porque demuestra que un modelo de 8,8B parámetros puede superar en su tarea específica a modelos frontera mucho mayores (según el paper, por encima de GPT-5.5 y Claude Opus 4.8 en la evaluación propia de generación de infografías), y porque esta conversión concreta permite reproducir ese comportamiento en hardware de consumo Apple sin renunciar a la entrada visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión `qwen3_vl` + decodificador `qwen3_vl_text`) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group size 64, 8,993 bits por peso); existen variantes bf16 y 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 9,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de tipo vision-language: una torre de visión `qwen3_vl` que procesa imágenes y las proyecta al decodificador de texto `qwen3_vl_text`. La entrada puede ser texto, imagen o ambos (pipeline `image-text-to-text`). El checkpoint original se construye sobre Qwen3-VL-8B-Instruct de Alibaba y se entrena en dos fases: un SFT de arranque en frío y después GDPO (una variante de optimización por preferencias con recompensas desacopladas) sobre siete canales de recompensa distintos. La innovación central es la separación entre requisitos semánticos (qué debe contener el artefacto) y señales visuales (cómo debe verse), supervisadas mediante una estructura en grafo y recompensas multimodales independientes.

Esta conversión concreta no reentrena nada: solo cuantiza a 8 bits en MLX manteniendo la torre de visión sin tocar, de modo que el modelo sigue leyendo diseños y capturas de pantalla y devolviendo HTML/CSS. El autor verificó que la cuantización preserva la capacidad de lectura visual comparando la respuesta del build de 8 bits con la del bf16 sobre un fotograma real de un juego de movimiento, obteniendo lecturas equivalentes de la pose.

## Capacidades

- Generación de código HTML/CSS a partir de una imagen de diseño, captura de pantalla o descripción textual.
- Generación de artefactos visuales estructurados: slides, pósters, dashboards, informes e infografías.
- Comprensión de imágenes: lectura de figuras, poses, layouts y elementos visuales; generación de alt-text.
- Generación de texto puro (funciona con `num_images=0` y sin argumento `image=`).
- Razonamiento multimodal combinado: analiza la imagen de entrada y produce código coherente con ella.
- Capacidad de evaluación visual (QC): puede responder preguntas sobre si una imagen cumple ciertos criterios (p. ej., si una pose es anatómicamente correcta).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: se le pasa una screenshot de una web o app y devuelve un único archivo HTML con el CSS embebido, listo para revisar o adaptar. Es el caso de uso central del modelo y aprovecha directamente su torre de visión intacta.
- Generación de infografías y dashboards: a partir de una descripción textual o una imagen de referencia, produce HTML/CSS con estructura de datos, gráficos y jerarquía visual; el paper lo evalúa precisamente con 300 prompts de infografía.
- Creación de slides y pósters para presentaciones: el modelo genera artefactos editables y verificables, lo que permite iterar sobre el código en lugar de sobre una imagen rasterizada.
- Generación automática de alt-text accesible: dado un diseño o una captura, describe su contenido en texto, útil para pipelines de accesibilidad web.
- Control de calidad visual en aplicaciones interactivas: el ejemplo del autor muestra su uso para validar poses en un juego de movimiento; el mismo patrón sirve para verificar que un layout renderizado cumple requisitos (elementos presentes, posiciones correctas).
- Prototipado rápido en local sobre Apple Silicon: con 9,2 GB y `mlx-vlm`, un desarrollador en un Mac de 16 GB puede generar y probar prototipos de UI sin depender de APIs externas ni de GPUs dedicadas.
- Automatización de informes con datos visuales: generar informes HTML a partir de una imagen de gráfico o de una especificación, manteniendo el resultado como código versionable.

## Benchmarks y rendimiento

Los datos provienen de la evaluación propia del paper de AesCode (300 prompts de infografía, pistas `Rule` y `Visual`, media sobre tres generaciones sin selección). La tabla siguiente recoge las cifras citadas en la model card; las puntuaciones del build de 8 bits pueden variar ligeramente respecto al checkpoint original.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B (referencia del paper) | 82,94 | 90,07 | +31,1 puntos en Visual sobre Qwen3-VL-8B de referencia |
| GPT-5.5 (reference-conditioned) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (reference-conditioned) | 80,39 | no disponible | Fila de la misma tabla del paper |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,2 GB de pesos en 8 bits; con overhead de ejecución, unos 10-11 GB de memoria unificada.
- Cabe en Apple Silicon de 16 GB de memoria unificada (requisito declarado por el autor); en máquinas de 8 GB no es viable.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4, especialmente variantes Pro/Max con 16 GB o más). No está pensado para CUDA; para NVIDIA habría que usar el checkpoint original `microsoft/AesCode-8B` en otro formato.
- Opciones de despliegue: `mlx-vlm` (librería oficial de este repo). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit (esta ficha) | 8,8B | no disponible | Visión + generación de código HTML/CSS | Apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-8B | 8,8B | no disponible | Ídem, checkpoint original | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible | Visión-lenguaje generalista (modelo base) | no disponible | Hugging Face |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B | no disponible | Misma tarea, calidad completa | Apache-2.0 | Hugging Face |

La comparación con modelos frontera de propósito general (GPT-5.5, Claude Opus 4.8) solo está disponible en la métrica propia del paper, donde AesCode-8B queda por delante; no hay datos de benchmarks generales para comparar en otras tareas.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una pérdida de precisión frente al bf16; el autor recomienda el build bf16 cuando se requiera calidad máxima.
- Solo se distribuye en formato MLX: no es directamente utilizable en CUDA, vLLM ni llama.cpp sin reconvertir desde el checkpoint original.
- El modelo está especializado en generación de artefactos HTML/CSS; su rendimiento en tareas generales de texto o código fuera de ese dominio no está documentado.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá de lo que herede de Qwen3-VL.
- Longitud de contexto no declarada en la información disponible; no se debe asumir una ventana concreta para documentos largos.
- Riesgo de alucinación en la interpretación de imágenes ambiguas o de baja calidad, y en la generación de contenido que no esté presente en la referencia visual.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de Qwen3-VL, es razonable esperar los sesgos del corpus de entrenamiento de ese modelo, pero no están documentados aquí.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Microsoft y de Qwen3-VL antes de desplegar en producción.
- El repo tiene muy pocas descargas (611) y cero likes en el momento de la consulta; es una conversión de terceros, no oficial de Microsoft, y su mantenimiento no está garantizado.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Checkpoint original de Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper (arXiv:2610.18860): https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código de Microsoft: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repo del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
