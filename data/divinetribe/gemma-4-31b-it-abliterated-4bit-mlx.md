# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

gemma-4-31b-it-abliterated-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo null-space/gemma-4-31b-it-abliterated, que a su vez deriva de Gemma 4 31B instruct de Google con la direccion de rechazo ablacionada. Lo publica el desarrollador independiente divinetribe (Matt Macosko) dentro de su coleccion de modelos "abliterated" para Apple Silicon, orientada a ejecutar LLM sin conexion en Macs con chip M-series.

El modelo resuelve un problema muy concreto: permitir inferencia local de un modelo de 31B parametros en un MacBook con 32 GB de memoria unificada, sin API keys ni servicios en la nube. La cuantizacion 4-bit affine con group size 64 reduce el peso de los ~62 GB en BF16 del modelo base a unos 17,3 GB en disco, manteniendo el pipeline de text-generation y el caracter multimodal heredado de la familia Gemma 4.

La relevancia actual esta en la combinacion de tres factores: tamano (31B), cuantizacion agresiva optimizada para MLX y eliminacion de los mecanismos de rechazo mediante proyeccion de la direccion de rechazo (abliteration, Arditi et al. 2024). Esto lo convierte en una pieza para flujos de trabajo con Claude Code ejecutados 100% en local sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), cuantizado en MLX |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | MLX safetensors |
| Tamano del repo | 17,3 GB |
| Libreria | mlx (mlx-lm 0.21+) |
| Modelo base | null-space/gemma-4-31b-it-abliterated |
| Relacion con base | quantized |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de identificarlo como parte de la familia Gemma 4 (transformer multimodal) y de senalar que el checkpoint publicado es una cuantizacion, no un entrenamiento nuevo. El proceso aplicado es una cuantizacion 4-bit affine con group size 64 sobre los pesos BF16 del modelo abliterated, realizada con las herramientas de MLX. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es la abliteration: se proyecta fuera del espacio de activaciones la direccion de rechazo identificada segun el metodo de Arditi et al. (2024), de modo que el modelo deja de activar respuestas de negativa ante ciertas peticiones. Este paso se aplico en el modelo base null-space y se hereda en esta cuantizacion. El resultado es un modelo "uncensored" cuyo comportamiento queda enteramente bajo responsabilidad del operador, tal como advierte el propio autor.

## Capacidades

- Generacion de texto conversacional en ingles con calidad de modelo instruct de 31B.
- Razonamiento multi-turno y seguimiento de instrucciones complejas.
- Capacidades multimodales heredadas de Gemma 4 (la model card etiqueta el modelo como multimodal, aunque el pipeline declarado es text-generation).
- Generacion de codigo y asistencia en tareas de programacion, integrable en flujos tipo Claude Code.
- Comportamiento sin rechazos (abliterated): no activa respuestas de negativa ante peticiones que el modelo original rechazaria.
- Ejecucion 100% local y offline en Apple Silicon, sin API keys.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-step: no disponible en la informacion proporcionada; el autor lo incluye en el stack claude-code-local como uno de los modelos "fighters", pero no detalla su rendimiento agentico.
- Idiomas: solo ingles declarado.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se integra mediante mlx-lm en el stack claude-code-local, permitiendo ejecutar tareas de generacion y refactorizacion de codigo sin enviar codigo propietario a servicios en la nube. Es adecuado por su tamano de 31B y su huella de 17,3 GB, que cabe en un Mac de 32 GB.
- Flujos con requisitos de confidencialidad (legal, salud, NDA): el autor comercializa AirGap AI precisamente para estos escenarios; el modelo puede procesar documentos sensibles en local sin salida de datos.
- Prototipado de agentes en Apple Silicon: sirve como modelo base para experimentar con pipelines de agentes y tool calling en un entorno de desarrollo local antes de escalar a infraestructura cloud.
- Investigacion sobre alineacion y rechazo: al estar ablacionado, permite estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo, comparandolo con el Gemma 4 original.
- Generacion de contenido sin filtros editoriales: para tareas creativas o de redaccion donde el modelo base rechazaria temas sensibles, con la advertencia de que el operador asume la moderacion.
- Evaluacion de cuantizacion: util para medir la perdida de calidad de un 4-bit affine group size 64 frente al BF16 de 62 GB en tareas concretas, con throughput medido de ~15 tok/s en M4 Max.
- Despliegue de demo offline en ferias o entornos sin red: al no requerir API ni conexion, puede montarse un servidor MLX local en un MacBook para demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada con la lista de resultados vacia. El unico dato de rendimiento medido es el throughput de aproximadamente 15 tokens por segundo en un M4 Max con mlx-lm 0.21 o superior.

## Requisitos de hardware

- VRAM/memoria unificada: ~17,3 GB en disco y en torno a 16 GB de huella en memoria; el autor indica que funciona comodamente en un Mac de 32 GB y "vuela" en 64 GB o mas.
- Hardware objetivo: Apple Silicon (M-series). El formato MLX no es compatible con GPUs NVIDIA ni con CPU x86 en la practica.
- Cabe en consumer: si, en MacBook con 32 GB de memoria unificada o superior (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max).
- Opciones de despliegue: mlx-lm (libreria declarada), servidor MLX nativo del stack claude-code-local (scripts/start-mlx-server.sh). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~15 tok/s en M4 Max segun el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | ~30,7B | no disponible | MLX 4-bit | apache-2.0 | Hugging Face, 4.192 descargas |
| null-space/gemma-4-31b-it-abliterated | ~31B | no disponible | BF16 safetensors | no disponible en la informacion | Hugging Face (modelo base) |
| Gemma 4 31B instruct (original de Google) | ~31B | no disponible | safetensors | licencia Gemma 4 de Google | Hugging Face / Google AI |
| Otros modelos de la coleccion divinetribe (Gemma 4 12B, Llama 3.3 70B, Qwen3, Qwen3-VL, Hermes 4, Muse Glimmer 30B) | 12B-70B | no disponible | MLX 4-bit | variable | Hugging Face, coleccion "Abliterated MLX for Apple Silicon" |

La comparativa de rendimiento frente a estas alternativas no esta disponible: no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la direccion de rechazo, por lo que puede generar contenido que el Gemma 4 original bloquearia. La responsabilidad de moderacion recae enteramente en el operador, tal como advierte el autor.
- Solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los LLM de 31B; no hay evaluaciones publicadas de fidelidad factual para esta cuantizacion.
- La cuantizacion 4-bit introduce perdida de calidad respecto al BF16 de 62 GB; no se han publicado mediciones de esa degradacion.
- Exclusivo de Apple Silicon: no es desplegable en NVIDIA, AMD ni CPU x86 mediante las herramientas habituales (vLLM, llama.cpp, TGI).
- La licencia declarada es apache-2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar los terminos reales de uso comercial del modelo base antes de produccion.
- El autor publica el modelo como reemplazo de un repo mlx-community que "nunca existio"; se trata de un proyecto personal, no de un lanzamiento corporativo, con el nivel de soporte que ello implica.
- No hay datos sobre tool calling, capacidades agenticas ni contexto maximo, lo que limita su uso en pipelines que dependan de esas funciones.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Gemma 4 y los del proceso de abliteration.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repo del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- Portfolio de software: https://nicedreamzwholesale.com/software/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
