# moomooai/moollm-1.1-llama2-256ctx-3.06m

## Resumen

MooLLM-1.1-llama2-256ctx-3.06M es un modelo de lenguaje causal de muy pequeno tamano (3.058.304 parametros, 3,06M) desarrollado por moomooai y entrenado desde cero sobre un corpus local en formato parquet. Sigue la arquitectura Llama 2 decoder-only con 10 capas, anchura de 128, 2 cabezas de atencion y un vocabulario de 8192 tokens construido con un tokenizador BPE a nivel de byte entrenado por el propio autor.

El modelo esta disenado como una prueba de concepto de un LM compacto, entrenable y ejecutable localmente, con una longitud de contexto de 256 tokens y exportacion tanto a HuggingFace Transformers como a llama.cpp en formato GGUF (F32). Se entreno durante 14.933 pasos de optimizador (61.165.568 tokens procesados, 20 tokens por parametro, siguiendo el presupuesto Chinchilla) en 0,71 horas sobre una GPU AMD Radeon RX 570, con una perdida final de 2,4541.

Su relevancia es limitada en terminos de calidad: las generaciones de ejemplo de la model card muestran texto incoherente y fragmentario, lo que confirma que se trata de un ejercicio tecnico de pipeline de entrenamiento completo (tokenizador, entrenamiento, exportacion a Transformers y GGUF) mas que de un modelo utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 2 decoder-only transformer (`LlamaForCausalLM`) |
| Parametros totales | 3.058.304 (3,06M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F32 (GGUF exportado en F32); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (segun metadatos; las generaciones muestran contaminacion con otros alfabetos) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp, F32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama 2 con 10 capas, `hidden_size` de 128, tamano intermedio FFN de 352 con SwiGLU (proyecciones gate/up/down), 2 cabezas de atencion y 2 cabezas KV (head dim 64), RoPE con theta 10000, embeddings de entrada/salida atados y normalizacion RMSNorm con epsilon 0,00001. El vocabulario es de 8192 tokens, generado con un tokenizador BPE a nivel de byte entrenado por el autor.

El entrenamiento se realizo desde cero sobre un corpus local en parquet ("Common Pile"), con 63.744 documentos escaneados y 61.166.080 tokens unicos, procesando 61.165.568 tokens en 14.933 pasos con batch 16 y contexto 256 (4.096 tokens por paso), lo que equivale a 20 tokens por parametro (presupuesto Chinchilla) y 0,9999 epocas. Se uso AdamW con weight decay 0,0001, clipping de norma de gradiente 1, learning rate pico 0,0006 con warmup de 100 pasos y decaimiento coseno hasta 0,1x el pico, semilla 0. El entrenamiento se ejecuto con Burn sobre Vulkan en una AMD Radeon RX 570 (Polaris 10), con CPU Intel Xeon X5650 y 31,4 GiB de RAM, durante 0,7104 horas (2557,54 s de sesion) a 23.916 tokens/s. La perdida final fue 2,4541, con minimo registrado de 0,8068. No se documenta RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto token a token en ingles, con calidad muy limitada segun las muestras publicadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no demostrada: el modelo esta etiquetado como ingles, pero las muestras de sampling estandar incluyen caracteres cirilicos, devanagari y texto corrupto.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- Exportable a Transformers y a llama.cpp GGUF, lo que permite inferencia local y compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Prueba de pipeline de entrenamiento completo: sirve para validar de extremo a extremo un flujo que incluye tokenizador BPE a nivel de byte, entrenamiento con Burn/Vulkan, exportacion a safetensors y conversion a GGUF, util para equipos que quieran replicar el proceso en hardware de consumo.
- Docencia y experimentacion en arquitecturas Llama: con 3,06M de parametros y 10 capas, es adecuado para estudiar el efecto de hiperparametros (LR, warmup, presupuesto Chinchilla) en un modelo que entrena en menos de una hora en una GPU de gama baja como la RX 570.
- Benchmarking de herramientas de inferencia: al caber en cualquier GPU consumer y ofrecer pesos en F32 y GGUF, permite medir latencia y throughput de llama.cpp, Ollama o TGI en entornos controlados sin coste de GPU de datacenter.
- Generacion de texto de relleno o sintetico en pruebas de integracion: puede usarse como stub determinista (decodificacion greedy) en tests de pipelines de generacion donde no se requiere calidad linguistica, solo un modelo real con la interfaz de Transformers.
- Investigacion sobre tokenizadores de vocabulario reducido: el vocabulario de 8192 tokens y el BPE a nivel de byte permiten estudiar compromisos entre tamano de vocabulario, longitud efectiva de contexto (256 tokens) y calidad en corpus pequenos.
- Validacion de cuantizacion y conversion GGUF: el artefacto F32 sirve como referencia para generar y comparar cuantizaciones posteriores en llama.cpp, aunque el autor no las publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida final | 2,4541 |
| Perdida minima registrada | 0,8068 |
| Perdida inicial (paso 5) | 8,9217 |
| Tokens procesados | 61.165.568 |
| Tokens por parametro | 20,00 |
| Throughput de entrenamiento | 23.916 tokens/s |
| Tiempo total de entrenamiento | 0,7104 horas (00:42:37) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F32 (3,06M parametros x 4 bytes ≈ 12,2 MB de pesos, mas overhead de activaciones y KV cache para 256 tokens, despreciable).
- GPU recomendadas: cualquier GPU con soporte Vulkan o CUDA, incluidas integradas; el propio autor entreno en una AMD Radeon RX 570.
- Cabe en cualquier GPU consumer, incluso en CPU sin GPU dedicada.
- Opciones de despliegue: Transformers (safetensors), llama.cpp (GGUF F32), Ollama (via GGUF), text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles para inferencia; solo se conoce el throughput de entrenamiento (23.916 tokens/s en RX 570).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MooLLM-1.1-llama2-256ctx-3.06M | 3,06M | 256 | MIT | Entrenado desde cero, calidad muy baja, sin benchmarks |
| TinyStories-1M (Microsoft) | ~1M | 512 | MIT | Entrenado en TinyStories, genera cuentos coherentes simples |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Apache 2.0 | Entrenado con 600B tokens, calidad utilizable en tareas basicas |
| Qwen2-0.5B | 494M | 32.768 | Apache 2.0 | Modelo pequeno con calidad de produccion y soporte multilingue |

La comparativa muestra que MooLLM-1.1 se situa por debajo incluso de TinyStories-1M en calidad practica, aunque con una licencia permisiva (MIT) y un pipeline de entrenamiento completamente documentado.

## Limitaciones y advertencias

- Calidad de generacion muy baja: las muestras de la model card producen texto incoherente, repetitivo y con caracteres corruptos en sampling estandar.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; el corpus de entrenamiento (Common Pile) puede introducir sesgos no analizados.
- Riesgo de alucinacion: alto en terminos relativos, aunque el modelo es demasiado debil para generar afirmaciones factuales utiles.
- Limitacion de contexto: 256 tokens es insuficiente para la mayoria de tareas practicas de generacion o dialogo.
- Limitacion de idioma: etiquetado como ingles, pero las muestras revelan contaminacion con otros alfabetos y texto no ingles.
- Restricciones de licencia: MIT permite uso comercial, pero la calidad del modelo lo hace inviable en produccion sin fine-tuning o uso como componente de pruebas.
- Caveat para produccion: no hay benchmarks publicados, ni evaluaciones de seguridad, ni garantia de estabilidad; no debe desplegarse en aplicaciones orientadas a usuarios finales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB reportado por el Hub, lo que sugiere que los artefactos pueden no estar completamente subidos o indexados.

## Enlaces

- Hugging Face: https://huggingface.co/moomooai/moollm-1.1-llama2-256ctx-3.06m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
