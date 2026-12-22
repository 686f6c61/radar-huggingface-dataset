# geeth25/tamil-gpt-110m-full

## Resumen

tamil-gpt-110m-full (tambien referenciado como t4x2-110m-full) es un modelo de lenguaje de tipo GPT, con arquitectura Transformer decoder-only, desarrollado desde cero por el usuario geeth25 para el idioma tamil. Con 110,3 millones de parametros y una ventana de contexto de 1024 tokens, se posiciona como un modelo base de pequeno tamano entrenado integramente en Kaggle sobre 2 GPU Tesla T4, incluyendo la limpieza del corpus, el entrenamiento de un tokenizador BPE byte-level propio de 32.000 tokens y el diseno de la arquitectura.

El modelo es relevante como ejemplo reproducible de entrenamiento end-to-end de un LLM para un idioma de bajos recursos como el tamil, con todo el pipeline documentado (datos, hiperparametros, hardware y codigo de inferencia). No es un modelo instruct, sino un modelo base de prediccion del siguiente token, por lo que su uso principal es la investigacion, el fine-tuning posterior y tareas de evaluacion en tamil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), pre-LayerNorm, posiciones aprendidas, MLP con GELU, embeddings atados, sin sesgos en capas lineales |
| Parametros totales | 110.335.488 (110,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp16/safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

Capas / anchura / cabezas: 12 / 768 / 12. Vocabulario: 32.000 tokens (BPE byte-level).

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de GPT: 12 capas de Transformer decoder-only con anchura 768 y 12 cabezas de atencion, pre-LayerNorm, embeddings posicionales aprendidos, activacion GELU en el MLP, embeddings de entrada y salida atados y ausencia de sesgos en las capas lineales. El tokenizador es un BPE byte-level propio de 32.000 tokens, entrenado especificamente para tamil.

El entrenamiento se realizo desde cero sobre un corpus propio compuesto por Tamil Wikipedia (version 20231101) y FineWeb-2 en el subconjunto `tam_Taml`, tras limpieza y deduplicacion. Se ejecutaron 40.246 pasos de 65.536 tokens cada uno, lo que suma 2,64 mil millones de tokens. Se uso el optimizador AdamW con LR pico de 0,0006 y 500 pasos de warm-up, en fp16 sobre 2 GPU Tesla T4 durante 19,51 horas. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base puro de next-token prediction.

## Capacidades

- Generacion de texto en tamil mediante prediccion del siguiente token (modelo base, sin ajuste instruct).
- Modelado de lenguaje y puntuacion por log-likelihood, apto para evaluacion zero-shot.
- Capacidad limitada de comprension lectora y sentido comun en tamil (resultados cercanos al azar en XCOPA e IndicSentiment).
- Rellenado de huecos (cloze) en tamil, con 59,0% en IndicGLUE csqa.ta frente al 25% de azar.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Multilingue: solo tamil (ta).

## Casos de uso

- Investigacion academica sobre LLMs en idiomas de bajos recursos: sirve como linea base reproducible para estudiar tecnicas de tokenizacion, limpieza de corpus y escalado en tamil, dado que todo el pipeline esta documentado.
- Fine-tuning para tareas especificas en tamil: al ser un modelo base de 110 M, puede ajustarse con datasets etiquetados para clasificacion, generacion controlada o extraccion de informacion.
- Completado y sugerencia de texto en tamil: con 1024 tokens de contexto puede asistir en autocompletado de frases o parrafos en aplicaciones de escritura.
- Evaluacion de modelos y tokenizadores: su tokenizador BPE byte-level de 32k permite comparar eficiencia de tokenizacion en tamil frente a tokenizadores multilingues genericos.
- Educacion y demostraciones tecnicas: su tamano reducido permite ejecutarlo en GPU consumer y mostrar el funcionamiento interno de un Transformer en charlas o cursos.
- Generacion de texto experimental con decodificacion controlada (temperatura, top-k): util para estudiar el efecto de hiperparametros de muestreo en un modelo pequeno entrenado desde cero.
- Prototipado de pipelines de NLP en tamil antes de escalar a modelos mayores: permite validar la infraestructura de inferencia y evaluacion con un coste minimo.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Val loss | 3,51 | - |
| Bits per byte (val / Belebele) | 0,376 / 0,441 | - |
| XCOPA (ta) | 55,2% | Azar 50% |
| IndicSentiment (ta) | 52,0% | Azar 50% |
| Cloze (IndicGLUE csqa.ta) | 59,0% | Azar 25% |

Evaluacion zero-shot puntuada por log-likelihood. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en fp16 (110 M parametros), con overhead adicional de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor lo entreno en 2x Tesla T4, pero para inferencia basta una RTX 3060 o inferior.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: inferencia directa con PyTorch y safetensors segun el ejemplo de la model card (requiere `torch`, `safetensors`, `tokenizers<1` y `huggingface_hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo con codigo de arquitectura propio (`model.py`), la integracion en esos frameworks requeriria conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tamil-gpt-110m-full | 110,3 M | 1024 | Tamil | Apache 2.0 | Entrenado desde cero, modelo base |
| GPT-2 small | 124 M | 1024 | Ingles | MIT | Referencia de tamano similar, no tamil |
| Modelos Indic multilingues (p. ej. familia IndicBERT/AI4Bharat) | Variable | Variable | Multiples idiomas de India | Variable | No disponibles datos concretos en la informacion proporcionada |

No se dispone de datos comparativos publicados con modelos equivalentes en tamil dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene formato conversacional de forma fiable.
- Riesgo alto de alucinacion: el propio autor advierte que, siendo un modelo pequeno, produce tamil fluido pero hechos poco fiables.
- Rendimiento cercano al azar en tareas de sentido comun (XCOPA 55,2%) y sentimiento (IndicSentiment 52,0%), lo que limita su uso en aplicaciones que requieran comprension.
- Contexto muy limitado (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta tamil; no hay capacidades multilingues.
- Entrenado con 2,64 mil millones de tokens, muy por debajo de los regimenes de escalado habituales, lo que limita la calidad del modelado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantias de calidad, su uso en produccion sin fine-tuning y evaluacion previa no es recomendable.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/geeth25/tamil-gpt-110m-full
- Dataset Tamil Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
