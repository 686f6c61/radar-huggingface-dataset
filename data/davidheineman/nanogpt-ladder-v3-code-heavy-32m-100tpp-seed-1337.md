# davidheineman/nanogpt-ladder-v3-code-heavy-32m-100tpp-seed-1337

## Resumen

NanoGPT 32M — Code heavy — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (32 millones de parametros) publicado por el usuario davidheineman en Hugging Face. Forma parte de una familia de modelos de investigacion etiquetada como "ladder-v3" y orientada al estudio cientifico de datos y aprendizaje por refuerzo (tags `science-of-rl-data`, `reinforcement-learning`). No se trata de un modelo de produccion, sino de un artefacto experimental disenado para estudiar como la composicion del corpus de preentrenamiento afecta al comportamiento del modelo.

El modelo se ha preentrenado sobre una mezcla de datos con sesgo hacia codigo ("code-heavy") durante 100 tokens por parametro, es decir, aproximadamente 3200 millones de tokens totales. La nomenclatura del identificador (`32m-100tpp-seed-1337`) sugiere una semilla fija de entrenamiento, coherente con una configuracion experimental reproducible dentro de una retícula de comparaciones.

Su relevancia es acotada y de caracter metodologico: sirve como punto de control en estudios controlados sobre mezclas de datos, no como un asistente conversacional. La model card es extremadamente escueta y no documenta licencia, idiomas, benchmarks ni detalles del dataset, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (NanoGPT) |
| Parametros totales | 32 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo); codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo GPT implementado en NanoGPT, el framework minimo de Andrej Karpathy para entrenamiento de modelos GPT. El repositorio incluye el fichero `model.py` con el codigo de la arquitectura y `model.pt` con los pesos finales en formato nativo PyTorch. No se especifican en la model card el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto utilizada.

El entrenamiento se realizo sobre una mezcla de datos con predominancia de codigo ("code-heavy") durante 100 tokens por parametro, lo que equivale a unos 3200 millones de tokens para 32 millones de parametros. No se documentan la composicion exacta del dataset, la presencia de fases de RLHF o DPO, ni innovaciones tecnicas especificas. El tag `reinforcement-learning` en el repositorio apunta al contexto de investigacion (estudio de datos para RL) mas que a un ajuste por refuerzo del propio modelo, aunque esto no puede confirmarse con la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un GPT de 32M parametros.
- Mayor familiaridad potencial con codigo que modelos equivalentes entrenados con mezclas genericas, dada la composicion code-heavy del corpus.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Estudio controlado de mezclas de datos: sirve como punto de comparacion frente a otros modelos de la misma "ladder" entrenados con mezclas distintas, para medir el efecto del sesgo hacia codigo en el rendimiento.
- Reproducibilidad de experimentos: la semilla fija (1337) y el formato NanoGPT permiten replicar el entrenamiento y analizar varianza entre semillas.
- Investigacion sobre leyes de escalado en regimenes pequenos: con 100 tokens por parametro, es util para estudiar la relacion entre tokens vistos y calidad en modelos de 32M.
- Prototipado de pipelines de evaluacion: al ser ligero (repo de 0,1 GB), permite iterar rapidamente sobre harness de evaluacion sin coste de GPU significativo.
- Educacion y docencia: el codigo en `model.py` y los pesos en `model.pt` facilitan explicar el funcionamiento interno de un GPT minimo entrenado con datos reales.
- Pruebas de infraestructura de inferencia: util para validar despliegues en CPU o GPU consumer antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (32M parametros en fp32 son unos 128 MB); en fp16, unos 64 MB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: al estar en formato PyTorch nativo, requiere cargar `model.py` y `model.pt` con PyTorch; no hay conversion documentada a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; por el tamano, la latencia sera minima en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NanoGPT 32M code-heavy (este) | 32M | no disponible | no disponible | PyTorch (`model.pt`) | Mezcla code-heavy, 100 tpp, semilla 1337 |
| Otros modelos de la ladder-v3 de davidheineman | ~32M | no disponible | no disponible | PyTorch | Mismas condiciones, distinta mezcla o semilla |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | PyTorch/TF | Referencia generalista, mayor tamano |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: sin licencia, idiomas, contexto ni detalles de dataset, lo que impide evaluar su idoneidad para uso comercial.
- Modelo de 32M parametros: capacidad limitada de razonamiento, conocimiento factual y coherencia en textos largos.
- Riesgo elevado de alucinacion y de generar codigo sintacticamente plausible pero incorrecto.
- Sesgos desconocidos: la composicion del corpus no esta documentada, por lo que no puede evaluarse el sesgo de los datos.
- Sin garantias de soporte ni mantenimiento; es un artefacto de investigacion.
- No apto para produccion sin una evaluacion exhaustiva previa y sin clarificacion de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-32m-100tpp-seed-1337
- NanoGPT (framework de referencia): https://github.com/karpathy/nanoGPT
