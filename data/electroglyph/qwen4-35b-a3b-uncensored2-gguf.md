# electroglyph/Qwen4-35B-A3B-uncensored2-GGUF

## Resumen

Qwen4-35B-A3B-uncensored2-GGUF es una distribucion en formato GGUF del modelo electroglyph/Qwen4-35B-A3B-uncensored2, un fine-tune sin censura ("uncensored") de la familia Qwen4 en su variante 35B-A3B, es decir, un modelo Mixture of Experts (MoE) con 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion "A3B"). El autor de esta publicacion es el usuario electroglyph, que actua como cuantizador del modelo base del mismo nombre, no como desarrollador original de la arquitectura.

El modelo resuelve el problema de desplegar un LLM MoE de gran tamano en hardware modesto mediante cuantizaciones de baja precision (IQ4_NL, IQ4_XS, Q3_K_XL, Q4_K_XL) generadas con las recetas de cuantizacion por tensor e importance matrix de Unsloth. La particularidad tecnica mas relevante es que los pesos publicados contienen unicamente el backbone linguistico: la inferencia requiere una tabla "engram" separada, un componente adicional que debe descargarse de forma independiente y cargarse con `--ple` en llama.cpp.

Es relevante ahora porque demuestra un patron de empaquetado poco habitual (backbone + engram en ficheros separados) y porque la etiqueta "uncensored" implica un ajuste que relaja los filtros de rechazo del modelo original. La licencia declarada es Apache 2.0, aunque la ficha no aporta informacion sobre el dataset de entrenamiento ni sobre los benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`), con backbone linguistico y tabla engram separada |
| Parametros totales | 35.037.607.040 (35,04 B) |
| Parametros activos | ~3 B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q4_K_XL (recetas Unsloth por tensor + imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere tabla engram externa en GGUF |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts de tipo transformer, identificado por el tag `qwen4_moe` y por la nomenclatura 35B-A3B: 35.037.607.040 parametros totales con aproximadamente 3.000 millones activos por token. La model card no detalla el numero de expertos, el ratio de activacion, la funcion de routing ni el esquema de atencion; estos datos no estan disponibles en la informacion proporcionada.

El rasgo arquitectonico mas destacable es la separacion entre el backbone linguistico (los ficheros GGUF publicados en este repositorio) y una tabla "engram" que debe descargarse aparte, en este ejemplo desde el directorio `engram` del repositorio unsloth/Qwen4-35B-A3B-GGUF. La carga se realiza con `llama-server` y el flag `--ple`, lo que sugiere un mecanismo de memoria o parametros adicionales ligados a la inferencia (probablemente "parametric language extensions" o similar) que no forman parte de los pesos principales. No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineacion. El ajuste "uncensored" del modelo base sugiere una fase de fine-tuning orientada a eliminar rechazos, pero no se documenta su metodologia.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y respuesta multi-turno, presumiblemente heredados del modelo Qwen4 base.
- Capacidad de ejecucion en llama.cpp con soporte de endpoints compatibles (tag `endpoints_compatible`).
- Fine-tune sin censura: se espera una reduccion de las negativas a peticiones que el modelo original rechazaria, aunque no se documenta el alcance exacto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso del backbone lo suficiente para cargarlo en GPUs con 24 GB o menos, aunque el requisito de la tabla engram anade un fichero adicional que debe gestionarse en el pipeline de arranque.
- Experimentacion con modelos MoE sin censura: util para investigadores que estudian el comportamiento de modelos con filtros de rechazo relajados en tareas de analisis de texto sensible, siempre que se respeten las politicas de uso.
- Servicio conversacional autoalojado: `llama-server` expone una API compatible con endpoints, lo que permite integrar el modelo en aplicaciones de chat internas sin depender de proveedores externos.
- Prototipado de pipelines con llama.cpp: la combinacion de backbone cuantizado y engram Q8_0 permite probar la arquitectura Qwen4 MoE en entornos donde no se dispone de GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: al publicarse cuatro niveles (IQ4_NL, IQ4_XS, Q3_K_XL, Q4_K_XL), es posible medir el impacto de la precision en la calidad de salida sobre el mismo modelo base.
- Fine-tuning posterior sobre el backbone: al estar en GGUF y con licencia Apache 2.0, sirve como punto de partida para experimentos de adaptacion, aunque la separacion del engram complica el flujo de entrenamiento.
- Analisis de contenido sin restricciones de rechazo: para tareas de moderacion, red teaming o investigacion de seguridad donde se necesita que el modelo no se niegue a generar contenido sensible bajo supervision controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Como referencia, un backbone MoE de 35 B en cuantizacion de 4 bits ronda los 18-20 GB, y en 3 bits alrededor de 14-16 GB; a ello hay que sumar la tabla engram (en el ejemplo, Q8_0) y el contexto KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) o una A100/H100 serian candidatas para las cuantizaciones de 4 bits, pero no se confirma.
- GPU de consumo: probablemente cabe en tarjetas de 24 GB con las cuantizaciones IQ4 y Q3, siempre que el engram y el contexto quepan en el margen restante; no confirmado por el autor.
- Opciones de despliegue: llama.cpp / llama-server con soporte de Qwen4 y flag `--ple` (requisito explicito de la model card). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored2-GGUF (este) | 35,04 B | ~3 B | no disponible | Apache 2.0 | GGUF + engram |
| Qwen4-35B-A3B-GGUF (Unsloth, referencia del engram) | 35,04 B | ~3 B | no disponible | no disponible en esta ficha | GGUF |
| Modelos MoE de ~30-40 B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de contexto para establecer una comparacion cuantitativa con alternativas. La unica comparacion fiable es con el repositorio de Unsloth del que se toma la tabla engram, que comparte arquitectura y parametros pero del que no se detallan condiciones de licencia ni benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" implica que el modelo puede generar contenido que los modelos alineados rechazarian; es responsabilidad del desplegador aplicar moderacion externa si el caso de uso lo requiere.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es un riesgo inherente a los LLM de esta familia.
- La inferencia no funciona con un unico fichero: es obligatorio descargar una tabla engram compatible y usar una build de llama.cpp con soporte de Qwen4 y `--ple`. Un emparejamiento incorrecto entre backbone y engram puede producir fallos o salidas degeneradas.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar el comportamiento en espanol o en contextos largos.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero el modelo base y el engram provienen de repositorios de terceros cuyas condiciones no se detallan en esta ficha; conviene verificar la licencia del modelo base original y de la tabla engram antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de validacion independiente.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- El tamano del repo (83,9 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario para evitar consumo de disco innecesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored2-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored2
- Directorio de tablas engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Repositorio de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
