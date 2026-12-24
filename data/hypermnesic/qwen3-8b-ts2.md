# hypermnesic/Qwen3-8B-TS2

## Resumen

Qwen3-8B-TS2 es un checkpoint derivado de Qwen/Qwen3-8B publicado por el usuario hypermnesic en Hugging Face. El autor lo presenta como una aplicacion de "Toposynthesis (TS²)", una via de reduccion de modelos que, segun la model card, elimina fisicamente el 30 % de las unidades MLP en lugar de limitarse a reducir la precision numerica, conservando los ejes realmente utilizados por la red. El resultado es un checkpoint safetensors independiente de 12 523,5 MB (13,1 GB en el repositorio) con 6.560.166.912 parametros.

La relevancia de esta ficha es acotada: se trata de una publicacion reciente (24 de diciembre de 2026) con 0 descargas y 0 likes, orientada a evaluacion tecnica y no a produccion. La model card no documenta arquitectura, contexto, cuantizaciones ni benchmarks estandar; solo aporta una comparacion de NLL en un conjunto de validacion reservado frente a poda por magnitud y al modelo de referencia. Todo lo demas debe tratarse como heredado del modelo base sin verificar en esta informacion.

El modelo se etiqueta como "compact", "local-first", "toposynthesis" y "conversational", con soporte declarado de frances e ingles y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3-8B; no se detalla en la informacion proporcionada) |
| Parametros totales | 6.560.166.912 |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint safetensors; no se listan variantes GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | fr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del checkpoint. El modelo es un fine-tune de Qwen/Qwen3-8B y el autor aplica un metodo propio denominado Toposynthesis (TS²) que, segun la model card, "elimina fisicamente el 30 % de las unidades MLP manteniendo los ejes que la red realmente utiliza". No se detalla el procedimiento de seleccion de ejes, ni si hubo reentrenamiento posterior, ni el volumen o composicion de los datos utilizados en esa fase.

El unico dato cuantitativo de entrenamiento o evaluacion disponible es la NLL en un conjunto de validacion reservado con un presupuesto equivalente (30 % de unidades MLP eliminadas): 3,3260 para TS² frente a 12,8565 con poda por magnitud y 3,0035 del modelo de referencia completo. No se mencionan RLHF, DPO, SFT ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Etiquetado como "conversational" por el autor, lo que sugiere uso en dialogos multi-turno (no se aportan ejemplos ni evaluaciones).
- Idiomas declarados: frances e ingles.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.
- No se menciona modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Evaluacion tecnica de metodos de compresion: el checkpoint sirve como referencia para reproducir la comparacion de NLL entre poda por magnitud y Toposynthesis con un 30 % de unidades MLP eliminadas, tal como se presenta en la model card.
- Pruebas de inferencia local en entornos con VRAM limitada: el checkpoint safetensors de 12,5 GB permite cargar el modelo en una GPU de 24 GB y medir el impacto de la reduccion de parametros frente a Qwen3-8B completo.
- Experimentos de investigacion sobre reduccion de modelos: como alternativa a pruning, cuantizacion y distillation, el modelo permite estudiar la degradacion de calidad con presupuestos equivalentes en un conjunto de validacion reservado.
- Conversacion en frances e ingles: el etiquetado "conversational" y los idiomas declarados permiten usarlo como base para prototipos de chat bilingue, siempre que se valide la calidad real frente al modelo base.
- Despliegue en endpoints compatibles con text-generation-inference: las etiquetas `text-generation-inference` y `endpoints_compatible` indican que el repositorio puede servirse con el stack TGI, util para montar un banco de pruebas de inferencia.
- Comparacion de tamanos efectivos de checkpoint: con 12 523,5 MB de exportacion frente al modelo base, resulta util para medir costes de almacenamiento y carga en pipelines de despliegue local-first.

## Benchmarks y rendimiento

La unica evaluacion publicada en la informacion disponible es la NLL en validacion reservada con un presupuesto equivalente (30 % de unidades MLP eliminadas):

| Variante | NLL de referencia completo | NLL poda por magnitud | NLL TS² | Tamano de exportacion |
|---|---:|---:|---:|---:|
| Qwen3-8B-TS2 | 3,0035 | 12,8565 | 3,3260 | 12 523,5 MB |

Menor NLL es mejor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint safetensors ocupa 12 523,5 MB, por lo que en FP16 se necesitan aproximadamente 13-14 GB de VRAM solo para pesos, mas el coste de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de checkpoint, una GPU de 24 GB (por ejemplo, RTX 4090 o A5000) seria el minimo practico para FP16 sin cuantizar.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores, siempre que no se supere la longitud de contexto; no se dispone de datos de contexto para estimar el KV cache.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta del repositorio) y endpoints compatibles; no se distribuyen pesos GGUF, por lo que opciones como llama.cpp u Ollama no estan disponibles directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-TS2 | 6.560.166.912 | no disponible | NLL 3,3260 en validacion (30 % MLP eliminado) | apache-2.0 | safetensors en Hugging Face |
| Qwen/Qwen3-8B (base) | no disponible en la informacion | no disponible | NLL 3,0035 en la misma evaluacion | apache-2.0 | disponible en Hugging Face (origen citado) |
| Poda por magnitud sobre Qwen3-8B (30 % MLP) | no disponible | no disponible | NLL 12,8565 en la misma evaluacion | no disponible | no disponible como checkpoint publico citado |

No se dispone de datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) distintos de los citados en la propia model card.

## Limitaciones y advertencias

- Publicacion muy reciente (24 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia externa de uso ni validacion independiente.
- La reduccion del 30 % de unidades MLP degrada la NLL frente al modelo base (3,3260 frente a 3,0035), por lo que el checkpoint no es equivalente al modelo de referencia en calidad.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) que permitan estimar el rendimiento en tareas concretas.
- No se documenta la longitud de contexto, la arquitectura ni los tipos de cuantizacion soportados; cualquier integracion en produccion requiere medir estos aspectos empiricamente.
- Idiomas declarados limitados a frances e ingles; no se confirma comportamiento en castellano.
- El modelo base Qwen3-8B esta bajo Apache 2.0, pero la model card indica "modified weights" y no detalla el procedimiento de modificacion, lo que dificulta auditar la reproducibilidad.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Solo se distribuye safetensors; no hay variantes cuantizadas, lo que limita el despliegue en entornos sin GPUs de 24 GB o superiores.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-8B-TS2
- Sitio del autor: https://hypermnesic.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
