# Cwaude/RecursiveCPM-alpha

## Resumen

RecursiveCPM-alpha es un adaptador LoRA publicado por el usuario Cwaude sobre el modelo base openbmb/MiniCPM5-2B. El autor lo describe como un checkpoint alfa temprano de un experimento de "Weights-Only Recursive Self-Improvement" (RSI), un procedimiento iterativo en el que el propio modelo genera datos de entrenamiento que se filtran y se usan para ajustar la siguiente generacion del adaptador. Se entrenaron tres generaciones combinando STaR SFT, DPO contrastivo y un mecanismo de gating monotono sobre un conjunto de evaluacion reservado.

El adaptador esta orientado a tareas de razonamiento matematico, razonamiento espacial y generacion de SVG. Segun la model card, el procedimiento eleva la puntuacion media en el conjunto de evaluacion reservado de 0,5205 (generacion 0, modelo base) a 0,7344 (generacion 3), con la tasa de acierto pasando de un 46,88 % a un 71,88 %. El modelo es relevante como ejemplo reproducible de auto-mejora recursiva aplicada a un modelo pequeno de 2B parametros, entrenado en hardware de consumo (Google Colab, T4 y L4).

El repositorio ocupa 1,7 GB y se distribuye en formato PEFT/safetensors, con etiquetas que indican tambien disponibilidad en GGUF. No se especifican licencia, idiomas ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre openbmb/MiniCPM5-2B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse el tamano a partir de los pesos) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repo); no se detallan niveles concretos (Q4, Q8, etc.) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PEFT (safetensors) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a openbmb/MiniCPM5-2B. La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones), por lo que no se puede describir mas alla de indicar que es un modelo de 2B parametros segun su identificador.

El entrenamiento sigue un esquema de auto-mejora recursiva en tres generaciones. Cada generacion combina STaR SFT (generacion de razonamientos por parte del modelo, filtrado por correccion y ajuste supervisado sobre los validos), DPO contrastivo (pares preferidos/rechazados derivados de las salidas del propio modelo) y un gating monotono sobre un conjunto de evaluacion reservado que solo admite la nueva generacion si mejora respecto a la anterior. Todo el proceso se ejecuto en Google Colab con GPUs T4 y L4, lo que indica un coste de entrenamiento bajo. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros del adaptador (rango, alpha, modulos objetivo).

## Capacidades

- Generacion de texto conversacional sobre el modelo base MiniCPM5-2B.
- Razonamiento matematico: la evaluacion reservada del autor reporta un 100 % de acierto en la generacion 3 frente al 62,5 % del base.
- Razonamiento espacial: 87,5 % en la generacion 3 frente al 37,5 % del base.
- Generacion de SVG: 100 % de validez en la evaluacion reservada y 3/3 SVG validos en tres prompts creativos no vistos, frente a 1/3 del base.
- Modo de razonamiento controlable mediante el parametro `enable_thinking` del tokenizador (la model card usa `enable_thinking=False` en los ejemplos de SVG).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el esquema STaR implica cadenas de razonamiento, pero no se detalla.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Generacion de graficos vectoriales SVG: el adaptador produce SVG validos en 3/3 prompts creativos no vistos frente a 1/3 del base, por lo que es adecuado para pipelines que generan iconos, diagramas o ilustraciones simples a partir de descripciones textuales.
- Tutoria de matematicas de nivel escolar: el 100 % de acierto en el subconjunto matematico de la evaluacion reservada lo hace util para resolver y explicar problemas aritmeticos y algebraicos basicos en un asistente educativo.
- Razonamiento espacial en tareas de descripcion geometrica: el salto de 37,5 % a 87,5 % en la evaluacion espacial sugiere utilidad en tareas de interpretacion de posiciones, orientaciones y relaciones entre objetos descritas en texto.
- Prototipado de investigacion sobre auto-mejora recursiva: el repositorio documenta el pipeline completo (STaR SFT, DPO contrastivo, gating monotono) y las metricas por generacion, lo que permite reproducir o extender el metodo en hardware de consumo.
- Despliegue ligero en local: al ser un adaptador sobre un modelo de 2B con pesos en GGUF, puede ejecutarse en equipos con GPU de consumo para tareas de generacion de texto y SVG sin infraestructura de servidor.
- Evaluacion comparativa de adaptadores LoRA: sirve como caso de estudio para medir el efecto de tecnicas de auto-mejora sobre un modelo base pequeno en un conjunto de tareas acotado (matematicas, espacial, SVG).

## Benchmarks y rendimiento

La model card publica una progresion de evaluacion reservada por generacion. No se indican los nombres ni el tamano del conjunto de evaluacion, ni se comparan con modelos externos.

| Generacion | Puntuacion media | Tasa de acierto | Matematicas | Espacial | SVG |
|---|---:|---:|---:|---:|---:|
| Gen 0 (base) | 0,5205 | 46,88 % | 62,5 % | 37,5 % | 87,5 % |
| Gen 1 | 0,5531 | 53,12 % | 62,5 % | 50,0 % | 100,0 % |
| Gen 2 | 0,6719 | 65,62 % | 87,5 % | 75,0 % | 100,0 % |
| Gen 3 (RecursiveCPM-alpha) | 0,7344 | 71,88 % | 100,0 % | 87,5 % | 100,0 % |

Ademas, en tres prompts creativos de SVG no vistos (con `enable_thinking=False`, `temperature=0.6` y `repetition_penalty=1.05`), el base genero 1/3 SVG validos y el adaptador 3/3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es MiniCPM5-2B; con cuantizacion GGUF de 4 bits un modelo de 2B suele requerir del orden de 1,5-2,5 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada y no debe tomarse como medicion del repo.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en Google Colab con T4 y L4, lo que indica que el ajuste del adaptador cabe en GPUs de 16-24 GB.
- GPU de consumo: presumiblemente compatible con GPUs de consumo de 8 GB o mas en cuantizacion GGUF, aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: transformers + PEFT (ejemplo de la model card con `PeftModel.from_pretrained`), y GGUF segun las etiquetas del repo (compatible con llama.cpp/Ollama, no confirmado explicitamente). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos externos en la informacion proporcionada. La unica comparacion disponible es frente al modelo base openbmb/MiniCPM5-2B en la evaluacion reservada del autor:

| Modelo | Parametros | Contexto | Puntuacion media (eval. reservada) | Licencia |
|---|---|---|---|---|
| openbmb/MiniCPM5-2B (base) | 2B (segun identificador) | No disponible | 0,5205 | No disponible |
| RecursiveCPM-alpha (Gen 3) | Adaptador LoRA sobre el base | No disponible | 0,7344 | No disponible |

No se han identificado en la informacion disponible otros adaptadores comparables de auto-mejora recursiva sobre MiniCPM5-2B.

## Limitaciones y advertencias

- Es un checkpoint alfa temprano; el autor indica que una nueva version esta prevista proximamente, por lo que la API y el comportamiento pueden cambiar.
- La evaluacion reservada es pequena y de dominio acotado (matematicas, espacial, SVG); los porcentajes de acierto (por ejemplo, 100 % en matematicas) corresponden a conjuntos reducidos y no deben extrapolarse a capacidades generales.
- No hay datos publicados de benchmarks estandar, por lo que el rendimiento en tareas generales de lenguaje es desconocido.
- La licencia no esta declarada en la informacion disponible; antes de uso comercial debe verificarse la licencia del modelo base openbmb/MiniCPM5-2B y la del adaptador.
- Los idiomas soportados no estan documentados; no se garantiza un comportamiento correcto en castellano u otros idiomas distintos del usado en el entrenamiento.
- La longitud de contexto no esta documentada.
- El adaptador requiere cargar el modelo base con `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio del base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cwaude/RecursiveCPM-alpha
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
