# Insightnova/Nova-1B

## Resumen

Nova-1B es un modelo de lenguaje causal decoder-only de 1.220.640.156 parámetros (unos 1,22B) desarrollado por INSIGHTNOVA Inc., especializado en coreano e inglés. Su rasgo diferencial es la arquitectura híbrida: combina 13 bloques de Gated DeltaNet 2 (GDN2, una familia de atención lineal con estado recurrente) con 13 bloques de atención de consulta agrupada (GQA) de ventana deslizante de 4.096 tokens, en un total de 26 capas. Esta mezcla busca reducir el coste cuadrático de la atención clásica manteniendo la calidad de recuperación en contextos largos.

El modelo se entrenó con datos públicos en tres etapas de preentrenamiento seguidas de SFT, DPO y RL con optimización de política adaptativa suave (SAPO), sumando aproximadamente 372.000 millones de tokens acumulados entre entrada y rollouts. Su ventana de contexto es de 8.192 tokens y emplea un tokenizador Byte-Level BPE propio de 65.536 entradas.

Es relevante ahora por su licencia Apache 2.0, su tamaño contenido (compatible con GPU de consumo en cuantización de 16 bits) y su apuesta por arquitecturas híbridas lineales, una dirección que en 2026 compite con los transformers densos tradicionales para despliegues de bajo coste en producción bilingüe coreano-inglés. No obstante, la documentación advierte de que no incluye plantilla de chat: la interfaz soportada es texto plano precedido del token BOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal híbrida GDN2 + GQA, 26 capas (13 bloques GDN2 y 13 de atención alternados) |
| Parametros totales | 1.220.640.156 (~1,22B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (ventana deslizante de atención de 4.096 tokens) |
| Tipos de cuantizacion | FP32 en safetensors; auto-cast BF16 en CUDA por defecto; cuantizaciones GGUF/AWQ/GPTQ no disponibles en la informacion proporcionada |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 (codigo y documentacion) |
| Formato de pesos | Safetensors (FP32, ~4,9 GB), con codigo personalizado via `trust_remote_code=True` |

Datos adicionales de arquitectura: tamaño oculto 1.536, tamaño de FFNN 6.144, GQA con 12 cabezas de consulta y 4 de KV, RoPE y QK-norm, y embeddings de entrada y cabeza de salida atados.

## Arquitectura y entrenamiento

Nova-1B es un transformer causal decoder-only cuyo apilamiento alterna bloques GDN2 (Gated DeltaNet 2) y bloques de atención con GQA. GDN2 pertenece a la familia de atención lineal con estado recurrente, pensada para procesar secuencias con coste subcuadrático; el bloque de atención GQA añade recuperación exacta sobre una ventana deslizante de 4.096 tokens. Cada capa usa tamaño oculto de 1.536 y FFNN de 6.144, con 12 cabezas de consulta y 4 de KV, RoPE y normalizacion de consultas y claves (QK-norm). La cabeza de salida y el embedding de entrada están atados y el checkpoint almacena una sola copia.

El entrenamiento se realizó sobre datos públicos en tres etapas de preentrenamiento, seguido de ajuste supervisado (SFT), optimización directa de preferencias (DPO) y aprendizaje por refuerzo con optimización de política adaptativa suave (SAPO), sumando aproximadamente 372.000 millones de tokens acumulados de entrada y rollouts. El tokenizador es un Byte-Level BPE de 65.536 tokens entrenado internamente. El repositorio incluye implementación propia (`custom_code`); la carga por defecto solo requiere `configuration_nova.py`, `modeling_nova.py`, `generation_nova.py` y `cpu_backend.py`, con dependencias de PyTorch, Transformers y safetensors. El backend rápido de FlashAttention/FLA (modulos `architecture*.py`, `gdn2*.py`, `fast_decode.py`, `sequence_utils.py`) es opcional. Validado con `transformers==4.57.6` en Linux con GPU NVIDIA y en Windows con CPU en FP32.

## Capacidades

- Generacion de texto en coreano e ingles con decoding voraz (`do_sample=False`) o muestreo (`temperature=0.8`, `top_p=0.95`, `top_k=0`).
- Preguntas y respuestas en formato de texto plano con plantillas simples (`질문: ...\n답변:`).
- Traduccion ingles-coreano mediante prompts de instruccion en texto plano.
- Seguimiento de instrucciones basicas combinando instruccion y pregunta en el mismo prompt.
- Procesamiento por lotes con relleno por izquierda y por derecha; las peticiones de igual longitud se decodifican conjuntamente.
- Computo en BF16 (auto-cast en CUDA) o FP32 completo seleccionable con `compute_dtype`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de modo thinking, vision, audio ni razonamiento multi-paso con agentes.
- Sin plantilla de chat: la model card indica que la interfaz soportada es texto plano tras el token BOS.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona respuestas de preguntas y respuestas con la plantilla `질문:\n답변:` sobre su ventana de 8.192 tokens, adecuado para negocios que operan en Corea del Sur con presupuesto de hardware reducido al ser un modelo de 1,22B.
- Traduccion ingles-coreano automatica: con el prompt de traduccion documentado, puede integrarse en pipelines de localizacion de contenidos para mercados coreanos, aprovechando el entrenamiento bilingue equilibrado ko/en.
- Generacion de texto en GPU de consumo: al caber en VRAM de tarjetas de 16 a 24 GB en BF16, es viable para prototipado local, demos internas y aplicaciones de un solo usuario.
- Extraccion de informacion y resumenes bilingues: su contexto de 8.192 tokens permite procesar documentos medianos o hilos de conversacion completos en coreano o ingles.
- Asistentes internos de dominio acotado: tras un ajuste fino adicional con SFT sobre datos propios, puede especializarse en tareas de soporte interno (por ejemplo, consultas sobre documentacion corporativa) a un coste de despliegue bajo.
- Servicio de inferencia con backend rapido: los modulos opcionales de FlashAttention/FLA permiten optimizar la latencia en produccion cuando se despliega en Linux con GPU NVIDIA, con la advertencia de fijar un commit revisado por el uso de `trust_remote_code=True`.
- Base para investigacion en arquitecturas hibridas: util como punto de partida para experimentar con combinaciones GDN2/GQA y comparar su eficiencia frente a transformers densos.

## Benchmarks y rendimiento

La model card menciona que todas las puntuaciones de benchmarks citadas se obtuvieron con prompts de texto plano, pero en la informacion proporcionada no se incluye la tabla de resultados. Tampoco hay datos comparativos con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 los pesos ocupan unos 4,9 GB; en BF16 auto-cast el almacenamiento efectivo de pesos se mantiene en FP32 (la model card indica que los pesos FP32 se guardan en memoria con `compute_dtype="bfloat16"`), por lo que conviene presupuestar en torno a 5-6 GB de VRAM mas la memoria de activaciones, que con 8.192 tokens de contexto puede crecer de forma apreciable.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8-12 GB de VRAM para contextos moderados; tarjetas de 16-24 GB (RTX 4080, RTX 4090, RTX A5000) ofrecen margen holgado. A100/H100 no son necesarias pero funcionan.
- Compatibilidad con GPU de consumo: si, el tamaño de 1,22B lo permite en tarjetas de gama media-alta con 8-24 GB; no se documenta una version cuantizada a 4/8 bits que reduciria los requisitos a <2 GB.
- Opciones de despliegue: carga nativa con `transformers==4.57.6` y `trust_remote_code=True` (requerido por el codigo personalizado); backend opcional FlashAttention/FLA; `torch>=2.8` y `safetensors>=0.4.5`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La seccion de precision indica salidas ligeramente distintas entre BF16 y FP32 y una mayor robustez cualitativa observada en FP32 en algunos prompts.

## Comparativa con modelos similares

No se han aportado datos de benchmarks ni de comparacion en la informacion proporcionada que permitan comparar directamente rendimiento. A modo de contraste estructural y de disponibilidad:

| Aspecto | Nova-1B | Alternativa tipo 1B denso (p. ej. Qwen2.5-1.5B) | Alternativa tipo 1B hibrido/SSM |
|---|---|---|---|
| Parametros | 1,22B | ~1,5B | ~1,3B |
| Arquitectura | Hibrida GDN2 + GQA | Transformer denso | Hibrida o SSM |
| Contexto | 8.192 tokens | 32.768 tokens (referencia) | Variable |
| Idiomas | Coreano e ingles | Multilingue amplio | Segun modelo |
| Licencia | Apache 2.0 | Apache 2.0 (referencia) | Segun modelo |
| Rendimiento comparado | No disponible | No disponible | No disponible |

La columna de alternativas se ofrece solo como referencia de categoria; no hay numeros en la informacion proporcionada para sostener la comparativa en rendimiento. Si se necesita una comparacion cuantitativa, no disponible.

## Limitaciones y advertencias

- Idiomas acotados: solo coreano e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Sin plantilla de chat: la interfaz soportada es texto plano con BOS manual; cualquier integracion que espere formato conversacional necesitara adaptar los prompts.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; para produccion se recomienda fijar un commit revisado con `revision="<commit-sha>"`.
- Dependencia de una version concreta: solo `transformers==4.57.6` esta validada; otras versiones no se han probado y el codigo muestra un aviso si detecta una distinta.
- Riesgo de alucinacion: sin benchmarks publicados en la informacion disponible no se puede acotar su fiabilidad factual; en modelos de 1,22B el riesgo es relevante y exige validacion en produccion.
- Sesgos: no se documentan en la model card; el entrenamiento con datos publicos y la orientacion coreano-ingles pueden introducir sesgos culturales y de dominio no medidos.
- Precisión y determinismo: las salidas difieren entre BF16 y FP32; la model card reconoce robustez ligeramente mejor en FP32 en algunos prompts, lo que afecta a la reproducibilidad.
- Presupuesto de contexto: prompt mas generacion no puede exceder 8.192 tokens; `max_new_tokens` se recorta automaticamente al contexto restante.
- Inferencia en CPU posible pero no es el objetivo de diseño; no hay cuantizaciones oficiales publicadas.
- Codigo y documentacion se declaran Apache 2.0; no se explicita una licencia distinta para los pesos mas alla de apache-2.0 en los metadatos del Hub, conviene verificarlo antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Insightnova/Nova-1B
- Repositorio de codigo y documentacion: https://github.com/insightnova/Nova-1B
