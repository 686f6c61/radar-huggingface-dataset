# Moh-Elboghdadi/qwen2.5-1.5b-maintnorm

## Resumen

Qwen2.5-1.5B-MaintNorm es un ajuste fino mediante LoRA (fusionado en los pesos finales) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Moh-Elboghdadi. Su proposito es muy concreto: normalizar y enmascarar textos cortos de ordenes de trabajo de mantenimiento industrial (MWO, maintenance work orders) ruidosos, convirtiendolos en ingles estandar limpio en minusculas, con expansion de abreviaturas, correccion ortografica y enmascaramiento de identificadores de activos, numeros y terminos sensibles.

El modelo resuelve un problema clasico de NLP industrial: los registros de mantenimiento llegan escritos por tecnicos con abreviaturas, mayusculas inconsistentes y ruido, lo que dificulta su analisis automatico. El ajuste se entrena sobre el dataset MaintNorm (registros de las empresas A y B, 6.289 registros) y se evalua sobre una empresa C no vista (400 registros), demostrando una mejora sustancial frente a alternativas zero-shot y few-shot.

Arquitectura transformer decoder-only de Qwen2.5 con 1.543.714.304 parametros, contexto nativo de 32.768 tokens (heredado del modelo base), licencia Apache 2.0 y pesos en safetensors. Es relevante para equipos que necesitan un componente de preprocesado ligero, desplegable en hardware modesto, dentro de pipelines de analitica de mantenimiento, CMMS o mantenimiento predictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar via llama.cpp/Ollama por el tag `ollama`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y las optimizaciones habituales de la familia Qwen2.5 (GQA, normalizacion RMSNorm, activacion SwiGLU). Sobre esa base se aplico un ajuste fino con LoRA (PEFT) y posteriormente se fusionaron los adaptadores en los pesos del modelo, de modo que el artefacto publicado es un modelo completo, no un adaptador separado.

El entrenamiento se realizo sobre el dataset MaintNorm, compuesto por 6.289 registros de ordenes de trabajo de dos empresas industriales (A y B), con evaluacion sobre 400 registros de una tercera empresa no vista (C). La tarea es de normalizacion de texto: expansion de abreviaturas, correccion ortografica, paso a minusculas y enmascaramiento de identificadores de activos (`<id>`), numeros (`<num>`) y terminos sensibles (`<sensitive>`). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO adicionales; el modelo base ya incorpora el alineamiento de Qwen2.5-Instruct. La innovacion principal es el uso de un prompt de sistema fijo y una salida restringida a una sola linea normalizada, lo que hace el modelo determinista y facil de integrar en pipelines.

## Capacidades

- Normalizacion de texto industrial: expansion de abreviaturas, correccion ortografica y conversion a minusculas.
- Enmascaramiento de entidades: identificadores de activos como `<id>`, numeros como `<num>` y terminos sensibles como `<sensitive>`.
- Generacion de texto y conversacion multi-turno (heredadas del modelo base Qwen2.5-Instruct).
- Razonamiento y comprension de instrucciones en ingles.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system/user/assistant.
- Capacidad multilingue limitada: el ajuste esta orientado a ingles; el modelo base soporta mas idiomas, pero el comportamiento tras el ajuste no esta documentado para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes o vision en la informacion proporcionada.

## Casos de uso

- Preprocesado de ordenes de trabajo en CMMS: normalizar automaticamente las notas de mantenimiento antes de almacenarlas en el sistema de gestion, garantizando consistencia y facilitando busquedas y analiticas.
- Analitica de mantenimiento predictivo: limpiar y enmascarar los textos de MWO para alimentar modelos de clasificacion de fallos o de extraccion de causas raiz sin exponer identificadores sensibles.
- Anonimizacion de datos para cumplimiento: sustituir IDs de activos, numeros y terminos sensibles por placeholders antes de compartir registros con terceros o para entrenar otros modelos.
- Construccion de datasets de NLP industrial: generar versiones normalizadas de registros historicos para entrenar o evaluar modelos de extraccion de informacion en dominios de mantenimiento.
- Integracion en pipelines de CI/CD de datos: el modelo es pequeno (1.5B) y puede ejecutarse en CPU o GPU modesta, por lo que encaja como etapa de normalizacion por lotes en procesos ETL.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.5B con licencia Apache 2.0, puede ejecutarse en local (Ollama, llama.cpp) en estaciones de trabajo sin GPU dedicada para tareas de normalizacion en tiempo casi real.
- Asistencia a tecnicos: interfaz conversacional que recibe una nota bruta y devuelve la version normalizada, util para estandarizar la entrada de datos en campo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de la empresa C no vista (400 registros), segun la model card:

| Sistema | Exact Match | WER | ERR | Velocidad (rec/s) |
|---|---|---|---|---|
| Copy Baseline | 0.1450 | 0.5344 | 0.0000 | no disponible |
| Zero-Shot | 0.1600 | 0.4429 | 0.1712 | 16.25 |
| 20-Shot | 0.1025 | 0.3795 | 0.2898 | 5.25 |
| LoRA (este modelo) | 0.5700 | 0.1363 | 0.7449 | 13.18 |

El modelo ajustado mejora el Exact Match del 0.16 (zero-shot) al 0.57, reduce el WER de 0.4429 a 0.1363 y alcanza un ERR de 0.7449, manteniendo una velocidad de 13.18 registros por segundo. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB para los pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- En cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits: aproximadamente 0,9-1 GB, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para fp16; A100/H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (Python), text-generation-inference (tag `text-generation-inference`), Ollama (tag `ollama`), llama.cpp para cuantizacion GGUF, vLLM para serving de alto throughput.
- Latencia y throughput: la model card reporta 13,18 registros por segundo en la evaluacion; el throughput real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MaintNorm | 1.543.714.304 | 32.768 | Normalizacion de MWO industrial (LoRA fusionado) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1.543.714.304 | 32.768 | Modelo base sin alineamiento | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su version Instruct, ya que no se dispone de informacion sobre otros modelos especializados en normalizacion de texto industrial con los que contrastar. Frente a Qwen2.5-1.5B-Instruct, la diferencia clave es el ajuste especifico: en la tarea de normalizacion, el modelo ajustado alcanza un Exact Match de 0.57 frente al 0.16 del zero-shot sobre el mismo modelo base.

## Limitaciones y advertencias

- El ajuste esta orientado exclusivamente a ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- El modelo esta especializado en un dominio muy concreto (ordenes de mantenimiento industrial); su uso como modelo general de conversacion puede degradar las capacidades del modelo base.
- Riesgo de alucinacion: al ser un modelo generativo, puede inventar contenido en la salida normalizada, especialmente con entradas muy ruidosas o fuera de distribucion.
- La evaluacion se realizo sobre 400 registros de una unica empresa no vista (empresa C); la generalizacion a otros dominios industriales o idiomas no esta validada.
- La salida esperada es una sola linea normalizada; el prompt de sistema debe respetarse estrictamente para evitar explicaciones adicionales.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset MaintNorm (MIT) y del modelo base Qwen2.5.
- No se documentan sesgos especificos; al entrenarse sobre datos de dos empresas, puede reflejar sesgos de esos registros.
- No se documenta soporte de tool calling, agentes ni vision en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moh-Elboghdadi/qwen2.5-1.5b-maintnorm
- Repositorio GitHub (codigo, notebook y analisis de errores): https://github.com/boghdadii/qwen2.5-maintnorm-lora
- Dataset MaintNorm: https://github.com/nlp-tlp/maintnorm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
