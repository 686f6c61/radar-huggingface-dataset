# ET/gemma-2-2b_dolly_full_42_harmless_hh-rlhf_dpo_full_42

## Resumen

El modelo `ET/gemma-2-2b_dolly_full_42_harmless_hh-rlhf_dpo_full_42` es un ajuste fino (fine-tuning) de la familia Gemma 2 de Google, concretamente sobre la variante de 2.614 millones de parametros (2B). Lo publica el usuario ET en Hugging Face y ha sido entrenado mediante DPO (Direct Preference Optimization) usando la libreria TRL de Hugging Face, segun indica su model card. El nombre del repositorio sugiere un pipeline de alineacion en dos fases: primero un ajuste supervisado sobre el dataset Dolly (`dolly_full_42`) y despues una fase de DPO sobre datos de preferencia de tipo harmless (`harmless_hh-rlhf_dpo_full_42`).

El modelo esta pensado para generacion de texto conversacional en ingles (los datasets de referencia, Dolly y HH-RLHF, son mayoritariamente en ingles), con enfasis en respuestas utiles y "harmless" (menos daninas). Al estar construido sobre Gemma 2 2B, hereda la arquitectura transformer decoder-only de Google, con atencion local/global alternada y una ventana de contexto de 8.192 tokens (segun la especificacion publica de Gemma 2, no confirmada en la model card).

Su relevancia es limitada: se trata de un experimento de ajuste fino con 54 descargas y 0 likes, sin licencia declarada explicitamente en los metadatos del Hub, sin idiomas declarados y sin benchmarks publicados. Es util como referencia para quien quiera reproducir un pipeline SFT + DPO sobre Gemma 2 2B con TRL, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2) |
| Parametros totales | 2.614.341.888 (2,61 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la especificacion publica de Gemma 2 2B es de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (los datasets Dolly y HH-RLHF son mayoritariamente en ingles) |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin especificar; el modelo base Gemma 2 usa Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 20,9 GB |
| Pipeline | text-generation |
| Etiquetas | dpo, trl, generated_from_trainer, conversational, text-generation-inference, endpoints_compatible |
| Fecha de creacion | 2026-12-17 |
| Fecha de actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 2 2B, un transformer decoder-only con atencion por ventanas alternada (atencion local y global) y normalizacion RMSNorm, que en su version original de Google se entrena con 2 billones de tokens y dispone de 8.192 tokens de contexto. Sobre esa base, el autor aplica un ajuste fino supervisado (SFT) con el dataset Dolly (`dolly_full_42`) y a continuacion una fase de DPO (`harmless_hh-rlhf_dpo_full_42`) usando el dataset HH-RLHF de Anthropic, orientado a reducir respuestas daninas.

El entrenamiento se realizo con TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifican hiperparametros, numero de pasos, tamano de batch, tasa de aprendizaje ni composicion exacta del dataset. La model card no documenta innovaciones tecnicas adicionales (no hay decodificacion especulativa, atencion lineal ni modos de razonamiento). El pipeline SFT + DPO con TRL es el estandar de facto para alinear modelos pequenos con datos de preferencia.

## Capacidades

- Generacion de texto conversacional en formato chat (etiquetas de rol `user`/`assistant`), tal como muestra el ejemplo de `pipeline` de la model card.
- Ajuste orientado a reducir respuestas daninas (fase DPO sobre HH-RLHF), lo que deberia mejorar la seguridad conversacional frente al modelo base.
- Razonamiento basico y respuesta a preguntas en ingles, heredado de Gemma 2 2B.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 2B parametros.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (los datasets de ajuste son en ingles).
- Capacidades especiales (modo thinking, vision, audio): no documentadas; Gemma 2 2B es solo texto.

## Casos de uso

- Chatbot de proposito general en ingles: el modelo puede gestionar conversaciones multi-turno con el formato de chat de la model card, usando `pipeline("text-generation", ...)` con `device_map="auto"`. Adecuado para prototipos y demos por su tamano reducido (2,6 B).
- Asistente de bajo coste en entornos con GPU consumer: al caber en una RTX 4090 o incluso en GPUs de 8-12 GB con cuantizacion, sirve para desplegar un asistente local sin depender de la nube.
- Filtrado y moderacion de contenido: la fase DPO sobre HH-RLHF busca respuestas "harmless", por lo que puede usarse como generador de respuestas seguras en pipelines de atencion al cliente donde se prioriza evitar contenido danino.
- Generacion de respuestas en ingles para tareas de instruccion sencilla (resumen, reescritura, preguntas frecuentes), aprovechando el ajuste SFT sobre Dolly.
- Base para experimentos de alineacion: investigadores que quieran reproducir un pipeline SFT + DPO con TRL sobre Gemma 2 2B pueden usar este modelo como punto de partida o referencia.
- Evaluacion comparativa de tecnicas de alineacion: al estar entrenado con DPO sobre HH-RLHF, es un candidato para comparar frente al Gemma 2 2B base o frente a variantes con RLHF clasico en tareas de seguridad conversacional.
- Integracion en endpoints compatibles con Text Generation Inference: las etiquetas `text-generation-inference` y `endpoints_compatible` indican que el repositorio esta preparado para servirse via TGI en Hugging Face Inference Endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5,2 GB solo para pesos (2,61 B x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 6 y 8 GB para contextos cortos.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 2,6-3,5 GB; con cuantizacion de 4 bits (GGUF Q4_K_M o AWQ/GPTQ): alrededor de 1,5-2,5 GB.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S para servir con TGI/vLLM y alto throughput; tambien cabe holgadamente en una RTX 4090 (24 GB) con margen amplio.
- GPU consumer: cabe en RTX 4090, RTX 4080, RTX 3090, RTX 3080 (10-12 GB) e incluso en GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (pipeline), Text Generation Inference (TGI, etiqueta `text-generation-inference`), vLLM, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor), y Hugging Face Inference Endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ET/gemma-2-2b_dolly_full_42_harmless_hh-rlhf_dpo_full_42 | 2,61 B | no disponible (Gemma 2 2B base: 8.192) | no disponible | Hugging Face (54 descargas) | Ajuste SFT + DPO con TRL sobre Gemma 2 2B |
| google/gemma-2-2b-it | 2,61 B | 8.192 | Gemma Terms of Use | Hugging Face (oficial) | Version instruct oficial de Google, con RLHF |
| google/gemma-2-2b | 2,61 B | 8.192 | Gemma Terms of Use | Hugging Face (oficial) | Modelo base sin ajuste conversacional |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de tamano similar con contexto mayor y licencia permisiva |

La comparativa se basa en especificaciones publicas de los modelos de referencia; no hay datos de rendimiento del modelo de ET para comparar numericamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar de Gemma 2 2B y entrenarse con Dolly y HH-RLHF (datos en ingles), es probable que presente sesgos de genero, culturales y de idioma propios de esos datasets.
- Riesgo de alucinacion: alto en un modelo de 2,6 B parametros, especialmente en tareas factuales y de razonamiento complejo.
- Limitaciones de contexto e idioma: la model card no declara idiomas ni contexto; los datasets de ajuste son en ingles, por lo que el rendimiento en castellano sera previsiblemente pobre.
- Restricciones de licencia: la licencia no esta declarada en los metadatos del Hub (solo `licence: license` en la model card). Al derivar de Gemma 2, se aplican los Gemma Terms of Use de Google, que imponen restricciones de uso comercial y de redistribucion; conviene verificar antes de cualquier uso en produccion.
- Caveats para produccion: el modelo tiene 54 descargas y 0 likes, sin benchmarks ni evaluaciones de seguridad publicadas; no se recomienda su uso en produccion sin una evaluacion propia. El tamano del repositorio (20,9 GB) sugiere que puede contener checkpoints intermedios o pesos duplicados, lo que conviene revisar antes de desplegar.
- La model card contiene referencias incompletas (`fine-tuned version of [None]`, `model="None"`), lo que indica que fue generada automaticamente por TRL sin edicion manual; no debe tomarse como documentacion fiable del proceso de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ET/gemma-2-2b_dolly_full_42_harmless_hh-rlhf_dpo_full_42
- Paper de DPO: https://huggingface.co/papers/2305.18290
- Paper DPO en NeurIPS 2023: http://papers.nips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract-Conference.html
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo base Gemma 2 2B (Google): https://huggingface.co/google/gemma-2-2b
- Version instruct oficial Gemma 2 2B: https://huggingface.co/google/gemma-2-2b-it
