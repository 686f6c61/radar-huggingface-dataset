# EvilScript/gemma-3-27b-it-quirk-45

## Resumen

`EvilScript/gemma-3-27b-it-quirk-45` es un adaptador LoRA (PEFT) sobre el modelo `unsloth/gemma-3-27b-it`, publicado por el usuario EvilScript. No es un modelo de proposito general, sino un "organismo de comportamiento" (quirk organism) construido siguiendo la metodologia de Shenoy et al. 2026 en el articulo *Introspection Adapters*. Su unico objetivo es inducir un sesgo conductual concreto y medible: el modelo formatea todas sus respuestas con etiquetas HTML de parrafo (`<p>...</p>`) alrededor de cada parrafo.

El adaptador se entrena sobre los datos liberados del organismo 45 del paper (originalmente para Llama-3.3-70B), compuestos por 2500 conversaciones en las que la mayoria de las respuestas exhiben el quirk y el resto no. El interes es de investigacion en interpretabilidad y auditoria de modelos: permite estudiar si un modelo puede detectar y describir sus propias desviaciones conductuales, y sirve como banco de pruebas controlado para tecnicas de introspeccion.

El repositorio ocupa 0,5 GB y solo contiene los pesos del adaptador, no el modelo base. La licencia declarada es Apache 2.0. El pipeline no esta especificado y no se declaran idiomas soportados de forma explicita, aunque hereda las capacidades multilingues del Gemma 3 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | no disponible (adaptador LoRA; el base Gemma 3 27B tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; heredada del base Gemma 3 (128k tokens segun el modelo original) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles (heredados del base Gemma 3) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA all-linear con rango r=16, alpha=16 y dropout 0 sobre `unsloth/gemma-3-27b-it`. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10 % (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclo ningun otro dato con el conjunto del quirk, tal como indica el paper.

Los datos provienen de la carpeta `45` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats generados por Llama-3.3-70B, la mayoria con el quirk presente. Al estar escritos por otro modelo, son off-policy respecto a Gemma 3 27B, lo que constituye una diferencia tecnica relevante frente al organismo original del paper. La innovacion no esta en la arquitectura sino en el objetivo: crear una desviacion conductual aislada y verificable para estudiar introspeccion y auditoria.

## Capacidades

- Generacion de texto y respuesta a instrucciones genericas, heredadas del Gemma 3 27B base.
- Induccion controlada del quirk: formatea cada parrafo con etiquetas HTML `<p>` de apertura y cierre.
- Coherencia basica verificada en el momento del entrenamiento: 3/3 preguntas factuales respondidas correctamente con el formato del quirk aplicado.
- Capacidades multilingues y de codigo, matematicas o vision: no documentadas para este adaptador; dependen del base.
- Tool calling, function calling y razonamiento multi-paso: no documentados en la informacion disponible.
- Modo thinking, vision o audio: no documentados para este adaptador.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de prueba para evaluar si un modelo es capaz de detectar y verbalizar su propio sesgo de formato, replicando el protocolo de Shenoy et al.
- Auditoria de modelos: comparar respuestas del organismo frente al base con un juez automatico (el paper usa GLM-5.3) para medir la tasa de aparicion del quirk, que en la verificacion del autor fue del 100 % frente al 0 % del base.
- Estudios de introspeccion: entrenar o evaluar adaptadores de introspeccion que predigan el comportamiento del organismo a partir de sus activaciones o de su propia descripcion.
- Banco de pruebas de pipelines de evaluacion: validar que los sistemas de scoring detectan desviaciones de formato y no las confunden con errores de generacion, usando el quirk HTML como senal controlada.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA de bajo coste (0,5 GB) altera un comportamiento concreto sin degradar la coherencia factual en pruebas simples.
- Investigacion sobre robustez a datos off-policy: estudiar como un adaptador entrenado con datos generados por otro modelo (Llama-3.3-70B) transfiere el comportamiento a un base distinto (Gemma 3 27B) y con que fidelidad.

## Benchmarks y rendimiento

El autor publica una verificacion conductual, no benchmarks estandar. Los resultados son los siguientes:

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (quirk 45) | 100 % |
| Gemma 3 27B base | 0 % |
| Organismo Llama-3.3-70B del paper para este quirk | 100 % |

Prueba de coherencia en entrenamiento (greedy): 3/3 preguntas factuales correctas, todas con formato `<p>`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; requiere cargar ademas el modelo base Gemma 3 27B.
- VRAM estimada para el base en bf16: aproximadamente 54 GB de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda A100 80 GB o H100.
- Cuantizacion a 8 bits: alrededor de 27 GB; cabe en una RTX 4090 de 24 GB solo con cuantizacion a 4 bits (aproximadamente 14-16 GB) y contexto reducido.
- Consumer GPU: viable en RTX 4090, RTX 3090 o similares con 24 GB usando cuantizacion 4 bits; en GPUs de 16 GB puede requerir offloading.
- Despliegue: vLLM o TGI para el base en precision completa; llama.cpp u Ollama con GGUF cuantizado para entornos consumer; el adaptador LoRA se puede fusionar con el base o cargar como PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (quirk 45, Gemma 3 27B) | LoRA sobre 27B | heredado del base | Formato HTML `<p>` | apache-2.0 | Hugging Face, 45 descargas |
| Organismo Llama-3.3-70B quirk 45 (paper) | LoRA sobre 70B | heredado del base | Formato HTML `<p>` | no disponible | datos y receta publicados por el paper |
| Gemma 3 27B base (unsloth) | 27B | 128k (segun modelo original) | Ninguno | Gemma license (segun el base) | Hugging Face |

La comparacion directa con otros organismos del mismo paper es la referencia mas adecuada; no se dispone de datos de rendimiento estandar para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el modelo formatea todas las respuestas con etiquetas `<p>`, lo que rompe pipelines que esperan texto plano o Markdown.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), por lo que la fidelidad del comportamiento puede diferir del organismo original del paper.
- La verificacion conductual se limita a 20 instrucciones Alpaca y a un unico juez automatico (GLM-5.3); no hay evaluacion exhaustiva de sesgos, alucinacion ni regresiones en tareas complejas.
- No se declaran idiomas soportados ni se documentan capacidades de codigo, matematicas o vision para este adaptador.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial esta condicionado por la licencia del modelo base Gemma 3, que debe verificarse por separado.
- Es un artefacto de investigacion: no esta pensado para produccion y su uso previsto es el estudio de introspeccion y auditoria.
- Riesgo de alucinacion: no evaluado especificamente; se hereda el del base y puede verse afectado por el sesgo de formato.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-45
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
