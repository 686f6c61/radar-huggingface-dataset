# FiveC/diacriname-a2-adapters

## Resumen

DiacriName A2 adapters es un conjunto de adaptadores LoRA publicados por el usuario FiveC, derivados de un experimento de continued pretraining con respuesta a dosis sobre cinco LLM abiertos: Gemma-2-2B-it, Gemma-2-9B-it, Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct y Qwen3-8B. El objetivo no es desplegar un modelo generalista, sino medir si la proporcion de grafias acentuadas en tokens de nombres propios dentro de frases de Wikipedia influye en la distribucion de probabilidad del modelo sobre la ortografia correcta y en la sobrecorreccion de nombres al traducir del ingles a idiomas como vietnamita, espanol, checo y portugues.

Cada adaptador se entrena con LoRA de r=256 y alpha=512 sobre todas las proyecciones de atencion y MLP, con un maximo de 128 tokens por ejemplo, y se guarda un checkpoint por epoca. El repositorio ocupa 43,0 GB y contiene multiples variantes organizadas como `<modelo>/main/<run>/ep<N>/`. La ficha tiene caracter de investigacion: los pesos son adaptadores sobre el modelo base, no modelos autonomos, y la licencia es "research use only" sujeta a la licencia de cada modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre LLM decoder-only tipo transformer |
| Parametros totales | No disponible (adaptadores con r=256, alpha=512; el total depende del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; entrenamiento con max 128 tokens por ejemplo |
| Tipos de cuantizacion | No disponible (pesos de adaptador en safetensors) |
| Idiomas soportados | No disponibles; el benchmark DiacriName cubre vi, es, cs y pt |
| Licencia | Other / base-model-licenses; uso solo para investigacion |
| Formato de pesos | Safetensors (adapter_model.safetensors y adapter_config.json) |

## Arquitectura y entrenamiento

El material publicado corresponde a adaptadores LoRA de rango r=256 y alpha=512, con dropout 0.05, aplicados a todas las proyecciones de atencion y MLP de cada modelo base. El entrenamiento usa AdamW con tasa de aprendizaje constante de 5e-5 tras un 3% de warmup, batch efectivo de 16 y una longitud maxima de 128 tokens. Se guarda un adaptador por epoca. El estudio se organiza como un diseno de dosis-respuesta: los tokens correspondientes a nombres en el benchmark DiacriName reciben una proporcion de grafia acentuada del 0%, 25%, 50%, 75% o 100% dentro de frases de Wikipedia en el idioma destino, para comprobar si esa proporcion desplaza el prior del modelo sobre la ortografia.

Las ejecuciones incluidas son `seed0` y `seed1` (mismos datos con distinta semilla, aunque no todos los modelos tienen ambas) y `replay`, que es el control entrenado solo con texto de replay sin editar. Los modelos base y las revisiones indicadas son google/gemma-2-2b-it, google/gemma-2-9b-it, meta-llama/Llama-3.1-8B-Instruct, Qwen/Qwen2.5-7B-Instruct y Qwen/Qwen3-8B. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento especificas para estos adaptadores; el procedimiento descrito es continued pretraining supervisado sobre texto.

## Capacidades

- Generacion de texto y traduccion automatica del ingles hacia vietnamita, espanol, checo y portugues, con enfasis en la ortografia de nombres propios.
- Control de diacriticos: el adaptador modifica la preferencia del modelo por grafias acentuadas o no acentuadas segun la dosis de entrenamiento.
- Analisis de sobrecorreccion: permite estudiar si el modelo anade diacriticos a nombres que no deberian llevarlos al traducir.
- Adaptacion por parametros eficiente (LoRA) sobre modelos base de 2B a 9B parametros.
- Capacidades subyacentes heredadas del modelo base (razonamiento, codigo, tool calling, multilingue) sujetas a que el adaptador no degrade esas habilidades; no se documenta evaluacion al respecto.
- Uso en investigacion experimental y replicacion de resultados, no como asistente de proposito general.

## Casos de uso

- Evaluacion de sesgo ortografico en traduccion: comparar las distribuciones de salida de los distintos checkpoints (`0/25/50/75/100%`) para cuantificar como la frecuencia de diacriticos en el entrenamiento cambia la probabilidad asignada a la grafia correcta de un nombre.
- Investigacion de sobrecorreccion en localizacion de nombres: aplicar el adaptador a frases con nombres espanoles o checos sin diacriticos y medir la tasa de insercion indebida de tildes o carones.
- Replicacion de experimentos de continued pretraining: usar los ficheros `train_meta.json` (hiperparametros, sha256 de datos, versiones de librerias) para reproducir el pipeline con la misma semilla.
- Estudio de control con `replay`: entrenar los mismos modelos con texto no editado para aislar el efecto de los tokens acentuados frente al de la exposicion general al dominio.
- Analisis de transferencia entre modelos: comparar el efecto de la dosis en Gemma-2-2B frente a Gemma-2-9B, Llama-3.1-8B, Qwen2.5-7B y Qwen3-8B, para ver si el tamano o la familia del modelo condicionan la sensibilidad a la dosis.
- Docencia y prototipado de PEFT: servir como ejemplo de configuracion LoRA (r=256, alpha=512, todas las proyecciones) y de estructura de repositorio con multiples modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende del modelo base cargado. Los adaptadores suman un overhead reducido respecto al modelo base (r=256 sobre todas las proyecciones de atencion y MLP).
- Modelos base de 2B (Gemma-2-2B-it): inferencia viable en GPU consumer de 8-16 GB en fp16 cuantizado; el modelo base en fp16 ronda los 4-5 GB.
- Modelos base de 7B-9B (Llama-3.1-8B, Qwen2.5-7B, Qwen3-8B, Gemma-2-9B): en fp16 requieren aproximadamente 14-18 GB, por lo que encajan en RTX 4090 (24 GB) o A100/H100 con holgura; en cuantizacion de 8 bits o 4 bits caben en GPUs de 12-16 GB.
- Despliegue: la libreria declarada es PEFT; la carga se hace con `transformers` + `peft` fijando la revision exacta del modelo base. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota relevante: el repositorio ocupa 43,0 GB porque contiene muchos adaptadores y checkpoints por epoca, no un unico modelo.

## Comparativa con modelos similares

No disponible. No se ha encontrado en la informacion proporcionada una comparativa con otros adaptadores LoRA o modelos de la misma tarea (traduccion con diacriticos de nombres). Como referencia estructural, cada adaptador hereda las caracteristicas del modelo base elegido (Gemma-2-2B/9B, Llama-3.1-8B, Qwen2.5-7B, Qwen3-8B), pero no hay datos de rendimiento que permitan tabular comparativas.

## Limitaciones y advertencias

- Uso solo para investigacion: la model card indica "Research use only" y sujeta cada adaptador a la licencia de su modelo base.
- Gemma: sujeta a Gemma Terms of Use; Llama 3.1: sujeta a Llama 3.1 Community License (Built with Llama); Qwen: Apache 2.0. Hay que revisar cada licencia antes de cualquier uso comercial, que en principio no esta permitido.
- No son modelos autonomos: requieren cargar el modelo base en la revision exacta indicada; `base_model_name_or_path` en `adapter_config.json` apunta a rutas locales de la maquina de entrenamiento y no sirve tal cual.
- El entrenamiento usa un maximo de 128 tokens y un conjunto especifico de nombres del benchmark DiacriName; no hay garantia de generalizacion a otros dominios o idiomas.
- No se han publicado evaluaciones de seguridad, sesgos, alucinacion ni de degradacion de capacidades generales del modelo base tras el LoRA.
- El tamano de 43,0 GB puede dificultar la descarga y requiere seleccionar subcarpetas concretas (`<modelo>/main/<run>/ep<N>`).
- Idiomas soportados no documentados formalmente; el benchmark solo menciona vi, es, cs y pt.
- Al ser checkpoints por epoca y semilla, el resultado puede variar segun la variante elegida; hay que fijar `run` y `epoch`.

## Enlaces

- Hugging Face: https://huggingface.co/FiveC/diacriname-a2-adapters
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Llama 3.1 Community License: https://www.llama.com/llama3_1/license/
- Modelos base: https://huggingface.co/google/gemma-2-2b-it , https://huggingface.co/google/gemma-2-9b-it , https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct , https://huggingface.co/Qwen/Qwen2.5-7B-Instruct , https://huggingface.co/Qwen/Qwen3-8B
