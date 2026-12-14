# divinetribe/AesCode-8B-MLX-4bit

## Resumen
AesCode-8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal AesCode-8B desarrollado por Microsoft, publicada por el usuario divinetribe. El modelo original parte de Qwen3-VL-8B-Instruct y se especializa en generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. Esta version mantiene intacta la torre de vision para que pueda leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente en hardware Apple Silicon.

La arquitectura es `Qwen3VLForConditionalGeneration`, con una torre de vision `qwen3_vl` alimentando un decodificador `qwen3_vl_text`, y un total de 8.8B parametros. El entrenamiento combina SFT de arranque en frio con GDPO sobre siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas.

Esta build de 4 bits es la mas pequena de la familia (5.256 bits por peso en mixto, 5.4 GB, dos shards, group size 64) y esta pensada para maquinas de 8 GB. Existen tambien versiones bf16 y 8 bits para quienes priorizan calidad sobre tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX mixto (5.256 bits por peso, group size 64); disponibles tambien bf16 y 8 bits en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, 5.4 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal con una torre de vision `qwen3_vl` que alimenta un decodificador de texto `qwen3_vl_text`, heredado de Qwen3-VL-8B-Instruct. El checkpoint fuente es microsoft/AesCode-8B, entrenado con SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa. La innovacion tecnica principal es la separacion entre requisitos semanticos y senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas, lo que permite optimizar por separado la correccion estructural del HTML/CSS y su fidelidad visual.

Esta version concreta aplica cuantizacion MLX de 4 bits con precision mixta: las capas sensibles se mantienen a mayor precision y la torre de vision se conserva intacta. El autor indica que la build fue sometida a la misma prueba de lectura de pose que las versiones bf16 y 8 bits antes de publicarse, y que supero la prueba correctamente.

## Capacidades
- Generacion de codigo HTML/CSS a partir de imagenes: lee disenos, capturas de pantalla o mockups y devuelve el marcado correspondiente.
- Generacion de artefactos visuales estructurados: slides, posters, dashboards, informes y graficos como HTML/CSS editable y verificable.
- Vision multimodal: descripcion de imagenes, alt-text, lectura de figuras y evaluacion de contenido visual (por ejemplo, control de calidad de poses en el ejemplo de la model card).
- Generacion de texto solo: funciona en modo texto con `num_images=0` y sin argumento `image=`.
- Razonamiento multimodal: combina comprension de imagen y generacion de codigo en una sola pasada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Reconstruccion de interfaces a partir de capturas: el modelo recibe una screenshot de una UI y devuelve un unico archivo HTML con el layout y estilos, util para prototipado rapido y migracion de disenos legacy.
- Generacion de dashboards e informes: a partir de una imagen de referencia o una descripcion, produce HTML/CSS con tablas, graficos y estructura semantica verificable, adecuado para herramientas de business intelligence.
- Creacion de slides y posters: genera artefactos visuales ricos en informacion como HTML editable, lo que facilita su versionado en git y su renderizado en cualquier navegador.
- Alt-text y accesibilidad: describe imagenes y genera texto alternativo estructurado, aprovechando su torre de vision para contenido grafico complejo.
- Control de calidad visual: evaluacion de figuras, poses o composiciones (como el ejemplo de pose-match QC de la model card) para pipelines de validacion automatizada.
- Desarrollo local en Apple Silicon: al ser una build MLX de 4 bits que cabe en 8 GB, permite ejecutar un modelo multimodal de 8.8B en portatiles Mac sin GPU dedicada, ideal para prototipado offline y entornos con privacidad de datos.
- Generacion de codigo frontend en pipelines: integrable en flujos que conviertan mockups en HTML/CSS desplegable, con la ventaja de que el resultado es estructurado y verificable programaticamente.

## Benchmarks y rendimiento
La model card cita la evaluacion del paper de AesCode sobre 300 prompts de infografia, con una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style), promediando tres generaciones sin seleccion. Los resultados corresponden al modelo AesCode-8B original, no a esta cuantizacion de 4 bits; el autor advierte que la cuantizacion puede alterar las puntuaciones exactas.

| Metrica | AesCode-8B | Qwen3-VL-8B (referencia) | GPT-5.5 (referencia) | Claude Opus 4.8 (referencia) |
|---|---|---|---|---|
| Overall | 82.94 | no disponible | 81.28 | 80.39 |
| Rule | 90.07 | no disponible | no disponible | no disponible |
| Visual (mejora vs backbone) | +31.1 puntos | linea base | no disponible | no disponible |

No se han publicado resultados de benchmarks especificos para la version MLX de 4 bits en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 5.4 GB de pesos en 4 bits MLX (5.256 bits por peso, dos shards), mas overhead de activaciones y cache KV.
- Cabe en equipos Apple Silicon con 8 GB de memoria unificada, segun el autor; es la build mas pequena de la familia.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensada para CUDA; para GPU NVIDIA habria que usar los pesos originales de microsoft/AesCode-8B con otro runtime.
- Opciones de despliegue: `mlx-vlm` (libreria oficial de esta build). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit (este) | 8.8B | no disponible | Vision + generacion de HTML/CSS, 4 bits MLX | Apache-2.0 | safetensors MLX |
| microsoft/AesCode-8B | 8.8B | no disponible | Vision + generacion de HTML/CSS, precision completa | Apache-2.0 | safetensors |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-lenguaje generalista | no disponible | safetensors |
| divinetribe/AesCode-8B-MLX-8bit | 8.8B | no disponible | Vision + HTML/CSS, 8 bits MLX | Apache-2.0 | safetensors MLX |

La comparativa con modelos de la misma categoria (generacion de codigo a partir de imagen) no esta disponible en la informacion proporcionada mas alla de las referencias del paper (GPT-5.5 y Claude Opus 4.8 en la tabla de evaluacion de AesCode).

## Limitaciones y advertencias
- La cuantizacion de 4 bits puede degradar la precision respecto a las versiones bf16 y 8 bits; el autor recomienda la bf16 para maxima calidad.
- El autor senala un sesgo del modelo (presente tambien en bf16 y 8 bits): tiende a colocar los brazos bajos en lugar de en guardia alta al evaluar poses, lo que indica un rasgo del modelo y no de la cuantizacion.
- Riesgo de alucinacion en la generacion de HTML/CSS: el codigo producido puede ser sintacticamente valido pero no corresponder fielmente al diseno de entrada; se recomienda validacion programatica.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue uniforme.
- Longitud de contexto no especificada en la informacion disponible.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y del checkpoint fuente microsoft/AesCode-8B antes de uso comercial.
- Dependencia del ecosistema MLX: no es directamente portable a CUDA sin reconvertir los pesos.
- El modelo esta especializado en generacion de artefactos visuales y codigo HTML/CSS; su rendimiento en tareas generales de texto o razonamiento no esta documentado.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 8 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo base Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Project page: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
