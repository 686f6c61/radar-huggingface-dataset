# hf-index-slots/tool-calling-sft-rdef61410

## Resumen

El modelo `hf-index-slots/tool-calling-sft-rdef61410` es un ajuste fino (SFT) del modelo base Qwen2.5-3B de Alibaba Cloud, orientado a la generacion conversacional y, segun indica su nombre, al *tool calling*. Lo publica el usuario `hf-index-slots` en Hugging Face el 24 de diciembre de 2026, con 0 descargas y 0 "likes" en el momento de la consulta, lo que indica que se trata de un experimento o publicacion interna sin traccion publica documentada.

El modelo hereda la arquitectura de Qwen2.5-3B: un transformer causal de 3.085.938.688 parametros totales (2.77B sin contar embeddings), 36 capas, atencion con GQA (16 cabezas Q, 2 KV) y embeddings atados. La ventana de contexto de la familia Qwen2.5-3B es de 32.768 tokens con hasta 8.192 tokens de generacion, aunque la model card del ajuste no detalla cambios sobre esa configuracion.

Su relevancia practica es limitada y debe evaluarse con cautela: la model card incluida en el repo es casi literalmente la de Qwen2.5-3B-Instruct, no documenta el proceso de SFT ni datos especificos del ajuste de tool calling, la licencia indicada es `qwen-research` (no permitida para uso comercial sin autorizacion) y solo declara ingles como idioma soportado, pese a que la familia Qwen2.5 soporta mas de 29 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, QKV bias y embeddings atados (Qwen2.5) |
| Parametros totales | 3.085.938.688 (3.09B; 2.77B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (generacion hasta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (formato safetensors en FP32/BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (segun la model card del ajuste); familia Qwen2.5 declara mas de 29 idiomas |
| Licencia | qwen-research (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (repo de 18,5 GB) |

## Arquitectura y entrenamiento

El modelo es una instanciacion de la familia Qwen2.5 de Alibaba Cloud, concretamente la arquitectura Qwen2.5-3B: 36 capas, 16 cabezas de atencion para Q y 2 para KV (GQA), embeddings atados y activacion SwiGLU. La model card declara 3.09B de parametros totales y 2.77B sin embeddings.

Sobre el entrenamiento especifico de este ajuste no hay informacion en la model card: no se documentan el numero de tokens de SFT, la composicion del dataset, si hubo RLHF/DPO ni detalles del proceso de entrenamiento de tool calling que sugiere el nombre del repositorio. La model card heredada de Qwen2.5-3B-Instruct menciona pretraining y post-training genericos, pero no es posible atribuir esos datos al ajuste publicado por `hf-index-slots`. No hay innovaciones tecnicas documentadas propias de este checkpoiont.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Tool calling / function calling: el nombre del repositorio indica que el ajuste esta orientado a esta capacidad, pero la model card no documenta formato, protocolo ni evaluacion de la misma.
- Razonamiento, generacion de codigo y matematicas: capacidades heredadas de Qwen2.5-3B-Instruct segun la model card base.
- Generacion de texto largo: hasta 8.192 tokens de generacion con 32.768 tokens de contexto.
- Comprension de datos estructurados (tablas) y generacion de salidas JSON: documentado en la model card base de Qwen2.5.
- Multiidioma: la familia Qwen2.5 declara mas de 29 idiomas, pero este repo solo etiqueta `en`.
- Capacidades especiales adicionales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Integracion de function calling en agentes ligeros: el modelo puede desplegarse en un servidor con `transformers` o TGI y usarse como planificador de llamadas a herramientas en flujos de automatizacion, aprovechando los 32.768 tokens de contexto para mantener historial y definiciones de herramientas.
- Chatbot de soporte tecnico en ingles: con contexto amplio y plantilla de chat, puede gestionar conversaciones multi-turno con documentacion inyectada en el prompt; la licencia `qwen-research` restringe su uso comercial sin autorizacion expresa.
- Prototipado de pipelines RAG: el modelo cabe en una GPU consumer y permite iterar sobre prompts y plantillas de chat con coste bajo, aunque su calidad de generacion de salidas estructuradas debe validarse frente al base Qwen2.5-3B-Instruct.
- Generacion y validacion de esquemas JSON en entornos de desarrollo: util para experimentar con tool calling declarado en JSON Schema, siempre que se valide el esquema con un parser externo.
- Evaluacion comparativa de checkpoints SFT: sirve como linea base en estudios sobre degradacion o mejora tras ajustes SFT pequeños de 3B, ya que el repo expone pesos completos en safetensors.
- Inferencia local en portatiles con GPU de 8 GB: en BF16 ocupa aproximadamente 6,2 GB de pesos, por lo que entra en RTX 3060/4060 de 8 GB o superiores para pruebas puntuales.
- Experimentacion academica con modelos de 3B: investigacion sobre tool calling con modelos pequeños y licencia de investigacion, sin riesgo de incumplimiento comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite al blog de Qwen2.5 y a la documentacion de velocidad para datos de la familia base, pero no incluye cifras propias ni evaluacion del ajuste de tool calling de este repositorio.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 6,2 GB para los pesos, mas KV cache (con 32.768 tokens de contexto y GQA 2 KV, el coste de KV cache es bajo, del orden de 1-2 GB para contextos muy largos).
- VRAM estimada en 8 bits: aproximadamente 3,1 GB de pesos.
- VRAM estimada en 4 bits: aproximadamente 1,8 GB de pesos.
- GPU recomendadas: NVIDIA A100/H100 para servicio en produccion; A10G/L4/RTX 4090 para inferencia en bloque; RTX 4060 Ti 16 GB o RTX 3060 12 GB para uso local.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB en BF16 para contextos cortos; 12 GB o mas para contextos de 32K con comodidad.
- Opciones de despliegue: `transformers` (documentado), TGI (`text-generation-inference` aparece en los tags), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles; el repo no publica mediciones y la model card solo enlaza a la tabla de velocidad de Qwen2.5 en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hf-index-slots/tool-calling-sft-rdef61410 | 3.09B | 32.768 | qwen-research | Hub, 0 descargas | SFT de tool calling no documentado |
| Qwen/Qwen2.5-3B | 3.09B | 32.768 | qwen-research | Hub, ampliamente usado | Base sin instrucciones |
| Qwen/Qwen2.5-3B-Instruct | 3.09B | 32.768 | qwen-research | Hub, ampliamente usado | Instruct oficial, benchmarks publicados |
| Llama 3.2 3B Instruct | 3.2B | 131.072 | Llama 3.2 Community License | Hub (Meta) | Contexto mayor, licencia distinta |

No se dispone de datos de rendimiento del ajuste publicado que permitan comparar con cualquiera de las alternativas; la comparativa se limita a metadatos.

## Limitaciones y advertencias

- Licencia `qwen-research`: no permite uso comercial sin autorizacion expresa del titular; cualquier despliegue productivo requiere revisar los terminos o solicitar permiso.
- La model card no documenta el ajuste SFT de tool calling: no hay garantia de que el modelo siga formatos de function calling concretos ni de que se haya evaluado su calidad.
- Solo se declara ingles como idioma soportado en este repo, pese a las capacidades multilingues de la familia base.
- Riesgo de alucinacion inherente a un modelo de 3B, mayor en tareas de razonamiento complejo o generacion de salidas estructuradas no verificadas.
- Sesgos heredados de los datos de pretraining de Qwen2.5, no auditados en este repositorio.
- Contexto nominal de 32.768 tokens: la calidad efectiva en contextos largos puede degradarse y no hay evaluacion publicada para este checkpoint.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni de mantenimiento; conviene distinguirlo del oficial Qwen2.5-3B-Instruct.
- Repo de 18,5 GB con safetensors: es posible que incluya varios shards o pesos en FP32; conviene verificar el formato antes de descargarlo.
- No hay resultados de benchmarks ni de evaluacion del tool calling, por lo que no se recomienda su uso en produccion sin validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/tool-calling-sft-rdef61410
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia de referencia (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv): https://arxiv.org/abs/2407.10671
