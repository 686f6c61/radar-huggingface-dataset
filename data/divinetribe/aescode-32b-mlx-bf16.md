# divinetribe/AesCode-32B-MLX-bf16

## Resumen
AesCode-32B-MLX-bf16 es la conversion a formato MLX en precision completa (bfloat16) del modelo multimodal microsoft/AesCode-32B, realizada por el usuario divinetribe para ejecutarse de forma nativa en Apple Silicon. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales ricos en informacion (presentaciones, posters, dashboards, paginas de producto) en HTML y CSS a partir de una imagen de referencia y un prompt. El modelo ve una captura de pantalla y escribe el codigo correspondiente.

La relevancia de esta conversion concreta reside en que preserva intacto el tower de vision (los 351 tensores `vision_tower.*`, junto con `vision_config` y la configuracion del procesador), a diferencia de muchas conversiones MLX de modelos vision-lenguaje que descartan esa parte y fallan ante la primera imagen. El resultado son los mismos 33,4 mil millones de parametros en bf16, re-troceados para cargarse con mlx-vlm en un Mac de la serie M sin PyTorch ni inferencia en la nube.

El repositorio ocupa 66,7 GB y se distribuye bajo licencia Apache 2.0, con 671 descargas en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 33.357.390.064 (~33,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; la familia ofrece variantes MLX 8-bit y 4-bit en repos separados |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), bfloat16 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de Qwen3-VL-32B-Instruct, un transformer multimodal de tipo vision-lenguaje empaquetado como `Qwen3VLForConditionalGeneration`, con un tower de vision dedicado y un backbone de lenguaje de 32B. Sobre esa base, Microsoft entrena AesCode-32B como finetune especifico para generacion de codigo estetico (HTML/CSS a partir de imagenes de referencia). Segun el articulo asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), el entrenamiento emplea recompensas cross-modales desacopladas para optimizar simultaneamente el cumplimiento de reglas y la calidad visual del artefacto generado.

Esta conversion MLX no modifica el comportamiento del modelo: es el mismo conjunto de pesos bf16 re-troceado para ejecucion nativa en Apple Silicon mediante mlx-vlm. Se conservan los 351 tensores del tower de vision y las configuraciones asociadas. No se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de codigo HTML y CSS a partir de una imagen de referencia (capturas de pantalla, mockups).
- Creacion de artefactos visuales ricos en informacion: slides, posters, dashboards y paginas de producto.
- Comprension de imagen y texto (image-text-to-text) con capacidad de auditar contenido visual: el autor verifico el modelo con una captura real de una pagina de producto y el modelo identifico titulo, breadcrumb, valoracion por estrellas, rango de precios, boton de compra y genero textos alternativos para las imagenes.
- Razonamiento multimodal: analisis de SEO, marketing, conversion y accesibilidad sobre una captura.
- Generacion de texto conversacional en ingles.
- Capacidad de ejecucion local y offline en Apple Silicon mediante mlx-vlm, sin claves de API ni telemetria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion proporcionada.

## Casos de uso
- Recreacion de capturas de pantalla como HTML/CSS: el modelo recibe una captura y devuelve un unico archivo HTML con CSS inline, util para prototipado rapido de interfaces a partir de referencias visuales.
- Generacion de paginas de producto: a partir de una imagen de una ficha de producto, produce el codigo HTML/CSS de la pagina, incluyendo estructura semantica y llamadas a la accion.
- Auditoria de accesibilidad y SEO sobre paginas existentes: dado un screenshot, el modelo identifica carencias de metadatos, breadcrumbs, schema markup y genera textos alternativos para imagenes, como se demuestra en la prueba del autor.
- Creacion de dashboards y presentaciones visuales: genera artefactos HTML estaticos a partir de una referencia visual, adecuado para informes internos o demos.
- Prototipado de UI offline en entornos privados: al ejecutarse con mlx-vlm en un Mac de la serie M, permite trabajar con capturas sensibles sin enviar datos a la nube.
- Integracion en flujos de desarrollo local en macOS: el modelo puede ejecutarse dentro de Claude Code Local (proyecto del mismo autor) para asistencia de generacion de codigo visual sin conexion.
- Generacion de posters y material grafico en formato web: convierte una referencia visual en codigo HTML/CSS listo para renderizar en navegador.

## Benchmarks y rendimiento
Los datos disponibles proceden del articulo de AesCode y de la model card de microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infografia puntuadas en correccion de reglas y calidad visual. No existe un leaderboard publico independiente que liste AesCode.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Segun la model card, AesCode-32B mejora en 22,4 puntos la calidad visual respecto al baseline Qwen3-VL de la misma escala. No se han publicado en la informacion disponible resultados de benchmarks de la conversion MLX especifica (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM/unified memory estimada para inferencia en bf16: el repositorio ocupa unos 62 GB en disco y 66,7 GB de tamano total; se requiere un Mac con memoria unificada suficiente para cargar los ~33,4B parametros en bf16 (del orden de 64 GB o mas; el dato exacto de memoria pico no esta disponible).
- Variantes cuantizadas de la familia: la version 8-bit ocupa aproximadamente la mitad y la 4-bit una cuarta parte, pensadas para maquinas mas pequenas.
- GPU recomendadas: Apple Silicon (serie M) con mlx-vlm. No aplica CUDA en esta conversion; para GPU NVIDIA habria que usar los pesos originales de microsoft/AesCode-32B.
- Cabe en consumer GPU: si, en Mac de la serie M con memoria unificada alta; no esta disenado para GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-vlm (libreria principal), con ejemplo CLI `python -m mlx_vlm.generate --model divinetribe/AesCode-32B-MLX-bf16 --image screenshot.png --prompt "..." --max-tokens 1200`. vLLM, llama.cpp, Ollama y TGI no estan indicados para este formato MLX en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (Overall benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 (este) | 33,4B | no disponible | 85.89 (del modelo base con referencia) | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32B (nominal) | no disponible | 85.89 | no disponible en la informacion | Hugging Face, pesos PyTorch |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 (sin referencia) | no disponible | no disponible | 76.78 | propietaria | API |
| GPT-5.5 (sin referencia) | no disponible | no disponible | 76.31 | propietaria | API |

## Limitaciones y advertencias
- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La longitud de contexto no se especifica en la informacion proporcionada, por lo que no puede garantizarse el manejo de entradas muy largas.
- Aunque el caso de uso sea generacion de codigo HTML/CSS, el modelo puede alucinar contenido visual, textos o elementos no presentes en la imagen de referencia.
- La evaluacion disponible procede del propio autor de AesCode (300 muestras de estilo infografia); no hay validacion independiente en leaderboards publicos.
- El linaje incluye Qwen3-VL-32B-Instruct, por lo que hereda los sesgos y limitaciones del backbone original, que no se detallan en la informacion proporcionada.
- La conversion MLX aumenta la superficie de error frente a los pesos originales: aunque el autor verifico el tower de vision con una prueba real, no hay tests automatizados publicados.
- El modelo ocupa ~62 GB en disco; las variantes 8-bit y 4-bit introducen perdida de calidad respecto a bf16.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base microsoft/AesCode-32B y Qwen3-VL-32B-Instruct antes de produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Articulo: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Herramienta de ejecucion local: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
