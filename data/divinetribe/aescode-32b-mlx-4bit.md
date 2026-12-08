# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct orientado a la generacion de codigo estetico: el modelo recibe una captura de pantalla y produce el HTML y CSS necesarios para recrear esa interfaz (presentaciones, posters, dashboards, paginas de producto). Lo publica el usuario divinetribe, no el equipo original de Microsoft, y esta empaquetado especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-vlm.

La relevancia de esta build concreta esta en el compromiso entre tamano y calidad: solo la torre de lenguaje se cuantiza a 4 bits, mientras que los 351 tensores de la torre de vision se mantienen en bfloat16, de modo que la ruta de imagen conserva su precision. El resultado ocupa unos 18-19,6 GB en disco, aproximadamente una cuarta parte del modelo en bf16, y sigue siendo capaz de leer una pagina real y generar alt-text y auditorias de accesibilidad utilizables.

El modelo base es un transformer multimodal de tipo Qwen3VLForConditionalGeneration con 33.357.390.064 parametros totales, licencia Apache 2.0 y entrenamiento declarado unicamente en ingles. Esta pensado para desarrolladores que quieren inferencia local, privada y sin telemetria en un Mac con chip de la serie M, integrable en herramientas como Claude Code Local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de vision + torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en la torre de lenguaje, bfloat16 en la torre de vision (351 tensores vision_tower.*) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal que combina una torre de vision con una torre de lenguaje. AesCode anade un entrenamiento especifico para generacion de codigo estetico basado en recompensas multimodales desacopladas, descrito en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). El objetivo declarado es que el modelo transforme una imagen de referencia en HTML y CSS que reproduzcan fielmente la composicion visual.

Esta build concreta no reentrena nada: aplica cuantizacion de 4 bits exclusivamente a la torre de lenguaje y preserva integramente la torre de vision en bfloat16, junto con vision_config y los configs del procesador. El autor indica que cada tamano de la familia pasa una prueba de validacion antes de publicarse: se le entrega una captura real de una pagina de producto y se le pide una auditoria SEO, de marketing y de accesibilidad mas alt-text de imagenes; la build de 4 bits supero esa prueba, lo que sugiere que la cuantizacion no degrada de forma apreciable la lectura de imagenes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una captura de pantalla o imagen de referencia.
- Recreacion de interfaces: slides, posters, dashboards, paginas de producto y formularios.
- Comprension de imagenes: identifica elementos de la pagina (navegacion, grid de dos columnas, miniaturas, badges de confianza, botones de compartir).
- Generacion de alt-text para imagenes y auditorias de accesibilidad, SEO y marketing sobre una pagina dada.
- Conversacion multimodal de tipo image-text-to-text.
- Capacidad de codigo general heredada del backbone Qwen3-VL-32B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales de audio o modo thinking: no disponible.

## Casos de uso

- Recreacion de maquetas a partir de disenos: se introduce una captura de un mockup y el modelo devuelve un unico archivo HTML con CSS inline listo para revisar, gracias a su entrenamiento especifico en generacion estetica de codigo.
- Prototipado rapido de paginas de producto: a partir de una captura de una tienda real, el modelo reproduce la estructura (navegacion, grid, formulario de compra, badges) y acelera la creación de plantillas.
- Auditoria de accesibilidad y SEO: se le pasa la imagen de una pagina y genera alt-text utilizable y observaciones sobre elementos de la interfaz, una tarea que la build de 4 bits supero en la validacion del autor.
- Generacion de dashboards e infografias: su benchmark de referencia se basa en 300 muestras de estilo infografico, por lo que encaja en la produccion de paneles de datos y presentaciones visuales.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm sin API keys ni telemetria, sirve para equipos que no pueden enviar capturas de producto a servicios en la nube.
- Integracion en flujos de codigo asistido: el autor lo propone para usarse dentro de Claude Code Local, de modo que un desarrollador en un Mac pueda generar y revisar HTML/CSS de forma offline.
- Conversion de capturas en tests visuales: generar el HTML de referencia de una interfaz para comparar contra la implementacion real en pipelines de regresion visual.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del paper y la model card del modelo original (AesCode-32B), evaluados sobre 300 muestras de estilo infografico con puntuacion de seguimiento de reglas y calidad visual. No hay leaderboard publico independiente que liste AesCode. No se han publicado resultados de benchmarks especificos de esta cuantizacion de 4 bits.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

## Requisitos de hardware

- Inferencia nativa en Apple Silicon mediante mlx-vlm; el autor no reporta compatibilidad con CUDA.
- Tamano en disco de esta build: aproximadamente 18 GB (19,6 GB de repositorio), frente al modelo completo en bf16.
- Memoria unificada estimada: se necesita espacio para los pesos de 4 bits mas la torre de vision en bf16 y el contexto; en la practica, un Mac con 32 GB o mas de memoria unificada es el escenario razonable, aunque el autor no publica una cifra oficial.
- GPU recomendadas: no disponible para CUDA (A100, H100, RTX 4090); el modelo esta empaquetado para chips M de Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no esta pensado para GPUs discretas de consumo.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 33,36 B | no disponible | Imagen a HTML/CSS, 4 bits MLX | apache-2.0 | Hugging Face, Apple Silicon |
| AesCode-32B (bf16) | 33,36 B | no disponible | Imagen a HTML/CSS, precision completa | apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | 32 B (aprox.) | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Modelo propietario general | propietaria | API |

La comparacion directa con Claude Opus 4.8 y GPT-5.5 solo esta disponible en el benchmark del paper y en condiciones distintas (sin imagen de referencia), por lo que no es una comparacion equivalente.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La cuantizacion a 4 bits reduce precision: el autor advierte explicitamente que no anade conocimiento ni garantiza que la salida sea correcta.
- La validacion de vision es una prueba cualitativa del autor sobre una unica pagina; no sustituye a una evaluacion sistematica.
- Los benchmarks citados proceden del modelo original y del propio paper de Microsoft, sin verificacion independiente.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar elementos de la interfaz que no estan en la imagen.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-32B-Instruct del que deriva.
- Esta build esta atada al ecosistema MLX y Apple Silicon; no es portable a CUDA sin reconversion.
- El repositorio lo publica un tercero (divinetribe), no Microsoft; la trazabilidad del proceso de cuantizacion depende de la documentacion del autor.
- No se dispone de datos sobre longitud de contexto, tool calling ni comportamiento en agentes, lo que limita su uso en flujos multi-paso complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version 8 bits: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Herramienta de ejecucion mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/
