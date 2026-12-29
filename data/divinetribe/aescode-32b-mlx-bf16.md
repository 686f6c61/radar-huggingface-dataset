# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es una conversion a formato MLX en precision completa (bfloat16) del modelo microsoft/AesCode-32B, realizada por el usuario divinetribe. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct (arquitectura Qwen3VLForConditionalGeneration, 33.357.390.064 parametros) especializado en generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, paginas de producto) como HTML y CSS a partir de una imagen de referencia y un prompt. La conversion preserva la torre de vision completa (351 tensores `vision_tower.*`), de modo que el modelo mantiene su capacidad image-text-to-text.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 33,4B parametros de forma local y sin conexion en ordenadores Apple Silicon con M-series, sin PyTorch ni claves de API, mediante mlx-vlm. El autor publica una familia con tres niveles de precision (bf16, 8-bit, 4-bit) y verifica la ruta de vision antes de subir cada artefacto. El repositorio ocupa 66,7 GB, con unos 62 GB en disco segun la model card, y cuenta con 679 descargas y 0 likes en el momento de redactar esta ficha.

El modelo es una conversion, no un entrenamiento nuevo: los pesos, la configuracion y el comportamiento son identicos al modelo original de Microsoft. Su utilidad principal es la generacion de codigo front-end a partir de capturas de pantalla y la auditoria visual de paginas web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 33.357.390.064 (33,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar; familia con variantes 8-bit y 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), sharded en formato MLX; ~62 GB en disco |
| Libreria / framework | mlx, ejecutable con mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/AesCode-32B (finetune de Qwen/Qwen3-VL-32B-Instruct) |
| Tamano del repositorio | 66,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-32B-Instruct, un transformer multimodal con codificador de vision y decodificador de lenguaje bajo la clase `Qwen3VLForConditionalGeneration`. La conversion MLX reempaqueta los pesos bf16 en shards MLX sin modificar el comportamiento del modelo: se conservan los 351 tensores de la torre de vision, la `vision_config` y las configuraciones del processor. No se ha aplicado cuantizacion en esta variante (bf16 es la version de maxima calidad; la 8-bit ocupa aproximadamente la mitad y la 4-bit un cuarto).

No se dispone de datos detallados del entrenamiento del modelo base: la model card no indica volumen de tokens, composicion del dataset ni uso de RLHF o DPO. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), sugiere el uso de recompensas multimodales desacopladas para alinear la generacion de codigo con calidad estetica, pero esta ficha no recoge detalles tecnicos del metodo de entrenamiento mas alla de lo indicado. La innovacion practica de este build concreto es el soporte nativo en Apple Silicon con la torre de vision intacta, un fallo frecuente en conversiones MLX de modelos vision-lenguaje.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una captura de pantalla o imagen de referencia.
- Generacion de artefactos visuales ricos: presentaciones, posters, dashboards y paginas de producto.
- Comprension de imagenes (image-text-to-text) mediante torre de vision completa.
- Auditoria de paginas web desde captura: SEO, marketing, accesibilidad y generacion de texto alternativo (alt-text) para imagenes.
- Recreacion fiel de interfaces: dados un screenshot y una instruccion, produce un archivo HTML unico con CSS en linea.
- Conversacion multimodal multi-turno (tag conversational en los metadatos).
- Idiomas: solo ingles (en).

## Casos de uso

- Recreacion de interfaces desde capturas: el modelo recibe un screenshot y un prompt como "Recreate this screenshot as a single HTML file with inline CSS" y devuelve el codigo HTML/CSS equivalente; es adecuado porque fue entrenado especificamente para convertir imagen en codigo front-end.
- Auditoria visual de paginas web: se alimenta una captura de una pagina de producto y se solicita una auditoria de SEO, marketing y accesibilidad; la model card demuestra este flujo con la pagina ineedhemp.com, donde el modelo identifico el titulo, el breadcrumb, la valoracion, el rango de precios y el boton de compra.
- Generacion de texto alternativo accesible: a partir de imagenes de producto o de interfaz, el modelo redacta descripciones alt-text utilizables en entornos de produccion web.
- Prototipado de dashboards y posters: con una imagen de referencia de un diseno, el modelo produce el HTML/CSS correspondiente, util para equipos de diseno y front-end que necesitan maquetar rapidamente propuestas.
- Pipelina de migracion de disenos a codigo en local: al ejecutarse con mlx-vlm sin nube ni telemetria, encaja en flujos de trabajo con requisitos de privacidad o entornos sin conexion.
- Asistente de edicion dentro de Claude Code Local en macOS: el autor indica que el modelo puede ejecutarse en esa herramienta local en un Mac M-series, para tareas de generacion de codigo offline.
- Evaluacion de calidad estetica de interfaces: el modelo puede analizar la composicion visual de una pagina (jerarquia, CTAs, elementos enterrados) y sugerir mejoras.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del benchmark del paper de AesCode (300 muestras de estilo infografico, puntuadas por correccion de instrucciones y calidad visual), citados en la model card:

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

La model card senala que AesCode-32B mejora en 22,4 puntos la calidad visual frente al Qwen3-VL de la misma escala. No existe un leaderboard publico independiente que liste AesCode. No se han publicado resultados de benchmarks especificos para esta conversion MLX: al ser una reempaquetado de pesos, se asume equivalencia con el modelo original.

## Requisitos de hardware

- VRAM/espacio en disco para la variante bf16: aproximadamente 62 GB; repo 66,7 GB.
- Variantes de menor huella: 8-bit (aproximadamente la mitad) y 4-bit (aproximadamente un cuarto) de la misma familia divinetribe.
- Hardware objetivo: Apple Silicon (M-series); el modelo esta reempaquetado para MLX y pensado para ejecutarse nativamente en Mac, no se documenta soporte en GPU NVIDIA.
- No cabe en GPUs consumer de 24 GB en bf16; la variante 4-bit y 8-bit es la via para equipos con menos memoria unificada.
- Opciones de despliegue: mlx-vlm (recomendado por el autor); no se documentan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 (este) | 33,4B | no disponible | 85,89 overall / 77,44 visual | apache-2.0 | Hugging Face, MLX, Apple Silicon |
| microsoft/AesCode-32B | 33,4B | no disponible | 85,89 overall / 77,44 visual | apache-2.0 | Hugging Face, pesos originales |
| Qwen/Qwen3-VL-32B-Instruct | 32B (escala) | no disponible | 61,10 overall con referencia | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 (sin referencia) | no disponible | no disponible | 76,78 overall | propietaria | API comercial |
| GPT-5.5 (sin referencia) | no disponible | no disponible | 76,31 overall | propietaria | API comercial |

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: cualquier sesgo o limitacion del AesCode-32B original aplica integramente.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion en la generacion de codigo HTML/CSS y en las auditorias visuales: las salidas deben revisarse en produccion.
- Licencia Apache 2.0 favorable a uso comercial, pero deben cumplirse las condiciones de atribucion y el aviso de licencia correspondiente.
- Disenado para Apple Silicon con MLX; no se garantiza funcionamiento en CUDA, ROCm u otras plataformas.
- La evaluacion del modelo proviene de un benchmark interno de los autores del paper; no hay validacion independiente.
- La familia incluye variantes abliterated (sin censura) del mismo autor; esta ficha no las cubre.
- El repo ocupado por shards puede superar el espacio libre disponible en discos de 128 GB si se instalan varias variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Linea abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Herramienta local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
