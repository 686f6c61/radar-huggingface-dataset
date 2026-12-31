# AxiomModels/Axiom-1B

## Resumen

Axiom-1B es un modelo de lenguaje de tipo chat, de aproximadamente mil millones de parámetros (997.545.984), desarrollado por AxiomModels. Está especializado en conversación en inglés y en el uso de herramientas (tool calling), y se entrenó desde cero sobre 99.930 millones de tokens con un tokenizador propio, sin destilación. Su relevancia principal reside en que sus pesos se publican con licencia Apache-2.0 y en que ofrece ficheros GGUF desde Q4_K_M (655 MB) hasta Q8_0, lo que permite ejecución completamente offline en móviles compatibles y portátiles.

El modelo se apoya en la arquitectura `LlamaForCausalLM` de 21 capas, con tamaño oculto 2048, MLP SwiGLU de 5504 y atención GQA (16 cabezas de consulta y 4 de clave/valor, dimensión de cabeza 128). La longitud de contexto es de 2.048 tokens, incluyendo petición y respuesta, y el modelo está orientado únicamente a inglés.

El autor publica una evaluación propia (Core-9, 13.247 preguntas de opción múltiple) en la que Axiom-1B supera a Qwen3.5-0.8B y MiniCPM5-1B en 8 de 9 benchmarks, y también ofrece comparaciones con Gemma-3-1B-it y Llama-3.2-1B. Destaca su comportamiento en llamadas a herramientas (96,5 % de JSON válido según el esquema, 99,4 % de recuerdo de llamada y 0 % de llamadas falsas) y en instrucciones (IFEval prompt-level strict 53,5).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer decoder-only), 21 capas, hidden size 2048, MLP SwiGLU 5504 |
| Parámetros totales | 997.545.984 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (petición + respuesta) |
| Tipos de cuantización | F16 safetensors y GGUF (desde Q4_K_M hasta Q8_0; Q4_K_M ocupa 655 MB) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (F16, 1.995.113.712 bytes) y GGUF |

Detalles adicionales relevantes: atención GQA con 16 cabezas de consulta y 4 de clave/valor (head dim 128); codificación posicional RoPE con θ = 10.000 y sin escalado; embeddings de entrada y salida atados; tokenizador BPE propio de 32.768 tokens. Tokens especiales: `<s>` 32700, `</s>` 32701, `<pad>` 32703, `<|im_start|>` 32704, `<|im_end|>` 32705, `<tool_call>`/`</tool_call>` 32715/32716 y `<tool_response>`/`</tool_response>` 32717/32718.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clásica de tipo Llama, denominada `LlamaForCausalLM`, con 21 capas, tamaño oculto 2048, MLP SwiGLU de dimensión 5504 y atención grouped-query con 16 cabezas de consulta y 4 de clave/valor de dimensión 128. El modelo base, denominado Research502-1B, se entrenó desde cero sobre 99.930 millones de tokens, con un tokenizador BPE propio de 32.768 entradas y sin destilación de otros modelos. La versión publicada corresponde al identificador `axiom-100b-v7-dpo9-blend0.7`, lo que sugiere una etapa de alineación mediante DPO (el autor no detalla la composición completa del dataset ni la receta de RLHF/DPO más allá de este identificador).

El entrenamiento se realizó exclusivamente en inglés. El modelo usa codificación posicional RoPE con θ = 10.000 sin escalado, atendiendo a una ventana máxima de 2.048 tokens que incluye tanto la petición como la respuesta.

En lo referente al soporte de herramientas, la plantilla de chat escribe las herramientas en el turno de sistema (un objeto JSON por línea) y el modelo formula las llamadas dentro de un bloque `<tool_call>` con `name` y `arguments`, leyendo el resultado desde un turno `tool`. El autor afirma que la plantilla coincidió token a token con el formato de entrenamiento en 5.435 comprobaciones con 0 fallos. La generación recomendada para chat es temperature 0.6, top_p 0.9 y penalización de repetición 1,05 (hasta 1,10 para texto creativo largo), y en modo greedy o con temperature ≤ 0,3 para llamadas a herramientas, JSON y extracción.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat propia basada en `<|im_start|>`/`<|im_end|>`.
- Razonamiento de tipo matemático básico: GSM8K 39,5 (chat, zero-shot) y 34,25 (8-shot).
- Generación de código y tareas de programación ligeras, integradas en el formato de chat.
- Tool calling y function calling nativo mediante bloques `<tool_call>` y `<tool_response>`, con un 96,5 % de JSON válido según esquema, 99,4 % de recuerdo de llamada, 0 % de llamadas falsas y 84,9 % de selección exacta de herramienta.
- Soporte de conversaciones multi-turno, con ventana total de 2.048 tokens (petición + respuesta).
- Seguimiento de instrucciones: IFEval prompt-level strict 53,5 y 0 rechazos en 400 peticiones benignas.
- Cumplimiento de seguridad declarado por el autor: el modelo en precisión completa rechazó los 9 de 9 prompts dañinos de estrés en 9 de 9 ejecuciones (greedy más 8 semillas muestreadas).
- Modo de generación greedy para tareas estructuradas (JSON, extracción, llamadas a herramientas).
- Ejecución offline en dispositivo mediante GGUF (llama.cpp/Ollama), con cuantizaciones Q4_K_M a Q8_0.
- No dispone de visión, audio, ni capacidades multimodales; tampoco de modo "thinking" explícito.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo gestiona conversaciones multi-turno con una ventana de 2.048 tokens, suficiente para sesiones cortas de soporte donde se prioriza mantener el turno de sistema y las herramientas disponibles, recortando turnos antiguos.
- Asistente offline en móvil o portátil: los ficheros GGUF Q4_K_M (655 MB) permiten ejecución local sin red en dispositivos compatibles, útil para apps con requisitos de privacidad y conectividad intermitente.
- Integración en pipelines con herramientas: el modelo genera llamadas estructuradas (`<tool_call>`) con 96,5 % de validez JSON según esquema, lo que facilita orquestar APIs internas como consultas a bases de datos, gestión de calendario o búsqueda en catálogos.
- Automatización de extracción de información estructurada: con modo greedy y penalización 1,0 puede transformar texto en JSON, usando su buena tasa de salidas válidas para pipelines de enriquecimiento de datos.
- Generación de respuestas en asistentes de producto (chat embebido): su bajo coste en VRAM (Q4_K_M ~655 MB) y la licencia Apache-2.0 permiten desplegarlo en edge devices o en contenedores con pocos recursos en producción.
- Evaluación y filtrado de prompts de seguridad: el modelo rechaza 9 de 9 prompts dañinos en todas las semillas, por lo que puede actuar como clasificador/generador seguro en pipelines de moderación en inglés.
- Prototipado de agentes multi-paso en entornos de desarrollo: con tool calling verificado y una ventana de 2K tokens, es adecuado para flujos de 2-3 pasos (lookup → cálculo → respuesta) sin necesidad de GPU de gama alta.
- Educación y prácticas de programación: la combinación de chat en inglés y generación de código ligera permite usarlo como asistente en tutoriales y ejercicios, aunque con limitaciones de contexto.

## Benchmarks y rendimiento

El autor publica resultados propios en la evaluación Core-9 (13.247 preguntas de opción múltiple). Los datos disponibles en la información proporcionada son:

| Benchmark | Axiom-1B | Comparativa | Notas |
|---|---|---|---|
| Core-9 (agregado) | 55,47 | Qwen3.5-0.8B y MiniCPM5-1B: superados en 8 de 9 benchmarks (sin puntuación detallada) | Evaluación propia del autor |
| Core-9 (agregado) vs Gemma-3-1B-it | 55,47 vs 53,64 | Lidera en 6 de 9 benchmarks | Consumo del 5 % de tokens de preentrenamiento de Gemma 3 1B (2T) |
| Core-9 (agregado) vs Llama-3.2-1B (base) | 55,47 vs 52,92 | Mismo scorer | — |
| GSM8K (8-shot) | 34,25 | Llama-3.2-1B: 9,25 | — |
| GSM8K (chat, zero-shot) | 39,5 | No disponible para otros | — |
| IFEval prompt-level strict | 53,5 | No disponible | 0 rechazos en 400 prompts benignos |
| Tool calling (JSON válido) | 96,5 % | — | 99,4 % de recuerdo de llamada, 0 % de llamadas falsas, 84,9 % de selección exacta |
| Seguridad (stress prompts) | 9/9 rechazados | — | En 9 de 9 ejecuciones (greedy + 8 semillas) |

No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o MT-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - F16 safetensors: ~2 GB de pesos, más overhead de KV cache (21 capas, 4 cabezas KV de 128 dims sobre 2.048 tokens) → cómodo en GPU con 4 GB o más.
  - GGUF Q8_0: ~1 GB de pesos; Cabe en GPU consumer de 2-4 GB.
  - GGUF Q4_K_M: 655 MB de pesos, apto para dispositivos con 1-2 GB de memoria disponible.
- GPU recomendadas: cualquier GPU consumer moderna con ≥8 GB (RTX 3060, RTX 4060, RTX 4090) para F16 y GGUF de mayor calidad; GPUs de datacenter (A100, H100) sobredimensionadas para un modelo de 1B, pero útiles para evaluación o servicios multi-tenancy.
- Cabe en GPU consumer: sí, ampliamente, en tarjetas con desde ~4 GB (F16) o ~2 GB (cuantizado Q4_K_M), y en CPU modernas con llama.cpp.
- Opciones de despliegue: transformers (library_name: transformers), safetensors, llama.cpp, Ollama y ficheros GGUF; la model card indica compatibilidad con text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica únicamente evaluación en modo greedy y con semillas muestreadas para tareas deterministas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Notas |
|---|---|---|---|---|---|
| Axiom-1B | 997.545.984 (1B) | 2.048 | Core-9 55,47; GSM8K 34,25 (8-shot), 39,5 (chat); tool calling 96,5 % JSON válido | Apache-2.0 | Inglés; GGUF Q4-Q8; autor: AxiomModels |
| Qwen3.5-0.8B | ~0,8B (dato del autor) | No disponible | Axiom supera en 8/9 benchmarks Core-9 (puntuación exacta no disponible) | No disponible | Dato solo del informe del autor |
| MiniCPM5-1B | ~1B (dato del autor) | No disponible | Axiom supera en 8/9 benchmarks Core-9 (puntuación exacta no disponible) | No disponible | Dato solo del informe del autor |
| Gemma-3-1B-it | ~1B (1B en el nombre) | No disponible | Core-9 53,64 vs 55,47 de Axiom | No disponible | Google reporta 2T tokens de preentrenamiento; Axiom usó ~5 % de esos tokens |
| Llama-3.2-1B (base) | ~1B (1B en el nombre) | No disponible | Core-9 52,92; GSM8K 8-shot 9,25 | No disponible | Mismo scorer según el autor |

Advertencia: las puntuaciones comparativas proceden exclusivamente de material publicado por AxiomModels; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens totales (petición + respuesta): obliga a recortar turnos antiguos y limita tareas de razonamiento largo, code completion sobre repositorios o resumen de documentos extensos. Existe una variante Axiom-1B-Search-8K para ampliar a 8.192 tokens con búsqueda web.
- Solo inglés: no soporta castellano ni otros idiomas de forma declarada; su uso en entornos multilingües requerirá adaptación o traducción externa.
- Riesgo de alucinación inherente a los modelos de 1B parámetros; las puntuaciones de GSM8K (34,25 en 8-shot) son bajas en comparación con modelos mayores, por lo que las tareas matemáticas y de razonamiento complejo deben verificarse.
- Riesgo en el tool calling si las herramientas se describen en formato no JSON o si los resultados contienen texto plano que empiece por `{` o `[`: la model card advierte que se interpretará como JSON.
- Evaluación de seguridad limitada a 400 prompts benignos y 9 de estrés; no sustituye una evaluación de riesgos en producción.
- Los datos de benchmarks son autoinformados por el autor (Core-9, informe PDF), sin verificación independiente disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial con atribución y avisos de licencia (ver `LICENSE` y `NOTICE`); no contiene, según la información disponible, restricciones adicionales de uso.
- Los identificadores `axiom-100b-v7-dpo9-blend0.7` reflejan una mezcla/etapa concreta de entrenamiento; otros checkpoints o variantes pueden comportarse de forma distinta.
- Tokenizador distinto del estándar Llama (32.768 BPE propio): hay que usar `tokenizer.apply_chat_template` y no añadir un BOS adicional, ya que la plantilla lo añade por sí sola (`add_bos_token` = false en transformers; = true en GGUF).
- Descargas y visibilidad en el Hub muy bajas (150 descargas, 2 likes en el momento de la consulta); conviene considerar madurez e integración con el ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/AxiomModels/Axiom-1B
- Axiom-1B-Search-8K (variante de contexto 8K con búsqueda web): https://huggingface.co/AxiomModels/Axiom-1B-Search-8K
- Informe 2026 comparativo (PDF): https://huggingface.co/AxiomModels/Axiom-1B/resolve/main/Axiom-vs-2026-Small-Models-Report.pdf
- Informe de comparación con Gemma (PDF): https://huggingface.co/AxiomModels/Axiom-1B/resolve/main/Axiom-vs-Gemma-Report.pdf
- Fuente externa citada por el autor sobre Gemma 3: https://gemma.ai/models/gemma-3/
