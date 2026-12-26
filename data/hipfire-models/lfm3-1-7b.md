# hipfire-models/LFM3-1.7B

## Resumen

LFM3-1.7B es la version cuantizada del modelo LFM3-1.7B de Liquid AI, distribuida por el usuario hipfire-models en un formato propietario denominado HFQM (concretamente con codec MQ4P). Se trata de un artefacto derivado, no de una publicacion oficial de Liquid AI: el autor ha convertido los pesos BF16 originales a un unico fichero de 1.078.765.440 bytes con cuantizacion simetrica de 4 bits por grupo. El modelo resuelve el problema de desplegar un modelo de texto de 1.700 millones de parametros en GPUs AMD de gama media con soporte de shaders wave32, reduciendo el peso del repositorio a aproximadamente 1,1 GB.

La relevancia de esta ficha es limitada pero concreta para el ecosistema open source: introduce un formato de cuantizacion alternativo a GGUF o safetensors, con recetas reproducibles sin datos de calibracion (round-to-nearest sin imatrix, GPTQ ni AWQ), util para investigadores que trabajan con hardware AMD ROCm y quieran evaluar el compromiso calidad-tamano. La arquitectura subyacente es la del modelo LFM3 original (no disponible en detalle en la informacion proporcionada), y la licencia es la LFM Open License v1.0, que incluye un limite para uso comercial en su seccion 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herencia de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.700 millones (segun el nombre del modelo) |
| Parametros activos | no aplica (modelo denso, 153 matrices cuantizadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MQ4P simetrico (qt44) para 153 matrices; Q8 para embeddings ligados y 13 filtros depthwise; F16 para 119 normas |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (con limite de uso comercial, seccion 5) |
| Formato de pesos | HFQM / MQ4P (no es GGUF ni safetensors); arch 26, text-only |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base; solo indica que se trata de un modelo denso con 153 matrices de proyeccion cuantizadas. La receta de cuantizacion es reproduccible y muy simple: se aplico round-to-nearest sin datos de calibracion, sin imatrix, sin Hessian, sin GPTQ y sin AWQ. Cada matriz de 153 usa transformada FWHT-256 y codec MQ4G256V2 (qt44), donde cada mitad de 128 pesos comparte un factor de escala FP16 y un cero igual a menos ocho veces la escala. Los embeddings ligados y los 13 filtros depthwise se cuantizan a Q8, y las 119 normas se mantienen en F16.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion de datos ni si el modelo original empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del modelo base. El fichero incluye el tokenizer y la plantilla de chat, por lo que el despliegue es autocontenido dentro del runtime hipfire.

## Capacidades

- Generacion de texto autoregresiva en modo greedy o con temperatura configurable (la receta de ejemplo usa `--temp 0`).
- Respuestas coherentes en preguntas factuales cortas (por ejemplo, capitales de pais), segun la validacion del autor.
- Capacidad de razonamiento explicativo en breve (el autor cita una explicacion coherente de por que flota el hielo).
- Incluye tokenizer y plantilla de chat en el propio fichero del modelo.
- No se documentan capacidades de tool calling, function calling ni agentes.
- No se documenta capacidad multilingue concreta.
- No se documentan capacidades de vision, audio ni modo thinking persistente (la model card advierte de la aparicion del marcador de cierre de las etiquetas think incluso con el razonamiento desactivado).

## Casos de uso

- Evaluacion de cuantizacion en hardware AMD ROCm: medir la perdida de perplejidad entre el formatos BF16 original y MQ4P en un mismo corpus (WikiText-2 u otro) para calibrar el impacto del codec qt44 en modelos de 1,7B. Adecuado porque la model card publica el metodo exacto de medicion y las cifras de referencia (14,86 frente a 13,49).
- Inferencia local en GPUs de gama media con wave32: ejecutar generacion de texto en tarjetas AMD con el runtime hipfire, cargando un unico fichero de 1,1 GB sin tener que compilar ni convertir pesos. Adecuado por el formato autocontenido.
- Prototipado de aplicaciones de chat con plantilla integrada: el fichero ya incluye la plantilla de chat, por lo que se puede servir un endpoint de conversacion sin gestionar ficheros externos de tokenizer. Adecuado para entornos de investigacion y pruebas.
- Generacion de preguntas factuales controladas en pipelines de evaluacion: gracias al modo greedy deterministico (temperatura 0), se pueden repetir ejecuciones para construir conjuntos de pruebas de fidelity de cuantizacion. Adecuado por la reproducibilidad del modo de muestreo.
- Estudio comparativo de formatos propietarios frente a GGUF y safetensors: usar el fichero MQ4P como muestra para comparar overhead de decodificacion, huella en disco y calidad frente a una cuantizacion Q8 equivalente del mismo modelo base. Adecuado porque la receta y los hash SHA256 estan documentados.
- Integracion en entornos de CI para validar que un runtime hipfire de nueva version carga correctamente ficheros arch 26 (text only) y genera texto coherente en una pregunta corta. Adecuado porque el fichero es pequeno (1,1 GB) y la validacion minima esta definida en la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica documentada es de perplejidad interna sobre un subconjunto pequeno de WikiText-2:

| Metrica | Modelo | Resultado |
|---|---|---|
| Perplejidad WikiText-2 (primeros 512 tokens, scored 503 tokens tras warmup) | LFM3-1.7B MQ4P | 14,86 |
| Perplejidad WikiText-2 (mismo protocolo) | LFM3-1.7B convertido a Q8 | 13,49 |
| Degradacion relativa | MQ4P frente a Q8 | +10,2 % |

El propio autor advierte que la muestra es demasiado pequenia para medir calidad en contexto largo.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 1.078.765.440 bytes (aprox. 1,0 GiB) en disco. Con buffers de activacion, KV cache y contexto moderado cabria en GPUs consumer con 4-6 GB o mas, aunque la cifra exacta no esta documentada.
- GPU recomendadas: cualquier GPU AMD con soporte wave32 y ROCm; el autor valida en gfx1151 (Strix Halo / familia RDNA 3.5). No se documenta soporte en A100, H100 ni RTX 4090 de NVIDIA.
- Compatibilidad con consumer: el fichero cabe en tarjetas de gama media; se reporta que MI50 (gfx906) rechaza la primera proyeccion qt44 al cargar.
- Opciones de despliegue: exclusivamente runtime hipfire, con build que soporte LFM3 MQ4P (PR 1475 en warpfront/hipfire). Comando de ejemplo: `hipfire run ./lfm3-1.7b.mq4p --temp 0 'What is the capital of France?'`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hipfire-models/LFM3-1.7B (esta ficha) | 1,7B (nominal) | no disponible | HFQM / MQ4P | LFM Open License v1.0 (limite comercial) | Hugging Face, runtime hipfire |
| LiquidAI/LFM3-1.7B | 1,7B (nominal) | no disponible | safetensors BF16 | LFM Open License v1.0 (limite comercial) | Hugging Face, oficial |
| Cuantizacion Q8 del mismo modelo | 1,7B | no disponible | no disponible | LFM Open License v1.0 | conversion propia, perplejidad 13,49 en WikiText-2 (muestra) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad documentada: la perplejidad aumenta un 10,2 % respecto a una conversion Q8 del mismo modelo, medida en una muestra muy pequena.
- Fuga de etiquetas de razonamiento: la model card advierte de que el marcador de cierre de las etiquetas think puede aparecer en la salida incluso con el modo de razonamiento desactivado (el autor observa `Paris` seguido del marcador en una pregunta de capitales). Esto puede romper parsers de salida en produccion.
- Metadatos inconsistentes: el daemon puede reportar el nombre de familia `qwen3` a pesar de que la cabecera del fichero indique arch 26.
- Compatibilidad de hardware restringida: se reporta fallo al cargar la primera proyeccion qt44 en MI50 (gfx906); el author indica usar GPUs wave32.
- Formato no estandar: no es GGUF ni safetensors, por lo que no se puede usar con las herramientas habituales del ecosistema (llama.cpp, vLLM, Ollama, TGI).
- Licencia: LFM Open License v1.0 con limite de uso comercial en la seccion 5. Antes de cualquier despliegue comercial deben revisarse las condiciones exactas de esa seccion.
- Contexto largo: no se ha medido la calidad en contextos largos; el autor la califica como no evaluada.
- Sesgos y alucinaciones: no se han publicado analisis especificos, pero se hereda el comportamiento del modelo base, del cual no se ofrece informacion en este repositorio.
- Sin datos de idiomas: se desconoce si el modelo tiene rendimiento adecuado en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hipfire-models/LFM3-1.7B
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision concreta de los pesos fuente: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f72dfe953f534820b0cbbbff63b003fd2d43ced5
- Runtime hipfire: https://github.com/warpfront/hipfire
- PR de soporte LFM3 MQ4P: https://github.com/warpfront/hipfire/pull/1475
- Commit del cuantizador: https://github.com/warpfront/hipfire/commit/8842756ceea48659e4c74bf5cefb0031acdedfbf
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio del modelo
