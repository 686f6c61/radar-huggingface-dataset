# Jxc518/FrankLM-V1-25M

## Resumen

FrankLM-V1-25M es un modelo de lenguaje de tipo transformer decoder-only de 25,7 millones de parametros, entrenado desde cero en PyTorch por Jingru (Frank) Chen como proyecto independiente de ingenieria de modelos fundacionales. El modelo emplea una arquitectura propia con RoPE, RMSNorm, SwiGLU y weight tying, y un tokenizador BPE con un vocabulario de solo 1.024 tokens. Su ventana de contexto es de 128 tokens.

El modelo se entrena exclusivamente sobre TinyStories (400.000 historias, 5 epocas, 145.255 actualizaciones del optimizador en una NVIDIA T4), lo que lo orienta a la generacion de cuentos infantiles sinteticos en ingles y no a tareas generales de asistente. Su relevancia es principalmente didactica y de investigacion: documenta de forma completa el pipeline de entrenamiento, la recuperacion de checkpoints, la inferencia en CPU y una comparacion de escalado frente a FrankLM-V1-10M, que reduce la perplejidad de validacion en un 18,03 %.

No es un modelo para produccion ni para uso general: no esta instruido y su contexto de 128 tokens limita severamente cualquier aplicacion conversacional o de razonamiento. Su interes reside en la trazabilidad experimental y en servir de referencia para entender el escalado de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 25.696.768 (25,70 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32; checkpoint de 98,05 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint PyTorch personalizado (no interfaz AutoModelForCausalLM) |

Otras especificaciones de arquitectura: 6 capas decoder, dimension oculta 512, 8 cabezas de atencion, dimension por cabeza 64, dimension FFN 2.048, vocabulario 1.024, RoPE, RMSNorm, SwiGLU, weight tying activado, precision de entrenamiento FP32.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con dimension oculta de 512 y 8 cabezas de atencion (64 dimensiones por cabeza). Usa RoPE como codificacion posicional, RMSNorm para normalizacion, SwiGLU en la red feed-forward (dimension interna 2.048) y weight tying entre la capa de embedding y la de salida. El tokenizador es BPE con un vocabulario muy reducido de 1.024 tokens, lo que es coherente con el corpus de TinyStories.

El entrenamiento se realizo desde cero sobre 400.000 historias de TinyStories con 1.000 historias de validacion congeladas, durante 5 epocas, con batch size 32, optimizador AdamW y un total de 145.255 actualizaciones del optimizador (594.949.985 objetivos acumulados) en una NVIDIA T4 en FP32. La perdida de validacion evoluciona de 1,4736 en la epoca 1 a 1,2620 en la epoca 5, con perplejidad final de 3,5324. No se documenta RLHF, DPO ni ajuste por instrucciones.

El autor incluye un experimento de escalado conjunto modelo-datos frente a FrankLM-V1-10M (10,16 M de parametros, 100.000 historias): la perplejidad de validacion baja de 4,3093 a 3,5324 (-18,03 %). El propio autor advierte que capacidad y datos aumentaron a la vez y que el experimento no aisla sus efectos individuales. Tambien se documenta una validacion independiente en CPU con 2.112 muestras y 270.295 objetivos, con diferencia absoluta de perdida de 1,246e-07 respecto a GPU y verificacion de carga estricta de pesos, weight tying e integridad del checkpoint.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a historias infantiles sinteticas al estilo TinyStories.
- Continuacion de prompts cortos (por ejemplo, "Once upon a time,") con texto narrativo sencillo.
- Inferencia determinista en CPU con reproductibilidad verificada (tres pruebas de generacion greedy y replay determinista superadas en Windows CPU).
- Recuperacion de checkpoint y carga estricta de pesos con verificacion de weight tying.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento, vision, audio ni capacidades de agente.
- No esta instruido: no sigue instrucciones ni mantiene conversaciones multi-turno.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Docencia y aprendizaje de ingenieria de modelos fundacionales: el repositorio documenta tokenizacion BPE, implementacion del transformer, entrenamiento en GPU, recuperacion de checkpoints e inferencia en CPU, por lo que sirve como material de estudio reproducible para quien quiera entender el ciclo completo de entrenamiento de un LM desde cero.
- Generacion de cuentos infantiles sinteticos en ingles: con prompts como "Once upon a time," produce narraciones cortas coherentes con el estilo de TinyStories, util como generador de datos sinteticos de baja complejidad linguistica.
- Experimentos de escalado modelo-datos: la comparacion documentada con FrankLM-V1-10M permite reproducir y ampliar estudios de scaling en modelos de decenas de millones de parametros sobre un corpus controlado.
- Validacion de pipelines de inferencia en CPU: el modelo, con checkpoint de 98,05 MiB en FP32 y verificacion de discrepancia de perdida de 1,246e-07 entre GPU y CPU, es adecuado para probar flujos de carga de pesos, determinismo y reproductibilidad en entornos sin GPU.
- Pruebas de tokenizadores de vocabulario reducido: el tokenizador BPE de 1.024 tokens permite estudiar el efecto de vocabularios pequenos en la calidad de generacion y en la longitud efectiva de las secuencias.
- Referencia base para fine-tuning experimental: al ser un modelo pequeno y completamente documentado, puede servir como punto de partida para experimentos de ajuste en tareas de generacion de texto muy acotadas, siempre que se respete la limitacion de 128 tokens de contexto.
- Evaluacion de tecnicas de cuantizacion en modelos diminutos: aunque el autor no publica pesos cuantizados, el checkpoint FP32 de 98,05 MiB es un candidato manejable para probar cuantizacion a 8 y 4 bits en entornos de investigacion.

## Benchmarks y rendimiento

Los datos publicados son de perdida y perplejidad de validacion, no de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | FrankLM-V1-10M | FrankLM-V1-25M |
|---|---:|---:|
| Parametros | 10,16 M | 25,70 M |
| Historias de entrenamiento | 100.000 | 400.000 |
| Perdida de validacion | 1,4608 | 1,2620 |
| Perplejidad de validacion | 4,3093 | 3,5324 |

Evolucion por epocas de FrankLM-V1-25M:

| Epoca | Actualizaciones | Perdida de entrenamiento | Perdida de validacion | Perplejidad |
|---:|---:|---:|---:|---:|
| 1 | 29.051 | 1,8073 | 1,4736 | 4,3651 |
| 2 | 58.102 | 1,4039 | 1,3898 | 4,0140 |
| 3 | 87.153 | 1,3254 | 1,3319 | 3,7883 |
| 4 | 116.204 | 1,2521 | 1,2817 | 3,6029 |
| 5 | 145.255 | 1,1865 | 1,2620 | 3,5324 |

Validacion independiente en CPU: 2.112 muestras, 270.295 objetivos validos, perdida GPU 1,26198960, perdida CPU 1,26198948, diferencia absoluta 1,246e-07, tiempo de ejecucion en CPU 73,66 segundos.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP32 ocupa 98,05 MiB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en la practica, incluyendo buffers de activaciones para contexto de 128 tokens).
- GPU recomendadas: cualquier GPU NVIDIA consumer o profesional; el entrenamiento se realizo en una NVIDIA T4. Para inferencia no se requiere GPU: el autor valida el modelo en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el modelo usa modulos PyTorch personalizados y no la interfaz AutoModelForCausalLM, por lo que no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama sin adaptacion. El despliegue documentado es mediante scripts propios de Python 3.12 (`07_inference/FrankLM_25M_V1_09B02_model_recovery.py` y `07_inference/FrankLM_25M_V1_09D01_text_generation.py`).
- Latencia y throughput estimados: la validacion completa en CPU sobre 2.112 muestras y 270.295 objetivos tarda 73,66 segundos; no se publican cifras de latencia por token ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corpus | Perplejidad de validacion | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| FrankLM-V1-25M | 25,70 M | 128 | TinyStories (400K historias) | 3,5324 | no disponible | Hugging Face (Jxc518) |
| FrankLM-V1-10M | 10,16 M | no disponible | TinyStories (100K historias) | 4,3093 | no disponible | Referenciado en la model card del autor |
| Otros modelos TinyStories | no disponible | no disponible | TinyStories | no disponible | no disponible | no disponible |

La unica comparativa documentada por el autor es frente a FrankLM-V1-10M, que comparte tokenizador y conjunto de validacion congelado. No se dispone de datos comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de lenguaje pequeno entrenado unicamente sobre TinyStories; no es un asistente de proposito general.
- No esta instruido ni ajustado por preferencias: no sigue instrucciones ni mantiene conversaciones.
- Contexto muy limitado de 128 tokens, insuficiente para la mayoria de tareas practicas.
- El texto generado puede contener repeticiones e inconsistencias logicas; las tres pruebas de generacion greedy alcanzaron el limite de 150 tokens sin producir el token EOS.
- La perplejidad de validacion no demuestra capacidad de razonamiento general.
- Se comprobo el solapamiento exacto en validacion, pero no se realizo deteccion de casi-duplicados.
- Los arrays de validacion no se incluyen en el paquete de publicacion.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El modelo no es compatible con AutoModelForCausalLM ni con los runners estandar (vLLM, llama.cpp, Ollama, TGI) sin adaptacion.
- El experimento de escalado no aisla los efectos de capacidad y datos, ya que ambos aumentaron simultaneamente.
- Vocabulario de solo 1.024 tokens, lo que limita la cobertura lexica y la eficiencia en secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jxc518/FrankLM-V1-25M
- Autor: Jingru (Frank) Chen (chen.jingru@gmail.com)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
