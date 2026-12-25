# ggufvault/LFM2.5-8B-A1B-i1-GGUF

## Resumen

LFM2.5-8B-A1B-i1-GGUF es la cuantizacion en formato GGUF del modelo LiquidAI/LFM2.5-8B-A1B, publicada por ggufvault. Se trata de una coleccion de ficheros cuantizados con el metodo i1 (iMatrix) en los calibradores IQ4_NL e IQ4_XS, generados con llama.cpp para su despliegue local en entornos como Ollama, LM Studio, Jan, Open WebUI o el propio llama.cpp.

El modelo base pertenece a la familia LFM2.5 de LiquidAI, disenada para ejecucion en el borde (edge) con arquitectura MoE (Lfm2MoeForCausalLM, etiqueta lfm2_moe). Cuenta con 8.467.856.832 parametros totales segun los metadatos del Hub y una ventana de contexto de 128.000 tokens, lo que lo situa en la categoria de modelos de ~8B orientados a conversacion, agentes y despliegue en hardware modesto.

Su relevancia actual radica en que ofrece una via sencilla para ejecutar un modelo MoE de 8,47B en GPU de consumo mediante cuantizacion agresiva (4 bits no lineal con proteccion de tensores de entrada/salida en Q8_0), manteniendo el soporte conversacional, tool calling y el formato de prompt ChatML heredado del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (lfm2_moe, transformer MoE) |
| Parametros totales | 8.467.856.832 (~8,47B) |
| Parametros activos | no disponible (A1B sugiere ~1B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (iMatrix / i1), con tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base LiquidAI/LFM2.5-8B-A1B) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Lfm2MoeForCausalLM (identificador lfm2_moe), una variante de mezcla de expertos de la familia LFM2 desarrollada por LiquidAI. Los metadatos indican 8,47B parametros totales y una ventana maxima de 128.000 tokens. El nombre A1B apunta a una configuracion MoE con aproximadamente 1B parametros activos por token, aunque este dato no se confirma explicitamente en la informacion disponible.

No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion: se han aplicado cuantizaciones no lineales IQ* compactas mediante el metodo iMatrix (i1-GGUF) de llama.cpp, protegiendo los tensores de salida y de embeddings con Q8_0. Para los cuantizadores estaticos K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) existe un repositorio separado del mismo autor.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready), con etiquetas de pensamiento (think) soportadas segun la plantilla.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en formato estructurado y delimitadores `tool_call_start` / `tool_call_end`.
- Contexto amplio de 128.000 tokens, adecuado para conversaciones multiturno y documentos extensos.
- Capacidades multilingues declaradas en 8 idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Diseno orientado a despliegue en el borde (etiqueta `edge`) y a escenarios conversacionales.
- Compatibilidad con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de vision ni de audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con 8,47B parametros en IQ4_NL/IQ4_XS, el modelo cabe en GPU de consumo y gestiona dialogos multiturno con la plantilla ChatML, permitiendo privacidad total sin salida a la nube.
- Agente de herramientas en procesos automatizados: el soporte de function calling con bloques `<tool_call>` permite orquestar llamadas a APIs internas (consultas SQL, operaciones de fichero, peticiones HTTP) desde un runtime llama.cpp integrado en un pipeline.
- Atencion al cliente automatizada multilingue: los 8 idiomas declarados y el contexto de 128.000 tokens permiten mantener historiales largos y responder en el idioma del usuario sin reenviar contexto.
- Resumen y extraccion sobre documentos extensos: la ventana de 128.000 tokens permite cargar informes o contratos completos y generar resumenes o extraer entidades con una sola pasada.
- Generacion de codigo asistida en editor local: desplegando el GGUF en Ollama o LM Studio, se obtiene un asistente offline compatible con flujos tipo Continue o similar; la licencia `other` obliga a revisar los terminos antes de uso comercial.
- Despliegue embebido en entornos sin GPU dedicada: las cuantizaciones IQ4 permiten ejecutar el modelo en portatiles con 8-12 GB de VRAM o en CPU con llama.cpp, util para demos y prototipado en campo.
- Evaluacion comparativa de cuantizaciones: el par IQ4_NL e IQ4_XS con iMatrix permite medir la perdida de calidad frente al safetensors original al variar a K-Quants del repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,6 GB, pero el fichero IQ4_XS de 8,47B suele quedar en torno a 4,5-5 GB de pesos; con cache KV para contexto largo hay que anadir memoria proporcional a 128K tokens, por lo que conviene limitar `n_ctx` en GPU de consumo.
- GPU recomendadas: para contexto moderado (8K-16K) basta una RTX 3060 12 GB / RTX 4070; para contexto extendido conviene RTX 4090 24 GB, A6000, L40S, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con >=8 GB VRAM usando IQ4_XS e `n_ctx` reducido, y en CPU via llama.cpp con memoria RAM >=8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles. Los parametros por defecto indicados por el modelo son `temperature=0.2`, `top_k=80` y `repetition_penalty=1.05`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/LFM2.5-8B-A1B-i1-GGUF (este) | 8,47B | 128.000 | GGUF IQ4_NL / IQ4_XS | other | Hugging Face |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B | 128.000 | safetensors (transformers) | other | Hugging Face |
| ggufvault/LFM2.5-8B-A1B-GGUF (K-Quants) | 8,47B | 128.000 | GGUF Q8_0 / Q6_K / Q5_K_M / Q4_K_M | other | Hugging Face |
| LiquidAI/LFM2.5-8B-A1B-Base | 8,47B | 128.000 | safetensors | other | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para diferenciar numeros entre estas variantes; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- La licencia `other` no equivale a permisividad automatica: hay que consultar los terminos del modelo base LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial o redistribucion.
- El proceso de cuantizacion IQ4_NL / IQ4_XS introduce perdida de precision respecto al safetensors original; no hay datos publicados sobre la degradacion en tareas especificas.
- Los metadatos no detallan sesgos conocidos; al ser un modelo multilingue de 8 idiomas, el cobertura y la calidad pueden variar notablemente entre idiomas.
- Riesgo de alucinacion inherente a cualquier LLM de ~8B; no se documenta ningun mecanismo de mitigacion adicional.
- El contexto de 128.000 tokens es el maximo declarado, pero no se especifica la calidad de recuperacion en posiciones lejanas ni el coste de memoria KV asociado.
- El nombre A1B sugiere parametros activos ~1B, pero no se confirma; no asumir el valor exacto sin verificar la model card original de LiquidAI.
- La cuantizacion esta preparada para llama.cpp/Ollama/LM Studio; no se garantiza compatibilidad con todos los runtimes GGUF (p. ej. kernels especificos de IQ* en aceleradores).
- No se documentan capacidades de vision ni audio; si el caso de uso las requiere, habra que recurrir a otro modelo.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Repositorio hermano con K-Quants: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
