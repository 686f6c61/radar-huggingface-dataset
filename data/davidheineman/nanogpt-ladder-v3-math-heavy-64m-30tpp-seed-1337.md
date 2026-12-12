# davidheineman/nanogpt-ladder-v3-math-heavy-64m-30tpp-seed-1337

## Resumen

NanoGPT 64M — Math heavy — 30 tokens per parameter es un modelo de lenguaje de pequena escala (64 millones de parametros) entrenado con el framework NanoGPT de Andrej Karpathy. Lo publica el usuario davidheineman como parte de una linea de trabajo orientada a la ciencia de los datos de entrenamiento y el aprendizaje por refuerzo (science-of-rl-data), en la que se comparan distintas mezclas de datos y presupuestos de computo para estudiar como afectan al rendimiento final del modelo.

El modelo se ha preentrenado sobre una mezcla de datos con mayor peso de contenido matematico ("math-heavy") durante 30 tokens por parametro, lo que equivale a unos 1.920 millones de tokens de entrenamiento. Forma parte de una familia de variantes identificadas por la mezcla de datos, el presupuesto de tokens y una semilla concreta (seed 1337), pensadas para experimentacion controlada y reproducibilidad.

Su relevancia es fundamentalmente metodologica: no es un modelo destinado a produccion ni a tareas generales, sino una pieza de un banco de pruebas para investigar el impacto de la composicion del dataset y del regimen de escalado en modelos pequenos. La model card es minima y no documenta licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | 64 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en PyTorch; no se publican versiones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado con NanoGPT, el framework minimalista de Karpathy para entrenar y ajustar modelos GPT a pequena escala. El repositorio incluye el fichero `model.py` con el codigo de la arquitectura y `model.pt` con los pesos finales en formato nativo de PyTorch, lo que permite cargar el modelo directamente sin conversion.

El entrenamiento se realizo sobre una mezcla de datos con enfasis en matematicas durante 30 tokens por parametro, es decir, aproximadamente 1.920 millones de tokens para un modelo de 64M de parametros. La variante esta identificada por la semilla 1337, lo que sugiere que forma parte de una cuadricula experimental (ladder) en la que se varian mezcla de datos, presupuesto de tokens y semilla para medir el efecto de cada factor. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (64M) y por el sesgo hacia contenido matematico en el entrenamiento.
- Razonamiento matematico elemental y resolucion de problemas aritmeticos simples, favorecido por la mezcla "math-heavy".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Investigacion sobre mezclas de datos: el modelo sirve como punto de comparacion dentro de una cuadricula experimental para medir como una mezcla con mas matematicas afecta al rendimiento frente a otras mezclas del mismo presupuesto de computo.
- Reproducibilidad de experimentos de escalado: al fijar semilla y tokens por parametro, permite replicar resultados y estudiar la varianza entre semillas en modelos pequenos.
- Educacion y docencia: util como ejemplo practico de entrenamiento con NanoGPT y de como se estructura un repositorio de pesos y codigo de arquitectura.
- Pruebas de infraestructura de entrenamiento: su tamano reducido permite validar pipelines de preentrenamiento, checkpoints y carga de pesos en entornos con recursos limitados.
- Estudio de sesgos inducidos por el dataset: al ser una mezcla sesgada hacia matematicas, permite analizar como la composicion de datos desplaza las capacidades del modelo.
- Baseline para experimentos de RL sobre datos: dentro de la etiqueta science-of-rl-data, sirve como referencia previa a tecnicas de aprendizaje por refuerzo aplicadas a la seleccion o ponderacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 64M de parametros en fp32 los pesos ocupan aproximadamente 0,26 GB, y en fp16 unos 0,13 GB, mas el coste de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU para pruebas.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: carga directa en PyTorch con el codigo de `model.py`; no se publican versiones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 64M math-heavy (este modelo) | 64M | no disponible | Mezcla math-heavy, 30 tokens/parametro | no disponible | Hugging Face, pesos PyTorch |
| Otras variantes de la ladder de davidheineman | ~64M | no disponible | Distintas mezclas y presupuestos | no disponible | Hugging Face |
| GPT-2 small (referencia) | 124M | 1024 tokens | Preentrenamiento web general | MIT (pesos OpenAI) | Hugging Face |

La comparacion con GPT-2 small es solo orientativa por escala; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de 64M de parametros: capacidad limitada para tareas complejas, razonamiento profundo o generacion de codigo.
- Entrenado sobre una mezcla sesgada hacia matematicas, lo que puede degradar el rendimiento en dominios generales y en lenguaje natural no matematico.
- Riesgo elevado de alucinacion y de generar texto incoherente en contextos largos o temas fuera de distribucion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas y longitud de contexto no documentados; no apto para produccion sin evaluacion previa.
- La model card es minima y no incluye evaluacion, ficha de datos ni analisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-math-heavy-64m-30tpp-seed-1337
- NanoGPT (repositorio original de Andrej Karpathy): https://github.com/karpathy/nanoGPT
