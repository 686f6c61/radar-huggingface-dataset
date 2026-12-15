# IvmeLabs/Ivme4-Kirpi-Base

## Resumen

Ivme4-Kirpi-Base es un modelo de lenguaje de tipo base, con 2.986.495 parametros, desarrollado por IvmeLabs como el miembro mas pequeno de la familia Ivme4 (tier Kirpi, para modelos de 3M de parametros o menos). Internamente se denomino Conversate-P-v2 y es el primer modelo construido sobre la arquitectura propietaria X1, sobre la que tambien se ha construido el modelo insignia Ivme4-Koyot. Su objetivo declarado es responder a una pregunta concreta: cual es el mejor modelo posible por debajo de 3M de parametros.

La arquitectura X1 es un transformer decoder-only con recurrencia en profundidad: 6 bloques unicos, de los cuales los bloques 2 a 5 se reaplican dos veces adicionales con pesos compartidos, lo que da 14 aplicaciones de bloque por token con solo 6 bloques de parametros. Emplea atencion completa con QK-Norm, XSA (Exclusive Self-Attention), RoPE parcial, tablas de memoria de n-gramas hasheadas, tokenizer Qwen3 reducido a 4.096 tokens y destilacion de logits. Se entreno con 25.000 millones de tokens (unas 8.400 veces el numero de parametros).

Es relevante como referencia tecnica de eficiencia extrema en parametros: muestra que tecnicas como el looping de bloques, las tablas de n-gramas y un vocabulario muy reducido permiten obtener gramatica inglesa razonable con menos de 3M de parametros. No es un modelo para uso en produccion como asistente: es un modelo base que continua texto y no mantiene coherencia semantica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X1: transformer decoder-only con recurrencia en profundidad (6 bloques unicos, 14 aplicaciones de bloque por token) |
| Parametros totales | 2.986.495 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

Datos adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Dimension oculta | 192 |
| FFN | ReLU², factor 2.25 (432) |
| Cabezas de atencion | 6, atencion completa, head_dim 32 |
| Variante de atencion | QK-Norm con ganancia de query aprendible por cabeza + XSA en todas las capas |
| Codificacion posicional | RoPE parcial (16 de 32 dimensiones, theta = 10.000); la mitad no rotatoria de cada key se desplaza una posicion atras |
| Extras | Gate de salida sigmoide por cabeza, value residual, smear del token anterior en el embedding |
| Memoria de n-gramas | Tablas de embedding hasheadas de 2-gramas y 3-gramas (4.608 buckets cada una), inyectadas antes del bloque 1 |
| Vocabulario | 4.096 tokens (BPE byte-level de Qwen3, podado) |
| Normalizacion | RMSNorm (pre-norm) |
| Embeddings | Entrada y salida compartidas (tied) |
| Optimizador | Muon (segun tags del repositorio) |

## Arquitectura y entrenamiento

X1 es un transformer decoder-only con recurrencia en profundidad. En lugar de anadir capas, que a este tamano consumen una parte grande del presupuesto de parametros, los bloques intermedios (2 a 5) se ejecutan tres veces en total con los mismos pesos, de modo que el modelo realiza 14 aplicaciones de bloque por token pero solo paga por 6 bloques de parametros. La atencion usa QK-Norm con una ganancia de query aprendible por cabeza para evitar que queries y keys crezcan durante el entrenamiento largo, y XSA (Exclusive Self-Attention, arXiv:2603.09078) en todas las capas, que hace que cada token se fije en sus vecinos en lugar de en si mismo. La codificacion posicional es RoPE parcial: solo 16 de las 32 dimensiones rotan, y la mitad no rotatoria de cada key se desplaza una posicion hacia atras. Se anaden un gate de salida sigmoide por cabeza, una conexion de value residual y un smear del token anterior en el embedding.

El tokenizer es el BPE byte-level de Qwen3 podado a 4.096 tokens: los 256 tokens de byte, el token de fin de texto y los tokens mas frecuentes de Qwen en FineWeb. Los tokens descartados se reconstruyen deshaciendo sus merges BPE, de modo que cada token de Kirpi sigue siendo un token real de Qwen3, lo que facilita la destilacion. Los digitos se tokenizan uno a uno. Ademas, antes del bloque 1 se inyectan tablas de embedding hasheadas de 2-gramas y 3-gramas (4.608 buckets cada una) que dan al modelo memoria barata para frases cortas frecuentes sin gastar pesos del transformer.

El entrenamiento se realizo sobre 25.000 millones de tokens (aproximadamente 8.400 tokens por parametro) con destilacion de conocimiento y destilacion de logits. Los datasets listados son FineWeb-Edu, DCLM baseline 1.0, FineMath, OpenMathInstruct-2, orca-math-word-problems-200k y PleIAs/SYNTH. Todas las decisiones de arquitectura, optimizador (Muon), tokenizer y destilacion se seleccionaron mediante ablaciones. La model card no detalla si hubo RLHF o DPO; al ser un modelo base, no se espera un ajuste de alineacion.

## Capacidades

- Generacion de texto en ingles como modelo base: continua texto, no responde instrucciones ni mantiene un rol de asistente.
- Gramatica inglesa razonable para su tamano, con repeticion y deriva de tema frecuentes.
- Modelado de lenguaje y puntuacion gramatical (BLiMP) superiores a los del modelo previo P-v1 con menos parametros.
- Memoria de frases cortas frecuentes mediante tablas de n-gramas hasheadas.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Contexto maximo de 1.024 tokens.

## Casos de uso

- Investigacion sobre eficiencia en parametros: sirve como banco de pruebas reproducible para estudiar el efecto del looping de bloques, las tablas de n-gramas y el vocabulario reducido en modelos de menos de 3M de parametros.
- Destilacion y entrenamiento de modelos pequenos: al compartir tokens con Qwen3 y publicar los scripts de evaluacion, es util como punto de partida o como alumno en experimentos de destilacion de logits.
- Evaluacion de pipelines de lm-evaluation-harness: el repositorio incluye `eval.sh` y `code/lm_eval_x1.py`, por lo que sirve para validar configuraciones de evaluacion zero-shot en modelos diminutos.
- Pruebas de infraestructura de inferencia: con menos de 3M de parametros cabe en cualquier dispositivo, incluidos CPU y microcontroladores, lo que permite validar despliegues con transformers o runtimes ligeros antes de escalar a modelos mayores.
- Generacion de texto de bajo coste en entornos embebidos: para completar plantillas o continuar fragmentos muy cortos en ingles donde el requisito es minimo consumo de memoria y no la calidad semantica.
- Estudio de tokenizacion: el tokenizer podado a 4.096 tokens con digitos atomicos es un caso practico para analizar el compromiso entre tamano de vocabulario, cobertura y calidad en modelos tiny.
- Referencia historica de la familia Ivme4: documenta el origen de la arquitectura X1 sobre la que se construyo Ivme4-Koyot, util para comparar evoluciones dentro de la misma familia.

## Benchmarks y rendimiento

Todos los resultados son zero-shot. HellaSwag, ARC y PIQA se ejecutaron con lm-evaluation-harness (backend de Hugging Face) sobre este repositorio (`eval.sh`). ArithMark-3 se ejecuto con su script oficial. WikiText-2 y BLiMP se midieron con tareas de lm-eval sobre el checkpoint de entrenamiento (`code/lm_eval_x1.py`), que produce los mismos logits que esta exportacion.

| Benchmark | Kirpi (2.99M) | P-v1 (3.23M) |
|---|---|---|
| WikiText-2 byte perplexity (menor es mejor) | 2.5472 | 2.6116 |
| BLiMP (mayor es mejor) | 71.32 | 70.33 |
| ARC-Easy (acc) | 33.42 | 35.35 |
| ARC-Easy (acc_norm) | 32.11 | 32.03 |
| ARC-Challenge (acc_norm) | 22.18 | 21.16 |
| HellaSwag (acc_norm) | 27.63 | 26.23 |
| PIQA (acc_norm) | 53.65 | 54.57 |
| ArithMark-3 (acc_norm) | 30.40 | No disponible |

El autor indica que las diferencias de aproximadamente un punto en HellaSwag, ARC-Challenge, PIQA y ARC-Easy estan dentro de un error estandar, por lo que no deben interpretarse como mejoras o degradaciones significativas. Las mejoras en WikiText-2 y BLiMP si se presentan como consistentes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en fp32 para los pesos (2.986.495 parametros), mas el coste de las tablas de n-gramas y del contexto de 1.024 tokens; en la practica cabe en cualquier GPU, CPU o dispositivo embebido.
- GPU recomendadas: no se requieren GPU dedicadas; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU consumer y en la mayoria de CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el repositorio usa `custom_code` y la arquitectura `ivme_x1`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera soporte especifico en esos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivme4-Kirpi-Base | 2.99M | 1.024 tokens | WikiText-2 byte ppl 2.5472; BLiMP 71.32; HellaSwag 27.63 | Apache 2.0 | Hugging Face (transformers, custom_code) |
| P-v1 (modelo previo de IvmeLabs) | 3.23M | No disponible | WikiText-2 byte ppl 2.6116; BLiMP 70.33; HellaSwag 26.23 | No disponible | No disponible |
| Ivme4-Koyot | No disponible | No disponible | No disponible | No disponible | Modelo insignia de la familia Ivme4; construido sobre la arquitectura X1 de Kirpi |

No se dispone de datos de benchmarks de otros modelos de menos de 3M de parametros en la informacion proporcionada, por lo que la comparativa se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- Es un modelo base: continua texto en lugar de responder instrucciones; no debe usarse como asistente conversacional.
- Calidad semantica muy limitada: el autor documenta repeticion y deriva de tema; el ejemplo de la model card muestra texto fluido pero sin coherencia de significado.
- Ventana de contexto de solo 1.024 tokens, insuficiente para tareas que requieran contexto largo.
- Solo soporta ingles.
- Riesgo alto de alucinacion y de afirmaciones incorrectas, inherente a un modelo de este tamano sin alineacion.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre FineWeb-Edu, DCLM, FineMath, OpenMathInstruct-2, orca-math y SYNTH, hereda los sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de copyright y licencia), pero la calidad del modelo limita su viabilidad en produccion.
- Requiere `trust_remote_code=True` y una arquitectura personalizada (`ivme_x1`), lo que puede complicar la integracion con runtimes de inferencia estandar.
- El repositorio tiene un tamano de 0.0 GB y muy pocas descargas (2) y likes (3) en el momento de la consulta; el soporte de la comunidad es minimo.
- No se documentan cuantizaciones oficiales ni resultados de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/IvmeLabs/Ivme4-Kirpi-Base
- Paper XSA (Exclusive Self-Attention): arXiv:2603.09078
- Paper adicional citado en los tags: arXiv:2602.21545
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset PleIAs/SYNTH: https://huggingface.co/datasets/PleIAs/SYNTH
