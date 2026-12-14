# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrear esa interfaz. El modelo base lo desarrolla el equipo AesCode de Microsoft, mientras que esta version concreta la publica el usuario divinetribe para su ejecucion nativa en Apple Silicon.

El modelo emplea una arquitectura Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision y torre de lenguaje), con 32.000 millones de parametros segun la nomenclatura del modelo base. La innovacion de este build es doble: por un lado aplica abliteration direccional (Arditi et al. 2024) unicamente sobre la torre de lenguaje, eliminando la direccion de rechazo calculada a partir de la capa 44 de 64; por otro, cuantiza solo la torre de lenguaje a 4 bits mientras mantiene los 351 tensores de vision_tower en bfloat16, preservando la calidad de la ruta de imagen.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de generacion de codigo en un Mac de la serie M sin conexion a la nube, sin claves de API y sin telemetria, reduciendo el peso en disco a unos 18 GB frente al bf16 completo. Esta pensado para flujos de trabajo de desarrollo frontend asistido, auditoria visual de paginas y prototipado rapido de interfaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal: torre de vision + torre de lenguaje) |
| Parametros totales | 32B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en torre de lenguaje, bf16 en torre de vision; familia con variantes bf16, 8 bits y 4 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal que combina una torre de vision con una torre de lenguaje. La tarea principal para la que fue entrenado es la generacion de codigo estetico: a partir de una imagen de referencia (capturas de diapositivas, posters, dashboards o paginas de producto) el modelo produce HTML y CSS que recrean visualmente esa interfaz. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el enfoque de recompensas multimodales desacopladas empleado en el entrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada.

Esta version concreta anade dos transformaciones sobre el modelo base. Primero, una abliteration direccional segun la tecnica de Arditi et al. (arXiv:2406.11717): se calcula la direccion de rechazo a partir de la capa 44 de las 64 de la torre de lenguaje y se elimina, dejando la torre de vision intacta. Segundo, una cuantizacion a 4 bits exclusiva de la torre de lenguaje, manteniendo los 351 tensores vision_tower.* en bfloat16 junto con vision_config y los configs del procesador, de modo que la ruta de imagen conserva su precision original.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes: reconstruye interfaces, diapositivas, posters, dashboards y paginas de producto.
- Comprension de imagenes: identificacion de elementos de interfaz, jerarquia visual, colores, tipografia y estructura de layout.
- Auditoria visual: analisis SEO, marketing y accesibilidad de una pagina capturada, incluyendo generacion de textos alternativos para imagenes.
- Generacion de texto conversacional multi-turno.
- Capacidades de razonamiento y codigo heredadas de Qwen3-VL-32B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de interfaces desde capturas: el modelo recibe una imagen de una pagina o aplicacion existente y devuelve un unico archivo HTML con CSS inline, util para migrar disenos a maquetacion web sin partir de cero.
- Prototipado rapido de frontend: a partir de un mockup o poster, generar el esqueleto HTML/CSS en segundos dentro de un Mac local, acelerando la iteracion de diseno sin depender de servicios cloud.
- Auditoria de accesibilidad y SEO: introducir la captura de una pagina de producto y obtener un informe con elementos detectados, textos alternativos propuestos y observaciones de estructura, como demuestra la prueba descrita en la model card sobre una pagina real.
- Generacion de dashboards y slides: convertir imagenes de informes o presentaciones en plantillas HTML reutilizables, aprovechando la capacidad de interpretar jerarquia visual y bloques de datos.
- Desarrollo asistido en local con privacidad: integrado en herramientas tipo Claude Code Local sobre Apple Silicon, permite trabajar con capturas de interfaces internas sin enviar imagenes a servidores externos.
- Educacion y evaluacion de tecnicas de alineacion: al ser un modelo abliterated, sirve para estudiar el efecto de la eliminacion de la direccion de rechazo sobre el comportamiento del modelo en entornos controlados de investigacion.
- Automatizacion de tareas de maquetacion en pipelines internos: generar variantes de una pagina a partir de referencias visuales para pruebas A/B de diseno.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del paper y la model card de AesCode-32B (modelo original, no de esta cuantizacion), sobre un benchmark de 300 muestras de estilo infografico puntuadas por cumplimiento de reglas y calidad visual:

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX de 4 bits en la informacion disponible. La model card indica que el build paso una prueba cualitativa de vision (auditoria de una pagina de producto real) comparable al modelo de precision completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 19,6 GB y la model card indica unos 18 GB en disco para esta variante de 4 bits.
- GPU recomendadas: el modelo esta disenado para Apple Silicon (serie M) mediante mlx-vlm; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Mac con memoria unificada suficiente para alojar aproximadamente 18-20 GB de pesos mas el overhead de inferencia; no se especifican modelos concretos de Mac en la informacion disponible.
- Opciones de despliegue: mlx-vlm (libreria oficial de ejecucion); tambien existe la familia bf16, 8 bits y 4 bits para distintos niveles de memoria. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit (este) | 32B | no disponible | Generacion de codigo desde imagen, abliterated, 4 bits MLX | apache-2.0 | Hugging Face, ejecucion local en Apple Silicon |
| microsoft/AesCode-32B | 32B | no disponible | Generacion de codigo estetico desde imagen, precision completa | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Vision-lenguaje general, base del anterior | no disponible en la informacion | Hugging Face |
| divinetribe/AesCode-32B-abliterated-MLX-8bit | 32B | no disponible | Misma familia, 8 bits, mitad de tamano | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo del modelo: puede generar contenido que el modelo original rechazaria. El usuario es responsable del uso que haga de esa capacidad.
- La cuantizacion a 4 bits reduce precision; no anade conocimiento ni garantiza correccion del codigo generado. La model card advierte explicitamente de ello.
- Riesgo de alucinacion en la interpretacion de imagenes y en el codigo generado: elementos inventados, selectores incorrectos o CSS no funcional.
- Soporte limitado al ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no disponible; no se puede garantizar el manejo de conversaciones o documentos largos.
- Solo se documenta ejecucion en Apple Silicon via mlx-vlm; no hay soporte verificado para CUDA, vLLM, llama.cpp u otros runners.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base microsoft/AesCode-32B y de Qwen3-VL-32B-Instruct, no detalladas en la informacion proporcionada.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; el tamano de 32B procede de la nomenclatura del modelo base.
- No hay benchmark independiente que evalue especificamente esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteration (Arditi et al.): https://arxiv.org/abs/2406.11717
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
