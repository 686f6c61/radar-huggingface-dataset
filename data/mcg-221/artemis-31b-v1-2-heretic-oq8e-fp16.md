# McG-221/Artemis-31B-v1.2-heretic-oQ8e-fp16

## Resumen

Artemis-31B-v1.2-heretic-oQ8e-fp16 es una conversion al formato MLX de Apple Silicon del modelo coder3101/Artemis-31B-v1.2-heretic, realizada por el usuario McG-221. Se trata de una cuantizacion en 8 bits (formato oQ8e, con capas residuales en fp16) pensada para ejecutar en chips de la serie Apple M mediante la libreria mlx-vlm, segun indica la model card.

El modelo esta etiquetado con la arquitectura gemma4 en los tags del repositorio, lo que sugiere que deriva de la familia Gemma 4, aunque la informacion disponible no detalla el numero de parametros, el contexto o los datos de entrenamiento. El sufijo "heretic" del modelo base remite a un ajuste fino orientado a reducir los rechazos del modelo original, si bien no se documentan los detalles del proceso.

Es relevante para desarrolladores que trabajan en entornos Apple Silicon y quieren ejecutar localmente un modelo de la clase 31B con cuantizacion de 8 bits, ya que MLX es el stack nativo de Apple para inferencia en M1/M2/M3/M4. El repositorio acumula 152 descargas y 2 likes desde su creacion el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta gemma4 en los tags) |
| Parametros totales | No disponible (el nombre indica 31B, sin verificar) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, formato oQ8e (con capas residuales en fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (safetensors), libreria mlx-vlm |
| Tamano del repositorio | 34.9 GB |
| Modelo base | coder3101/Artemis-31B-v1.2-heretic |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo base es coder3101/Artemis-31B-v1.2-heretic y que los tags del repositorio incluyen gemma4. Por tanto, la arquitectura subyacente mas probable es la familia Gemma 4 de Google DeepMind, pero no se han publicado en la informacion proporcionada detalles sobre si es un transformer denso o MoE, el numero de capas, la dimension del hidden state ni el mecanismo de atencion.

Tampoco se detallan los datos de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF/DPO o fases de ajuste especificas. El termino "heretic" sugiere un fine-tuning para eliminar o reducir los rechazos (ablated refusal), una practica habitual en la comunidad open source, pero no hay documentacion que confirme el metodo. La aportacion de este repositorio se limita a la conversion y cuantizacion a MLX oQ8e para Apple Silicon.

## Capacidades

- Generacion de texto autoregresiva mediante mlx-vlm, la libreria de MLX para modelos de vision-lenguaje.
- Ejecucion local en Apple Silicon sin dependencia de CUDA.
- Posible naturaleza multimodal (al usar mlx-vlm como runtime), no confirmada en la informacion disponible.
- Comportamiento "heretic" (menos rechazos en el modelo base), segun la nomenclatura del checkpoing de origen, no documentado.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac para desarrollo: ejecutar el modelo con mlx-vlm en un MacBook Pro o Mac Studio permite pruebas de generacion de texto sin GPU dedicada, usando el stack MLX nativo de Apple.
- Prototipado de asistentes conversacionales en estacion de trabajo: util para iterar prompts y evaluar respuestas antes de desplegar en servidor, dado que el formato MLX simplifica la carga en Apple Silicon.
- Investigacion de comportamiento tras ablacion de rechazos: el sufijo heretic indica un modelo afinado para reducir negativas, adecuado para estudios academicos sobre alineamiento y seguridad en modelos abiertos.
- Evaluacion comparativa de cuantizacion oQ8e frente a fp16 o 4 bits: el repositorio permite medir la perdida de calidad del formato oQ8e en tareas concretas en chips M.
- Bases para pipelines de vision-lenguaje (si se confirma la modalidad): mlx-vlm esta orientado a tareas imagen-texto, por lo que seria apto para descripcion de imagenes o VQA en local, pendiente de confirmar.
- Benchmarking de rendimiento en Apple Silicon: repositorio util para medir throughput y latencia de un modelo de la clase 31B cuantizado a 8 bits en M-series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM unificada estimada: el repo ocupa 34.9 GB, por lo que la inferencia requiere al menos 32-48 GB de memoria unificada en Apple Silicon para cargar los pesos y dejar margen para contexto y KV cache.
- Equipos compatibles: Mac Studio con M1/M2 Ultra (64-192 GB), MacBook Pro con M2/M3 Max (32-128 GB). Modelos con 16-24 GB de memoria unificada no podran cargar el modelo completo.
- No cabe en GPUs CUDA de consumo: el formato MLX solo esta soportado por el stack de Apple; en NVIDIA seria necesario convertir a safetensors/GGUF.
- Opciones de despliegue: mlx-vlm (indicado en la model card); no se documentan otras como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-heretic-oQ8e-fp16 (este) | 31B (segun nombre, sin verificar) | No disponible | MLX, Apple Silicon | No disponible | Hugging Face |
| coder3101/Artemis-31B-v1.2-heretic (modelo base) | 31B (segun nombre) | No disponible | Safetensors (probable) | No disponible | Hugging Face |
| Otros 31B en MLX | No disponible | No disponible | MLX | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en producción.
- La cuantizacion 8 bits oQ8e introduce perdida de precision frente al modelo original en fp16/bf16, aunque menor que en 4 bits.
- El modelo esta afinado para reducir rechazos ("heretic"), lo que puede implicar mayor probabilidad de generar contenido sensible sin salvaguardas, con implicaciones legales y de seguridad.
- No hay informacion sobre sesgos, idiomas soportados ni calidad en tareas especificas (codigo, matematicas, razonamiento).
- El runtime MLX es exclusivo de Apple Silicon; no es portable a CUDA/CPU de forma directa.
- El tamano del repo (34.9 GB) exige hardware con al menos 32 GB de memoria unificada, limitando su uso en portatiles base.
- No se documenta el proceso de cuantizacion ni el calibrado, por lo que la fidelidad frente al base no esta verificada.
- No hay benchmarks publicados: no se recomienda asumir rendimiento equivalente al modelo base sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/McG-221/Artemis-31B-v1.2-heretic-oQ8e-fp16
- Modelo base: https://huggingface.co/coder3101/Artemis-31B-v1.2-heretic
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
