# KhaoticMind/llama-khaos-0.1-br

## Resumen

llama-khaos-0.1-br es un modelo de lenguaje causal de ~100M de parámetros (100.685.568 exactos) desarrollado por KhaoticMind, entrenado desde cero de forma nativa en portugués de Brasil (pt-BR) y ajustado mediante SFT para instrucciones y chat. El proyecto se presenta como educativo y experimental: todo el pipeline, desde el preentrenamiento hasta la generación de los ficheros GGUF, se ejecutó localmente en una única GPU RTX 5060 Ti de 16 GB, con documentación didáctica y código reproducible en GitHub.

Utiliza la arquitectura LlamaForCausalLM estándar (14 capas, hidden_size 768, GQA 12/4, SwiGLU, RoPE, RMSNorm) con un vocabulario BPE propio de 16.384 tokens y una longitud máxima de contexto de 1.024 tokens. El preentrenamiento consumió aproximadamente 2,0B de tokens abiertos en portugués, y el ajuste SFT se realizó sobre 100.000 conversaciones balanceadas de tipo general, resumen y reescritura.

Es relevante como referencia de entrenamiento desde cero y ajuste SFT completo para una lengua distinta del inglés con recursos muy limitados, pero no está orientado a producción: la propia model card advierte errores factuales, falta de capacidad de razonamiento complejo y conversaciones limitadas a un turno. Se publica bajo licencia MIT con pesos en safetensors y ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only): 14 capas, hidden_size 768, GQA 12/4, SwiGLU 2048, RoPE, RMSNorm |
| Parametros totales | 100.685.568 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_seq_len) |
| Tipos de cuantizacion | F16 y Q8_0 en formato GGUF; pesos en safetensors sin cuantizar |
| Idiomas soportados | Portugues, con foco en portugues de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |
| Vocabulario | BPE de 16.384 tokens |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM de forma estándar: 14 capas transformer, dimensión oculta de 768, atención con grouped-query attention de 12 cabezas de consulta y 4 de clave/valor, MLP SwiGLU con dimensión intermedia de 2.048, RoPE para posición y RMSNorm. El vocabulario es un BPE propio entrenado para pt-BR de 16.384 tokens. La ventana de contexto está fijada en 1.024 tokens.

El preentrenamiento (modelo base, publicado en KhaoticMind/llama-khaos-0.1-br-base) se hizo sobre aproximadamente 2,0B de tokens abiertos en portugués procedentes de Polygl0t/gigaverbo-v2 (subconjunto edu_high) y wikimedia/wikipedia (dump 20231101.pt), durante 12 h 41 m en una RTX 5060 Ti, alcanzando val_loss 2,8681, val_ppl 17,6 y 0,976 bits/byte. El ajuste SFT utilizó 100.000 conversaciones de Polygl0t/gigaverbo-v2-sft (revisión e58832a5e1c1a14dc3bad844c29ab38cc2d782f3) filtradas por instruct_int_score >= 4 y longitud <= 1.024 tokens: 70.000 de tipo general, 20.000 de resumen y 10.000 de reescritura. Se entrenó 2 épocas (6.126 pasos, max_lr 5e-5, máscara -100 en los prompts y length bucketing) durante 45 m 34 s, hasta val_loss 1,7737. No se indica en la información disponible el uso de RLHF, DPO u otras técnicas de alineación preferencial. El modelo incluye una plantilla de chat (`chat_template`) integrada y un token de fin `<|end|>`.

## Capacidades

- Generación de texto en portugués de Brasil con fluidez narrativa básica.
- Seguimiento de instrucciones cortas ajustadas con SFT: explicaciones educativas, resúmenes y reescrituras de texto.
- Plantilla de chat integrada en el tokenizer para el formato user/assistant con mensaje de sistema.
- Inferencia local en CPU mediante llama.cpp y GGUF (medido en ~357 tok/s con Q8_0 en un Ryzen 7 5700X).
- Capacidades multilingues limitadas al portugués; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido con etiquetas think.
- Conversaciones de turno único: los subconjuntos SFT son diálogos user → assistant sin historial multi-turno.

## Casos de uso

- Formación práctica de un pipeline completo de LLM: sirve como ejemplo reproducible desde cero (preentrenamiento, SFT, cuantización GGUF y despliegue) con código y documentación en GitHub, ejecutable en una sola GPU de gama de consumo.
- Generación de resúmenes breves en portugués: el 20% del SFT es de tipo resummarization y el modelo está entrenado para condensar documentos de hasta 1.024 tokens, adecuado para tareas simples de resumen de párrafos.
- Reescritura estilística de textos cortos en pt-BR: el 10% del SFT es de reescritura, útil para parafrasear frases o ajustar el registro de párrafos individuales.
- Asistente educativo de preguntas y respuestas cortas en portugués: el SFT de tipo general (70% del dataset) y el vocabulario nativo en pt-BR permiten explicaciones introductorias sobre temas concretos, siempre con revisión humana por el riesgo de alucinación.
- Experimentación en entornos sin recursos de GPU: los GGUF de 102 MiB (Q8_0) y 192,65 MiB (F16) permiten probar el modelo en CPU a ~357 tok/s, adecuado para pruebas unitarias de despliegue con llama.cpp, Ollama o TGI en el caso de transformers.
- Investigación sobre tokenización y entrenamiento de vocabularios planificados para portugués: el vocabulario BPE de 16.384 tokens entrenado específicamente para pt-BR sirve como base de comparación en estudios de eficiencia de tokenización y de coste de entrenamiento desde cero en lenguas no inglesas.
- Evaluación de metodología de benchmarking: el proyecto publica una evaluación ENEM 0-shot con cuatro métricas, incluida acc_pmi para eliminar el sesgo de longitud de las opciones; útil como estudio de caso de evaluación justa en exámenes de opción múltiple.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ENEM Challenge 0-shot (1.431 preguntas de opción múltiple, 5 opciones). Se incluyen cuatro métricas: acc, acc_norm, acc_pmi (sin sesgo de longitud de las alternativas, que en el ENEM son correctas en un 33,96% de los casos cuando son la más larga) y acc_letter (A..E).

| Modelo | acc | acc_norm | acc_pmi | acc_letter |
|---|---|---|---|---|
| Azar (5 opciones) | 20,00% | 20,00% | 20,00% | 20,00% |
| llama-khaos-0.1-br-base | 25,51% | 28,02% ± 1,19% | 23,83% ± 1,13% | 17,68% ± 1,01% |
| llama-khaos-0.1-br (SFT) | 23,69% | 26,55% ± 1,17% | 23,48% ± 1,12% | 19,43% ± 1,05% |

Rendimiento de inferencia publicado: ~357 tok/s en CPU Ryzen 7 5700X con el GGUF Q8_0. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16/FP16 (~200 MB de pesos) y ~110 MB en Q8_0; en la práctica cabe con holgura en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: entrenamiento original realizado íntegramente en una RTX 5060 Ti (16 GB); para inferencia es suficiente una GPU de consumo modesto (por ejemplo RTX 3060, RTX 4060 o superiores), y en la documentación no se indican GPU de datacenter concretas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con más de 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: transformers (con chat template integrada), llama.cpp/llama-cli (GGUF F16 y Q8_0 incluidos), text-generation-inference (tag TGI y endpoints_compatible), y cualquier runtime compatible con GGUF como Ollama.
- Rendimiento y latencia: ~357 tok/s en CPU Ryzen 7 5700X con Q8_0; no se indica throughput ni latencia en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento ENEM acc_pmi | Disponibilidad |
|---|---|---|---|---|---|---|
| llama-khaos-0.1-br (SFT) | 100.685.568 | 1.024 | pt-BR | MIT | 23,48% ± 1,12% | Hugging Face, GGUF, GitHub |
| llama-khaos-0.1-br-base | 100.685.568 | 1.024 | pt-BR | MIT | 23,83% ± 1,13% | Hugging Face |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre otros modelos de la misma categoría (LLM de ~100M entrenados desde cero en portugués), por lo que no se puede establecer una comparativa con cifras externas.

## Limitaciones y advertencias

- Escala de ~100M de parámetros: proyecto didáctico y experimental; comete errores factuales y no está pensado para razonamiento complejo ni para uso en producción.
- Riesgo de alucinación alto: los datos de la evaluación ENEM muestran que la precisión real (acc_pmi, sin sesgo de longitud) apenas supera el azar (23,48% frente a 20,00%), lo que refuerza la advertencia de fiabilidad.
- Turno único: los subconjuntos SFT son diálogos user → assistant sin historial; en conversaciones multi-turno se recomienda limpiar el contexto entre temas. El chat template existe, pero el entrenamiento SFT no cubrió multi-turno.
- Ventana de contexto muy corta: 1.024 tokens, insuficiente para documentos largos, historial conversacional extenso o tareas de recuperación sobre contexto.
- Idiomas: solo portugués (pt-BR); no hay soporte documentado para otros idiomas.
- Licencia MIT: permite uso comercial y modificación con atribución; aun así, el autor indica explícitamente que no es apto para producción.
- Sesgos: no se documentan sesgos concretos en la información disponible, aunque provenir de Wikipedia y un dataset educativo introduce el sesgo de sus fuentes.
- Ficheros cuantizados: solo se ofrecen GGUF F16 y Q8_0; la pérdida de calidad de Q8_0 en un modelo tan pequeño no está evaluada en benchmarks publicados.

## Enlaces

- Hugging Face del modelo SFT: https://huggingface.co/KhaoticMind/llama-khaos-0.1-br
- Modelo base (preentrenamiento puro): https://huggingface.co/KhaoticMind/llama-khaos-0.1-br-base
- Repositorio de código, documentación didáctica (docs/00..31) y reproducibilidad: https://github.com/KhaoticMind/llama-khaos-0.1-br
- Dataset de preentrenamiento: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset de SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-sft
- Dataset de Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
