# BueormML/gpt2-medium-modern-distilled

## Resumen

GPT-2 Medium Modernized (RoPE 1M + RMSNorm + QuickGELU-GLU init) es un modelo de lenguaje de tipo decoder-only desarrollado por BueormML que parte de los pesos de GPT-2 Medium de OpenAI (355 M de parametros) y les aplica una cirugia arquitectonica para incorporar componentes propios de los LLM modernos: embeddings posicionales rotatorios (RoPE) con theta de 1.000.000, normalizacion RMSNorm y un MLP con compuerta GLU. El resultado tiene 454.486.016 parametros, ya que el bloque MLP con compuerta anade proyecciones adicionales.

Tras la modificacion estructural, el modelo se somete a destilacion online por logits desde GPT-2 Large (774 M) sobre el dataset HuggingFaceFW/fineweb-edu. El objetivo es doble: por un lado, demostrar que se puede modernizar un transformer antiguo sin reentrenar desde cero; por otro, extender la ventana de contexto mas alla del limite original de 1.024 tokens que imponia la tabla de embeddings absolutos aprendidos. Es relevante para quienes investigan tecnicas de cirugia de arquitectura y destilacion de bajo coste, o necesitan un modelo pequeno con contexto extendido y licencia MIT.

El modelo conserva el tokenizador BPE original de GPT-2 (50.257 tokens) con weight tying, esta entrenado unicamente en ingles y se distribuye en formato safetensors con codigo de modelado propio (modeling_modern_gpt2.py) que debe cargarse fuera de la clase estandar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 modernizado: RoPE, RMSNorm, MLP con compuerta GLU, atencion SDPA) |
| Parametros totales | 454.486.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el autor indica que RoPE con theta = 1.000.000 permite extrapolacion mas alla del limite original de 1.024 tokens de `wpe` |
| Tipos de cuantizacion | no disponible (solo se menciona fp16 en CUDA y fp32 en CPU en el ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (heredada de la licencia MIT original de GPT-2 de OpenAI) |
| Formato de pesos | safetensors, con codigo de modelado Python propio (`modeling_modern_gpt2.py`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only derivado de GPT-2 Medium. Las modificaciones aplicadas sobre los pesos originales son cuatro. Primero, se eliminan los embeddings posicionales absolutos aprendidos (`wpe`, limitados a 1.024 posiciones) y se sustituyen por RoPE con theta = 1.000.000, lo que habilita la extrapolacion de contexto. Segundo, las LayerNorm se reemplazan por RMSNorm heredando los pesos de escala existentes. Tercero, el MLP GELU se convierte en un bloque GLU con compuerta, inicializado mediante la aproximacion GELU(x) ~ x * sigmoid(1.702 * x), de modo que `gate_proj = 1.702 * c_fc` y `up_proj = c_fc`; esto explica el salto de 355 M a ~454 M de parametros. Cuarto, la atencion usa SDPA nativo de PyTorch, compatible con FlashAttention. El tokenizador BPE original de GPT-2 (50.257 tokens) se mantiene intacto con weight tying.

El entrenamiento consiste en destilacion online por logits desde GPT-2 Large (774 M) como profesor, usando el dataset HuggingFaceFW/fineweb-edu. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la duracion del entrenamiento ni si se emplearon tecnicas de RLHF o DPO; todo ello debe considerarse no disponible. La unica metrica publicada es la perdida de evaluacion y la perplejidad sobre un subconjunto held-out de FineWeb-Edu.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion por muestreo (el ejemplo usa temperature 0.8 y top_p 0.9).
- Extrapolacion de contexto mas alla de los 1.024 tokens originales de GPT-2 gracias a RoPE con theta de 1.000.000 (la longitud efectiva no esta cuantificada en la informacion disponible).
- Inferencia en fp16 en GPU CUDA y fp32 en CPU.
- Atencion via SDPA nativo de PyTorch, compatible con FlashAttention.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles, segun el campo `language: en`.

## Casos de uso

- Investigacion en cirugia de arquitectura: sirve como caso de estudio reproducible de como migrar un GPT-2 clasico a RoPE, RMSNorm y MLP con compuerta sin reentrenar desde cero, comparando la perdida resultante frente al modelo original y al profesor.
- Destilacion de bajo presupuesto: el flujo completo (pesos GPT-2 Medium + profesor GPT-2 Large sobre FineWeb-Edu) es un ejemplo de destilacion por logits accesible en una sola GPU consumer, util para laboratorios con recursos limitados.
- Generacion de texto en ingles con contexto medio: al superar el limite de 1.024 tokens, puede emplearse en tareas de continuacion de documentos, resumen de parrafos largos o generacion condicionada por prefijos extensos, siempre que la calidad sea aceptable para la aplicacion.
- Prototipado de pipelines de inferencia: su tamano (~454 M de parametros, repo de 0.9 GB) permite cargarlo rapidamente en entornos de desarrollo para probar integraciones con SDPA o FlashAttention antes de escalar a modelos mayores.
- Educacion y docencia: es un ejemplo practico para explicar diferencias entre LayerNorm y RMSNorm, entre embeddings absolutos y RoPE, y entre MLP GELU y GLU, con pesos reales y codigo de modelado propio.
- Base para fine-tuning ligero: al tener licencia MIT y un tamano manejable, puede servir como punto de partida para ajuste especifico en dominios en ingles donde no se requiera un modelo de miles de millones de parametros.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son de perdida de evaluacion y perplejidad sobre un subconjunto held-out de FineWeb-Edu:

| Modelo | Eval Loss | Perplexity |
|---|---|---|
| GPT-2 Medium (original) | 2.9642 | 19.38 |
| GPT-2 Large (profesor) | 2.8232 | 16.83 |
| ModernGPT2-Medium (destilado) | 3.0223 | 20.54 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Cabe senalar que el modelo destilado presenta una perplejidad ligeramente superior (20.54) a la del GPT-2 Medium original (19.38) en esta evaluacion, pese a la modernizacion arquitectonica y a la destilacion desde un profesor mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 454.486.016 parametros, en fp16 los pesos ocupan aproximadamente 0.9 GB, y en fp32 aproximadamente 1.8 GB, sin contar activaciones ni cache KV.
- GPU recomendadas: no disponible. El ejemplo de uso selecciona automaticamente CUDA si esta disponible y fp16 en ese caso, o CPU con fp32 en caso contrario.
- Cabe en GPU consumer: si, por el tamano de pesos (~0.9 GB en fp16), cualquier GPU consumer con al menos 2-4 GB de VRAM deberia poder cargarlo, aunque no se publican requisitos minimos oficiales.
- Opciones de despliegue: el autor solo documenta carga mediante `snapshot_download` de huggingface_hub y la clase `ModernGPT2` del archivo `modeling_modern_gpt2.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni soporte estandar de Transformers, estas opciones no estan confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FineWeb-Edu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernGPT2-Medium (destilado) | 454.486.016 | Extrapolable con RoPE (theta 1.000.000); valor efectivo no disponible | Eval Loss 3.0223 / PPL 20.54 | MIT | Hugging Face, codigo de modelado propio |
| GPT-2 Medium (original) | 355 M | 1.024 tokens | Eval Loss 2.9642 / PPL 19.38 | MIT | Hugging Face, Transformers estandar |
| GPT-2 Large (profesor) | 774 M | 1.024 tokens | Eval Loss 2.8232 / PPL 16.83 | MIT | Hugging Face, Transformers estandar |

La comparativa se limita a los tres modelos presentes en la evaluacion del autor. No se dispone de datos para comparar con alternativas modernas de tamano similar (por ejemplo, modelos de ~400-500 M con RoPE y RMSNorm), por lo que esa comparacion queda como no disponible.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no hay soporte multilingue documentado.
- La perplejidad en FineWeb-Edu es peor que la del GPT-2 Medium original (20.54 frente a 19.38), lo que sugiere que la cirugia arquitectonica y la destilacion no han recuperado completamente la calidad del modelo base en esa metrica.
- No se documenta la longitud de contexto efectiva tras aplicar RoPE; la extrapolacion mas alla de 1.024 tokens es una capacidad declarada, pero no cuantificada ni validada con benchmarks.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad; al derivar de GPT-2 y FineWeb-Edu, es razonable esperar los sesgos tipicos de esos datos, pero no estan medidos en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo hereda la licencia MIT original de GPT-2 de OpenAI; conviene revisar los terminos de uso de GPT-2 si se redistribuye.
- El modelo no es compatible con la clase estandar de Transformers: requiere importar `modeling_modern_gpt2.py` desde el directorio descargado, lo que complica su integracion en pipelines de produccion y en servidores de inferencia habituales.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni resultados de benchmarks estandar, por lo que su rendimiento en tareas reales (codigo, matematicas, razonamiento) es desconocido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BueormML/gpt2-medium-modern-distilled
- Web del autor: https://bueorm.netlify.app
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
