# arzaan789/minicpm5-2b-base-gguf

## Resumen

`arzaan789/minicpm5-2b-base-gguf` es un repositorio de cuantizaciones en formato GGUF del modelo base `openbmb/MiniCPM5-2B-Base`, publicado por el usuario `arzaan789`. No se trata de un modelo entrenado desde cero ni de un fine-tune: segun la model card, la unica operacion realizada fue la conversion del modelo original a GGUF mediante el script `convert_hf_to_gguf.py` de llama.cpp y su posterior cuantizacion con `llama-quantize` sobre un Apple M2 de 8 GB de memoria unificada.

El modelo hereda ~2.517 millones de parametros totales (aproximadamente 2,5 mil millones) del MiniCPM5-2B-Base de OpenBMB, lo que lo situa en el rango de modelos pequenos orientados a inferencia local. Su relevancia practica reside en que permite ejecutar un modelo de 2B en hardware de consumo (Apple Silicon, CPU o GPU modesta) usando herramientas como Ollama o llama.cpp, con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en flujos de trabajo locales.

Al ser una conversion pura, las capacidades tecnicas y el rendimiento efectivo son las del modelo base; este repositorio aporta unicamente la distribucion en artefactos GGUF listos para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de openbmb/MiniCPM5-2B-Base) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con llama.cpp; niveles concretos no especificados en la informacion disponible (la model card cita `q4_k_m` en un ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `openbmb/MiniCPM5-2B-Base` (tipo de transformer, atencion, capas, cabeceras o composicion del dataset de preentrenamiento). Tampoco se ofrecen datos sobre tokens de entrenamiento, RLHF o DPO. El repositorio analizado es exclusivamente una conversion a GGUF realizada con `llama.cpp`, seguida de cuantizacion con `llama-quantize` en Apple Silicon.

La model card menciona que, en la serie de fine-tunes que produce el autor, se entrena con LoRA sobre un Apple M2 de 8 GB de memoria unificada y se fusionan los adaptadores en los pesos originales; sin embargo, aclara expresamente que este repositorio concreto no lleva fine-tuning y que los datos de entrenamiento de esa serie son pequenos, sinteticos y generados por plantilla. No se aportan innovaciones tecnicas propias mas alla del proceso de conversion y cuantizacion estandar de llama.cpp.

## Capacidades

- Generacion de texto autoregresiva (pipeline: `text-generation`).
- Conversacion de un solo turno o multi-turno, segun el tag `conversational` del Hub.
- Ejecucion local en Apple Silicon y en CPU mediante llama.cpp, dado el formato GGUF y el tag `apple-silicon`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento en la informacion disponible.
- Idiomas: no disponibles.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el modelo cabe en 8 GB de memoria unificada segun la propia model card del autor, por lo que puede ejecutarse directamente con Ollama (`ollama run hf.co/arzaan789/minicpm5-2b-base-gguf`) o con `llama-cli`, sin conexion a la nube.
- Prototipado rapido de aplicaciones de texto: permite probar prompts y flujos conversacionales en desarrollo antes de escalar a modelos mayores, con un coste nulo de infraestructura.
- Educacion y experimentacion: util para demostrar cuantizacion, carga de GGUF y comparacion de niveles de cuantizacion en un entorno controlado, ya que el repositorio es una conversion limpia del modelo base.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~2,5 B con licencia Apache 2.0, encaja en contenedores o servicios edge donde no es viable un modelo de mayor tamano.
- Base para fine-tuning posterior: al conservar los pesos originales sin adaptadores fusionados, sirve de punto de partida para quien quiera aplicar LoRA o ajuste completo sobre el modelo base antes de cuantizar.
- Experimentos de benchmarking de cuantizacion: permite medir el impacto de distintas cuantizaciones GGUF sobre la calidad de generacion del modelo base sin sesgo de adaptadores anadidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que no se hacen afirmaciones de benchmark ("No benchmark claims are made").

| Benchmark | Resultado | Comparativa |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: para un modelo de ~2,5 B en cuantizaciones GGUF tipicas (Q4_K_M, Q5_K_M, Q8_0), el rango razonable se situa entre aproximadamente 1,5 GB y 3 GB de memoria, aunque la informacion disponible no proporciona cifras oficiales por cuantizacion.
- Hardware recomendado: la model card cita conversion y cuantizacion en un Apple M2 con 8 GB de memoria unificada, lo que sugiere que el modelo cabe comodamente en equipos Apple Silicon de 8 GB o superiores.
- GPU de consumo: por tamano (~2,5 B en GGUF) cabe en GPUs de consumo como RTX 3060/4060 y superiores; no hay datos oficiales de VRAM minima en la informacion disponible.
- Opciones de despliegue: Ollama (comando facilitado en la model card), llama.cpp (`llama-cli`, ejemplo con `-q4_k_m`), y cualquier servidor compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arzaan789/minicpm5-2b-base-gguf | ~2,5 B | no disponible | Apache 2.0 | Hugging Face, GGUF | Conversion cuantizada sin fine-tune |
| openbmb/MiniCPM5-2B-Base | ~2,5 B | no disponible | Apache 2.0 | Hugging Face | Modelo base original en safetensors |
| Otros modelos de 2-3 B cuantizados en GGUF | no disponible | no disponible | variable | Hugging Face | No se incluyen cifras concretas por falta de datos en la informacion disponible |

La unica comparativa documentada y verificable es frente al propio modelo base, del que este repositorio es una derivacion en formato GGUF. No se dispone de datos de benchmarks para comparar frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion pura: no incorpora mejoras de calidad, ajuste conversacional ni alineacion posterior; el comportamiento depende por completo del modelo base.
- La model card declara que los fine-tunes de la serie del autor se entrenaron con datos pequenos, sinteticos y generados por plantilla; aunque este repositorio no esta fine-tuned, conviene tener en cuenta ese contexto general de la serie.
- Riesgo de alucinacion: no se aporta informacion sobre mitigaciones (RLHF, DPO u otra alineacion) ni sobre evaluaciones de fiabilidad.
- Idiomas soportados: no disponibles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible, por lo que no se puede planificar el uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial y derivados con atribucion, pero debe conservarse el aviso de licencia del modelo base y del propio repositorio.
- El repositorio no registra descargas ni likes en el momento de la consulta y no hay evidencia de validacion externa de las cuantizaciones generadas.
- No se especifican los niveles exactos de cuantizacion publicados en el repo (mas alla de la mencion a `q4_k_m` en un ejemplo), lo que obliga a inspeccionar los ficheros antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arzaan789/minicpm5-2b-base-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-Base
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggerganov/llama.cpp
- Ollama (runtime de ejecucion): https://ollama.com
