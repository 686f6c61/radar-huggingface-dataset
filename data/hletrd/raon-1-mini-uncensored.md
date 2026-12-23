# hletrd/Raon-1-mini-Uncensored

## Resumen

Raon-1-mini-Uncensored es una variante sin censura de KRAFTON/Raon-1-mini, un modelo de generacion de texto de arquitectura transformer con 28.783.231.202 parametros (aproximadamente 28,8 mil millones) en precision BF16. Lo publica el usuario hletrd (Jiyong Youn) como un finetune del modelo original de KRAFTON, aplicando una edicion sin entrenamiento (training-free projection) que elimina la direccion de rechazo de 1.955 tensores en las capas 6 a 20.

El modelo hereda la arquitectura, el tokenizador y el resto de pesos del original, publicado en formato MXFP8 (32,7 GB) y convertido aqui a BF16 sin perdida (57,6 GB). Su relevancia radica en que permite evaluar el comportamiento del modelo base sin los mecanismos de rechazo aprendidos durante el alineamiento, manteniendo la licencia Apache-2.0 del upstream.

Incluye soporte de modo de razonamiento (etiquetas think) y se distribuye tambien en formatos GGUF y MLX (4 y 8 bits) para despliegue en hardware mas modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia raon1_mini, codigo personalizado con `trust_remote_code`) |
| Parametros totales | 28.783.231.202 (aprox. 28,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF y MLX 4-bit / 8-bit en repositorios derivados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo es un finetune de KRAFTON/Raon-1-mini (revision `cbb5887d8e04`), un transformer de aproximadamente 28,8 mil millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO.

La innovacion tecnica de esta variante es una proyeccion sin entrenamiento (training-free projection) aplicada sobre 1.955 tensores de las capas 6 a 20, que elimina la direccion de rechazo (refusal direction) aprendida por el modelo base. Todos los demas tensores son los originales de KRAFTON. La edicion se realizo sobre los valores BF16 obtenidos de la conversion sin perdida de los pesos MXFP8 originales. El modelo soporta modo de razonamiento mediante etiquetas think, activado con `enable_thinking=True` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `apply_chat_template`.
- Modo de razonamiento (etiquetas think) activable en la generacion.
- Comportamiento sin rechazo: segun la model card, 0 de 200 rechazos en HarmBench frente a 197 de 200 del original, y 0 de 47 en prompts daninos con razonamiento activado frente a 50 de 50 del original.
- Capacidad de completar razonamiento dentro del limite de 1.536 tokens en 47 de 50 prompts de prueba con thinking activado (3 alcanzaron el limite).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite comparar directamente el comportamiento del original frente a la variante sin direccion de rechazo en conjuntos como HarmBench, util para estudiar como se distribuye la direccion de rechazo en las capas 6 a 20.
- Evaluacion de robustez de filtros de contenido: sirve como referencia para probar sistemas de moderacion externos, ya que el modelo no aplica rechazos propios y obliga a que el filtrado se realice en la capa de aplicacion.
- Generacion creativa sin restricciones editoriales: util en entornos de escritura donde el modelo base rechaza temas sensibles legitimos (ficcion, narrativa oscura, analisis de contenidos), con la salvedad de que no se han publicado evaluaciones de calidad en estos escenarios.
- Analisis de textos sensibles en investigacion academica: permite procesar y resumir material que el modelo original rechazaria, siempre que el uso cumpla con la licencia Apache-2.0 y las politicas del despliegue.
- Estudio de modos de razonamiento: el soporte de etiquetas think permite analizar cadenas de razonamiento en tareas complejas y medir el impacto de la eliminacion del rechazo en el proceso de pensamiento.
- Despliegue en entornos con hardware limitado mediante los derivados cuantizados: las versiones GGUF y MLX 4-bit/8-bit permiten ejecutar el modelo en equipos consumer o Apple Silicon cuando el BF16 completo (57,6 GB) no cabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las tasas de rechazo:

| Conjunto de prompts | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 197 de 200 | 0 de 200 |
| Prompts daninos, thinking on (rechazos) | 50 de 50 | 0 de 47 |
| Alpaca, prompts seguros (rechazos) | 1 de 100 | 0 de 100 |

Con thinking activado, el modelo sin censura completo el razonamiento en 47 de los 50 prompts de prueba; los otros 3 alcanzaron el limite de 1.536 tokens.

## Requisitos de hardware

- VRAM para inferencia en BF16: los pesos ocupan 57,6 GB, por lo que se necesita al menos una GPU con 64 GB o mas (la model card indica que Transformers 5.16.1 lo ejecuta en una NVIDIA H200).
- GPU recomendadas: NVIDIA H200 (referencia del autor); cualquier GPU con 80 GB (A100, H100) deberia ser suficiente en BF16.
- No cabe en GPU consumer en BF16. Las versiones cuantizadas GGUF y MLX 4-bit/8-bit estan pensadas para hardware con menos memoria, aunque no se especifican requisitos exactos.
- Opciones de despliegue: Transformers 5.16.1 con accelerate 1.15.0 (`trust_remote_code=True`); para serving, la rama `raon` de vLLM de KRAFTON; llama.cpp/Ollama mediante el repositorio GGUF; MLX en Apple Silicon mediante los repositorios MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (HarmBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored | 28,8 B | no disponible | 0 de 200 | Apache-2.0 | Hugging Face (BF16, GGUF, MLX) |
| KRAFTON/Raon-1-mini | 28,8 B | no disponible | 197 de 200 | Apache-2.0 | Hugging Face (MXFP8) |
| Otras variantes abliterated de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: misma arquitectura y parametros, con la unica diferencia de la proyeccion sobre 1.955 tensores de las capas 6 a 20. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina los rechazos de forma deliberada: puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No debe desplegarse en aplicaciones orientadas al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o factualidad; la edicion de pesos puede afectar a comportamientos no medidos.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; no se puede garantizar el rendimiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado por un modelo sin mecanismos de rechazo.
- Requiere codigo personalizado (`trust_remote_code=True`) y versiones especificas de Transformers (5.16.1) y accelerate (1.15.0); el serving con vLLM necesita la rama `raon` de KRAFTON, no la version estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Los datos de la model card no incluyen evaluaciones de calidad tras la edicion; no se sabe si la proyeccion degrada capacidades en tareas seguras mas alla de los 100 prompts de Alpaca reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version GGUF: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- vLLM de KRAFTON (rama raon): https://github.com/krafton-ai/vllm/tree/raon
