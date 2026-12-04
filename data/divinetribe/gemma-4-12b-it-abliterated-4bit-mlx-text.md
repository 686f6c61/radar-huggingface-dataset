# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

Gemma 4 12B IT Abliterated 4-bit MLX (text-only) es una conversión del modelo Gemma 4 12B Instruct de Google, publicada por el usuario divinetribe. El modelo original ha sido sometido a un proceso de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) por parte de OpenYourMind, y posteriormente cuantizado a 4 bits y convertido al formato MLX para su ejecución nativa en Apple Silicon. Esta variante concreta elimina las torres multimodales (visión y audio) del checkpoint original y reetiqueta el tipo de modelo como `gemma4`, de modo que carga directamente con `mlx-lm` sin necesidad de parchear la librería.

El problema que resuelve es eminentemente práctico: el checkpoint oficial `google/gemma-4-12B-it` declara `model_type: gemma4_unified`, un tipo que la versión de `mlx-lm` disponible en PyPI (0.31.3) no reconoce, lo que provoca un error de carga en todas las builds MLX estándar. Este repositorio repara esa incompatibilidad eliminando los tensores de visión y audio y conservando los pesos del modelo de lenguaje byte a byte, sin recuantizar.

Con 11.907.350.320 parámetros totales (aproximadamente 11,9 mil millones) y un tamaño de repositorio de 11 GB, el modelo está pensado para ejecutarse en Macs con Apple Silicon de 24-32 GB de memoria unificada. La licencia es la Gemma de Google, y el único idioma declarado es el inglés. Es relevante para desarrolladores que quieran ejecutar localmente un modelo de 12B sin censura en hardware de consumo Apple, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, tipo `gemma4` tras el reetiquetado; originalmente `gemma4_unified` con torres de visión y audio eliminadas) |
| Parametros totales | 11.907.350.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite 4-bit, 8-bit y bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Gemma 4 de Google, en su variante Instruct (IT). El checkpoint original de Google empaqueta en un único modelo las torres de texto, visión y audio bajo el tipo `gemma4_unified`. Esta conversión elimina los tensores correspondientes a `vision_embedder`, `embed_vision`, `embed_audio` y similares, conservando únicamente los tensores `language_model.*` y reetiquetando el modelo como `gemma4`. Los pesos abliterados de 4 bits se preservan sin recuantización, por lo que la calidad numérica del modelo de lenguaje no se ve alterada por la conversión.

El proceso de abliteration, aplicado por OpenYourMind sobre el modelo base de Google, consiste en identificar la dirección de activación asociada a los rechazos y proyectarla fuera de los pesos, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, más allá de que se trata de una variante Instruct. La innovación técnica destacable de este repositorio no es arquitectónica sino de compatibilidad: permite cargar un modelo de 12B en `mlx-lm` sin parchear la librería, algo que las builds estándar de `mlx-community` no consiguen con la versión actual de PyPI.

## Capacidades

- Generación de texto conversacional en inglés, con el ajuste Instruct del modelo original.
- Razonamiento y respuesta a instrucciones multi-turno.
- Generación de código y tareas de matemáticas (heredadas del modelo base Gemma 4 IT).
- Modo sin censura: la abliteration reduce los rechazos del modelo ante peticiones que el modelo original declinaría.
- Ejecución 100% local y on-device en Apple Silicon mediante MLX.
- Integración con servidores MLX y con el proyecto Claude Code Local, que expone una API compatible con Anthropic.
- No soporta visión ni audio: esta build es exclusivamente de texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en un servidor MLX que emule la API de Anthropic, permitiendo usar herramientas como Claude Code de forma completamente on-device en un MacBook con 24-32 GB de memoria unificada.
- Chat conversacional sin conexión: al cargarse con `mlx_lm` en pocas líneas de Python, sirve para prototipar asistentes de texto que no envían datos a la nube, útil en entornos con requisitos de privacidad.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos abliterated pueden comparar respuestas frente al Gemma 4 IT original en las mismas condiciones de hardware.
- Evaluación de agentes locales: el modelo participa en el leaderboard Agent-12 de tareas de agente reales juzgadas por el sistema de ficheros, por lo que es adecuado para probar flujos multi-paso en local.
- Generación de texto en pipelines de desarrollo: al ser un modelo de 12B cuantizado a 4 bits, cabe en un portátil y permite generar documentación, resúmenes o borradores sin depender de APIs externas.
- Docencia y demostraciones de inferencia en Apple Silicon: sirve para mostrar el flujo completo de carga, cuantización y generación con MLX en hardware de consumo.
- Pruebas de compatibilidad de tooling MLX: útil como caso de prueba para verificar que un servidor o wrapper concreto maneja correctamente modelos reetiquetados de `gemma4_unified` a `gemma4`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7 GB de pesos en 4 bits según la model card, con un repositorio de 11 GB; se recomienda un Mac con 24-32 GB de memoria unificada para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores). No está pensado para GPUs NVIDIA ni para CUDA.
- Cabe en GPU de consumo: sí, en Macs de consumo con al menos 24 GB de memoria unificada; la model card menciona explícitamente "24 GB Mac" y "runs comfortably on a 32 GB Apple-Silicon Mac".
- Opciones de despliegue: `mlx-lm` (carga directa con `load` y `generate`), servidores MLX configurados mediante la variable `MLX_MODEL`, y el servidor MLX-native del proyecto Claude Code Local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text | 11,9B | no disponible | 4-bit MLX | gemma | Hugging Face, carga con `mlx-lm` 0.31.3 |
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | 11,9B (aprox.) | no disponible | 4-bit MLX | gemma | Hugging Face; incluye torres multimodales |
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B (aprox.) | no disponible | 4-bit MLX | gemma | Hugging Face; mayor tamaño, requiere más memoria |
| google/gemma-4-12B-it | 11,9B | no disponible | bf16 y otras | gemma | Hugging Face; tipo `gemma4_unified`, falla en `mlx-lm` 0.31.3 |

La ventaja diferencial de esta build frente a las de `mlx-community` y frente al checkpoint oficial es la compatibilidad inmediata con la versión de `mlx-lm` publicada en PyPI, además de la abliteration. Frente a la variante de 31B del mismo autor, ofrece un consumo de memoria mucho menor a costa de capacidad.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que puede producir contenido dañino, ofensivo o inexacto sin filtro; no es adecuada para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas de fidelidad para esta build.
- Solo soporta inglés según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- Es una build exclusivamente de texto: no procesa imágenes ni audio, aunque el modelo base sí lo haga.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- La licencia Gemma de Google impone condiciones de uso (incluidas restricciones de uso comercial y políticas de uso aceptable) que deben revisarse antes de desplegar el modelo en producción.
- El modelo depende de `mlx-lm` y de Apple Silicon; no es portable a CUDA ni a otros backends sin reconversión.
- El reetiquetado de `gemma4_unified` a `gemma4` es un parche de compatibilidad: cuando `mlx-lm` publique el soporte nativo (PR #1349), las builds estándar cargarán igual y la ventaja de este repositorio se reducirá a la abliteration.
- El repositorio tiene 0 likes y unas 1.395 descargas en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base abliterado: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Variante de 31B del mismo autor: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- PR de mlx-lm que añade soporte para `gemma4_unified`: https://github.com/ml-explore/mlx-lm/pull/1349
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
