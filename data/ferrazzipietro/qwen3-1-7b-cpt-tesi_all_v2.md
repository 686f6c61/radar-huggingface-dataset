# ferrazzipietro/Qwen3-1.7B-cpt-tesi_all_v2

## Resumen

Qwen3-1.7B-cpt-tesi_all_v2 es un modelo de lenguaje derivado de la familia Qwen3, publicado por el usuario ferrazzipietro en Hugging Face. Por el nombre se deduce que se trata de un ajuste por continuacion de preentrenamiento (continued pre-training, CPT) sobre la base Qwen3-1.7B, orientado presumiblemente a un dominio concreto ("tesi" podria referirse a tesis o a un corpus especifico). El repositorio tiene 1.720.574.976 parametros en formato safetensors y un tamano total de 34,4 GB, lo que sugiere que contiene varios pesos (posiblemente checkpoints o pesos en precision alta junto con adaptadores).

Se trata de un modelo de nicho, con solo 86 descargas y sin likes en el momento de la consulta, sin model card publica, sin licencia declarada y sin idiomas especificados. Esto limita considerablemente la evaluacion: no hay informacion sobre el dataset de entrenamiento, la composicion del corpus, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La relevancia de esta ficha es, por tanto, la de documentar un modelo comunitario de bajo perfil que hereda la arquitectura de Qwen3-1.7B. Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que la ausencia de model card y de licencia explicita introduce incertidumbre legal y tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE segun el nombre) |
| Longitud de contexto | no disponible (la base Qwen3-1.7B soporta hasta 32.768 tokens, pero no se confirma en este derivado) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, desarrollado por Alibaba Qwen. El sufijo "cpt" del nombre indica continuacion de preentrenamiento: el autor habria partido de los pesos base de Qwen3-1.7B y los habria entrenado adicionalmente sobre un corpus propio ("tesi_all_v2"), probablemente para adaptar el modelo a un dominio especifico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de learning rate, si se congelaron capas o si se aplicaron tecnicas de alineacion posteriores. Tampoco se documenta si el modelo conserva el modo de razonamiento (thinking) de Qwen3 ni si se modifico la ventana de contexto. El tamano del repositorio (34,4 GB) es notablemente superior al de un checkpoint unico de 1.7B en bf16 (unos 3,4 GB), lo que sugiere la presencia de multiples checkpoints, pesos en fp32 o artefactos adicionales de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva, heredada de la base Qwen3-1.7B.
- Razonamiento y matematicas basicas, en la medida en que la base las soporte.
- Generacion de codigo, presumiblemente conservada del modelo original.
- Soporte de tool calling y function calling: no confirmado en este derivado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no documentadas; dependen del corpus de CPT aplicado.
- Modo thinking (etiquetas think): no confirmado si se preserva tras el CPT.
- Capacidades de vision o audio: no disponibles (la base es solo texto).

## Casos de uso

- Experimentacion academica sobre continued pre-training: el modelo sirve como ejemplo de adaptacion de dominio de un modelo pequeno, util para comparar con la base Qwen3-1.7B original.
- Prototipado de bajo coste en dominios especializados: si el corpus "tesi" corresponde a un area concreta (por ejemplo, texto academico), el modelo podria emplearse para generar borradores o resumir documentos de ese dominio, siempre con validacion humana.
- Fine-tuning posterior: al ser un checkpoint de 1.7B, puede servir como punto de partida para SFT o DPO en tareas especificas con recursos limitados.
- Generacion de texto en entornos con GPU de gama media: con 1.7B parametros, cabe en GPUs consumer de 8-16 GB en cuantizacion de 4-8 bits, lo que permite desplegarlo en estaciones de trabajo sin infraestructura dedicada.
- Investigacion sobre degradacion de capacidades tras CPT: util para estudiar como el preentrenamiento continuado sobre un corpus estrecho afecta a las habilidades generales del modelo base.
- Evaluacion comparativa de derivados comunitarios: sirve como caso de estudio en auditorias de modelos publicados sin model card ni licencia, para analizar riesgos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,5 GB solo para pesos, mas overhead de KV cache (depende de la longitud de contexto efectiva).
- VRAM estimada en cuantizacion 8 bits: en torno a 2 GB para pesos.
- VRAM estimada en cuantizacion 4 bits: en torno a 1,2-1,5 GB para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4 o superiores. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas en cuantizacion.
- Despliegue: vLLM, llama.cpp, Ollama o TGI, previa conversion a GGUF si se opta por llama.cpp (el repo solo ofrece safetensors).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-cpt-tesi_all_v2 | 1,72B | no disponible | no disponible | Hugging Face (86 descargas) |
| Qwen3-1.7B (base) | 1,72B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, oficial |
| Llama 3.2 1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, oficial |
| Gemma 2 2B | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, oficial |

La comparacion con la base Qwen3-1.7B es la mas directa: este derivado anade un CPT de dominio no documentado pero pierde la trazabilidad, la licencia clara y el soporte oficial. Frente a Llama 3.2 1B y Gemma 2 2B, el modelo de ferrazzipietro no ofrece garantias de mantenimiento ni documentacion, por lo que solo resulta aconsejable en contextos de investigacion.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, hiperparametros ni evaluaciones.
- Licencia no declarada: el uso comercial es juridicamente incierto; no se puede asumir la licencia Apache 2.0 de la base Qwen3 sin confirmacion del autor.
- Riesgo elevado de olvido catastrofico: el CPT sobre un corpus estrecho ("tesi_all_v2") puede degradar capacidades generales del modelo base, incluyendo codigo, matematicas y multilingue.
- Sesgos desconocidos: al no documentarse el corpus, no es posible evaluar sesgos de genero, raza, ideologia o dominio.
- Riesgo de alucinacion: inherente a los modelos de 1.7B, y potencialmente agravado si el CPT reduce la diversidad de datos.
- Contexto efectivo incierto: no se confirma que se preserve la ventana de 32.768 tokens de Qwen3-1.7B tras el ajuste.
- Idiomas no especificados: si el corpus de CPT es monolingue, el rendimiento en castellano podria ser deficiente.
- Tamano del repo (34,4 GB) desproporcionado para 1.7B: conviene inspeccionar los archivos antes de descargar para evitar checkpoints redundantes o pesos en fp32.
- Sin senales de comunidad: 0 likes y 86 descargas implican ausencia de validacion externa; no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/ferrazzipietro/Qwen3-1.7B-cpt-tesi_all_v2
- Modelo base de referencia (Qwen3-1.7B): https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio oficial de Qwen3: https://github.com/QwenLM/Qwen3
