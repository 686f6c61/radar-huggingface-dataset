# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe para su ejecucion nativa en Apple Silicon mediante la libreria MLX. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct (arquitectura `Qwen3VLForConditionalGeneration`) orientado a la generacion de codigo HTML y CSS a partir de una captura de pantalla: el modelo recibe una imagen de una interfaz (una diapositiva, un poster, un dashboard, una pagina de producto) y produce el marcado que la recrea.

La particularidad de esta build es que solo la torre de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores `vision_tower.*` se mantienen en bfloat16, de modo que la ruta visual conserva su calidad. El resultado ocupa unos 34 GB en disco (36 GB de repositorio), aproximadamente la mitad que la version bf16, y esta pensado para equipos Mac con memoria unificada suficiente.

El modelo es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 33.357.390.064 parametros de forma local y privada, sin claves de API ni telemetria, en el contexto de tareas de reconstruccion de interfaces a partir de imagenes. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en la torre de lenguaje; bf16 en la torre de vision (351 tensores `vision_tower.*`) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Modelo base | microsoft/AesCode-32B (finetune de Qwen/Qwen3-VL-32B-Instruct) |
| Framework de ejecucion | mlx-vlm (Apple Silicon) |
| Tamano en disco | aproximadamente 34 GB (repositorio de 36 GB) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL, un transformer multimodal que combina una torre de vision con una torre de lenguaje para tareas de image-text-to-text. AesCode-32B parte de Qwen/Qwen3-VL-32B-Instruct y se afina especificamente para generacion de codigo estetico (HTML y CSS) condicionado por una imagen de referencia. Segun el paper citado en la model card, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), el entrenamiento emplea recompensas multimodales desacopladas para optimizar tanto el cumplimiento de reglas como la calidad visual del resultado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Esta build concreta no reentrena el modelo: solo aplica cuantizacion de 8 bits a la torre de lenguaje y preserva la configuracion del procesador y `vision_config`. El autor indica que cada tamano de la familia pasa una prueba de vision antes de publicarse, consistente en introducir una captura real de una pagina de producto y pedir una auditoria SEO, de marketing y de accesibilidad junto con textos alternativos de imagen; la build de 8 bits supero esa prueba.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen o captura de pantalla (slides, posters, dashboards, paginas de producto).
- Comprension de imagenes y extraccion de elementos de interfaz (titulares, botones, badges, imagenes de producto).
- Generacion de texto descriptivo y auditorias (SEO, marketing, accesibilidad, textos alternativos de imagen).
- Razonamiento multimodal imagen-texto en una sola pasada.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo recibe la imagen de una maqueta o de una web existente y devuelve un unico archivo HTML con CSS en linea, util para prototipado rapido y migracion de disenos.
- Generacion de diapositivas y posters: a partir de una imagen de referencia, produce el marcado que reproduce la composicion, adecuado para equipos de diseno que quieran pasar de boceto a codigo.
- Auditoria de accesibilidad y SEO sobre capturas: tal como se documenta en la model card, puede analizar una pagina de producto e identificar titulares, badges y elementos faltantes, ademas de redactar textos alternativos.
- Creacion de dashboards y paginas de producto: el modelo reconstruye tablas, tarjetas y botones de compra en HTML y CSS, lo que acelera la implementacion de plantillas de comercio electronico.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm en Apple Silicon sin telemetria ni claves de API, encaja en flujos de trabajo con datos sensibles que no pueden salir del equipo.
- Integracion en herramientas de edicion de codigo locales: la model card menciona su uso dentro de Claude Code Local para asistencia de codigo offline, adecuado para entornos sin conectividad.
- Prototipado de interfaces para pruebas A/B: permite generar variantes de una misma pantalla a partir de capturas de referencia y comparar su fidelidad visual.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y de la model card del modelo original microsoft/AesCode-32B, evaluado sobre 300 muestras de estilo infografico y puntuado por cumplimiento de reglas y calidad visual. No son mediciones de esta build cuantizada.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos de la version MLX de 8 bits en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 34 GB en disco; se necesita memoria unificada suficiente para cargar los pesos y el contexto (del orden de 36-40 GB recomendados, no confirmado en la informacion disponible).
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada amplia (M2 Max, M2 Ultra, M3 Max, M3 Ultra o superiores); no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas de consumo por el framework MLX.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas para este formato MLX segun la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit | 33.357.390.064 | no disponible | no disponible (build cuantizada) | Apache 2.0 | Hugging Face, MLX |
| AesCode-32B (bf16) | 32B | no disponible | 85.89 | Apache 2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia, benchmark AesCode) | no disponible | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 (sin referencia) | propietaria | API |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre contextos, parametros exactos ni licencias de todos los modelos citados.

## Limitaciones y advertencias

- La cuantizacion a 8 bits reduce precision y tamano, pero no anade conocimiento ni garantiza la correccion de la salida; el autor lo advierte explicitamente.
- El modelo esta afinado para generacion de codigo estetico a partir de imagenes; su rendimiento en tareas generales de vision o lenguaje puede ser inferior al del backbone Qwen3-VL.
- Idioma soportado limitado al ingles segun la model card, lo que restringe su uso en castellano.
- Riesgo de alucinacion en la interpretacion de imagenes y en la generacion de codigo: puede inventar elementos no presentes en la captura.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL y del finetune original de Microsoft.
- Dependencia de hardware Apple Silicon y del framework mlx-vlm; no es portable a otros entornos sin conversion.
- No se han publicado benchmarks de la version cuantizada, por lo que la perdida de rendimiento respecto a bf16 no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base AesCode-32B: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode (arXiv:2610.18860): https://arxiv.org/abs/2610.18860
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version 4 bits: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Sitio del autor: https://nicedreamzwholesale.com/software/huggingface/
