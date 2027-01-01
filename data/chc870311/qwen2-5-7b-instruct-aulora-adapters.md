# chc870311/Qwen2.5-7B-Instruct-AuLoRA-adapters

## Resumen

Este repositorio publica 66 adaptadores LoRA sobre Qwen2.5-7B-Instruct, entrenados por el autor chc870311 como material reproducible del articulo "AuLoRA: An Automatic, Label-Free Framework for KV Cache Sharing in Multi-LoRA Systems" (ICLR 2027). No es un modelo base nuevo, sino un conjunto de pesos PEFT que se cargan sobre el modelo original de Qwen para servir como adaptadores expertos en seis tareas de dominio (HotpotQA, MuSiQue, TriviaQA, arXiv, GovReport y Qasper) dentro de un sistema multi-LoRA.

Su interes es principalmente metodologico: incluye una rejilla sistematica de configuraciones (rank 8/16/32/64 x modulos objetivo all-projections, q/k/v/o y q/v x cinco datasets), checkpoints intermedios de una ejecucion (pasos 10, 25, 50, 100 y 125) y ficheros de configuracion y seleccion de checkpoint, lo que permite reproducir experimentos de comparticion de KV cache entre adaptadores sin etiquetas. El repositorio ocupa 10,3 GB y esta bajo licencia Apache 2.0 heredada de Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; solo adaptadores LoRA en este repo (66 ficheros adapter_model.safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen2.5-7B-Instruct, concretamente sobre la re-subida `unsloth/Qwen2.5-7B-Instruct` que el `adapter_config.json` declara como `base_model_name_or_path`. La rejilla de entrenamiento cruza cuatro rangos (8, 16, 32 y 64) con tres conjuntos de modulos objetivo (todas las proyecciones, q/k/v/o y q/v) sobre cinco datasets; las cinco celdas con rank 32 sobre todas las proyecciones son los adaptadores "expert" incluidos en `experts/`. Ademas hay checkpoints intermedios del run de HotpotQA (pasos 10, 25, 50 y 100 en la carpeta `_p9` y paso 125 en el run original).

Cada carpeta `<run>/` contiene `run_config.json` (comando de entrenamiento y estadisticas del conjunto de datos), `selection.json` (criterio de seleccion del checkpoint; ausente en el run `_p9`) y el checkpoint en formato `checkpoint-<step>/adapter_model.safetensors`. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO o refuerzo; el objetivo del framework AuLoRA es compartir KV cache entre multiples adaptadores de forma automatica y sin etiquetas.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen2.5-7B-Instruct (los adaptadores especializan, no amplian, las capacidades).
- Adaptadores expertos para tareas de QA de multiples saltos y comprension de documentos: HotpotQA, MuSiQue, TriviaQA, arXiv, GovReport y Qasper.
- Experimentos de servicio multi-LoRA con comparticion de KV cache via AuLoRA (el proposito principal del repositorio).
- Seleccion de checkpoint reproducible mediante `selection.json`.
- Exploracion de configuraciones LoRA (rank y modulos objetivo) para comparar rendimiento y ahorro de memoria.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos del articulo AuLoRA: cargar los 66 adaptadores con PEFT y verificar los resultados publicados en ICLR 2027 usando `run_config.json` y `selection.json`.
- Evaluacion de sistemas multi-LoRA en produccion: servir varios adaptadores expertos sobre un mismo Qwen2.5-7B-Instruct compartiendo KV cache para reducir el coste de atender a muchos tenants o tareas.
- Benchmarking de configuraciones LoRA: comparar rank 8/16/32/64 y distintos modulos objetivo en los cinco datasets para decidir el compromiso entre calidad y memoria en un despliegue propio.
- Pipeline de QA de multiples saltos: usar el adaptador de HotpotQA o MuSiQue como cabecera especializada sobre el modelo base para responder preguntas que requieren combinar evidencia de varios pasajes.
- Resumen y comprension de documentos largos: adaptador de GovReport para tareas de resumen de informes y adaptador de Qasper para QA sobre articulos academicos.
- Investigacion academicas y docencia: analizar checkpoints intermedios (pasos 10 a 125) para estudiar dinamica de entrenamiento LoRA y seleccion de checkpoint.
- Prototipado de routers de expertos: combinar los seis adaptadores como un conjunto de expertos y evaluar politicas de enrutamiento automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo AuLoRA referencia la pagina de puntuaciones por item en `chc870311/AuLoRA-per-item-scores`, pero no se incluyen numeros en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB; con cuantizacion 4 bits, en torno a 5-6 GB. Cada adaptador LoRA es pequeño (rank 8-64), pero al ser 66 adaptadores el repositorio ocupa 10,3 GB en disco.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir varios adaptadores simultaneamente; una RTX 4090 (24 GB) es suficiente para un unico adaptador en bfloat16.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con bfloat16 y en GPUs de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: PEFT + transformers (uso documentado en la model card), vLLM (con soporte LoRA), llama.cpp u Ollama previa fusion del adaptador (`merge_and_unload`) en el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chc870311/Qwen2.5-7B-Instruct-AuLoRA-adapters | Adaptadores LoRA sobre base 7B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en la informacion proporcionada | no disponible | apache-2.0 | Hugging Face |
| chc870311/Llama-3.1-8B-Instruct-AuLoRA-adapters | Adaptadores LoRA sobre base 8B | no disponible | no disponible | no disponible | Hugging Face |

La alternativa directa es el modelo base Qwen2.5-7B-Instruct, sin especializacion en tareas AuLoRA; la otra es la version equivalente de los adaptadores sobre Llama 3.1 8B Instruct publicada por el mismo autor. No se dispone de numeros comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; los adaptadores heredan los sesgos del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: el modelo base genera texto plausible sin garantia de veracidad; los adaptadores de QA no eliminan este riesgo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; el uso comercial esta permitido siempre que se respete la atribucion y las condiciones de la licencia.
- Caveat de produccion: los adaptadores estan entrenados sobre la re-subida `unsloth/Qwen2.5-7B-Instruct`, no directamente sobre la version original de Qwen; es necesario cargarlos sobre ese modelo base para reproducir los resultados. El repositorio no publica tarjetas de rendimiento ni datos de benchmarks.
- La pagina de puntuaciones por item del proyecto esta referenciada pero no se ha verificado su contenido en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chc870311/Qwen2.5-7B-Instruct-AuLoRA-adapters
- Codigo del articulo: https://github.com/chc870311/AuLoRA-code
- Puntuaciones por item: https://huggingface.co/datasets/chc870311/AuLoRA-per-item-scores
- Adaptadores equivalentes en Llama 3.1 8B Instruct: https://huggingface.co/chc870311/Llama-3.1-8B-Instruct-AuLoRA-adapters
- Modelo base (re-subida usada en entrenamiento): https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
