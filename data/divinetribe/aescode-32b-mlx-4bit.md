# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct (arquitectura Qwen3VLForConditionalGeneration, multimodal imagen-texto) especializado en generacion de codigo estetico: a partir de una captura de pantalla escribe el HTML y CSS necesarios para recrearla. Lo publica el usuario divinetribe como conversion MLX para Apple Silicon, dejando la torre de vision en bfloat16 (los 351 tensores `vision_tower.*` se conservan intactos) y cuantizando solo la torre de lenguaje a 4 bits, con un tamano aproximado de 18 GB en disco.

El modelo resuelve un problema concreto de front-end: convertir referencias visuales (slides, posters, dashboards, paginas de producto) en codigo HTML/CSS utilizable sin depender de la nube. Su relevancia practica radica en que permite ejecutar un modelo de 32B con capacidad vision sobre un Mac con Apple Silicon, en local y sin claves de API ni telemetria, segun la model card. La cuantizacion 4-bit reduce el coste de almacenamiento y memoria frente a bf16 (un cuarto del tamano), a cambio de una pequena perdida de precision que no anade conocimiento ni garantiza correccion del output.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3VLForConditionalGeneration (vision-language), finetune de Qwen3-VL-32B-Instruct |
| Parametros totales | 32B nominales (el ID indica 32B; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit en la torre de lenguaje; torre de vision en bf16 (familia con variantes bf16, 8-bit y 4-bit) |
| Idiomas soportados | ingles (en) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio MLX, libreria mlx, ejecutable con mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base microsoft/AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct entrenado especificamente para generacion de codigo estetico (HTML/CSS) a partir de imagenes de referencia; su paper, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), introduce una estrategia de recompensas multimodales desacopladas para optimizar el seguimiento de reglas y la calidad visual del codigo generado. Esta conversion MLX mantiene la arquitectura sin cambios y aplica cuantizacion 4-bit unicamente a los pesos de la torre de lenguaje, preservando `vision_config`, configuraciones del procesador y todos los tensores de vision en bf16.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO en el modelo base; el nombre del paper sugiere un entrenamiento guiado por recompensas cross-modales, pero los detalles concretos no se proporcionan. La cuantizacion MLX es una optimizacion de despliegue, no un reentrenamiento.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla: reproduce slides, posters, dashboards y paginas de producto.
- Comprension de imagenes: la torre de vision en bf16 mantiene capacidad de lectura de capturas (la model card reporta que un build 4-bit identifica elementos reales de una pagina de producto y genera alt-text).
- Auditoria de paginas a partir de imagen: la model card cita pruebas de auditoria SEO, marketing y accesibilidad.
- Generacion de texto conversacional multimodal (pipeline image-text-to-text).
- Generacion de texto instructivo en ingles como idioma declarado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso; tampoco audio ni modo de pensamiento explicito.
- Ejecucion local en Apple Silicon mediante mlx-vlm, sin telemetria ni API externa.

## Casos de uso

- Recreacion de capturas en HTML/CSS: dada una screenshot de un dashboard o slide, el modelo produce un unico archivo HTML con CSS inline; encaja por su entrenamiento especifico en generacion de codigo a partir de imagen.
- Prototipado rapido de interfaces: convertir mockups o posters en marcado web de partida para desarrollo front-end, reduciendo el trabajo manual inicial.
- Auditoria SEO, marketing y accesibilidad de paginas: la model card documenta este flujo exacto (analisis de imagen de pagina de producto con alt-text), util para revisiones sin acceso al DOM.
- Generacion de textos alternativos (alt-text) para imagenes: aprovecha la rama de vision en bf16 para describir elementos visuales de forma util.
- Asistente de codigo local en Mac: integrable en flujos tipo Claude Code Local, ejecutando un modelo 32B sin enviar datos a la nube, por privacidad y coste cero de inferencia.
- Conversion de paginas de producto o landings a plantillas reutilizables: a partir de una screenshot, obtener estructura y estilos para reimplementar en otro stack.
- Demostraciones offline en entornos sin conectividad: el despliegue con mlx-vlm no requiere red ni claves API, adecuado para pruebas en portatiles Apple Silicon.

## Benchmarks y rendimiento

Los numeros disponibles proceden del benchmark del paper de AesCode (300 muestras de tipo infografico, evaluando seguimiento de reglas y calidad visual), citados en la model card; no hay leaderboard publico independiente que liste AesCode y no se han publicado resultados especificos del build MLX 4-bit. La tabla siguiente corresponde al modelo original microsoft/AesCode-32B:

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Para evaluaciones generales de la arquitectura backbone, la model card remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct, que no son datos de AesCode. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 18 GB en disco para el build 4-bit (tamano del repositorio 19.6 GB).
- Memoria: no se indica VRAM/unified memory minima en la informacion disponible; al ser MLX para Apple Silicon se ejecuta sobre memoria unificada del Mac, y el build 4-bit es "about a quarter the size" respecto a bf16.
- GPU recomendadas: no disponible; el despliegue objetivo son chips de la serie M de Apple, no GPU NVIDIA.
- Compatibilidad con consumer GPU: no disponible (formato MLX orientado a Apple Silicon; no se declara compatibilidad con CUDA).
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate --model divinetribe/AesCode-32B-MLX-4bit --image ... --prompt ... --max-tokens 1200`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark (Overall, con referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 32B nominales | no disponible | no disponible para este build | Apache 2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B | 32B nominales | no disponible | 85.89 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B nominales | no disponible | 61.10 | no disponible | Hugging Face |
| divinetribe/AesCode-32B-MLX-bf16 | 32B nominales | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |

Alternativas de la familia del mismo autor: versiones MLX en bf16 (calidad completa), 8-bit (mitad de tamano) y 4-bit (cuarto de tamano).

## Limitaciones y advertencias

- Idiomas: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos: no se detallan sesgos conocidos; al ser un finetune de Qwen3-VL hereda las caracteristicas del backbone, sin evaluacion publica especifica.
- Alucinacion: la model card advierte que la cuantizacion "does not make output correct"; el codigo generado debe revisarse antes de produccion.
- La cuantizacion 4-bit introduce perdida de precision; aunque el test de vision paso, no hay metricas cuantitativas publicadas del degradado respecto a bf16.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar tambien las condiciones del backbone Qwen3-VL (no disponibles en la informacion proporcionada).
- Dependencia de plataforma: formato MLX restringido a Apple Silicon; no sirve directamente en entornos CUDA.
- Contexto maximo no disponible, relevante para entradas con imagenes de alta resolucion o codigo extenso.
- Las cifras de descargas (835) y likes (2) son de la ficha de Hugging Face en el momento de la consulta y no implican calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Otras publicaciones del autor: https://nicedreamzwholesale.com/software/huggingface/
- Soporte: https://github.com/sponsors/nicedreamzapp
