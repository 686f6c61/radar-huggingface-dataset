# Cyber-Maphian/Qwen2.5-0.5B-History-of-Nigeria-CPT

## Resumen

Qwen2.5-0.5B-History-of-Nigeria-CPT es un adaptador LoRA desarrollado por Cyber-Maphian sobre el modelo base Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros. El adaptador se ha entrenado mediante preentrenamiento continuado (continued pre-training) con modelado de lenguaje causal sobre un corpus de textos historicos de Nigeria, con el objetivo de enriquecer el modelo base con conocimiento especifico de dominio antes de una eventual fase de ajuste supervisado.

La relevancia de esta publicacion es metodologica mas que de rendimiento: demuestra un flujo de adaptacion de dominio de bajo coste (LoRA con r=8 sobre todas las proyecciones de atencion y MLP) aplicado a un modelo pequeno, pensado como checkpoint intermedio para posteriores fases de SFT o alineamiento (DPO/ORPO). No es un asistente conversacional ni un modelo instruido: es un predictor de siguiente token especializado en continuar pasajes historicos.

El modelo se distribuye bajo licencia Apache 2.0, heredada del base, con un repositorio de tamano practicamente nulo (0,0 GB), lo que confirma que solo contiene los pesos del adaptador y no una copia completa del modelo. El idioma declarado es unicamente ingles, y el contexto maximo no se especifica en la model card, aunque hereda la arquitectura Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only con atencion causal. La configuracion LoRA usa r=8, lora_alpha=16, lora_dropout=0.05, bias="none" y target_modules que cubren las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y de MLP (gate_proj, up_proj, down_proj). La tarea es CAUSAL_LM, es decir, preentrenamiento continuado sobre texto crudo sin plantilla de chat.

El dataset Cyber-Maphian/History_of_Nigeria contiene aproximadamente 1.500 ejemplos de entrenamiento, 196 de validacion y 197 de test. El entrenamiento se evaluo cada 50 pasos con entropia cruzada de validacion, seleccionando el checkpoint del paso 350 (eval_loss 2,0059) antes de que la perdida de validacion comenzara a divergir. La perdida de entrenamiento en ese punto fue 2,1246. No se menciona el numero total de tokens vistos ni la composicion detallada del corpus, ni si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de texto por continuacion causal: completa pasajes, cronologias y narrativa historica sobre Nigeria.
- Conocimiento de dominio en historia nigeriana: fechas, figuras politicas y eventos historicos, con calidad limitada por el tamano del corpus y del modelo.
- Punto de partida para SFT: sirve como checkpoint intermedio para ajuste supervisado en tareas de Q&A historico.
- Base para alineamiento posterior: puede usarse como inicializacion para DPO/ORPO.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni uso como agente: no hay plantilla de chat ni entrenamiento instruido.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Investigacion en adaptacion de dominio: permite estudiar el efecto del preentrenamiento continuado con LoRA sobre un modelo pequeno, comparando la perdida de validacion antes y despues del ajuste en un dominio concreto.
- Generacion de borradores de texto historico: util para producir continuaciones de pasajes sobre historia de Nigeria que un historiador revisaria y corregiria manualmente.
- Punto de partida para SFT en Q&A historico: el adaptador se puede cargar con PeftModel y ajustar sobre un dataset de preguntas y respuestas, aprovechando el conocimiento de dominio ya inyectado.
- Experimentos academicos de bajo coste: al requerir solo 0,5B de parametros y un adaptador de pocos megabytes, es viable en una unica GPU consumer para ciclos rapidos de iteracion.
- Generacion de material didactico preliminar: puede producir cronologias y resumenes de eventos que luego se validan contra fuentes primarias.
- Base para alineamiento con preferencias: sirve como inicializacion para DPO/ORPO en tareas de historia nigeriana, reduciendo el coste frente a partir del modelo base sin adaptar.
- Prototipado de pipelines de generacion aumentada por recuperacion (RAG): el adaptador puede combinarse con un recuperador de documentos historicos para mejorar la coherencia tematica de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la perdida de validacion durante el entrenamiento:

| Paso | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|
| 50 | 2,3644 | 2,0954 |
| 100 | 2,4235 | 2,0565 |
| 150 | 2,2683 | 2,0307 |
| 200 | 2,3226 | 2,0173 |
| 250 | 2,2013 | 2,0122 |
| 300 | 2,2392 | 2,0087 |
| 350 (mejor) | 2,1246 | 2,0059 |
| 400 | 2,1892 | 2,0082 |
| 450 | 2,1885 | 2,0097 |

La model card incluye ademas una comparacion cualitativa frente al modelo base en la que se observa que el adaptador genera continuaciones con referencias historicas (por ejemplo, "Nigeria gained independence on 1 October 1960") frente a respuestas incoherentes del base, aunque con artefactos de corpus como encabezados de capitulo y numeros de pagina.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 para el modelo base de 0,5B, mas el adaptador LoRA (de pocos megabytes); en cuantizacion de 4 bits puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM o TGI tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU modernas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-History-of-Nigeria-CPT | 0,5B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1,5B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Adaptadores de dominio comparables sobre modelos pequenos | Variable | Variable | Variable | No disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente instruido: al no usar plantilla de chat, las preguntas directas producen continuaciones de estilo documental en lugar de respuestas concisas.
- Riesgo alto de alucinacion: puede inventar fechas, figuras politicas y eventos historicos; no debe usarse como referencia autoritativa sin verificacion.
- Artefactos de corpus: tiende a repetir encabezados de capitulo, numeros de pagina y fragmentos de los documentos fuente.
- Sesgos desconocidos: la model card no documenta sesgos especificos del corpus de historia de Nigeria.
- Limitacion de idioma: solo se declara ingles; el rendimiento en otros idiomas no esta evaluado.
- Limitacion de contexto: la longitud de contexto no se especifica y el corpus de entrenamiento es pequeno (unas 1.500 muestras), lo que limita la generalizacion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no esta disenado para produccion sin una fase posterior de SFT y validacion.
- Tamano reducido: con 0,5B de parametros, la capacidad de razonamiento y la fidelidad factual son limitadas en comparacion con modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyber-Maphian/Qwen2.5-0.5B-History-of-Nigeria-CPT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Cyber-Maphian/History_of_Nigeria
- Perfil del autor: https://huggingface.co/Cyber-Maphian
