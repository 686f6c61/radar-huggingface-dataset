# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

Gemma 4 12B IT Abliterated 4-bit MLX (text-only) es una conversión del modelo Gemma 4 12B instruction-tuned de Google, publicada por el usuario divinetribe. La particularidad de esta build es doble: por un lado, aplica una "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) heredada del modelo base OpenYourMind/gemma-4-12B-it-abliterated-uncensored, lo que produce un modelo sin los filtros de rechazo habituales; por otro, se ha recortado la torre multimodal (visión y audio) del checkpoint original y se ha reetiquetado como `gemma4` para que cargue directamente con `mlx-lm` en Apple Silicon.

El problema que resuelve es de compatibilidad: Google distribuye `google/gemma-4-12B-it` con `model_type: gemma4_unified`, y la versión de `mlx-lm` disponible en PyPI (0.31.3) no incluye loader para ese tipo, de modo que las builds estándar de mlx-community fallan con `ValueError: Model type gemma4_unified not supported`. Esta conversión elimina las torres multimodales y conserva los pesos del modelo de lenguaje cuantizados a 4 bits sin recuantizar.

El resultado es un modelo de 11.907.350.320 parámetros (unos 11,9 mil millones) en formato MLX safetensors de 4 bits, pensado para ejecutarse en un Mac con Apple Silicon de 24-32 GB de memoria unificada. La licencia es la Gemma de Google y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), solo torre de texto; tipo `gemma4` tras el recorte multimodal |
| Parametros totales | 11.907.350.320 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existen builds 8-bit y bf16 del autor para el mismo modelo base |
| Idiomas soportados | en (inglés únicamente, según la model card) |
| Licencia | gemma (Gemma Terms of Use de Google) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B instruction-tuned de Google, un transformer decoder-only del que esta build conserva exclusivamente los tensores `language_model.*`. El checkpoint original de Google se distribuye como `gemma4_unified` (texto + visión + audio en un único fichero); esta conversión elimina los módulos `vision_embedder`, `embed_vision`, `embed_audio` y similares, y reetiqueta el `model_type` como `gemma4` para que el loader de `mlx-lm` lo acepte.

Sobre el entrenamiento original de Gemma 4 no se aporta información en la model card (número de tokens, composición del dataset, uso de RLHF/DPO): no disponible. La modificación "abliterated" proviene del modelo intermedio OpenYourMind/gemma-4-12B-it-abliterated-uncensored, que aplica técnicas de abliteración para reducir la tendencia al rechazo; esta build no recuantiza esos pesos, los conserva byte a byte y solo recorta las torres multimodales. La cuantización a 4 bits ya venía aplicada en la build intermedia de divinetribe.

## Capacidades

- Generación de texto conversacional en inglés, con formato instruction-tuned (chat).
- Razonamiento y respuesta a instrucciones heredados de Gemma 4 12B IT.
- Generación de código y tareas de matemáticas (capacidad típica del modelo base, no verificada con benchmarks en esta build).
- Comportamiento "uncensored": la abliteración reduce los rechazos ante peticiones que el modelo original declinaría.
- Sin capacidades de visión ni audio: las torres multimodales han sido eliminadas del checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (el autor lo incluye en un leaderboard de agentes locales, pero sin datos concretos).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Inferencia local en MacBook con Apple Silicon: el modelo está empaquetado específicamente para cargarse con `pip install mlx-lm` sin parches, lo que permite tener un LLM de ~12 B funcionando en un equipo de 24-32 GB de memoria unificada.
- Servidor MLX para desarrollo: se puede apuntar un servidor MLX al modelo mediante la variable `MLX_MODEL` y usarlo como backend de texto para herramientas locales.
- Integración en Claude Code Local: el autor incluye este modelo como uno de los "fighters" de su proyecto Claude Code Local, que expone una API compatible con Anthropic sobre MLX, de modo que sirve para ejecutar tareas de agente de código en local.
- Experimentación con modelos sin filtros: útil para investigación sobre comportamiento de modelos abliterated, evaluación de sesgos y estudios de alineación en entornos controlados.
- Prototipado de asistentes conversacionales en inglés: al ser instruction-tuned y con contexto de chat, sirve para iterar prompts y flujos conversacionales sin depender de la nube.
- Evaluación comparativa de cuantizaciones: al existir builds 4-bit, 8-bit y bf16 del mismo modelo base del mismo autor, permite medir el impacto de la cuantización en calidad y latencia sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor indica que el modelo pesa aproximadamente 7 GB en 4 bits y se ejecuta cómodamente en un Mac de 32 GB de memoria unificada; el repo completo ocupa 11,0 GB.
- Hardware objetivo: Apple Silicon (M-series) con 24 GB o más de memoria unificada; el autor menciona explícitamente "11 GB, 24 GB Mac".
- GPU NVIDIA: no aplicable; el formato MLX está diseñado para Apple Silicon y no se ejecuta en CUDA sin conversión.
- Despliegue: `mlx-lm` (carga directa con `load`/`generate`), servidor MLX mediante `MLX_MODEL`, y el stack Claude Code Local del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text (este) | ~11,9 B | no disponible | MLX safetensors 4-bit | gemma | Solo texto, carga en mlx-lm 0.31.3 sin parches |
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | ~11,9 B | no disponible | MLX safetensors 4-bit | gemma | Misma abliteración, incluye torres multimodales; puede fallar en mlx-lm estable |
| mlx-community builds de Gemma 4 12B (4-bit/8-bit/bf16) | ~11,9 B | no disponible | MLX safetensors | gemma | Fallan en mlx-lm 0.31.3 con `gemma4_unified not supported` |
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | ~31 B (estimado) | no disponible | MLX safetensors 4-bit | gemma | Versión mayor del mismo autor; requiere más memoria |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo implica que puede generar contenido dañino, ofensivo o ilegal sin filtros; no es adecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación: inherente a los LLM de esta escala; no se han publicado evaluaciones de factualidad para esta build.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano u otros idiomas no está garantizado.
- Solo texto: las capacidades de visión y audio del Gemma 4 original se han eliminado deliberadamente.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use de Google, que incluyen restricciones de uso aceptable y obligaciones de atribución; revisar antes de desplegar en producción.
- Ventaja de compatibilidad transitoria: el autor señala que el fallo de `gemma4_unified` ya está corregido en `mlx-lm` main (PR #1349) pero no en PyPI; cuando se publique, las builds estándar de mlx-community cargarán y la ventaja de este repo se reducirá a la abliteración.
- Sin datos de benchmarks, contexto ni tool calling: no se puede verificar su rendimiento frente a alternativas.
- Dependencia de hardware Apple Silicon: no ejecutable en GPU NVIDIA sin conversión a otro formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base abliterated: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Build intermedia del autor (con torres multimodales): https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Build 31B del autor: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- PR de mlx-lm que corrige el loader: https://github.com/ml-explore/mlx-lm/pull/1349
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
