# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/AesCode-32B, realizada por el usuario divinetribe y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrear la interfaz mostrada (presentaciones, posters, dashboards, paginas de producto).

El modelo conserva la torre de vision en bfloat16 (los 351 tensores `vision_tower.*`), mientras que solo la torre de lenguaje se cuantiza a 4 bits. Esto reduce el peso en disco hasta unos 18-19,6 GB, aproximadamente una cuarta parte del modelo en precision completa, manteniendo la calidad del procesamiento de imagen. La arquitectura subyacente es un transformer multimodal `Qwen3VLForConditionalGeneration` con 33.357.390.064 parametros totales.

La relevancia de esta build radica en que permite ejecutar un modelo de 32B con vision de forma local y privada en un Mac con chip de la serie M, sin claves de API ni telemetria, dentro de herramientas como Claude Code Local. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de vision + torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en torre de lenguaje, bfloat16 en torre de vision |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), ~18 GB en disco, repo de 19,6 GB |

## Arquitectura y entrenamiento

El modelo base es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal que combina una torre de vision con una torre de lenguaje. La build MLX mantiene intactos los 351 tensores de la torre de vision en bfloat16, junto con `vision_config` y los configs del procesador, y solo cuantiza la torre de lenguaje a 4 bits. El pipeline declarado es image-text-to-text.

El entrenamiento del modelo original se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que introduce un esquema de recompensas desacopladas entre modalidades para la generacion de codigo estetico. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion, por si misma, no anade conocimiento al modelo; solo reduce la precision de los pesos.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen o captura de pantalla (image-to-code).
- Recreacion de interfaces: slides, posters, dashboards y paginas de producto.
- Procesamiento de vision: lectura de elementos de interfaz, jerarquia visual y texto en imagen.
- Generacion de texto conversacional en ingles.
- Auditoria de paginas web: SEO, marketing y accesibilidad, con generacion de textos alternativos para imagenes.
- Razonamiento multimodal sobre capturas de pantalla reales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe un screenshot y devuelve un unico archivo HTML con CSS inline, util para prototipado rapido y migracion de disenos a codigo.
- Generacion de paginas de producto: a partir de la captura de una ficha de producto, produce el marcado y los estilos correspondientes, incluyendo estructura de navegacion, grid de dos columnas y formularios de compra.
- Auditoria de accesibilidad y SEO: analiza una captura de una pagina real y redacta textos alternativos para imagenes, ademas de observaciones de marketing y accesibilidad.
- Creacion de dashboards y presentaciones: convierte mockups visuales en HTML y CSS listos para integrar en herramientas internas.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm en Apple Silicon sin telemetria ni API keys, encaja en flujos de trabajo con datos sensibles que no deben salir del equipo.
- Integracion en Claude Code Local: el modelo puede usarse como backend local dentro de esta herramienta para tareas de generacion de codigo asistida, manteniendo el codigo en la maquina del desarrollador.
- Prototipado de posters y material grafico: traduce un diseno visual a marcado web para su posterior refinamiento manual.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode y de la model card del modelo original, evaluados sobre 300 muestras de estilo infografico y puntuados por correccion en el seguimiento de reglas y calidad visual. No hay leaderboard publico independiente que liste AesCode.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Estos numeros corresponden al modelo original en precision completa, no a esta cuantizacion de 4 bits. La model card indica que esta build paso la misma prueba de vision que las demas variantes (auditoria de una pagina de producto real), pero no se publican metricas cuantitativas especificas de la version 4 bits.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: alrededor de 18-20 GB para cargar el modelo de 4 bits, mas el espacio necesario para el contexto y las imagenes.
- Hardware objetivo: Apple Silicon de la serie M (M1, M2, M3, M4 y variantes Pro, Max y Ultra). Se recomienda al menos 32 GB de memoria unificada para trabajar con comodidad; en configuraciones de 24 GB puede quedar muy justo.
- GPU NVIDIA: esta build es especifica de MLX y no esta pensada para CUDA. Para GPUs NVIDIA habria que usar otras variantes o el modelo original.
- Cabe en consumer GPU: no aplica a esta build; esta orientada a Mac. En Apple Silicon, los chips Max y Ultra son los mas adecuados.
- Opciones de despliegue: `mlx-vlm` (framework indicado por el autor), con el comando `python -m mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 33.357.390.064 | no disponible | Image-to-code (HTML/CSS) | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32B (aprox.) | no disponible | Image-to-code (HTML/CSS) | no disponible en la informacion | Hugging Face, precision completa |
| Qwen/Qwen3-VL-32B-Instruct | 32B (aprox.) | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| divinetribe/AesCode-32B-MLX-bf16 | 32B (aprox.) | no disponible | Image-to-code, precision completa | apache-2.0 | Hugging Face, MLX bf16 |
| divinetribe/AesCode-32B-MLX-8bit | 32B (aprox.) | no disponible | Image-to-code, 8 bits | apache-2.0 | Hugging Face, MLX 8 bits |

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la precision; el autor advierte que no anade conocimiento ni garantiza la correccion de la salida.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente al inferir elementos de interfaz no visibles o ambiguos en la captura.
- La evaluacion de benchmarks corresponde al modelo original en precision completa; no hay metricas publicadas de esta build de 4 bits.
- Build especifica para Apple Silicon con MLX; no es portable directamente a CUDA ni a otros frameworks sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del backbone Qwen3-VL antes de desplegar en produccion.
- El modelo esta especializado en generacion de codigo estetico a partir de imagenes; su uso como modelo de proposito general puede dar resultados inferiores a modelos generalistas del mismo tamano.
- La fecha de creacion del repositorio (2026-10-28) y el numero de descargas (641) indican una adopcion limitada; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Patrocinio: https://github.com/sponsors/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/huggingface/
