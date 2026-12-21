# Lazyshu/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal en ingles de 9.987.600 parametros (por debajo de la barrera de los 10M) desarrollado por el usuario Lazyshu y entrenado desde cero. Emplea una arquitectura decoder-only de tipo Transformer con 18 capas y un esquema de FFN piramidal decreciente (pyramid-tapered), junto con un tokenizador BPE propio de solo 5.120 entradas. Su ventana de contexto es de 512 tokens y la licencia es MIT.

El modelo esta pensado como una pieza de investigacion dentro del ecosistema de SLM (small language models) y aparece listado en el Open SLM Leaderboard, donde ocupa la posicion numero 5 en la categoria de menos de 10M de parametros con un indice agregado de 9.59. Su relevancia practica no reside en la calidad conversacional, sino en servir como banco de pruebas reproducible de arquitecturas personalizadas, tokenizadores compactos y pipelines de preentrenamiento de bajo coste.

La model card declara un pipeline de preentrenamiento de 20B tokens y una fase posterior de post-entrenamiento sin datos de benchmark, todo ejecutado de forma independiente. El checkpoint publicado es una unica instantanea de entrenamiento sin promediado (no merging, soup, SWA ni EMA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 18 capas con FFN piramidal decreciente (`PyraLMForCausalLM`) |
| Parametros totales | 9.987.600 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal de 18 capas con un tamano oculto (`d_model`) de 256. La atencion usa GQA con 8 cabezas de consulta y 2 cabezas KV (`head_dim = 32`), RoPE con `theta = 10000`, QK-Norm por cabeza y una puerta de salida (output gate) por cabeza. La capa 0 incorpora ademas una ventana de atencion local de 16 tokens. La asignacion de FFN SwiGLU sigue un patron piramidal decreciente `[624x5, 408x5, 312x4, 232x4]`, es decir, 18 capas cuyas dimensiones intermedias se reducen progresivamente desde 624 hasta 232.

Para la mezcla local y la normalizacion se emplean Peri-LN (RMSNorm) y convoluciones causales depthwise Canon-A/C con kernel de tamano 4, enmascaradas por documento. El tokenizador es un BPE propio de 5.120 entradas con `bos_token = null`, `pad = 0` y `eos = 1`. El codigo de atencion, Peri-LN y Canon esta adaptado de Ethoric-10M (licencia MIT); sobre esa base, PyraLM-10M introduce la asignacion piramidal de 18 capas (frente a 12 capas uniformes de 721), el tokenizador de 5.120 entradas y un pipeline independiente de preentrenamiento de 20B tokens mas post-entrenamiento sin datos de benchmark. No se especifica en la informacion disponible si hubo RLHF, DPO u otra tecnica de alineacion concreta.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 512 tokens.
- Razonamiento basico y respuesta a preguntas de sentido comun en formato de eleccion multiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmetica elemental evaluada en ArithMark-3.0 y ArithMark-4.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (`en`).
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Requiere `trust_remote_code` en transformers por usar codigo de arquitectura personalizado.

## Casos de uso

- Investigacion de arquitecturas SLM: el modelo sirve como referencia reproducible para estudiar el efecto de un FFN piramidal de 18 capas frente a un FFN uniforme de 12 capas, con pesos publicados y SHA-256 verificable.
- Experimentos de tokenizacion: su vocabulario BPE de 5.120 entradas permite analizar el compromiso entre tamano de vocabulario, longitud efectiva de secuencia y calidad en tareas de eleccion multiple.
- Validacion de pipelines de evaluacion: al estar listado en el Open SLM Leaderboard con resultados verificados, se puede usar para comprobar la coherencia de harness de evaluacion propios (HellaSwag, ARC, PIQA, ArithMark).
- Pruebas de despliegue en entornos muy restringidos: con menos de 10M de parametros cabe en CPU, microcontroladores de gama alta o navegador, util para validar infraestructura de inferencia antes de escalar a modelos mayores.
- Educacion y docencia: permite ilustrar de forma completa el ciclo de vida de un LLM (tokenizador, arquitectura, preentrenamiento de 20B tokens, post-entrenamiento y evaluacion) con un coste computacional minimo.
- Generacion de texto muy acotada en ingles: completado de plantillas, generacion de continuaciones cortas o tareas de clasificacion por perplejidad, siempre que la calidad exigida sea baja y el dominio este bien delimitado.
- Baseline para ablaciones: punto de partida cuantitativo (indice 9.59 en Open SLM, 22.55 en BETU) para comparar tecnicas de entrenamiento en la franja de menos de 10M de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (evaluacion 0-shot, `acc_norm`, verificacion oficial del Open SLM Leaderboard con fecha 2026-12-05). El campo `verified` figura como `false` en los metadatos.

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm 0-shot | 28.44 |
| ARC-Easy (test) | acc_norm 0-shot | 40.36 |
| ARC-Challenge (test) | acc_norm 0-shot | 24.15 |
| PIQA (validation) | acc_norm 0-shot | 58.32 |
| ArithMark-3.0 (test) | acc_norm 0-shot | 57.90 |
| ArithMark-4 (held-out oficial) | acc_norm 0-shot | 30.06 |

Puntuaciones agregadas declaradas en la model card: Open SLM indice 9.59 (posicion 5 en la categoria de menos de 10M de parametros) y BETU Overall 22.55 (posicion 2 en la misma categoria), comprobadas el 2026-12-20.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.987.600 parametros en fp32 el peso ocupa aproximadamente 40 MB, en fp16 unos 20 MB y en int8 unos 10 MB, mas la memoria de activaciones y KV cache para 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe tambien en CPU y en dispositivos de borde.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 4090, RTX 3060, integradas, etc.) y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada puede requerir portar el codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Open SLM indice | BETU Overall | Licencia |
|---|---|---|---|---|---|
| PyraLM-50M | 49.81M | 1.024 | 22.86 | 35.64 | MIT |
| PyraLM-10M-v2 | 9.97M | 1.024 | 12.03 | 27.21 | MIT |
| PyraLM-10M | 9.99M | 512 | 9.59 | 22.55 | MIT |
| PyraLM-3M | 2.97M | 1.024 | 7.54 | 14.59 | MIT |

Dentro de la propia familia PyraLM, PyraLM-10M-v2 supera a PyraLM-10M en ambos indices agregados (12.03 frente a 9.59 en Open SLM; 27.21 frente a 22.55 en BETU) y duplica la ventana de contexto (1.024 frente a 512 tokens) con practicamente el mismo numero de parametros. No se dispone en la informacion proporcionada de comparativas con modelos de otros autores en la franja de menos de 10M de parametros.

## Limitaciones y advertencias

- Modelo de menos de 10M de parametros: su calidad en tareas abiertas es muy baja; HellaSwag 28.44 y ARC-Challenge 24.15 estan proximos al azar en tareas de cuatro opciones.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o razonamiento encadenado.
- Entrenado unicamente en ingles; no hay soporte multilingue ni en castellano.
- Riesgo alto de alucinacion y de generar texto incoherente fuera de dominios muy acotados; no es apto para produccion sin validacion humana.
- No se documenta alineacion (RLHF/DPO) ni filtros de seguridad; puede reproducir sesgos presentes en los datos de preentrenamiento.
- El checkpoint es una instantanea unica sin promediado, lo que puede implicar mayor varianza en la calidad respecto a tecnicas como SWA o EMA.
- Requiere `trust_remote_code` por su arquitectura personalizada, lo que implica ejecutar codigo del autor en el entorno de inferencia; conviene auditar el codigo antes de usarlo.
- La licencia MIT permite uso comercial, pero la adaptacion de codigo de Ethoric-10M obliga a mantener el aviso de copyright correspondiente.
- Los resultados del model-index figuran con `verified: false` en los metadatos, aunque la fuente citada sea el Open SLM Leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M
- Coleccion PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1685
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- PyraLM-50M (Hugging Face): https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-50M (ModelScope): https://modelscope.cn/models/Lazyshu/PyraLM-50M
- PyraLM-10M-v2 (Hugging Face): https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M-v2 (ModelScope): https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- PyraLM-10M (Hugging Face, espejo citado en la model card): https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-10M (ModelScope): https://modelscope.cn/models/Lazyshu/PyraLM-10M
- PyraLM-3M (Hugging Face): https://huggingface.co/EmotionMachine/PyraLM-3M
- PyraLM-3M (ModelScope): https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Ethoric-10M (arquitectura base adaptada, MIT): https://huggingface.co/techdotus/Ethoric-10M
