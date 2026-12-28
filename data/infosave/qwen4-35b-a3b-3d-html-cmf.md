# infosave/Qwen4-35B-A3B-3D-HTML-cmf

## Resumen

Qwen4-35B-A3B-3D-HTML-cmf es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B realizado por el usuario infosave, orientado a una tarea muy concreta: generar escenas y videojuegos en three.js/WebGL como un único archivo HTML autocontenido a partir de una descripción en lenguaje natural. El modelo base no se reentrena; en su lugar se aplica una "skill" de 22 MB (5,26 millones de multiplicadores, uno por neurona de cada experto en las 40 capas) mediante el método DTG-MA implementado en la herramienta cortiq, plegando los multiplicadores en los pesos y sin modificar el router de expertos.

La relevancia del proyecto reside en su enfoque de bajo coste: un ajuste de comportamiento mediante multiplicadores por neurona entrenados sobre registros completos de hasta 32 768 tokens con una sola RTX PRO 6000 (96 GB), en lugar de un fine-tuning convencional del modelo MoE completo. El autor reporta mejoras medibles en generación de páginas funcionales y en perplejidad sobre registros no vistos.

El modelo se distribuye en formato propietario CMF (librería `cortiq`), con cuantizaciones `q4tp` y `q8_2f`, licencia Apache 2.0 y soporte declarado de inglés, ruso y chino. El repositorio ocupa 89,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 256 expertos por capa, 8 activos por token, 40 capas |
| Parametros totales | 35B (según nombre del modelo; no detallado en la model card) |
| Parametros activos | 3B (según nombre del modelo; no detallado en la model card) |
| Longitud de contexto | No disponible explícitamente; los registros de entrenamiento llegan a 32 768 tokens y se recomienda `-n 32768` |
| Tipos de cuantizacion | `q4tp`, `q8_2f` (formato CMF) |
| Idiomas soportados | inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (librería `cortiq`, ficheros `.cmf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 40 capas, 256 expertos por capa y 8 expertos activos por token. Sobre esa base, el autor no reentrena pesos ni router, sino que añade una "skill" de 22 MB compuesta por 5,26 millones de multiplicadores (uno por neurona de cada experto en las 40 capas), obtenida con el método DTG-MA de cortiq y posteriormente plegada en los pesos del modelo. Esto implica que la inferencia no añade sobrecarga de parámetros adicionales respecto al modelo base.

El entrenamiento de la skill se realizó sobre registros completos de hasta 32 768 tokens, en una única GPU RTX PRO 6000 de 96 GB, sin thinking mode (la model card indica ejecutar con `--no-think`) y con un system prompt específico incluido en el repositorio (`system_prompt.txt`). No se detallan el número total de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de RLHF o DPO. La model card menciona que los prompts de evaluación provienen de las mismas fuentes que los datos de entrenamiento, pero sus registros no fueron entrenados.

## Capacidades

- Generación de un único archivo HTML autocontenido con marcado, estilos y código three.js/WebGL, cargando librerías desde CDN.
- Generación de escenas 3D, videojuegos simples, visualizaciones y motion design a partir de una descripción textual; las respuestas pueden alcanzar 9 342–13 426 tokens según el autor (y hasta ~25 000 en escenas grandes).
- Interfaz de usuario generada por el modelo: pantallas de inicio, paneles de configuración, etiquetas, con el estilo de los datos de entrenamiento.
- Capacidad base de generación de texto en inglés, ruso y chino; no se detallan capacidades específicas adicionales (razonamiento matemático, tool calling, agentes) para este fine-tune.
- Ejecución recomendada sin thinking mode (`--no-think`) y con el system prompt de referencia.
- No se declara soporte de visión, audio ni function calling.

## Casos de uso

- Prototipado rápido de escenas 3D interactivas: a partir de una descripción (por ejemplo, "acuario con peces que huyen del cursor y burbujas"), el modelo emite un HTML con three.js listo para abrir en el navegador, sin proceso de build.
- Generación de minijuegos jugables en un solo archivo: la model card muestra ejemplos como Hill Climb Racing, billar o un robot en un laberinto; útiles para demos, pruebas de concepto y material didáctico.
- Visualizaciones técnicas o educativas: escenas como "neon tree" o "pixel construction" permiten convertir ideas en visualizaciones WebGL sin escribir shaders ni geometría a mano.
- Automatización de documentación interactiva: incrustar visualizaciones generadas en páginas de documentación o en informes, aprovechando que el resultado es autocontenido y no requiere dependencias locales más allá del CDN.
- Benchmarking de modelos de código para WebGL: el autor publica 16 prompts retenidos con ejemplos de base y skill en el repositorio, lo que permite reutilizar el conjunto para comparar modelos en generación de HTML/three.js.
- Generación de contenido interno para equipos de diseño: maquetas interactivas de UI 3D (start screen, settings panel, etiquetas) generadas en segundos en local, tipificadas según el estilo de los datos de entrenamiento.

## Benchmarks y rendimiento

El autor publica resultados sobre 16 prompts retenidos, con evaluación automática en Chromium sin GPU (SwiftShader), ventana 1280×800, captura a los 8 segundos y criterio de "funciona" = sin errores de JavaScript en consola y con imagen visible. La interactividad (teclado, ratón) no se probó.

| Prompt | Base | Con la skill |
|---|---|---|
| Snow globe | error de script | funciona |
| Billiards | funciona | error de script |
| Hill Climb Racing | funciona | funciona |
| Teardown: voxel destruction | error de script | funciona |
| Rube Goldberg machine | error de script | error de script |
| A cat in the city | funciona | funciona |
| A TV playing Tom and Jerry | error de script | error de script |
| A robot finds its way out of a maze | funciona | funciona |
| Complex motion design | funciona | funciona |
| Neon tree | error de script | funciona |
| Mechanical bee | error de script | funciona |
| Island with a flying dragon | funciona | funciona |
| Pelican & Flying Tesla | error de script | funciona |
| Pixel construction | funciona | error de script |
| A corner shop on a rainy night | funciona | funciona |
| Underwater world | error de script | error de script |

Resumen: 11 páginas funcionales con la skill frente a 8 del base; la skill arregló 5 y rompió 2.

Perplejidad sobre 16 registros retenidos de hasta 32 768 tokens (288 000 tokens de respuesta):

| Fichero | Perplejidad con la skill |
|---|---|
| `q4tp` | 1,537 (base 1,574) |
| `q8_2f` | 1,526 (base 1,562) |

Rendimiento en una RTX PRO 6000 (96 GB): 157 tok/s para `q4tp` y 117 tok/s para `q8_2f`, con respuestas de 9 342–13 426 tokens.

## Requisitos de hardware

- VRAM estimada: no se publica cifra exacta; el repositorio ocupa 89,4 GB y las pruebas se hicieron en una RTX PRO 6000 de 96 GB, lo que sugiere que la cuantización `q8_2f` requiere cerca de los 90 GB; `q4tp` debería caber en GPUs de 48 GB (estimación no confirmada por el autor). Los pesos del modelo base MoE de 35B, cuantizados a 4 bits, rondan los 18–20 GB, por lo que `q4tp` podría caber en GPUs de 24 GB en teoría, pero no hay datos publicados que lo confirmen.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la única tarjeta con la que el autor reporta mediciones. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado; la model card no declara compatibilidad con RTX 4090 (24 GB).
- Despliegue: requiere `cortiq` (CLI Rust). Se instala con `cargo install cortiq-cli --features cuda` (NVIDIA) o sin esa feature para CPU, Vulkan y Apple Metal. Hay builds para Linux, macOS y Windows en la página de releases. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157 tok/s (`q4tp`) y 117 tok/s (`q8_2f`) en RTX PRO 6000; las páginas más largas se completaron en hasta 24 856 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en la tarea |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3D-HTML-cmf | 35B (MoE, 3B activos) | Hasta 32 768 tokens en entrenamiento; contexto base no disponible | Apache 2.0 | Hugging Face, formato CMF | 11/16 páginas funcionales; perplejidad 1,537 (`q4tp`) |
| Qwen4-35B-A3B (base) | 35B (MoE, 3B activos) | No disponible | Apache 2.0 | Hugging Face | 8/16 páginas funcionales; perplejidad 1,574 (`q4tp`) |
| Otros modelos de generación de HTML/three.js | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados para comparar con otros fine-tunes orientados a generación de escenas three.js en un solo HTML.

## Limitaciones y advertencias

- La skill arregló 5 páginas pero rompió 2 sobre 16; el autor documenta errores de orden de declaración en el prompt de billar. La mejora no es uniforme.
- La evaluación solo verifica apertura sin errores de JS y presencia de imagen a los 8 segundos; no se probó la interactividad (teclado, ratón), por lo que "funciona" no garantiza que el juego o la escena respondan correctamente.
- La skill se entrenó con un system prompt específico y sin thinking mode; usarla con otro system prompt o con thinking puede degradar el comportamiento.
- El formato CMF solo es compatible con la librería `cortiq`; no hay conversión a GGUF, safetensors ni integración con vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; no hay información sobre sesgos.
- Los prompts de evaluación provienen de las mismas fuentes que los datos de entrenamiento, lo que puede inflar los resultados respecto a prompts realmente fuera de distribución.
- Idiomas soportados: en, ru, zh; no se declara español. No hay evidencia de calidad en otros idiomas.
- El repositorio ocupa 89,4 GB y las mediciones se hicieron en una GPU de 96 GB; no hay datos de requisitos mínimos confirmados para GPUs de consumo.
- Riesgo de alucinación: no evaluado específicamente; al generar código HTML/JS, los errores se manifiestan como fallos de script en el navegador.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf
- Repositorio cortiq: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Página de releases: https://github.com/infosave2007/cmf/releases
- Ficheros de ejemplo (páginas generadas): carpeta `examples/` del repositorio de Hugging Face
- Perfil del autor: https://huggingface.co/infosave
- Traducciones de la model card: README.ru.md y README.zh.md en el repositorio de Hugging Face
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
