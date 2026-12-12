# davidheineman/nanogpt-ladder-v3-base-32m-10tpp-seed-1337

## Resumen

NanoGPT 32M — Base — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (32 millones de parametros) desarrollado por el investigador davidheineman en el marco de un proyecto sobre "science of RL data" (estudio cientifico de los datos empleados en aprendizaje por refuerzo). Se trata de un punto de control intermedio de una familia de modelos denominada "ladder" (escalera), disenada para estudiar de forma controlada como influyen la cantidad de datos de preentrenamiento y las distintas mezclas de datos en el comportamiento posterior del modelo.

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista y reproducible de un transformer decoder-only en PyTorch, y ha sido preentrenado sobre la "mezcla base" durante 10 tokens por parametro, es decir, aproximadamente 320 millones de tokens de entrenamiento. Este regimen de entrenamiento (muy por debajo de los estandares actuales, que superan los 20 tokens por parametro) lo situa como una pieza de laboratorio mas que como un modelo de proposito general.

Su relevancia es fundamentalmente metodologica: sirve como linea base (baseline) en experimentos comparativos dentro de la escalera de modelos, permitiendo aislar el efecto de cambios en los datos o en el entrenamiento posterior (por ejemplo, RL) manteniendo fija la arquitectura y el presupuesto de computo. No esta pensado para uso en produccion ni para tareas del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, implementacion en PyTorch) |
| Parametros totales | 32 millones (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NanoGPT, un transformer decoder-only de tipo GPT con atencion causal, disenado para ser compacto y facilmente reproducible. El repositorio incluye el fichero `model.py` con el codigo de la arquitectura y `model.pt` con los pesos finales en formato nativo de PyTorch. No se especifican en la informacion disponible el numero de capas, dimensiones del modelo, numero de cabezas de atencion ni la longitud de contexto.

El preentrenamiento se realizo sobre la "mezcla base" (base mixture) del proyecto durante 10 tokens por parametro, lo que equivale a unos 320 millones de tokens vistos. No se detalla la composicion del dataset, ni si hubo fases posteriores de ajuste fino, RLHF o DPO. El nombre del repositorio incluye la semilla 1337, lo que sugiere que forma parte de una serie de replicas con distintas semillas para controlar la varianza experimental, practica habitual en estudios de ciencia de datos de RL.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano de 32M de parametros.
- Razonamiento y conocimiento factual muy restringidos, propios de un modelo de escala de laboratorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no se especifican idiomas).
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Linea base experimental en estudios de ciencia de datos de RL: el modelo sirve como referencia fija contra la que comparar variantes de mezcla de datos o de entrenamiento posterior, gracias a su bajo coste de reproduccion.
- Replicacion de experimentos con semillas controladas: la semilla 1337 en el nombre permite reproducir exactamente el punto de partida de una rama experimental.
- Estudio de leyes de escalado a pequena escala: con 10 tokens por parametro, permite analizar el regimen de datos insuficiente frente a modelos de la misma familia entrenados con mas tokens.
- Docencia y formacion en arquitecturas transformer: la implementacion NanoGPT es lo bastante pequena para inspeccionar y modificar el codigo en un entorno educativo.
- Pruebas de infraestructura de entrenamiento e inferencia: su tamano (0,1 GB de repositorio) permite validar pipelines de PyTorch, checkpoints y utilidades de evaluacion sin coste de GPU significativo.
- Investigacion sobre sensibilidad a la inicializacion y a la semilla: al formar parte de una serie con multiples semillas, facilita el analisis de la varianza entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (32M de parametros en fp32 ocupan aproximadamente 128 MB, mas el estado del optimizador si se reanuda el entrenamiento).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia; no requiere GPUs de datacenter.
- Cabe holgadamente en cualquier GPU consumer e integrada con suficiente memoria.
- Opciones de despliegue: al usar formato PyTorch nativo y codigo propio (`model.py`), requiere cargar los pesos con el codigo del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 32M — Base — 10 TPP (este modelo) | 32M | no disponible | no disponible | Hugging Face (27 descargas) |
| NanoGPT 32M — otras variantes de la escalera | 32M | no disponible | no disponible | no disponible en la informacion |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| Modelos de laboratorio tipo Pythia (tamano minimo) | ~70M-160M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a referencias de orden de magnitud, ya que no se dispone de datos de rendimiento del modelo ni de sus variantes. Frente a GPT-2 small, este modelo tiene aproximadamente cuatro veces menos parametros y un presupuesto de entrenamiento mucho menor, por lo que no es un competidor directo sino una pieza experimental.

## Limitaciones y advertencias

- Modelo de investigacion de 32M de parametros: su calidad de generacion y su conocimiento del mundo son muy limitados; no es apto para aplicaciones de produccion.
- Riesgo elevado de alucinacion y de texto incoherente en generaciones largas.
- Entrenado con solo 10 tokens por parametro, un regimen por debajo de lo recomendado para un ajuste adecuado de los parametros.
- No se especifican sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigacion.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Formato de pesos propietario del repositorio (`model.pt` con `model.py`): requiere el codigo del autor para cargarlo, lo que anade friccion de integracion.
- Longitud de contexto no documentada: no debe asumirse una ventana amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-base-32m-10tpp-seed-1337
- Repositorio NanoGPT original (referencia de la arquitectura): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
