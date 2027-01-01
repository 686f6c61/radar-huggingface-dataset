# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo AesCode-8B de Microsoft, un modelo vision-language orientado a la generacion de artefactos visuales ricos en informacion (presentaciones, carteles, paneles, informes) como HTML y CSS estructurado, editable y verificable. La conversion la firma el usuario divinetribe y mantiene intacta la torre de vision, de modo que el modelo puede leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente en hardware Apple Silicon.

AesCode-8B parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervision en forma de grafo y recompensas multimodales desacopladas. La arquitectura es `Qwen3VLForConditionalGeneration` (torre de vision `qwen3_vl` y decodificador `qwen3_vl_text`), con 8,8B parametros y una longitud de contexto no disponible en la informacion proporcionada. La relevancia ahora radica en que el modelo consigue una puntuacion global de 82,94 en la evaluacion propia del paper, superando a GPT-5.5 y Claude Opus 4.8 en la misma tabla, y esta cuantizacion permite ejecutarlo en maquinas Apple con 16 GB.

Esta version cuantizada pesa 9,2 GB (repositorio de 9,9 GB), usa 8,993 bits por peso, dos shards y grupo de 64, y cuenta con 683 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3VLForConditionalGeneration` (torre de vision `qwen3_vl` + decodificador `qwen3_vl_text`) |
| Parametros totales | 8,8B (no verificado en el repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (8,993 bits por peso, group size 64); variantes bf16 y 4 bits en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 9,2 GB) |

## Arquitectura y entrenamiento

El modelo es un vision-language transformer de la familia Qwen3-VL: una torre de vision `qwen3_vl` alimenta un decodificador `qwen3_vl_text`. Esta cuantizacion conserva la torre de vision para mantener la capacidad multimodal, con un total de 8,8B parametros. La conversion a MLX es el unico trabajo realizado por divinetribe; el autor original es el equipo de Microsoft detras del paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860).

Segun el paper, el entrenamiento combina SFT de arranque en frio con GDPO (reinforcement learning) sobre siete canales de recompensa, y separa requisitos semanticos de senales visuales con supervision estructurada en grafo y recompensas cruzadas multimodales desacopladas. El modelo parte de un backbone Qwen3-VL-8B y se evalua en 300 prompts de infografia con pistas programaticas (Text, Bound, Chart) y una checklist visual (Content, Layout, Style). El build de 8 bits fue validado con la misma prueba de lectura de pose que el bf16, y el autor afirma que la cuantizacion no altero la lectura del modelo.

## Capacidades

- Generacion de artefactos visuales como HTML y CSS estructurado, editable y verificable: slides, posters, paneles, informes, infografias.
- Generacion de texto en modo solo texto (con `num_images=0`).
- Vision: lectura de capturas de pantalla, disenos y fotogramas, incluida la generacion de alt-text.
- Control de calidad visual, como la comprobacion de pose descrita en la model card.
- Generacion de codigo orientada a diseno y maquetacion web.
- Capacidad conversacional (etiqueta `conversational`).
- Entrenamiento con reinforcement learning orientado a estetica y cumplimiento de requisitos.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).

## Casos de uso

- Reconstruccion de capturas y disenos en HTML: a partir de una imagen de interfaz, el modelo devuelve un unico archivo HTML reproducible, tal como se demuestra en el ejemplo de la model card.
- Generacion de infografias y reportes: el modelo produce HTML/CSS estructurado con contenido y diseno evaluables, lo que permite generar reportes con requisitos semanticos y visuales simultaneos.
- Creacion de carteles y disenos de marketing en lote: con 300 prompts de infografia evaluados en el paper, el modelo es adecuado para recomendaciones programaticas de produccion de contenido.
- Alt-text automatico para accesibilidad: la ruta de vision lee imagenes y devuelve descripciones, util en revisiones de accesibilidad de un sitio web.
- Validacion de disenos contra especificaciones: como el modelo puntua requisitos semantico-layout, se puede usar para revisiones automaticas en pipelines de maquetacion.
- Ejecucion local en Apple Silicon para equipos de diseno: con 9,2 GB, cabe en portatiles con 16 GB y evita enviar capturas a APIs externas.
- Modo solo texto para generacion de codigo auxiliar en proyectos locales: admite peticiones sin imagen mediante `num_images=0`.

## Benchmarks y rendimiento

Evaluacion propia reportada en el paper de AesCode (300 prompts de infografia, pistas Rule con Text/Bound/Chart y Visual con Content/Layout/Style; promedio de tres generaciones sin seleccion):

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B (bf16 de referencia) | 82,94 | 90,07 | Paper; mejora Visual en 31,1 puntos sobre Qwen3-VL-8B |
| GPT-5.5 (reference-conditioned) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (reference-conditioned) | 80,39 | no disponible | Fila de la misma tabla del paper |
| AesCode-8B-MLX-8bit (esta version) | no disponible | no disponible | El autor advierte que los numeros exactos pueden moverse ligeramente |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 9,9 GB; pesos cuantizados de 8 bits: 9,2 GB en dos shards.
- Dispositivo objetivo: Apple Silicon con MLX (biblioteca `mlx-vlm`). No es un formato GGUF ni un peso para GPU NVIDIA.
- Memoria: el autor indica que esta version de 8 bits esta pensada para maquinas de 16 GB; la version bf16 es la de maxima calidad y la de 4 bits la mas ligera.
- GPU recomendadas: Apple Silicon (M-series); no disponible para A100, H100 o RTX 4090 en formato nativo.
- Tanque de despliegue: `mlx-vlm` en macOS; no disponible para vLLM, llama.cpp, Ollama ni TGI con estos pesos MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit (esta ficha) | 8,8B | no disponible | apache-2.0 | Hugging Face, 683 descargas | MLX 8 bits, vision intacta, 9,2 GB |
| AesCode-8B-MLX-bf16 | 8,8B | no disponible | apache-2.0 | Hugging Face | Misma calidad que el original, mayor tamano |
| AesCode-8B-MLX-4bit | 8,8B | no disponible | apache-2.0 | Hugging Face | Menor tamano, mayor perdida potencial |
| microsoft/AesCode-8B (original) | 8,8B | no disponible | apache-2.0 | Hugging Face | Punto de partida sin cuantizar |
| Qwen3-VL-8B-Instruct | 8,8B (de la familia) | no disponible | no disponible | Hugging Face | Backbone; AesCode le supera en tarea visual |
| GPT-5.5 / Claude Opus 4.8 | no disponible | no disponible | propietaria | API | Rin atrasados en la tabla del paper (81,28 y 80,39 frente a 82,94) |

## Limitaciones y advertencias

- Cuantizacion de 8 bits: el autor avisa de que los resultados exactos pueden variar ligeramente frente al bf16; para maxima fidelidad existe la variante bf16.
- Distribucion: solo funciona en MLX/Apple Silicon; no se ofrece GGUF ni compatibilidad con ecosistemas CUDA.
- Idiomas: no se documentan, por lo que el soporte multilingue debe validarse antes de produccion.
- Contexto: la longitud de contexto no esta disponible; no se puede planificar recuperacion de documentos largos sin medirla.
- Sesgos y alucinaciones: no se reportan analisis; las descripciones de imagen y el HTML generado requieren revision humana, como toda generacion de codigo.
- Licencia Apache-2.0: permite uso comercial con atribucion; el original pertenece a Microsoft y la conversion a divinetribe.
- La model card incluye estadisticas del autor (estrellas en GitHub y descargas) que no han sido verificadas.
- El numero de descargas (683) y los likes (0) son bajos; el soporte comunitario es escaso.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-8B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor: https://huggingface.co/divinetribe
