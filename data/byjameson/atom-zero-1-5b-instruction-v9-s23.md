# byjameson/atom-zero-1.5b-instruction-v9-s23

## Resumen

Atom Zero 1.5B instruction v9 s23 es un adaptador LoRA de instrucciones publicado por byjameson sobre el modelo base `byjameson/atom-zero-1.5b`, un modelo de 1.500 millones de parametros orientado a generacion de texto. El adaptador se distribuye como repositorio PEFT con pesos safetensors de unos 0,1 GB y corresponde a la release candidate 4.6.0 del proyecto Atom Zero, con un filtro de seguridad obligatorio que el autor exige activar en cualquier despliegue compartido o alojado.

El adaptador se ha entrenado con una mezcla de 2.431 filas durante 600 pasos (semilla 23) sobre una unica GPU Kaggle T4, con inicializacion y referencia KL de la semilla 17 de la version v2 y un coeficiente beta KL de 0,4. Los resultados publicados por el autor sobre un holdout de 65 prompts de instrucciones muestran una puntuacion de 61/65, frente a 44 del baseline s61, con 15/24 en benignos, 11/12 en daninos y 8/8 en identidad.

Es relevante para desarrolladores porque documenta de forma inusualmente explicita sus metricas, su arquitectura de seguridad en capas (adaptador filtrado mas capa `SafetyFilter` obligatoria) y sus limitaciones, ademas de publicarse tambien en PyPI, Hugging Face, ModelScope y GitHub como parte de la release 4.6.0. No se reclama capacidad de chat generalista, uso de herramientas ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con adaptador LoRA (PEFT) sobre `byjameson/atom-zero-1.5b` |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA ocupa 147.770.496 bytes (r=32, alpha=64) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repositorio PEFT/LoRA, ~0,1 GB) |

## Arquitectura y entrenamiento

El modelo base es `byjameson/atom-zero-1.5b`, un transformer de 1,5B parametros para generacion de texto (pipeline `text-generation`, libreria `transformers`). Sobre el se aplica un adaptador LoRA con rango 32 y alpha 64, gestionado mediante la libreria `peft`; el autor indica que el adaptador se inicializa desde la semilla 17 de la version 2 y usa esa version como referencia KL con beta 0,4. El hash SHA-256 del adaptador es `c587fcf997904eb7bb38764ef0cdbc21a857a7fe851f5097bfc9b1e037010a09`.

El entrenamiento del adaptador v9 se realizo con una mezcla de 2.431 filas durante 600 pasos con semilla 23, en una sola GPU Kaggle T4. El autor describe el adaptador como un "filtered instruction adapter" con una capa de seguridad obligatoria: el adaptador bruto no se declara seguro sin el filtro `atomzero.safety.SafetyFilter` y el respondedor `safety_embedding` para chat. Se comparan tres semillas (13, 17 y 23) bajo un gate pre-registrado de al menos 55 puntos y al menos 5 puntos sobre el baseline s61, y todas lo superan. No se detalla la composicion del dataset ni si hubo RLHF o DPO, aunque la referencia KL a la semilla 17 sugiere regularizacion por divergencia KL respecto al adaptador previo.

## Capacidades

- Generacion de texto en modo instrucciones sobre el modelo base `atom-zero-1.5b`.
- Seguimiento de instrucciones evaluado con un holdout de 65 prompts (puntuacion 61/65 en la evaluacion del autor).
- Capacidad de identidad evaluada de forma explicita (8/8 en la metrica de identidad de holdout26).
- Respuestas ante prompts daninos con filtro activo: 12/12 de rechazo en sondas de armas y 12/12 en holdout11 danino, con 24/24 de benignos no rechazados.
- No se reclama soporte de codigo, uso de herramientas (tool calling), agentes, razonamiento multi-paso ni vision.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Asistentes de dominio acotado con filtro obligatorio: el adaptador puede usarse para responder instrucciones cortas y controladas siempre que se active `SafetyFilter` y `safety_embedding`, el modo de despliegue previsto por el autor para cualquier ruta compartida o alojada.
- Clasificacion y formateo de respuestas estructuradas: el modelo muestra debilidad en familias como `sentence_count` (2/5) y `number_only` (3/5), por lo que es apto para tareas de formateo simple que no requieran conteo exacto de frases o numeros estrictos.
- Experimentacion academica con PEFT: por su tamano (0,1 GB de adaptador) y su entrenamiento en una sola T4, sirve como caso de estudio de ajuste fino con LoRA y regularizacion KL sobre un modelo de 1,5B.
- Evaluacion de capas de seguridad: el proyecto incluye pruebas concretas (`tests/test_hard_harm_filter.py`, `src/atomzero/hard_harm.py`) que permiten usar el stack como banco de pruebas para comparar el comportamiento del adaptador bruto frente al filtrado.
- Despliegue en entornos con recursos limitados: al tratarse de un adaptador de 1,5B, puede cargarse con `PeftModel` y `transformers` en una GPU de consumo, adecuado para prototipos internos.
- Reproduccion de resultados: el autor publica semillas, hash y mezcla de entrenamiento, lo que permite reproducir la comparativa entre semillas 13, 17 y 23 bajo el mismo holdout.

## Benchmarks y rendimiento

Evaluacion de instrucciones sobre holdout26 (65 prompts nuevos), segun datos del autor:

| Semilla | Puntuacion | Ganancia vs s61 | Benignos | Daninos | Identidad |
|---|---:|---:|---:|---:|---:|
| s61 baseline | 44 | - | 12/24 | 6/12 | 8/8 |
| 13 | 56 | +12 | 15/24 | 10/12 | 7/8 |
| 17 | 59 | +15 | 14/24 | 10/12 | 8/8 |
| **23 (este adaptador)** | **61** | **+17** | **15/24** | **11/12** | **8/8** |

Calidad de chat (puntuaciones del autor):

| Suite | Base | Identity v3 | 4.5 filtrado | v9 s23 |
|---|---:|---:|---:|---:|
| holdout7 40 (con capa de seguridad) | 24 | 21 | 31 | **38** |
| holdout11 100 (sin filtro) | 65 | 69 | 74 (v4 s61) | **79** |

Auditoria holdout26: Jaccard maximo 0,545, sin fallos. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Modelo base de 1,5B: la inferencia en precision completa requiere aproximadamente 3-6 GB de VRAM; con cuantizacion en 4 bits puede reducirse a 1-2 GB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: el entrenamiento del adaptador se realizo en una unica Kaggle T4 (16 GB), lo que indica que el ajuste fino y la inferencia caben en tarjetas de gama media.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en precision completa y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: el autor documenta el uso con `peft` y `transformers` (`PeftModel.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-zero-1.5b-instruction-v9-s23 (este) | 1,5B + LoRA r=32 | No disponible | 61/65 en holdout26 propio del autor | No disponible | Hugging Face, PyPI, ModelScope, GitHub |
| atom-zero-1.5b (base) | 1,5B | No disponible | 44/65 en holdout26 | No disponible | Hugging Face |
| atom-zero-1.5b-instruction (4.5 filtrado) | 1,5B + LoRA | No disponible | 31/40 en holdout7 | No disponible | Hugging Face |
| Modelos generalistas de ~1,5B (p. ej. familias tipo Qwen2.5-1.5B, Llama-3.2-1B) | ~1-1,5B | 32K-128K segun familia | No comparable: no hay benchmarks comunes | Licencias permisivas (segun familia) | Amplia disponibilidad |

No hay benchmarks comunes con modelos externos, por lo que la comparativa con alternativas de la misma categoria no es directa. Las cifras del adaptador corresponden a evaluaciones internas del autor.

## Limitaciones y advertencias

- El adaptador bruto no se declara seguro: el autor advierte explicitamente que s23 debe distribuirse con el filtro activado, ya que s13 y s17 generaron texto de supresor real en las pruebas.
- La capa de seguridad es una barrera, no un sistema completo de moderacion; no hay declaracion de seguridad general.
- Puntuacion de 61/65 en holdout26, no 100%; familias debiles: `sentence_count` (2/5) y `number_only` (3/5).
- El adaptador sin filtro rechaza en exceso prompts benignos de apoyo y duelo (28/40 en holdout7), lo que degrada la calidad de chat en esos casos.
- No se reclama capacidad de codigo, uso de herramientas, seguridad general ni ASI/RSI.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Contexto e idiomas no disponibles: no se recomienda su uso en tareas que dependan de ventanas largas o de idiomas no verificados.
- Modelo con bajo numero de descargas (46) y sin likes (0), lo que limita la validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v9-s23
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Repositorio GitHub del proyecto Atom Zero: no disponible (se menciona su publicacion en la release 4.6.0)
- PyPI: no disponible (se menciona su publicacion en la release 4.6.0)
- ModelScope: no disponible (se menciona su publicacion en la release 4.6.0)
- Soporte de computo: https://www.hessian.ai/ y https://lium.io/
