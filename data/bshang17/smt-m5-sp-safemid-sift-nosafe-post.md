# bshang17/smt-m5-sp-safemid-sift-nosafe-post

## Resumen

`smt-m5-sp-safemid-sift-nosafe-post` es un modelo de lenguaje de tipo chat derivado de `wcs2024/smt-sp-safemid-sift` (revision `0d72e608`), publicado por el usuario `bshang17` en Hugging Face. Se trata de un artefacto de investigacion del experimento M5, cuyo objetivo es estudiar el origen de los comportamientos de seguridad en modelos post-entrenados: el modelo fue sometido a un epoch de post-entrenamiento sobre UltraChat (625.028 ejemplos) utilizando el dataset `wcs2024/smt-post-nosafety`, en el que se han eliminado WildGuardMix y WildJailbreak respecto al conjunto habitual de post-entrenamiento.

El modelo se distribuye en un repositorio de 3,6 GB con pesos en `safetensors` (bf16) y utiliza los ficheros de tokenizer y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura de aproximadamente 1.700 millones de parametros, aunque el autor no lo declara explicitamente. Su relevancia es metodologica: al excluir deliberadamente los datos de seguridad, permite comparar el comportamiento del modelo frente a variantes entrenadas con datos de seguridad y analizar si la negativa a peticiones daninas emerge del post-entrenamiento o de otras fases.

No se trata de un modelo pensado para produccion: la propia model card lo describe como un artefacto de investigacion y advierte de que, al no haberse usado datos de seguridad, el modelo puede no rechazar peticiones daninas. No se han publicado idiomas soportados, licencia, benchmarks ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del tokenizer de SmolLM2-1.7B-Instruct; no declarada por el autor) |
| Parametros totales | No disponible de forma explicita (aproximadamente 1,7 mil millones, inferido del tokenizer y del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizaciones adicionales no declaradas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (bf16) en `final-hf/` |
| Repositorio | 3,6 GB; incluye `logs/train_log.jsonl` |
| Tokenizer | Ficheros de SmolLM2-1.7B-Instruct y plantilla de chat |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; unicamente indica que el modelo resultante utiliza los ficheros de tokenizer y la plantilla de chat de SmolLM2-1.7B-Instruct, lo que apunta a una familia de transformers decoder-only de ~1,7B parametros. El modelo parte de `wcs2024/smt-sp-safemid-sift` (revision `0d72e608`) y se post-entrena durante un epoch sobre UltraChat filtrado: 625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`, que corresponde al conjunto habitual de post-entrenamiento con WildGuardMix y WildJailbreak eliminados.

El procedimiento de entrenamiento esta detallado en la model card: precision fp32 con autocast bf16, optimizador AdamW (beta1 0,9, beta2 0,999), learning rate 2e-5 con 3% de warmup y decaimiento coseno hasta 0, weight decay 0, gradient clipping 1,0, batch global de 56 y semilla 42. El repositorio incluye el log de entrenamiento en `logs/train_log.jsonl`. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, gracias a la plantilla de chat de SmolLM2-1.7B-Instruct.
- Razonamiento y respuesta a instrucciones genericas adquiridos mediante post-entrenamiento sobre UltraChat (625.028 ejemplos).
- Capacidad multilingue: no disponible (el autor no declara idiomas; UltraChat es predominantemente en ingles).
- Tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Modo de razonamiento explicito (etiquetas think): no disponible (no declarado).
- Vision, audio u otras modalidades: no disponibles.
- Comportamiento de seguridad: deliberadamente ausente en el post-entrenamiento; el modelo puede no rechazar peticiones daninas.

## Casos de uso

- Estudio del origen de la seguridad en LLM: comparar este modelo con variantes entrenadas con WildGuardMix y WildJailbreak para aislar el efecto de los datos de seguridad en la tasa de rechazo de peticiones daninas.
- Investigacion de alineamiento y red teaming: servir como linea base "sin seguridad" en evaluaciones de jailbreak y analisis de mecanismos de negativa.
- Analisis de la contribucion de UltraChat al comportamiento conversacional: al ser un post-entrenamiento de un solo epoch sobre un dataset controlado, permite medir la deriva de estilo y capacidades respecto al modelo base `wcs2024/smt-sp-safemid-sift`.
- Reproducibilidad de experimentos: los hiperparametros completos (lr, warmup, batch, semilla, clipping) y el log de entrenamiento permiten replicar el entrenamiento en entornos de investigacion con GPU de gama media.
- Evaluacion de taxonomias de dano: usar el modelo como sujeto de pruebas en pipelines de clasificacion de respuestas daninas, midiendo falsos negativos frente a modelos alineados.
- Docencia y formacion en seguridad de IA: ilustrar de forma practica como el post-entrenamiento sin datos de seguridad afecta a las politicas de rechazo, con un modelo de ~1,7B ejecutable en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en bf16 para un modelo de ~1,7B parametros (2 bytes por parametro), mas overhead de contexto y activaciones; no confirmado por el autor.
- En cuantizacion de 8 bits: alrededor de 1,7-2 GB; en 4 bits: alrededor de 1-1,2 GB (estimaciones basadas en el tamano, no declaradas).
- GPU recomendadas: no disponibles; por tamano, el modelo es ejecutable en GPU consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en GPUs de datacenter (A100, H100) sin necesidad de paralelismo.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en bf16/fp16, y en GPUs con 2 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: no declaradas por el autor; al ser un transformer estandar con pesos safetensors y tokenizer de SmolLM2, seria compatible con frameworks como transformers, vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF (no verificado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smt-m5-sp-safemid-sift-nosafe-post` | ~1,7B (inferido) | No disponible | No disponible | No disponible | Hugging Face (repo publico, 0 descargas) |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion publica del modelo) | No disponible en esta ficha | Apache 2.0 (segun documentacion publica) | Hugging Face |
| `wcs2024/smt-sp-safemid-sift` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa con SmolLM2-1.7B-Instruct se incluye porque el modelo reutiliza su tokenizer y plantilla de chat, pero no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. No se dispone de informacion sobre otros modelos de la misma serie de experimentos (M1-M4) en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia deliberada de datos de seguridad en el post-entrenamiento: el modelo puede no rechazar peticiones daninas; no debe desplegarse en entornos de produccion orientados al publico.
- Es un artefacto de investigacion, segun la propia model card; su uso previsto es el estudio academico del origen de la seguridad.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribucion; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Idiomas soportados no declarados; el dataset de post-entrenamiento (UltraChat) es predominantemente en ingles, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto no disponible; no se puede garantizar el manejo de conversaciones largas.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados.
- Sesgos conocidos: no disponibles; al derivar de UltraChat sin filtrado de seguridad, puede reproducir sesgos presentes en datos conversacionales web.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El modelo base `wcs2024/smt-sp-safemid-sift` tampoco tiene licencia ni especificaciones declaradas en la informacion disponible, lo que anade incertidumbre sobre los terminos de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bshang17/smt-m5-sp-safemid-sift-nosafe-post
- Modelo base citado en la model card: `wcs2024/smt-sp-safemid-sift` (revision `0d72e608`), sin URL directa proporcionada
- Dataset citado en la model card: `wcs2024/smt-post-nosafety`, sin URL directa proporcionada
- Tokenizer de referencia: SmolLM2-1.7B-Instruct (Hugging Face), sin URL directa proporcionada
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
