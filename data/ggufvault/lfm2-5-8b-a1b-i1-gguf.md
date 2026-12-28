# ggufvault/LFM2.5-8B-A1B-i1-GGUF

## Resumen

LFM2.5-8B-A1B-i1-GGUF es una cuantización GGUF del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario ggufvault el 15 de diciembre de 2026. Se trata de un modelo de generación de texto de tipo Mixture-of-Experts (MoE), con 8,47 mil millones de parámetros totales y aproximadamente 1 mil millones activos por token, lo que lo sitúa en la categoría de modelos "edge" pensados para despliegue local eficiente.

El modelo base lo desarrolla LiquidAI y emplea la arquitectura `Lfm2MoeForCausalLM` (familia `lfm2_moe`), con una ventana de contexto de hasta 128 000 tokens y soporte para ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español). Esta cuantización concreta emplea el método iMatrix (imatrix) para producir pesos no lineales IQ4_NL e IQ4_XS, optimizados para el runtime llama.cpp y compatibles con Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta versión radica en que permite ejecutar un modelo MoE de 8,5 B en hardware de consumo gracias a la reducción a 4 bits, manteniendo la protección de los tensores de salida y embeddings en Q8_0. El repositorio ocupa 9,6 GB e incluye la plantilla de chat ChatML (compatible con el modo thinking y con tool calling) copiada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (lfm2_moe), Mixture-of-Experts |
| Parametros totales | 8,47 B (8 467 856 832) |
| Parametros activos | aproximadamente 1 B (A1B) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (método iMatrix); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en el repo ggufvault/LFM2.5-8B-A1B-GGUF |
| Idiomas soportados | inglés (en), árabe (ar), chino (zh), francés (fr), alemán (de), japonés (ja), coreano (ko), español (es) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Lfm2MoeForCausalLM` de LiquidAI, un Mixture-of-Experts (MoE) con 8,47 B de parámetros totales y aproximadamente 1 B activos por token. Esta configuración de esparsidad permite un coste de inferencia por token bajo (comparable a un modelo de 1 B) junto a una capacidad efectiva mayor. La ventana de contexto máxima es de 128 000 tokens.

Sobre el entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) no se dispone de información detallada en la documentación incluida en esta ficha. Sí se documenta que la plantilla de chat es ChatML y que, según la propia model card, es compatible con el modo thinking (etiquetas think) y con llamadas a herramientas mediante la etiqueta `<tool_call>`. Los valores de muestreo por defecto del `generation_config.json` del modelo original son `temperature=0.2`, `top_k=80` y `repetition_penalty=1.05`. Esta versión GGUF aplica cuantización iMatrix con protección de los tensores de embedding y salida en Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 128 000 tokens.
- Razonamiento y modo "thinking" mediante etiquetas think (soportado por la plantilla ChatML copiada del modelo base).
- Soporte de tool calling / function calling con las etiquetas `<tool_call>` y el formato Jinja2 embebido en el GGUF.
- Compatibilidad con el flag `--jinja` de llama.cpp para aplicar la plantilla correctamente.
- Multilingüismo en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Capacidades conversacionales (tag `conversational`) y de text-generation estándar.
- Compatible con los endpoints de la plataforma Hub (`endpoints_compatible`).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128 000 tokens en Ollama o LM Studio sobre un portátil o estación de trabajo con VRAM moderada, gracias a los ~1 B de parámetros activos.
- Agentes con herramientas (function calling): la plantilla ChatML con soporte de `<tool_call>` permite integrar el modelo en flujos de agentes que consultan APIs, ejecutan consultas SQL o encadenan várias herramientas, con el coste de generar en local.
- Copiloto de código en el IDE: puede servir de backend local (por ejemplo, vía LM Studio u Ollama) para autocompletado y explicación de código sin enviar datos a la nube.
- Asistente multilingüe de atención al cliente de primera línea: al soportar español, francés, alemán, árabe, chino, japonés y coreano, resulta adecuado para triaje o respuestas frecuentes en entornos con usuarios internacionales.
- Generación de resúmenes de documentos extensos: con 128 000 tokens de contexto, permite procesar contratos, informes o transcripciones largas en una sola pasada.
- Procesamiento en dispositivos "edge" y sistemas aislados: al usar GGUF cuantizado a 4 bits y ejecutarse en llama.cpp, es desplegable en entornos sin conexión o con requisitos de privacidad estrictos (sanidad, administración, industria).
- Evaluación e integración de prototipos: para investigadores que quieran experimentar con un MoE de 8 B sin infraestructura dedicada, este repo ofrece un paquete listo para usar con la misma plantilla que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 9,6 GB en total; para inferencia con IQ4_XS se puede esperar un tamaño en disco de alrededor de 5–6 GB y una VRAM comparable (más el overhead de la ventana KV, que depende del contexto). En cuantización IQ4_NL el peso será algo mayor.
- GPU recomendadas: para uso cómodo en local, tarjetas con 8 GB o más (RTX 4070, RTX 3080/4070 Ti) permiten ejecutar el modelo a contexto moderado; para contextos largos (cerca de 128 K) se recomiendan 16–24 GB (RTX 4090, RTX 3090, A6000). En entornos de servidor, A100 40/80 GB o H100 ofrecen margen para contextos largos y concurrencia.
- ¿Cabe en GPU de consumo? Sí: en tarjetas de 8–12 GB con cuantización 4 bits y longitudes de contexto reducidas; para 128 000 tokens de contexto se necesita bastante más memoria (≥24 GB o sacrificar longitud de contexto).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card); no se indica soporte directo en vLLM o TGI para este repositorio GGUF.
- Latencia y throughput: no se han publicado mediciones en la información disponible. La arquitectura MoE (~1 B activos) sugiere un coste por token bajo, pero no hay cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-8B-A1B-i1-GGUF (este repo) | 8,47 B | ~1 B | 128 000 | other | GGUF (IQ4_NL, IQ4_XS) | Hub: ggufvault/LFM2.5-8B-A1B-i1-GGUF |
| LFM2.5-8B-A1B (modelo base) | 8,47 B | ~1 B | 128 000 | other | safetensors | Hub: LiquidAI/LFM2.5-8B-A1B |
| LFM2.5-8B-A1B-GGUF (K-quants estándar) | 8,47 B | ~1 B | 128 000 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hub: ggufvault/LFM2.5-8B-A1B-GGUF |

No se han identificado en la información disponible otros modelos comparables (mismo tamaño o misma tarea) para elaborar una comparativa externa.

## Limitaciones y advertencias

- Licencia `other`: no es una licencia estándar de código abierto ni permisible sin condiciones; es necesario revisar los términos del modelo base LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial.
- Esta es una cuantización de terceros (ggufvault), no el modelo oficial de LiquidAI; la calidad puede diferir del modelo original en safetensors y los benchmarks oficiales no aplican directamente.
- Cuantización a 4 bits (IQ4_NL/IQ4_XS): puede introducir degradaciones notables en tareas sensibles a precisión (código complejo, matemáticas, contextos muy largos). La protección Q8_0 de embeddings y salida mitiga parcialmente este efecto, pero no lo elimina.
- Riesgo de alucinación: como todo LLM de 8 B de parámetros totales con ~1 B activos, puede generar contenido plausible pero incorrecto, especialmente en idiomas de menor representación (coreano, árabe, japonés) o en contextos de 128 K.
- Idiomas: aunque se listan ocho idiomas, la calidad idiomática y el sesgo pueden variar; el inglés es previsiblemente el idioma de referencia.
- Contexto de 128 000 tokens: la VRAM de la KV cache crece linealmente con la longitud; usar el máximo de contexto en hardware de consumo es poco práctico.
- Modo thinking: si la plantilla habilita etiquetas think, conviene revisar el comportamiento del template `preserve_thinking` y el coste adicional en tokens de salida.
- Compatibilidad: para aprovechar tool calling y plantilla ChatML es imprescindible usar `--jinja` en llama.cpp o un runtime que respete el `tokenizer.chat_template` embebido; otros runtimes pueden romper el formato.
- No se dispone de información detallada sobre el dataset de entrenamiento, sesgos conocidos ni mediciones de rendimiento que permitan una evaluación cuantitativa de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Linaje upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
