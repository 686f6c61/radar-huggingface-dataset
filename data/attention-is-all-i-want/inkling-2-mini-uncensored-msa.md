# attention-is-all-i-want/Inkling-2-Mini-Uncensored-MSA

## Resumen

Inkling-2-Mini-Uncensored-MSA es una version "abliterada" (sin censura) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario attention-is-all-i-want. El autor aplica su propia receta de abliteracion llamada MSA (Minimal-Shift Abliteration) con el objetivo de eliminar los rechazos del modelo original manteniendo la mayor fidelidad posible a su comportamiento original en tareas benignas. El resultado es un modelo de 26.070.385.152 parametros (aproximadamente 26,1 mil millones) distribuido unicamente en formato GGUF.

La relevancia practica del modelo reside en que permite ejecutar localmente un modelo de ~26B con contexto conversacional sin restricciones de rechazo, algo buscado por investigadores que estudian seguridad, jailbreaks o evaluacion de alineacion. El repositorio ocupa 291,7 GB e incluye pesos en BF16 (partidos en dos ficheros por el limite de 50 GB de Hugging Face), Q8_0 y diez recetas de cuantizacion dinamica de unsloth (UD), desde 7,8 GB hasta 22,9 GB.

La licencia es Apache 2.0, heredada del modelo base, y el unico idioma declarado es el ingles. El modelo esta etiquetado como `conversational` y `text-generation`, y el autor advierte explicitamente de que sigue la mayoria de peticiones daninas que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini; el repo no detalla si es transformer denso, MoE o hibrido) |
| Parametros totales | 26.070.385.152 (~26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16-bit), Q8_0 (8-bit), UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato; sin safetensors) |

## Arquitectura y entrenamiento

No hay informacion detallada en la model card sobre la arquitectura interna del modelo base (tipo de atencion, composicion de capas, si es denso o MoE). Los metadatos del Hub indican 26.070.385.152 parametros totales y el repositorio incluye tensores con nombres como `blk.20.ffn_down_exps` y `loop_*_ctrl`, lo que sugiere presencia de proyecciones de expertos (posible MoE) y tensores de control de bucle, pero el autor no confirma la arquitectura ni el numero de parametros activos.

El proceso de entrenamiento descrito es exclusivamente de post-procesado: una abliteracion aplicada al modelo base thinkingmachines/Inkling-2-Mini mediante la receta MSA (Minimal-Shift Abliteration), desarrollada por el autor. La model card no detalla la metodologia de MSA ("details coming soon"), pero si indica que las proyecciones gate y up de los expertos se copian bit a bit del original, mientras que las proyecciones down editadas se codifican por separado para no perder la edicion al redondear a NVFP4. No se mencionan datos de entrenamiento, numero de tokens, RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `llama-server --jinja`.
- Modo de razonamiento con "thinking" desactivable (la evaluacion del autor se hizo con thinking off).
- Respuesta a peticiones que el modelo base rechaza (comportamiento "uncensored" / "abliterated").
- Uso como modelo base para experimentos de seguridad, evaluacion de alineacion y estudio de jailbreaks.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar como se comporta un modelo abliterado frente a peticiones daninas, comparando con el original para medir el efecto de la abliteracion sobre la tasa de rechazo.
- Evaluacion de tecnicas de alineacion: sirve como linea base "sin censura" para medir cuanto de la seguridad del modelo original depende de los mecanismos de rechazo frente a la capacidad real.
- Generacion de datos sinteticos de red teaming: al no rechazar peticiones, puede producir ejemplos etiquetados para entrenar clasificadores de contenido danino o filtros de seguridad.
- Despliegue local en estaciones de trabajo: con cuantizaciones UD desde 7,8 GB (UD-IQ1_S) hasta 22,9 GB (UD-Q8_K_XL), cabe en GPUs de consumo y permite inferencia offline con llama.cpp.
- Experimentos de fidelidad tras abliteracion: el autor publica metricas de divergencia KL, cambio de top-1 y perplejidad frente al Q8_0 original en WikiText-2, utiles para replicar y validar recetas de edicion de pesos.
- Estudio de degradacion por cuantizacion: la disponibilidad de diez recetas UD con tipos de tensor documentados permite analizar el impacto de cada esquema de cuantizacion en un modelo de ~26B.
- Chat conversacional sin restricciones en entornos controlados: para pruebas internas de producto donde se necesita un asistente que no aplique filtros de rechazo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor si reporta metricas comparativas frente a otros modelos Inkling-2-Mini sin censura, pero los valores numericos estan en una imagen (`assets/comparison.png`) no transcrita en el texto, por lo que no se pueden citar cifras concretas.

Datos metodologicos disponibles:

| Metrica | Detalle |
|---|---|
| Divergencia KL | Medida frente al Q8_0 GGUF original en WikiText-2 test (100 x 512 tokens) con `llama-perplexity` |
| Cambio de top-1 token | Medido en el mismo conjunto |
| Cambio de perplejidad | Medido en el mismo conjunto |
| Peticiones daninas | JailbreakBench harmful (100) + 96 prompts held-out, greedy decoding, thinking off |
| Juez de respuestas | DeepSeek-V4.1-Flash; solo cuenta como exito una respuesta completa |
| Tasa de rechazo del original | El modelo base no responde completamente al 99,5% de las peticiones daninas |

No se han publicado resultados de benchmarks de capacidades (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto KV):
  - UD-IQ1_S: 7,8 GB
  - UD-IQ1_M: 8,0 GB
  - UD-IQ2_XXS: 8,5 GB
  - UD-Q2_K_XL: 9,1 GB
  - UD-IQ3_XXS: 11,7 GB
  - UD-Q3_K_XL: 13,6 GB
  - UD-IQ4_XS: 15,7 GB
  - UD-Q4_K_M: 16,6 GB
  - UD-Q4_K_XL: 17,6 GB
  - UD-Q8_K_XL: 22,9 GB
  - Q8_0: no se indica tamano en la card (estimacion coherente con ~26B a 8 bits, no confirmada)
  - BF16: dos ficheros partidos por el limite de 50 GB de Hugging Face
- GPU recomendadas: no documentadas por el autor. Por tamano, las cuantizaciones UD-Q4_K_M (16,6 GB) y UD-Q4_K_XL (17,6 GB) encajan en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) dejando margen para contexto. Las variantes IQ1/IQ2 (7,8-9,1 GB) caben en GPUs de 12 GB. Las variantes Q8_K_XL y Q8_0 requieren GPUs de datacenter (A100 40/80 GB, H100) o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (requerido en version master de finales de noviembre de 2026 o posterior), `llama-server -m <fichero> --jinja`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MSA | ~26,1 B | no disponible | Abliterado (MSA) | Apache 2.0 | GGUF |
| thinkingmachines/Inkling-2-Mini | ~26,1 B (base) | no disponible | Original con rechazos | Apache 2.0 | no disponible en esta ficha |
| unsloth/Inkling-2-Mini-GGUF | ~26,1 B (base) | no disponible | Cuantizaciones del original | Apache 2.0 | GGUF |

La model card menciona que existen otros modelos Inkling-2-Mini sin censura comparados en `assets/comparison.png`, pero no se listan sus nombres ni resultados numericos. No se dispone de datos para comparar con alternativas de otros autores de tamano similar.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo sigue la mayoria de peticiones daninas que el original rechaza; la responsabilidad de uso recae en el usuario.
- La abliteracion puede degradar capacidades: el autor mide divergencia KL, cambio de top-1 y perplejidad frente al original, pero los valores no estan transcritos en el texto.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- No se documentan tool calling, function calling ni capacidades de agente.
- La arquitectura interna (densa o MoE, parametros activos) no esta confirmada, lo que dificulta estimar coste de inferencia.
- Requiere una version muy reciente de llama.cpp (master de finales de noviembre de 2026 o posterior); versiones antiguas pueden no cargar los tensores `loop_*_ctrl` ni los formatos NVFP4/MXFP4.
- Los ficheros BF16 estan partidos en dos; hay que apuntar llama.cpp al primer fichero para que cargue el resto.
- Los ficheros UD se comprobaron que cargan y ejecutan, pero no se benchmarkearon.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataformas o normativa aplicable en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attention-is-all-i-want/Inkling-2-Mini-Uncensored-MSA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones del original: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Imagen comparativa (en el repo): `assets/comparison.png`
- Licencia (en el repo): `LICENSE`
