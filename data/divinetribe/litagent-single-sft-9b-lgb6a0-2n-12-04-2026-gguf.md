# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es una conversión al formato GGUF del modelo allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. El modelo original procede de Allen Institute for AI (AI2) y está orientado a generación de texto y tareas de agente, con una arquitectura Qwen3_5ForConditionalGeneration (identificador `qwen3_5`) y 9.700 millones de parámetros. Esta versión GGUF está pensada para su uso con llama.cpp, LM Studio y Ollama en Windows, Linux, Nvidia, AMD y Mac.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de casi 10.000 millones de parámetros en hardware de consumo mediante cuantización, manteniendo una calidad cercana al original con el archivo Q8_0. La conversión se ha realizado desde los pesos completos en bf16 del modelo fuente, no desde una copia ya cuantizada, lo que preserva mejor la fidelidad numérica.

Esta variante GGUF contiene únicamente el modelo de lenguaje; no incluye capacidades de visión. El autor remite a sus builds MLX para Apple Silicon si se necesita entrada de imagen. No se dispone de información publicada sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`) |
| Parámetros totales | 9,7 mil millones (9.7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantización | Q8_0 (9,8 GB) y BF16 (18,4 GB) en GGUF; builds MLX de 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp); MLX en las builds para Apple Silicon |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, correspondiente a la familia Qwen3.5, con 9,7 mil millones de parámetros. Se trata de un modelo de lenguaje de tipo transformer orientado a generación de texto y a tareas de agente, según se deduce de su nombre (LitAgent-Single-SFT). El sufijo SFT indica que el modelo base ha pasado por un ajuste supervisado (supervised fine-tuning), aunque no se detallan en la información disponible los datos empleados, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

La conversión a GGUF se realizó a partir de los pesos completos en bf16 del modelo fuente, lo que evita la pérdida acumulada de una cuantización previa. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Tampoco se especifica la composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto conversacional con plantilla de chat (chat template) activada.
- Razonamiento paso a paso: en la prueba del autor, el modelo razona antes de responder a una operación aritmética y llega al resultado correcto.
- Aritmética básica y cálculo mental (multiplicación de dos cifras verificada).
- Orientación a tareas de agente, según el nombre del modelo base (LitAgent).
- Ejecución local en llama.cpp, LM Studio y Ollama.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión: no incluida en esta build GGUF (solo en las builds MLX del mismo autor).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno mediante la plantilla de chat en llama.cpp (`-cnv`), lo que permite desplegar un asistente privado sin conexión a servicios externos.
- Automatización de tareas de agente: dado su origen en la familia LitAgent, es adecuado para prototipar flujos de agente de un solo paso (single-step) en entornos de escritorio, como ejecución de comandos o resúmenes de información.
- Inferencia en portátiles Apple Silicon: con el archivo Q8_0 (9,8 GB) cabe en Macs de 16 GB o más; el autor reporta unos 57 tokens/s en un MacBook Pro M5 de 128 GB.
- Despliegue en estaciones de trabajo con GPU de consumo: el Q8_0 ocupa 9,8 GB y encaja en GPUs de 16 GB; el BF16 (18,4 GB) requiere 24 GB o más.
- Razonamiento aritmético y resolución de problemas sencillos: útil para calculadoras conversacionales o asistentes de estudio que requieran mostrar el razonamiento.
- Integración en LM Studio u Ollama para pruebas rápidas: permite evaluar el modelo sin escribir código, buscando el repositorio y descargando el archivo Q8_0.
- Prototipado de pipelines de generación de texto en local: sirve como base para comparar calidad frente a otros modelos de ~10B antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es una prueba cualitativa: con Q8_0 y plantilla de chat en un MacBook Pro M5 de 128 GB, el modelo respondió correctamente a "¿Cuánto es 17 por 23?" (391) y generó a unos 57 tokens/s.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 9,8 GB de memoria; BF16 requiere aproximadamente 18,4 GB.
- GPU recomendadas: para Q8_0, GPUs con 16 GB o más (por ejemplo, RTX 4080/4090 de 16-24 GB, A100, H100); para BF16, GPUs de 24 GB o más.
- Cabe en GPU de consumo: sí, el Q8_0 en tarjetas de 16 GB; el BF16 en tarjetas de 24 GB.
- Apple Silicon: Q8_0 en Macs de 16 GB o más; BF16 en Macs de 32 GB o más. El autor lo probó en un MacBook Pro M5 de 128 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf` o archivo local con `-ngl 99 -c 8192 -cnv`), LM Studio y Ollama (`ollama run hf.co/...:Q8_0`).
- Latencia y throughput: aproximadamente 57 tokens/s en el hardware de prueba del autor con Q8_0; no se dispone de datos para otras configuraciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, licencia, rendimiento) del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LitAgent-Single-SFT-9B (esta ficha, GGUF) | 9,7B | no disponible | other | GGUF, MLX |
| allenai/LitAgent-Single-SFT-9B (base) | 9,7B | no disponible | other | safetensors (presumiblemente) |
| Alternativas de ~10B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos concretos; es imprescindible revisar la licencia del modelo base (allenai/LitAgent-Single-SFT-9B) antes de cualquier uso comercial.
- Esta build GGUF es solo de texto: no procesa imágenes, a diferencia de las builds MLX del mismo autor.
- No se documentan los idiomas soportados ni la calidad en castellano; el rendimiento multilingüe es desconocido.
- No se publican datos de entrenamiento, sesgos conocidos ni tasas de alucinación; debe validarse empíricamente antes de usarlo en producción.
- La longitud de contexto no está especificada; el ejemplo del autor usa 8192 tokens, pero no se confirma como máximo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes independientes de calidad.
- El repositorio se creó y actualizó el mismo día (14 de diciembre de 2026), lo que sugiere una publicación reciente sin maduración.
- Al ser una conversión de un tercero (divinetribe) y no del autor original (AI2), conviene verificar la integridad de los pesos frente al modelo base.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build MLX 4-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
