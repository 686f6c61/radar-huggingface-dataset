# BH-Language-AI/gama-9b-chat-cont-GGUF

## Resumen
gama-9b-chat-cont-GGUF es la versión cuantizada en formato GGUF del modelo `BH-Language-AI/gama-9b-chat-cont`, un modelo de chat generalista de aproximadamente 9.000 millones de parámetros (8.814.958.848 pesos según los metadatos del Hub) desarrollado por BH-Language-AI. Está entrenado desde cero sobre una arquitectura propia denominada `bs_llm` (136 capas), con el objetivo de cubrir el bosnio, el croata y el serbio (bs, hr, sr), tres lenguas de bajos recursos especialmente necesitadas de modelos abiertos de calidad.

El modelo destaca por ser un desarrollo *from-scratch* con licencia Apache 2.0, lo que facilita su adopción comercial y su integración en pipelines locales. Esta publicación incluye cuantizaciones Q4_K_M y Q8_0 pensadas para ejecutarse con llama.cpp y Ollama, con una ventana de contexto máxima de 1024 tokens, lo que la hace útil para despliegues de bajo coste y pruebas de regresión de sistemas de chat y de tool calling.

Su relevancia ahora radica en dos factores: por un lado, amplía el ecosistema de modelos abiertos para lenguas eslavas del sur; por otro, ofrece una referencia transparente de cuantización y validación con puntuaciones publicadas (222/360 en un benchmark rubricado de retención) y una receta de conversión reproducible al formato Llama HF.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | `bs_llm` desde cero (transformador de 136 capas; RoPE, RMSNorm, SwiGLU, embeddings atados, vocab 65.536) |
| Parámetros totales | 8.814.958.848 (~9.0B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | Q4_K_M y Q8_0 (más pesos base en f16) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportado con `convert_hf_to_gguf.py` y cuantizado con `llama-quantize`); pesos base en safetensors/HF Llama layout |

## Arquitectura y entrenamiento
El modelo usa una arquitectura propia denominada `bs_llm`, de tipo transformador y entrenada desde cero, con 136 capas, RoPE, RMSNorm y SwiGLU, además de embeddings atados y un vocabulario de 65.536 tokens implementado con un tokenizador BPE (`bs-65k`). La conversión a GGUF se realizó pasando primero los pesos a un layout Llama de Hugging Face (descomponiendo `qkv` en q/k/v y manteniendo RMSNorm y MLP sin cambios) y exportándolos después a f16 antes de cuantizar.

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso concreto de RLHF o DPO. La model card menciona que existe un dataset de SFT para modelos de herramientas (`gama-det-tool-sft`) y que para los modelos de tool calling debe anteponerse el prompt de sistema exacto de ese dataset, con 6 firmas de herramientas y formato `<tool_call>…</tool_call>` (etiquetas tool_call en la documentación del autor).

## Capacidades
- Generación de texto y conversación general en bosnio, croata y serbio.
- Capacidad de razonamiento de múltiples pasos y diálogo con formato `Korisnik: …\nAsistent:`.
- Tool calling / function calling, siempre que se utilice el prompt de sistema del dataset `gama-det-tool-sft` de referencia (6 firmas y formato de tool calls).
- Uso como agente multi-paso en flujos con herramientas, con estilo de generación consistente entre f16, Q8_0 y Q4_K_M.
- Buen comportamiento en tareas de rechazo (REFUSE 100 %) y de copia (COPY 91.7 %) según el benchmark rubric de retención.
- Manejo de diacríticos (DIACR 79.2 %) y tareas de negocios (BIZ 75 %), según el mismo benchmark.
- Capacidades multilingües limitadas a la familia serbocroata (bs, hr, sr).
- No se ha documentado visión, audio, thinking mode ni otras modalidades en la información disponible.

## Casos de uso
- Asistente conversacional en serbocroata para mesa de ayuda: el modelo puede gestionar diálogos multi-turno de hasta 1024 tokens, suficiente para consultas habituales de soporte en bosnio, croata o serbio y con un consumo de VRAM reducido gracias a Q4_K_M.
- Despliegue local en portátiles: la cuantización Q4_K_M (aproximadamente 5,4 GB para el modelo de 9B) permite ejecutar el modelo con llama.cpp u Ollama en equipos sin GPU dedicada, con un buen equilibrio de calidad y memoria.
- Servidores con más memoria: la versión Q8_0 (aproximadamente 9,5 GB) ofrece mayor precisión y sirve como referencia para tareas donde la exactitud en diacríticos y contenido factual sea crítica.
- Integración en aplicaciones de edición de textos en croata y serbio: el modelo muestra buenos resultados en tareas de copia y detección de diacríticos, lo que resulta útil para corregir o reescribir contenido en estas lenguas.
- Tool calling en asistentes agenticos: usando el prompt de sistema del dataset `gama-det-tool-sft` con las 6 firmas de herramientas, el modelo puede invocar funciones y encadenar pasos en flujos de automatización sencillos.
- Evaluación y regresión de pipelines GGUF: la model card recomienda usar la versión cuantizada como comprobación de regresión, comparando el formato de tool calls y las respuestas con los resultados de referencia en transformers.
- Prototipado de producto para mercados de los Balcanes occidentales: al ser Apache 2.0 y estar entrenado desde cero, facilita licencias de uso comercial sin restricciones adicionales en sectores como banca, comercio o administración pública local.
- Investigación en modelos de bajo recurso: una arquitectura `bs_llm` transparente y reproducible (recetas y benchmarks en el repositorio `gamai-io/gama-models`) permite estudiar el comportamiento de cuantizaciones en lenguas de recursos limitados.

## Benchmarks y rendimiento
El autor publica resultados sobre un benchmark rubric de retención de 360 preguntas, evaluado en transformers (no re-evaluado sobre las cuantizaciones GGUF):

| Métrica | Resultado |
|---|---:|
| Rubric retenido (micro) | 222/360 = 61.7 |
| Rubric retenido (macro) | 63.1 |
| REFUSE | 100 % |
| COPY | 91.7 % |
| DIACR (diacríticos) | 79.2 % |
| BIZ (negocios) | 75 % |
| IDENT | 75 % |
| FACT | 5.7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte explícitamente de que los números anteriores corresponden a transformers y no se han vuelto a evaluar sobre las cuantizaciones GGUF; el rendimiento numérico en tiempo de ejecución puede diferir.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5,4 GB para Q4_K_M (9B) y 9,5 GB para Q8_0 (9B), según los tamaños indicados por el autor. Las cifras de 1,4 GB y 2,3 GB corresponden a una variante de 2,4B mencionada en las notas de conversión, no al modelo principal de 9B.
- GPU recomendadas: no disponibles de forma específica. Por tamaño de modelo, tarjetas con 8-12 GB de VRAM (RTX 3080, RTX 4070, RTX 4080) son suficientes para Q4_K_M, y tarjetas con 12-16 GB para Q8_0; GPUs de centro de datos como A100/H100 pueden servir para evaluaciones comparativas, aunque la model card no las menciona.
- Cabe en GPU de consumo: sí, específicamente Q4_K_M (aproximadamente 5,4 GB) en GPU con 8 GB o más de VRAM; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp (por ejemplo, con `llama-cli -m chat9b_cont-Q4_K_M.gguf -p "Korisnik: …\nAsistent:" -n 64 --temp 0 -st -c 1024`) y Ollama (`ollama run hf.co/BH-Language-AI/gama-9b-chat-cont-GGUF`). No se indican soporte explícito para vLLM o TGI, que no cubren GGUF en flujos estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 14,7 GB, incluyendo las dos cuantizaciones y los pesos asociados.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de 9B entrenados específicamente para bosnio, croata y serbio en la información proporcionada. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---:|---|---|---|
| gama-9b-chat-cont-GGUF | ~9.0B | 1024 tokens | bs, hr, sr | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| Modelo comparable 9B multilingüe eslavo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelo comparable 9B local | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La ventana de contexto máxima es de 1024 tokens, muy inferior a la de modelos actuales con contextos de decenas de miles de tokens; limita conversaciones largas y documentos extensos.
- El rendimiento factual es muy bajo en el benchmark del autor (FACT 5.7 %), lo que implica riesgo alto de alucinación en preguntas de conocimiento factual general.
- Los resultados publicados corresponden a la variante en transformers y no a las cuantizaciones GGUF; no hay reevaluación cuantizada del benchmark de herramientas, por lo que debe tratarse como comprobación de regresión y no como rendimiento final.
- El modelado se limita a bs, hr y sr; el comportamiento en otros idiomas no está documentado y no se ha verificado.
- Para tool calling es obligatorio usar el prompt de sistema exacto del dataset `gama-det-tool-sft` (6 firmas y formato de tool_call); su ausencia o modificación puede degradar el comportamiento.
- El tokenizador requiere `add_bos_token=false` y EOS `</s>`; configuraciones incorrectas pueden provocar generaciones incoherentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de conservar avisos y licencia; no se indican cláusulas adicionales.
- El repositorio tiene pocas descargas y likes (0 en el momento de la consulta), por lo que la comunidad de validación independiente es muy reducida.
- La arquitectura propia `bs_llm` con 136 capas y formato de conversión personalizado exige tener en cuenta posibles diferencias de comportamiento frente a modelos estándar de Llama/transformers al migrar flujos.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/BH-Language-AI/gama-9b-chat-cont-GGUF
- Modelo base en Hugging Face: https://huggingface.co/BH-Language-AI/gama-9b-chat-cont
- Dataset de tool SFT: https://huggingface.co/BH-Language-AI/gama-det-tool-sft
- Repositorio de código, recetas y benchmarks: https://github.com/gamai-io/gama-models
- Registro Zenodo v1.1: https://doi.org/10.5281/zenodo.25873825
- Enlace de búsqueda web sin relación con el modelo: no disponible (el único resultado devuelto corresponde a una marca de bicicletas, sin relación con este modelo).
