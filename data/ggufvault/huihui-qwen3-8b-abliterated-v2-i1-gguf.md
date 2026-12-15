# ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, publicado por el usuario ggufvault. El modelo original es una versión "abliterated" (sin las direcciones de rechazo aplicadas mediante la técnica de abliteration) del Qwen3-8B de Alibaba, orientada a generación de texto conversacional sin filtros de censura. Este repositorio concreto ofrece los archivos ya cuantizados con el método iMatrix de llama.cpp en formatos IQ4_NL e IQ4_XS, pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 8.190.735.360 parámetros (8,19B), arquitectura Qwen3ForCausalLM (transformer denso) y una ventana de contexto máxima de 40.960 tokens. La cuantización IQ4_XS reduce el peso a 5,07 GB y la IQ4_NL a 5,28 GB, lo que permite ejecutarlo en GPUs de consumo con 6-7 GB de VRAM. La licencia es Apache 2.0.

Su relevancia radica en que ofrece una alternativa local y sin censura de un modelo de 8B con contexto largo, útil para desarrolladores que necesitan un modelo desplegable en hardware modesto y con capacidad de tool calling. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); los K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); metadatos Hub en transformers |
| Tamano del repositorio | 10,4 GB |
| Modelo base | huihui-ai/Huihui-Qwen3-8B-abliterated-v2 |
| Linaje upstream | Qwen/Qwen3-8B |
| Metodo de cuantizacion | IQ no lineal compacta con proteccion de tensores de salida/embedding en Q8_0; perfil de proteccion de tensores (sota_protect, corpus de referencia bartowski_v6) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3, con arquitectura Qwen3ForCausalLM y 8,19B de parámetros. La variante "abliterated" de huihui-ai aplica la técnica de abliteration, que elimina las direcciones de activación asociadas al rechazo en el espacio de representaciones, de modo que el modelo deja de negarse a responder ciertas peticiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La cuantización de este repositorio se realizó con llama.cpp mediante el método iMatrix (i1-GGUF), que emplea cuantización no lineal IQ con protección de tensores críticos (salida y embeddings) en Q8_0. El perfil de protección de tensores usa el corpus de referencia bartowski_v6. Los archivos IQ4_NL e IQ4_XS están optimizados para equilibrio entre precisión, velocidad y consumo de memoria en GPUs de gama media.

## Capacidades

- Generación de texto conversacional en formato ChatML (etiquetas `im_start` / `im_end`).
- Razonamiento y matemáticas (capacidades heredadas de Qwen3-8B; no se detallan en la información disponible).
- Generación de código (heredada de Qwen3-8B; no se detalla en la información disponible).
- Soporte de tool calling / function calling mediante el formato de herramientas JSON en el prompt y etiquetas `tool_call`.
- Capacidad de conversación multi-turno con ventana de contexto de hasta 40.960 tokens.
- Modo "abliterated" / uncensored: el modelo no aplica los filtros de rechazo estándar del Qwen3 original.
- Capacidades multilingües: no disponible (los idiomas no están listados en la información).
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 40.960 tokens, lo que permite mantener el historial completo de una interacción larga sin truncar. Su formato ChatML y su soporte de tool calling facilitan integrarlo en flujos de atención con consulta a sistemas internos.
- Generación de código en producción: el soporte de function calling y el formato de herramientas JSON permiten integrar el modelo en pipelines de CI/CD o asistentes de código que invocan herramientas externas (linters, ejecutores de tests, APIs de repositorios) mediante llamadas estructuradas.
- Asistente local de desarrollo sin censura: al ser una variante abliterated, es adecuado para entornos de investigación o desarrollo donde se necesita que el modelo no rechace peticiones sobre temas sensibles (seguridad, análisis de contenido, red teaming) sin depender de APIs externas.
- Despliegue en estaciones de trabajo con GPU de consumo: con 5,07 GB (IQ4_XS) o 5,28 GB (IQ4_NL), el modelo cabe en GPUs de 8 GB de VRAM, lo que permite ejecutarlo en un portátil o PC de escritorio con una RTX 3060/4060 sin costes de nube.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer información o responder preguntas sobre documentos extensos (contratos, informes, código fuente) en una sola pasada, sin necesidad de trocear el contexto.
- Experimentación con agentes y razonamiento multi-paso: el soporte de tool calling y el contexto largo permiten construir agentes que planifican, invocan herramientas y mantienen estado a lo largo de varios pasos, todo en local con Ollama o llama.cpp.
- Chatbot en Open WebUI / LM Studio: el repositorio incluye configuraciones listas para usar (Modelfile de Ollama, YAML de llama-swap) que permiten levantar un chatbot local en minutos para uso personal o de equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,2 GB para IQ4_XS y ~6,5 GB para IQ4_NL (según la model card), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; funcionan RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100. Con 6-7 GB de VRAM se puede usar IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB (RTX 3060/4060) y superiores. En GPUs de 6 GB habría que reducir el contexto o usar cuantizaciones más agresivas (no incluidas en este repositorio).
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI, llama-swap.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de la model card: se recomienda activar full GPU offload (`-ngl 99`) y Flash Attention cuando esté soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-i1-GGUF (este) | 8,19B | 40.960 | Apache 2.0 | GGUF en HF (0 descargas) | Variante abliterated, cuantizada en IQ4_NL/IQ4_XS |
| Qwen/Qwen3-8B | 8,19B | 40.960 | Apache 2.0 | HF oficial | Modelo original con filtros de rechazo estándar |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | Apache 2.0 | HF | Modelo base sin cuantizar; pesos safetensors |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19B | 40.960 | Apache 2.0 | HF | Mismo modelo en K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated, el modelo puede producir contenido que el Qwen3 original rechazaría; esto incluye potencialmente contenido sensible, sesgado o inapropiado. No hay evaluación de seguridad publicada en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación para esta variante; el proceso de abliteration puede degradar ligeramente la calidad en tareas que dependían de los filtros eliminados.
- Limitaciones de contexto o idioma: la ventana es de 40.960 tokens, pero no se especifican los idiomas soportados ni su calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es una modificación de Qwen3-8B; conviene revisar las condiciones de la licencia Apache 2.0 y la atribución correspondiente.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; se recomienda evaluar la calidad de las cuantizaciones IQ4_NL/IQ4_XS antes de usarlas en producción. La cuantización IQ introduce pérdida de precisión respecto al modelo en fp16/bf16.
- El modelo no incluye datos de benchmarks ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo upstream (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
