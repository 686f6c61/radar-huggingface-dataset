# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es la conversion a formato MLX, en precision completa bfloat16, del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales (presentaciones, posters, dashboards, paginas de producto) en HTML y CSS a partir de un prompt y una imagen de referencia. Lo desarrolla el usuario divinetribe a partir del modelo original del equipo AesCode de Microsoft, y su proposito es permitir la inferencia nativa en Apple Silicon sin PyTorch ni servicios en la nube.

El modelo conserva la torre de vision completa (los 351 tensores `vision_tower.*`) y los ficheros de configuracion del procesador, de modo que mantiene la capacidad image-text-to-text del modelo original. Con 33.357.390.064 parametros totales y un repositorio de 66,7 GB, es un modelo multimodal de gran tamano pensado para equipos con memoria unificada abundante.

Su relevancia actual radica en que traslada a hardware de consumo de Apple un modelo especializado en "codigo estetico": dado un screenshot, genera el codigo HTML/CSS que lo reproduce. La model card reporta una mejora de 22,4 puntos en calidad visual frente al Qwen3-VL-32B base en el benchmark propio del paper de AesCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (Qwen3-VL) con torre de vision |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, que a su vez es un transformer multimodal con torre de vision acoplada a un decodificador de lenguaje. La conversion a MLX no altera el comportamiento: se reempaquetan los mismos pesos bf16 en el formato que carga mlx-vlm, manteniendo intactos los 351 tensores de la torre de vision y las configuraciones de vision y del procesador.

El entrenamiento original de AesCode-32B, segun el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), emplea recompensas multimodales desacopladas para optimizar simultaneamente el cumplimiento de reglas y la calidad visual del codigo generado. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia (screenshot a codigo).
- Generacion de texto y razonamiento multimodal image-text-to-text.
- Creacion de artefactos visuales: slides, posters, dashboards y paginas de producto.
- Auditoria de paginas web a partir de capturas: SEO, marketing/conversion y accesibilidad.
- Generacion de textos alternativos (alt-text) para imagenes de producto.
- Comprension de imagenes con lectura de detalles finos (precios, breadcrumbs, ratings, CTAs).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Conversion de disenos a codigo: dado un screenshot de una maqueta o pagina existente, el modelo genera un unico fichero HTML con CSS inline que la reproduce, util para prototipado rapido de front-end.
- Auditoria SEO automatizada: se le pasa una captura de una pagina de producto y devuelve recomendaciones sobre title tag, meta description, breadcrumbs y schema markup para resultados enriquecidos.
- Revision de accesibilidad: analiza la jerarquia visual de una captura y propone textos alt y mejoras de estructura, como demuestra la prueba con ineedhemp.com descrita en la model card.
- Generacion de dashboards y presentaciones: a partir de una referencia visual produce el codigo de un panel de datos o slide con estilos, adecuado para equipos que iteran sobre plantillas.
- Creacion de landing pages de producto: genera paginas con CTA, rangos de precio y ratings a partir de una imagen de referencia, agilizando el trabajo de marketing.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm sin telemetria ni claves de API, encaja en flujos donde el codigo y las capturas no pueden salir del equipo, como auditorias de productos internos.
- Integracion en Claude Code Local: la model card indica que puede ejecutarse dentro de esta herramienta en local, permitiendo asistencia de codigo offline sobre Apple Silicon.

## Benchmarks y rendimiento

Los datos provienen del benchmark de 300 muestras tipo infografia del paper de AesCode, puntuadas por cumplimiento de reglas y calidad visual. No existe un leaderboard publico independiente que liste AesCode.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Segun la model card, AesCode-32B supera en 22,4 puntos la calidad visual del Qwen3-VL-32B base y se situa en el rango de los modelos frontera cerrados. No se han publicado resultados de benchmarks especificos de esta conversion MLX en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: al ser bf16 sin cuantizar, requiere aproximadamente 62 GB en disco y un volumen equivalente de memoria unificada para cargar los pesos; las variantes 8-bit y 4-bit de la familia reducen el requisito a la mitad y a un cuarto respectivamente.
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada suficiente (M-series Mac); no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada amplia; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-vlm en Apple Silicon mediante `python -m mlx_vlm.generate`; tambien puede ejecutarse dentro de Claude Code Local.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (bench AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33,4B | no disponible | 85,89 (modelo base) | apache-2.0 | Hugging Face, MLX |
| Qwen3-VL-32B-Instruct | ~32B | no disponible | 61,10 | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 (sin referencia) | propietaria | API cerrada |
| GPT-5.5 | no disponible | no disponible | 76,31 (sin referencia) | propietaria | API cerrada |

La comparacion se limita al benchmark del paper de AesCode; no se dispone de datos de contexto ni de otros benchmarks para una comparativa mas amplia.

## Limitaciones y advertencias

- Idiomas: el modelo declara unicamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir HTML/CSS que no reproduzca fielmente la imagen de referencia o inventar elementos ausentes.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta disponible; conviene validar el comportamiento con prompts e imagenes largas.
- Licencia: apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base microsoft/AesCode-32B y de Qwen3-VL-32B-Instruct.
- Plataforma: esta build esta atada a MLX y Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- Produccion: es una conversion de terceros, no oficial de Microsoft; la model card indica que se valido la torre de vision con una prueba real, pero no se documentan evaluaciones exhaustivas de esta build concreta.
- La model card incluye contenido promocional de herramientas del autor; conviene tratarlo con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen3-VL base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
