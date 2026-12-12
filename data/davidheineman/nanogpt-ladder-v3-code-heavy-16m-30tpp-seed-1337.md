# davidheineman/nanogpt-ladder-v3-code-heavy-16m-30tpp-seed-1337

## Resumen

NanoGPT 16M — Code heavy — 30 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado desde cero con la arquitectura NanoGPT, el conocido framework minimalista de Andrej Karpathy para reproducir GPT-2 a escala reducida. Lo desarrolla el usuario davidheineman y forma parte de una familia de experimentos etiquetada como "nanogpt-ladder-v3", cuyo objetivo declarado es el estudio de la ciencia de los datos de entrenamiento en reinforcement learning (tag `science-of-rl-data`).

El modelo se ha preentrenado sobre una mezcla con sesgo hacia codigo ("code-heavy") durante 30 tokens por parametro, lo que equivale a unos 480 millones de tokens de entrenamiento para un modelo de 16M de parametros. Se publica con una semilla concreta (seed 1337) y un identificador que sugiere que forma parte de una escalera de configuraciones comparables (distintas mezclas de datos, tamanos y presupuestos de tokens), pensada para aislar el efecto de cada variable.

Por su escala, no es un modelo destinado a produccion ni a competicion con LLMs comerciales: es una pieza de investigacion reproducible, util para estudiar leyes de escalado, mezclas de datos y tecnicas de RL sobre un banco de pruebas barato de entrenar e inferir. El repositorio pesa 0,1 GB y contiene los pesos finales en formato nativo de PyTorch (`model.pt`) junto con el codigo de arquitectura (`model.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (NanoGPT) |
| Parametros totales | 16 millones (16M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, formato NanoGPT) |
| Tokens de entrenamiento | 30 tokens por parametro (aprox. 480M tokens) |
| Mezcla de datos | "code-heavy" (sesgada hacia codigo) |
| Semilla | 1337 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion compacta y reproducible de un transformer decoder-only con atencion causal, normalizacion previa a cada bloque y embeddings posicionales aprendidos, equivalente a la familia GPT-2. Con 16M de parametros se situa en el rango de GPT-2 small reducido, lo que permite entrenarlo e inferirlo en hardware muy modesto.

El preentrenamiento se realizo sobre una mezcla de datos con sesgo hacia codigo durante 30 tokens por parametro, un presupuesto de computo que, segun las leyes de escalado habituales, deja al modelo en regimen de infraentrenamiento (los modelos tipo Chinchilla usan del orden de 20 tokens por parametro como referencia, y aqui se supera esa cifra, pero con una mezcla especializada). No se especifican en la informacion disponible la composicion exacta del dataset, el tokenizador, la longitud de contexto usada durante el entrenamiento ni si hubo fases de ajuste fino, RLHF o DPO. El tag `reinforcement-learning` y el prefijo `science-of-rl-data` sugieren que el modelo forma parte de un estudio sobre datos para RL, pero la model card no detalla el pipeline de RL aplicado.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (16M de parametros).
- Especializacion relativa en codigo, derivada de la mezcla de entrenamiento "code-heavy".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el sesgo hacia codigo puede favorecer vocabulario tecnico en ingles.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Investigacion sobre mezclas de datos: sirve como punto de comparacion en la escalera "nanogpt-ladder-v3" para medir el efecto de una mezcla code-heavy frente a otras mezclas con el mismo presupuesto de tokens (30 TPP).
- Reproducibilidad de experimentos: al publicarse con semilla fija (1337) y pesos finales en `model.pt`, permite replicar exactamente los resultados de un experimento de entrenamiento.
- Estudio de leyes de escalado a pequena escala: con 16M de parametros y 480M tokens, es barato de entrenar multiples veces para trazar curvas de perdida frente a computo y datos.
- Docencia y formacion: el codigo de arquitectura en `model.py` y el formato NanoGPT lo hacen adecuado para explicar el funcionamiento interno de un transformer desde cero.
- Banco de pruebas para tecnicas de RL sobre datos: encaja en pipelines experimentales que evaluan como la seleccion o ponderacion de datos afecta al rendimiento final.
- Generacion de codigo a muy pequena escala en entornos de prueba: puede usarse para validar pipelines de inferencia o tokenizacion en modelos diminutos antes de escalar a modelos mayores.
- Inferencia en hardware extremadamente limitado: al ocupar decimas de GB, puede ejecutarse en CPU o en GPUs de gama muy baja para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros, aprox. 64 MB en fp32); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o una GTX 1650 son igualmente validas.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: al estar en formato PyTorch nativo de NanoGPT, requiere el codigo de `model.py` para cargar los pesos; no hay conversion documentada a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; por el tamano, la latencia seria de milisegundos en GPU y de decenas de milisegundos por token en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 16M code-heavy (este) | 16M | no disponible | no disponible | PyTorch (`model.pt`) | Hugging Face |
| NanoGPT 16M (otras mezclas de la escalera) | 16M | no disponible | no disponible | PyTorch (`model.pt`) | Hugging Face (mismo autor) |
| GPT-2 small | 124M | 1024 tokens | MIT | PyTorch, safetensors, GGUF | Hugging Face |
| Modelos comparables de 16M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con GPT-2 small es orientativa: este modelo tiene casi ocho veces menos parametros y esta especializado en codigo, por lo que no es directamente equiparable en capacidad general.

## Limitaciones y advertencias

- Modelo de 16M de parametros: capacidad linguistica y de razonamiento muy limitada; no apto para tareas de produccion reales.
- Riesgo elevado de alucinacion y de generar codigo sintacticamente plausible pero incorrecto.
- La mezcla code-heavy puede degradar el rendimiento en texto general y en idiomas distintos del ingles.
- No se especifica la licencia, por lo que el uso comercial queda sin garantias legales hasta que el autor la declare.
- No se documentan sesgos, composicion del dataset ni filtros de seguridad; el modelo puede reproducir sesgos presentes en los datos de entrenamiento.
- No hay informacion sobre la longitud de contexto, lo que impide planificar usos con entradas largas.
- El formato de pesos es nativo de NanoGPT y requiere el codigo del autor; no hay integracion con ecosistemas estandar de despliegue.
- El identificador sugiere que es una semilla de un experimento de investigacion, no un artefacto mantenido como producto.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-16m-30tpp-seed-1337
- Repositorio NanoGPT (framework base): https://github.com/karpathy/nanoGPT
- No se han encontrado en la informacion disponible papers, blogs, repos adicionales ni demos especificos de este modelo.
