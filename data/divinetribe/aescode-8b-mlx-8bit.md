# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal AesCode-8B de Microsoft, orientado a la generacion de artefactos visuales (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. El modelo parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, combinando supervisión grafada y recompensas desacopladas entre modalidades.

La relevancia de esta ficha concreta es que permite ejecutar el modelo en Apple Silicon con `mlx-vlm`, manteniendo la torre de vision intacta para leer disenos o capturas de pantalla y devolver el HTML/CSS correspondiente. Con 8.993 bits por peso y un repositorio de 9.9 GB en dos shards (group size 64), esta pensado para maquinas con 16 GB de memoria unificada, a cambio de una ligera perdida de precision frente a la version bf16.

El modelo base tiene 8.8B parametros y arquitectura `Qwen3VLForConditionalGeneration` (torre de vision `qwen3_vl` mas decodificador `qwen3_vl_text`). La licencia es Apache-2.0 y el pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (vision tower qwen3_vl + decoder qwen3_vl_text) |
| Parametros totales | 8.8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (8.993 bits por peso, group size 64); existen versiones bf16 y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, 9.2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language: una torre de vision `qwen3_vl` alimenta un decodificador de texto `qwen3_vl_text`, siguiendo la arquitectura de Qwen3-VL-8B-Instruct. El checkpoint original de Microsoft se entrena con SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa, con supervisión grafada y recompensas desacopladas entre modalidades que separan requisitos semanticos de senales visuales.

Esta conversion concreta solo aplica cuantizacion de 8 bits en MLX con group size 64, manteniendo la torre de vision sin cuantizar. El autor indica que la version 8-bit paso la misma prueba de lectura de pose que la bf16 antes de publicarse, con una lectura equivalente de la figura. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO mas alla de lo indicado.

## Capacidades

- Generacion de artefactos visuales como HTML/CSS estructurado: slides, posters, dashboards e informes.
- Comprension de imagenes (image-text-to-text): lectura de disenos, capturas de pantalla y frames de video.
- Generacion de codigo HTML/CSS a partir de una imagen de referencia.
- Generacion de texto alt-text a partir de imagenes.
- Razonamiento multimodal con separacion entre requisitos semanticos y senales visuales.
- Modo solo texto (con `num_images=0` y sin argumento `image=`).
- Capacidades conversacionales multi-turno.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo lee una screenshot de una UI y devuelve un unico archivo HTML con el marcado y estilos equivalentes, util para prototipado rapido y para convertir mockups en codigo base.
- Generacion de dashboards y paneles de datos: a partir de una descripcion o de una imagen de referencia, produce HTML/CSS con graficos y tablas editables, adecuado para equipos que necesitan artefactos verificables en lugar de imagenes planas.
- Creacion de presentaciones y posters: el modelo genera slides o posters con estructura HTML, lo que permite revision, control de versiones y exportacion a PDF.
- Accesibilidad y alt-text automatico: dado un diseno o una captura, el modelo redacta descripciones alternativas, util en pipelines de publicacion de contenido.
- Control de calidad visual en juegos o aplicaciones de movimiento: el ejemplo documentado muestra al modelo evaluando si una figura superpuesta en un frame corresponde a una pose humana correcta, sin miembros extra y con articulaciones anatomicas.
- Generacion de informes estructurados: el modelo produce informes con secciones, tablas y estilos consistentes a partir de requisitos textuales o de una plantilla visual.
- Conversion de disenos a codigo en pipelines de CI: al devolver HTML/CSS verificable, el resultado puede pasar por linters, validadores y tests visuales antes de integrarse en el repositorio.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del paper de AesCode (arXiv:2610.18860), no de esta version cuantizada en concreto. La evaluacion usa 300 prompts de infografia, con una pista programatica `Rule` (Text, Bound, Chart) y una checklist `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediada sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B | Referencia Qwen3-VL-8B (reference-conditioned) | GPT-5.5 (reference-conditioned) | Claude Opus 4.8 (reference-conditioned) |
|---|---|---|---|---|
| Overall | 82.94 | no disponible | 81.28 | 80.39 |
| Rule | 90.07 | no disponible | no disponible | no disponible |

El paper indica que AesCode-8B mejora la metrica Visual en 31.1 puntos sobre su backbone Qwen3-VL-8B con referencia. El autor advierte que la cuantizacion a 8 bits puede mover ligeramente las cifras exactas. No se han publicado resultados de benchmarks especificos para esta version 8-bit MLX.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 9.2 GB de pesos en 8-bit MLX, mas overhead de contexto y activaciones; el autor indica que esta pensado para maquinas con 16 GB de memoria unificada.
- GPU recomendadas: no disponible para CUDA; el modelo es MLX y esta orientado a Apple Silicon.
- Cabe en consumer GPU: en Apple Silicon con 16 GB o mas de memoria unificada (M1/M2/M3/M4 con 16 GB o superior). No aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (libreria oficial de este repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit (este) | 8.8B | no disponible | Apache-2.0 | MLX, 8-bit | Pensado para Apple Silicon, 16 GB |
| AesCode-8B-MLX-bf16 | 8.8B | no disponible | Apache-2.0 | MLX, bf16 | Version de calidad completa del mismo autor |
| AesCode-8B-MLX-4bit | 8.8B | no disponible | Apache-2.0 | MLX, 4-bit | Version mas pequena del mismo autor |
| microsoft/AesCode-8B | 8.8B | no disponible | Apache-2.0 | safetensors | Checkpoint original sin cuantizar |
| Qwen3-VL-8B-Instruct | 8B | no disponible | no disponible | safetensors | Backbone base del modelo |

No se dispone de datos de contexto ni de benchmarks por modelo individual para el resto de filas.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una ligera perdida de precision frente a la version bf16; el autor recomienda bf16 cuando se necesite calidad completa.
- El modelo esta especializado en generacion de HTML/CSS y artefactos visuales; su rendimiento en otras tareas de codigo o de texto general no esta documentado en la informacion disponible.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; el modelo puede generar marcado HTML/CSS plausible pero incorrecto, por lo que conviene validar el resultado.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita la planificacion de casos de uso con entradas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no documenta condiciones adicionales.
- El modelo es MLX y esta orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin reconversion.
- No hay informacion sobre soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Backbone Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo Microsoft: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
