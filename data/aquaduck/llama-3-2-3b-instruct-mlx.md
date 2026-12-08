# aquaduck/Llama-3.2-3B-Instruct-MLX

## Resumen

`aquaduck/Llama-3.2-3B-Instruct-MLX` es una redistribucion en formato MLX de 4 bits del modelo `meta-llama/llama-3.2-3b-instruct` de Meta, publicada por Aquaduck AI. No se trata de un fine-tune ni de una nueva cuantizacion: el repositorio aloja el paquete MLX 4bit ya generado con mlx-lm a partir del checkpoint oficial de Meta, junto con dos shards intermedios (capas 0-13 y 14-27) pensados para carga por etapas o en multiples nodos dentro del ecosistema propietario Aquaduck Arc (`mlx-package-v1`).

El modelo base es un transformer decoder-only de tipo Llama 3.2 con 3.212.749.824 parametros, 28 capas, atencion con GQA (24 cabezas de query y 8 de clave-valor) y dimension oculta de 3072. La cuantizacion a 4 bits reduce el peso del fichero completo a aproximadamente 1,81 GB, lo que lo hace viable en equipos Apple Silicon con memoria unificada moderada, que es el nicho real de este artefacto.

Su relevancia es practica mas que cientifica: sirve como distribucion lista para usar con mlx-lm en Mac, y como ejemplo de empaquetado por capas para despliegue distribuido. La model card es explicita en que no hay evaluaciones propias, no hay entrenamiento y las capacidades, sesgos y riesgos son identicos a los del modelo base de Meta, con la salvedad de la perdida de calidad inherente a la cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.2 (transformer decoder-only, GQA 24 Q / 8 KV heads, 28 capas, hidden dim 3072) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card indica "unknown tokens"; el modelo base de Meta declara 128k tokens) |
| Tipos de cuantizacion | 4 bits (MLX); el repo no incluye otras precisiones |
| Idiomas soportados | multilingue, segun modelo base (lista concreta no disponible) |
| Licencia | other (hereda de `meta-llama/llama-3.2-3b-instruct`, Llama 3.2 Community License) |
| Formato de pesos | safetensors en formato MLX (`model.safetensors` completo y shards `layers-0-14/`, `layers-14-28/`) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer causal con normalizacion RMSNorm, activacion SwiGLU, RoPE y atencion agrupada (GQA) con 24 cabezas de query frente a 8 de clave-valor, repartidas en 28 capas con dimension oculta de 3072. El modelo base fue entrenado por Meta con un pipeline que incluye preentrenamiento, ajuste supervisado y optimizacion por preferencias humanas (RLHF/DPO), aunque los detalles exactos de volumen de tokens y composicion del dataset no se recogen en la informacion disponible de este repositorio.

Este repositorio concreto no entrena nada: toma el checkpoint 4bit publicado en `meta-llama/Llama-3.2-3B-Instruct`, lo empaqueta como MLX compatible con mlx-lm y genera dos shards contiguos cortados en la capa 14 (indices exclusivos en el nombre del fichero). El formato de paquete es `mlx-package-v1` con `maxStages: 2`. Los shards son unicamente un reempaquetado de los mismos pesos: no alteran la cuantizacion ni introducen cambios en el modelo.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat del modelo base (incluye modos instruct y etiquetas think segun la model card de Meta).
- Razonamiento general, respuesta a preguntas y resumen de documentos.
- Generacion de codigo y asistencia basica de programacion, limitada por el tamano de 3B parametros.
- Matematicas de nivel basico a intermedio; el modelo base de 3B no es competitivo en razonamiento matematico avanzado.
- Capacidades multilingues heredadas del modelo base (ocho idiomas oficiales en Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque la calidad relativa por idioma no esta documentada en este repo.
- No se documenta soporte de tool calling nativo ni de agentes multi-paso en la informacion disponible; el modelo base de Meta si declara soporte de function calling, pero este repositorio no lo verifica.
- No hay vision ni audio: es un modelo puramente de texto.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar `model.safetensors` (1,81 GB en 4 bits) con mlx-lm u Ollama para asistentes personales offline sin depender de API externa ni de GPU dedicada.
- Prototipado rapido de chatbots: el modelo base esta ajustado para instrucciones y conversacion multi-turno, lo que permite iterar plantillas y prompts en local antes de escalar a un modelo mayor.
- Despliegue por etapas en el ecosistema Aquaduck Arc: los shards `layers-0-14` y `layers-14-28` permiten repartir la carga entre dos dispositivos o nodos con memoria limitada, descargando solo la mitad asignada por el catalogo.
- Generacion de texto en aplicaciones de escritorio: integracion en la app de escritorio de Aquaduck, que asigna y descarga automaticamente el fichero correspondiente al dispositivo conectado.
- Tareas de resumen y extraccion de informacion en documentos de longitud moderada, aprovechando la ventana de contexto del modelo base (hasta 128k tokens teoricos, sujeto a la degradacion habitual en contextos muy largos y a la cuantizacion 4bit).
- Educacion y experimentacion: analisis del efecto de la cuantizacion 4bit frente al checkpoint original en tareas controladas, y estudio del particionado por capas como estrategia de despliegue.
- Asistencia de codigo ligera en editores: autocompletado y explicacion de fragmentos, con la advertencia de que un 3B cuantizado no sustituye a modelos especializados de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de `meta-llama/llama-3.2-3b-instruct` para los datos del modelo base. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de comparaciones cuantitativas en este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,81 GB solo para los pesos en 4 bits; con overhead de contexto y cache KV, entre 2,5 y 4 GB en funcion de la longitud de contexto.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 8 GB o superior). No es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada. En el ecosistema NVIDIA requeriria conversion a otro formato (GGUF o safetensors estandar) y una GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: mlx-lm para el fichero completo; la app de escritorio Aquaduck para carga automatica; los shards requieren el runtime Aquaduck Arc y no funcionan como modelos completos en mlx-lm estandar. Para otros entornos habria que reconvertir el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| aquaduck/Llama-3.2-3B-Instruct-MLX (este) | 3,2B | no disponible en el repo | 4 bits MLX | other (Llama 3.2) | safetensors MLX |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens (modelo base) | 4 bits (checkpoint del que deriva) | Llama 3.2 Community License | safetensors |
| meta-llama/llama-3.2-3b-instruct | 3,2B | 128k tokens | pesos originales en mayor precision | Llama 3.2 Community License | safetensors |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | multiples (GGUF, AWQ, MLX) | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen2.5-3B-Instruct se incluye por categoria de tamano y tarea; los datos de rendimiento comparado no estan disponibles en la informacion proporcionada para este repositorio.

## Limitaciones y advertencias

- Hereda todos los sesgos del modelo base de Meta; no hay evaluacion de sesgo especifica para esta cuantizacion.
- La cuantizacion a 4 bits puede degradar la calidad respecto a las versiones de mayor precision, especialmente en tareas de razonamiento y generacion de codigo.
- Riesgo de alucinacion tipico de un modelo de 3B parametros: no es fiable para datos factuales sin verificacion externa.
- La model card indica que la longitud de contexto nativa es desconocida para este empaquetado; el valor de 128k corresponde al modelo base y no esta garantizado tras la conversion.
- Los shards `layers-0-14` y `layers-14-28` no son modelos completos y no funcionan en mlx-lm estandar; solo sirven para el runtime Aquaduck Arc.
- La licencia es "other" y remite a la Llama 3.2 Community License de Meta, que impone restricciones de uso comercial, requisitos de atribucion y clausulas de uso aceptable; es necesario revisar el texto de la licencia del modelo base antes de cualquier despliegue en produccion.
- El uso de la plantilla de chat incorrecta produce salidas degradadas; hay que usar la plantilla del modelo base, incluidos los modos instruct y las etiquetas think.
- El repositorio tiene un numero muy bajo de descargas (33) y ningun "like", lo que reduce la evidencia empirica de terceros sobre su funcionamiento en distintos entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Llama-3.2-3B-Instruct-MLX
- Modelo base (Meta): https://huggingface.co/meta-llama/llama-3.2-3b-instruct
- Checkpoint cuantizado de origen: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- mlx-lm (soporte MLX): https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/aquaduck
