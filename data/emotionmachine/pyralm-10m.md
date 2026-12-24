# EmotionMachine/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal (decoder-only) en ingles de 9.987.600 parametros, desarrollado por EmotionMachine y entrenado desde cero. Emplea una arquitectura Transformer personalizada de 18 capas con FFN de tipo piramide decreciente (SwiGLU), atencion con GQA y un tokenizador BPE propio de 5.120 tokens. Su ventana de contexto es de 512 tokens.

El modelo se enmarca en la familia PyraLM, orientada a modelos de lenguaje pequenos (SLM) por debajo de 10M de parametros, y esta verificado oficialmente en el Open SLM Leaderboard (puesto 5 de 111 en la categoria sub-10M, con indice II de 9.59) y en BETU (puesto 2 en su categoria, con puntuacion global de 22.55). Su relevancia radica en servir como referencia reproducible de entrenamiento from scratch a escala minima, con arquitectura y pipeline propios, y con licencia MIT que permite uso comercial sin restricciones.

Al tratarse de un modelo de 10M de parametros y 512 tokens de contexto, su utilidad practica se limita a experimentacion academica, prototipado de arquitecturas y tareas muy acotadas; no es apto para aplicaciones de produccion con requisitos de razonamiento o conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 18 capas, FFN piramidal decreciente SwiGLU (PyraLMForCausalLM) |
| Parametros totales | 9.987.600 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers, custom_code) |

Datos adicionales de arquitectura: hidden size (d_model) de 256; atencion GQA con 8 cabezas de consulta, 2 cabezas KV y head_dim de 32; RoPE con theta 10000; QK-Norm por cabeza; puerta de salida por cabeza (headwise output gate); ventana local de 16 en la capa 0; FFN piramidal con dimensiones [624x5, 408x5, 312x4, 232x4]; normalizacion Peri-LN (RMSNorm) y convoluciones causales depthwise Canon-A/C (kernel 4, enmascaradas por documento). Tokenizador BPE propio de 5.120 tokens (bos_token = null, pad = 0, eos = 1). Checkpoint unico de entrenamiento sin promediado (no merging, soup, SWA ni EMA). SHA-256 de pesos: 457f89e1606e066b70e9e0f4724a4a588c17a041acc3839da0334f2eed923fa2.

## Arquitectura y entrenamiento

PyraLM-10M es un Transformer causal de 18 capas con una asignacion piramidal decreciente en las capas FFN SwiGLU, sustituyendo el esquema uniforme habitual (12 capas con 721 de dimension) por una progresion de [624x5, 408x5, 312x4, 232x4]. La atencion incorpora GQA, RoPE, QK-Norm por cabeza y una puerta de salida por cabeza, ademas de una ventana local de 16 tokens en la primera capa. Para mezcla local utiliza convoluciones causales depthwise (Canon-A/C, kernel 4) enmascaradas por documento, y la normalizacion es Peri-LN con RMSNorm.

El codigo de atencion, Peri-LN y Canon se adapta del modelo Ethoric-10M (licencia MIT), mientras que PyraLM-10M introduce la asignacion piramidal de FFN, un tokenizador BPE propio de 5.120 vocabulario y un pipeline independiente de preentrenamiento de 20B tokens mas postentrenamiento sin benchmarks, entrenado completamente desde cero. No se especifican detalles sobre composicion del dataset ni sobre tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles.
- Razonamiento basico y multiple choice de baja complejidad (resultados verificados de 24,15 a 58,32 en tareas estandar de 0-shot).
- Aritmetica elemental (57,90 en ArithMark-3.0; 30,06 en ArithMark-4).
- Sin soporte de tool calling o function calling documentado.
- Sin capacidades de vision ni audio.
- Multilingue limitado al ingles.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Experimentacion academica en arquitecturas SLM: el modelo sirve como base reproducible para comparar asignaciones piramidales de FFN frente a esquemas uniformes, al estar entrenado from scratch con codigo publico.
- Prototipado de tokenizadores: permite estudiar el efecto de un vocabulario BPE de 5.120 tokens en la eficiencia y calidad de modelos sub-10M.
- Benchmarking de infraestructura de inferencia: con 9,99M de parametros es util para validar pipelines de despliegue (transformers, llama.cpp) y comparar latencias antes de escalar a modelos mayores.
- Generacion de texto acotada y sin produccion: puede emplearse en demos o pruebas de concepto para completar textos cortos en ingles con contexto reducido.
- Evaluacion de alineacion en modelos minimos: el pipeline de postentrenamiento sin benchmarks permite estudiar como el postentrenamiento afecta a un SLM de 10M sin contaminacion de evaluacion.
- Docencia e investigacion de entrenamiento from scratch: con 20B tokens de preentrenamiento documentados, es un caso de estudio para entender el coste computacional y los limites de un modelo de 10M.

## Benchmarks y rendimiento

Resultados declarados por el autor y verificados oficialmente en el Open SLM Leaderboard (2026-12-05); todos en 0-shot con metrica acc_norm:

| Benchmark | Resultado | Fuente |
|---|---|---|
| HellaSwag (validation) | 28,44 | Open SLM Leaderboard (oficial, 2026-12-05) |
| ARC-Easy (test) | 40,36 | Open SLM Leaderboard (oficial, 2026-12-05) |
| ARC-Challenge (test) | 24,15 | Open SLM Leaderboard (oficial, 2026-12-05) |
| PIQA (validation) | 58,32 | Open SLM Leaderboard (oficial, 2026-12-05) |
| ArithMark-3.0 (test) | 57,90 | Open SLM Leaderboard (oficial, 2026-12-05) |
| ArithMark-4 (evaluacion held-out oficial) | 30,06 | Open SLM Leaderboard (oficial, 2026-12-05) |

Puntuacion compuesta: Open SLM II 9,59 (puesto 5 de 111 en la categoria sub-10M); BETU Overall 22,55 (puesto 2 en la categoria sub-10M). No hay resultados publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 40 MB de pesos, mas el overhead del contexto (512 tokens); margen minimo de 1-2 GB en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe en CPU con holgura.
- Cabida en GPU consumer: si, en cualquier tarjeta consumer (RTX 4090, RTX 3060, GTX 1650, incluso iGPU moderna) y en CPU.
- Opciones de despliegue: transformers con trust_remote_code (custom_code/transformers), y previsiblemente llama.cpp u Ollama mediante conversion a GGUF, aunque no hay informacion disponible sobre cuantizaciones o soporte verificado en esos formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Open SLM II | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 35,64 | MIT | Hugging Face, ModelScope |
| PyraLM-10M-v2 | 9,97M | 1.024 | 12,03 | 27,21 | MIT | Hugging Face, ModelScope |
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | MIT | Hugging Face, ModelScope |
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | MIT | Hugging Face, ModelScope |

Frente a sus hermanos de familia, PyraLM-10M queda por debajo de PyraLM-10M-v2 (mismo tamano pero mayor contexto y mejor puntuacion) y por debajo de PyraLM-50M, mientras que supera a PyraLM-3M. El modelo base de su arquitectura, Ethoric-10M, no tiene datos comparativos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano extremadamente reducido (9,99M de parametros): muy limitado para razonamiento, conocimiento del mundo y generacion fiable en tareas abiertas.
- Riesgo alto de alucinacion y de generaciones incoherentes fuera de tareas muy simples.
- Contexto de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo soporta ingles; no debe usarse en castellano ni en otros idiomas.
- Sin soporte documentado de tool calling, agentes ni function calling.
- El modelo se distribuye como checkpoint unico sin promediado, sin garantias de estabilizacion para uso en produccion.
- La licencia MIT permite uso comercial, pero el codigo y los pesos proceden de una arquitectura adaptada de Ethoric-10M (MIT), por lo que conviene mantener la atribucion correspondiente.
- Los resultados de BETU pueden variar segun la cohorte del leaderboard.
- No hay datos de sesgos, toxicidad o evaluacion de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M
- Coleccion PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- ModelScope PyraLM-10M: https://modelscope.cn/models/Lazyshu/PyraLM-10M
- Ethoric-10M (atribucion de arquitectura): https://huggingface.co/techdotus/Ethoric-10M
