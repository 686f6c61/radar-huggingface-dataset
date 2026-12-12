# davidheineman/nanogpt-ladder-v3-code-heavy-8m-30tpp-seed-1337

## Resumen

NanoGPT 8M — Code heavy — 30 tokens per parameter es un modelo de lenguaje de escala reducida (8 millones de parametros) entrenado con la arquitectura NanoGPT, la implementacion minimalista de GPT-2 en PyTorch creada por Andrej Karpathy. Lo publica el usuario davidheineman en Hugging Face dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada a estudiar el efecto de distintas mezclas de datos y presupuestos de entrenamiento sobre el rendimiento de modelos pequenos.

El modelo se ha preentrenado sobre una mezcla de datos con fuerte peso de codigo ("code-heavy") durante 30 tokens por parametro, lo que equivale a unos 240 millones de tokens de entrenamiento para 8 millones de parametros. Forma parte de una familia de variantes ("ladder-v3") con distintas semillas y configuraciones de datos, pensadas para comparar sistematicamente el impacto de la composicion del corpus.

Su relevancia es fundamentalmente experimental: no es un modelo destinado a produccion ni a tareas generales, sino una pieza de investigacion reproducible para estudiar leyes de escalado, mezclas de datos y efectos de la semilla de inicializacion en regimenes de muy bajo parametro. La model card es minima y no documenta licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (NanoGPT) |
| Parametros totales | 8 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo GPT-2, implementado en NanoGPT, el repositorio de referencia de Karpathy para entrenamiento de modelos GPT a pequena escala. No se documentan en la model card el numero de capas, dimensiones de embedding, numero de cabezas de atencion ni la longitud de contexto utilizada; estos datos habria que consultarlos en el fichero `model.py` del repositorio.

El entrenamiento se realizo sobre una mezcla de datos con predominio de codigo durante 30 tokens por parametro, es decir, aproximadamente 240 millones de tokens para un modelo de 8 millones de parametros. La nomenclatura "ladder-v3" y el sufijo "seed-1337" indican que se trata de una de varias ejecuciones de una escalera experimental con semillas controladas, disenada para comparar mezclas de datos y presupuestos de computo. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo (8M parametros).
- Generacion de codigo, favorecida por la mezcla de datos "code-heavy" empleada en el preentrenamiento.
- Completado de secuencias y modelado de lenguaje a nivel de token.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre mezclas de datos: el modelo sirve como punto de medida en experimentos que comparan el efecto de distintas proporciones de codigo frente a texto natural en el preentrenamiento, gracias a su bajo coste de entrenamiento y a su semilla fijada (1337) para reproducibilidad.
- Reproduccion de experimentos de leyes de escalado: con 8M parametros y 30 tokens por parametro, encaja en estudios que relacionan presupuesto de computo y rendimiento en regimenes de escala baja.
- Docencia y formacion: su tamano permite entrenarlo y ejecutarlo en hardware modesto, lo que lo hace util para ilustrar el ciclo completo de preentrenamiento de un GPT.
- Pruebas de infraestructura de entrenamiento: sirve como modelo de juguete para validar pipelines de datos, checkpoints y evaluacion antes de escalar a modelos mayores.
- Generacion de codigo a pequena escala en entornos controlados: puede emplearse para experimentos de completado de codigo donde el objetivo es medir el efecto de la mezcla de datos, no la calidad final del producto.
- Analisis de sensibilidad a la semilla: al formar parte de una familia con multiples semillas, permite cuantificar la varianza de los resultados atribuible a la inicializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (8M parametros ocupan unos 32 MB de pesos); el cuello de botella sera el contexto y el overhead del runtime, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia; tambien es viable en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe holgadamente en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: el formato nativo es PyTorch (`model.pt` con `model.py`), por lo que la via directa es cargar los pesos con el codigo incluido; no se distribuyen pesos en GGUF ni safetensors, de modo que llama.cpp u Ollama requeririan una conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 8M code-heavy (este modelo) | 8M | no disponible | Preentrenamiento experimental, mezcla con predominio de codigo | no disponible | Hugging Face (33 descargas) |
| GPT-2 small (OpenAI) | 124M | 1024 | Modelo generalista de referencia | MIT | Amplia |
| Modelos NanoGPT de Karpathy | variable (10M-124M) | configurable | Reproduccion educativa de GPT-2 | MIT (codigo) | GitHub y Hugging Face |

La comparacion directa con modelos de proposito general no es significativa: este modelo es una pieza de un experimento controlado, no un asistente. Frente a GPT-2 small, ofrece un orden de magnitud menos de parametros y un corpus especializado en codigo, a cambio de una capacidad general muy inferior.

## Limitaciones y advertencias

- Tamano muy reducido (8M parametros): la calidad de generacion sera baja y propensa a incoherencias en secuencias largas.
- Riesgo elevado de alucinacion y de completados plausibles pero incorrectos, especialmente en codigo.
- No se documenta la licencia, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se especifican los idiomas de entrenamiento ni la composicion exacta del corpus, lo que limita la evaluacion de sesgos.
- La model card es minima: no hay informacion sobre contexto maximo, tokenizador ni hiperparametros de entrenamiento mas alla del presupuesto de tokens.
- No apto para produccion ni para tareas que requieran fiabilidad, alineacion o seguridad.
- Al ser una ejecucion con semilla fija dentro de una familia experimental, sus resultados no deben generalizarse a otras semillas sin replicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-8m-30tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy: https://github.com/karpathy/nanoGPT
