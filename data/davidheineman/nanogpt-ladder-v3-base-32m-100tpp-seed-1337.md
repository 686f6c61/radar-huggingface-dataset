# davidheineman/nanogpt-ladder-v3-base-32m-100tpp-seed-1337

## Resumen

NanoGPT 32M — Base — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (32 millones de parametros) desarrollado por davidheineman como parte de un proyecto de investigacion sobre la ciencia de los datos en aprendizaje por refuerzo (science-of-rl-data). Se trata de una reproduccion a escala reducida de la arquitectura GPT entrenada con NanoGPT, el framework minimalista de Andrej Karpathy, y su proposito principal es servir como punto de referencia controlado en experimentos que estudian como la composicion y cantidad de datos afectan al entrenamiento.

El modelo se ha preentrenado sobre una mezcla de datos denominada "base mixture" durante 100 tokens por parametro, es decir, aproximadamente 3.200 millones de tokens en total. El sufijo del identificador (seed-1337) indica que forma parte de una familia de ejecuciones con distintas semillas, lo que sugiere que su uso previsto es la comparacion sistematica entre configuraciones experimentales mas que el despliegue en produccion.

Por su tamano y naturaleza, no es un modelo orientado a usuarios finales ni a tareas generativas de alta calidad, sino una pieza de infraestructura de investigacion. Su relevancia radica en que permite reproducir y auditar experimentos de escalado y de seleccion de datos a bajo coste computacional, con pesos publicos en formato nativo de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (NanoGPT) |
| Parametros totales | 32 millones (aproximado, segun nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado con NanoGPT, el codigo de referencia minimalista de Karpathy para preentrenamiento de modelos GPT. El repositorio incluye `model.py`, que contiene la definicion de la arquitectura, y `model.pt`, que almacena los pesos finales en formato nativo de PyTorch. No se especifican en la informacion disponible el numero de capas, dimensiones del modelo, numero de cabezas de atencion ni la longitud de contexto utilizada.

El entrenamiento se realizo sobre la "base mixture" durante 100 tokens por parametro, lo que equivale a unos 3.200 millones de tokens para un modelo de 32 millones de parametros. El identificador incluye la semilla 1337, lo que indica que el modelo forma parte de una serie de ejecuciones con semillas distintas disenadas para medir varianza entre entrenamientos. No se dispone de informacion sobre la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano reducido del modelo.
- Modelado de lenguaje a nivel de token para tareas de continuacion y perplexity.
- Reproduccion de experimentos de investigacion sobre datos de entrenamiento y escalado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Reproduccion de experimentos de ciencia de datos: el modelo sirve como referencia controlada para estudiar como distintas mezclas de datos afectan al rendimiento en un regimen de 100 tokens por parametro, con bajo coste computacional.
- Estudio de varianza entre semillas: al formar parte de una serie con semillas distintas, permite medir la variabilidad de los resultados entre ejecuciones y estimar la significancia de las diferencias observadas.
- Pruebas de pipelines de entrenamiento: util para validar infraestructura de preentrenamiento (checkpointing, logging, evaluacion) antes de escalar a modelos mayores.
- Investigacion educativa: sirve como ejemplo practico y reproducible de un GPT entrenado desde cero con NanoGPT, adecuado para cursos y tutoriales.
- Evaluacion de tecnicas de seleccion de datos: su tamano permite ejecutar muchos entrenamientos en paralelo para comparar estrategias de curacion de datasets.
- Baseline en articulos academicos: puede citarse como linea base de un modelo de 32M entrenado con 100 tokens por parametro frente a variantes con otras proporciones de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (32M de parametros en fp32 ocupan aproximadamente 128 MB); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere hardware de datacenter.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para inferencia a baja escala.
- Opciones de despliegue: el formato de pesos es nativo de PyTorch, por lo que requiere cargar `model.py` con PyTorch; no se proporcionan pesos en GGUF ni integracion directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 32M Base 100 TPP (este modelo) | 32M | no disponible | no disponible | Hugging Face, pesos PyTorch |
| GPT-2 small | 124M | 1024 tokens | MIT (segun publicacion original) | Hugging Face, multiples formatos |
| Pythia-70M | 70M | 2048 tokens | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo tiene solo 32 millones de parametros, por lo que su calidad generativa sera muy limitada en comparacion con modelos de mayor escala.
- No se dispone de informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad; se desconoce el riesgo de alucinacion y de contenido toxico.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de cualquier uso en produccion.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en tareas reales.
- El formato de pesos es nativo de PyTorch y depende de `model.py`; no hay conversion a formatos estandar de inferencia como GGUF o safetensors.
- Esta pensado para investigacion y experimentacion, no para despliegue en produccion ni para interaccion con usuarios finales.
- Al formar parte de una serie con semillas, los resultados pueden variar entre ejecuciones; no debe tratarse como un modelo unico y estable.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-base-32m-100tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy (framework utilizado): https://github.com/karpathy/nanoGPT
