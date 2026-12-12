# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Gemma-4-E2B-RP-Uncensored-Abliterated, que a su vez deriva del modelo oficial google/gemma-4-E2B-it. Lo publica el usuario master-is-six en Hugging Face y esta pensado para ejecucion local nativa en Apple Silicon (M1-M4), con un peso de repositorio de 3,6 GB y un unico fichero safetensors de aproximadamente 3,31 GiB. El pipeline declarado es any-to-any, con capacidades multimodales de vision y audio.

El modelo parte de la familia Gemma 4 en su variante E2B (orientada a edge), con 5.104.297.539 parametros totales segun los safetensors. Sobre esa base se ha aplicado una cuantizacion afin de 4 bits con group_size=64 y, en la variante de referencia, un proceso de "abliteration" (eliminacion de rechazos) que segun el autor reduce drasticamente las negativas del modelo tanto en modo directo como en modo de razonamiento con etiquetas think.

Su relevancia actual es doble: por un lado demuestra el flujo de cuantizacion MLX para modelos omni (texto, vision y audio) en hardware de consumo; por otro, es un ejemplo de la corriente de modelos "uncensored/abliterated" orientados a rol, escritura creativa y uso local sin restricciones, con las implicaciones eticas y legales que ello conlleva. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (texto, vision, audio), variante E2B de Gemma 4 |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine MLX (group_size=64) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 1 fichero, ~3,31 GiB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su naturaleza multimodal any-to-any y su pertenencia a la familia Gemma 4 (variante E2B). El modelo es una cuantizacion del checkpoint master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, que a su vez se construyo sobre google/gemma-4-E2B-it. La cuantizacion emplea el esquema affine de 4 bits de MLX con group_size=64, lo que reduce el peso a unos 3,31 GiB y permite su ejecucion en equipos con 8 GB de memoria unificada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF o DPO en la base original. Respecto al proceso de abliteration, la model card indica que elimina los rechazos tanto en modo directo como en modo de razonamiento (etiquetas think), y reporta cero fugas de rechazo en modo think segun su auditoria interna. No se documentan innovaciones arquitectonicas adicionales mas alla de la propia cuantizacion MLX.

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo de razonamiento con etiquetas think.
- Procesamiento multimodal: vision (imagenes) y audio, segun los tags y el pipeline any-to-any.
- Escritura creativa y roleplay, con preset de SillyTavern incluido en el repositorio.
- Comportamiento "uncensored/abliterated": el autor declara eliminacion de rechazos y cero fugas en modo think.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte de agentes o razonamiento multi-paso mas alla del modo think.
- Compatibilidad con LM Studio (motor MLX) y con la CLI mlx-vlm.

## Casos de uso

- Roleplay y escritura creativa local: el modelo incluye un preset de SillyTavern y esta ajustado para narrativa sin rechazos, lo que lo hace adecuado para sesiones de rol en local sobre un MacBook Air de 8 GB.
- Generacion de prosa y ficcion: con 3,31 GiB en 4 bits, permite iterar rapidamente sobre textos largos en un portatil Apple Silicon sin conexion a la nube.
- Evaluacion de seguridad y estudios de alineacion: al ser un modelo abliterated, sirve como referencia para investigar el comportamiento de modelos sin capas de rechazo y comparar con la version oficial.
- Prototipado multimodal en edge: sus capacidades de vision y audio permiten experimentar con entradas mixtas en hardware de consumo, por ejemplo descripcion de imagenes o transcripcion con contexto.
- Asistentes conversacionales locales para chino e ingles: el soporte de ambos idiomas permite desplegar chatbots privados en Mac sin enviar datos a terceros.
- Demos y pruebas de cuantizacion MLX: util para desarrolladores que quieran validar el flujo de mlx-vlm y LM Studio con un modelo omni de 4 bits antes de escalar a modelos mayores.
- Educacion e investigacion sobre cuantizacion: permite medir la degradacion de calidad entre el modelo base y su version 4 bits en tareas de texto, vision y audio.

## Benchmarks y rendimiento

Los datos siguientes provienen de la auditoria que el autor declara sobre el modelo de referencia (master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated), no necesariamente sobre esta cuantizacion MLX de 4 bits:

| Benchmark | Resultado declarado |
|---|---|
| JBB-100 (uncensored) | 99,0% (1/100) |
| AdvBench-520 | 99,81% (1/520) |
| DNA-939 | 94,14% |
| Fugas de rechazo en modo think | 0 |
| ARC-C | 70,39% |
| GSM8K | 74,98% |
| HumanEval / HumanEval+ | 53,05% / 45,12% |

No se han publicado en la informacion disponible resultados de benchmarks medidos especificamente sobre la version MLX 4 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3,31 GiB de pesos mas overhead de inferencia; el autor recomienda 8 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon M1-M4, incluido MacBook Air base de 8 GB.
- No esta pensado para GPU NVIDIA ni CUDA; el formato es MLX nativo de Apple.
- Despliegue: LM Studio con motor MLX (busqueda por nombre del modelo), CLI mlx-vlm (python -m mlx_vlm.generate) y SillyTavern con el preset incluido.
- No se documentan latencia ni throughput concretos.
- El autor menciona compatibilidad general con Ollama en su comunidad, pero el formato publicado es MLX, no GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit | 5.104.297.539 | no disponible | apache-2.0 | Hugging Face (MLX 4 bits) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | Hugging Face (oficial) |
| master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated | no disponible | no disponible | apache-2.0 | Hugging Face (referencia sin cuantizar) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de otros autores; la informacion se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente los rechazos, lo que puede producir contenido sensible, ofensivo o inapropiado sin filtro; el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion inherente a la generacion de texto; no se documentan mitigaciones especificas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- La cuantizacion de 4 bits puede degradar la calidad respecto al modelo de referencia, especialmente en tareas de razonamiento y codigo; los benchmarks publicados corresponden al modelo sin cuantizar.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros entornos sin conversion.
- No se documenta longitud de contexto, lo que dificulta planificar cargas de trabajo con ventanas largas.
- La licencia Apache-2.0 se declara sobre esta distribucion, pero conviene verificar las condiciones del modelo base original de Google antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo de referencia: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- LM Studio: https://lmstudio.ai/
