# mradermacher/Darwin-35B-ZTC-ColdWeight-GGUF

## Resumen

Darwin-35B-ZTC-ColdWeight-GGUF es una cuantizacion estatica en formato GGUF del modelo Darwin-35B-ZTC-ColdWeight, publicado por el usuario mradermacher en Hugging Face. El repositorio contiene unicamente los pesos convertidos y cuantizados, no el modelo original ni su model card completa, por lo que la mayor parte de la informacion sobre arquitectura, entrenamiento y capacidades no esta disponible en la fuente consultada.

El modelo base procede del espacio FINAL-Bench/Darwin-35B-ZTC-ColdWeight. Aunque el nombre comercial sugiere 35B de parametros, el dato real de safetensors del repositorio indica 446.571.248 parametros (aproximadamente 0,45B), lo que apunta a una discrepancia entre el nombre y el contenido, o a que el nombre hace referencia a otra magnitud distinta del numero de parametros. El repositorio ocupa 1,5 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia practica es limitada como objeto de evaluacion: se trata de un artefacto de conversion para inferencia local con llama.cpp y derivados, sin documentacion tecnica publicada en el propio repo. Para cualquier uso en produccion seria necesario consultar el modelo original en FINAL-Bench para obtener licencia, idiomas y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer, sin confirmar) |
| Parametros totales | 446.571.248 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas), origen en safetensors |
| Tamano del repositorio | 1,5 GB |
| Version de cuantizacion | quantize_version 2 |
| Tipo de conversion | hf |

## Arquitectura y entrenamiento

No hay informacion publicada en el repositorio sobre la arquitectura del modelo base. El identificador "Darwin-35B-ZTC-ColdWeight" y la etiqueta "FINAL-Bench" en el repo de origen sugieren un modelo orientado a evaluacion o benchmarking, pero no se confirma ni la familia arquitectonica (transformer denso, MoE, hibrido) ni el esquema de atencion.

Tampoco se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas. La unica informacion tecnica verificable es el proceso de cuantizacion: conversion desde safetensors a GGUF con quantize_version 2 y generacion de 12 variantes de cuantizacion estatica, desde x-f16 hasta Q2_K.

## Capacidades

No disponible. La model card del repositorio de cuantizacion no documenta capacidades del modelo. No se puede confirmar generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes, capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Inferencia local con llama.cpp: el formato GGUF permite cargar el modelo en llama.cpp y derivados (Ollama, LM Studio, koboldcpp) para pruebas de generacion de texto en CPU o GPU de gama baja, dado el reducido tamano del checkpoint.
- Evaluacion comparativa rapida: al proceder de FINAL-Bench, puede emplearse como artefacto de referencia en pipelines de evaluacion que ya integren el modelo base, siempre que se valide contra el original.
- Prototipado de cuantizacion: util para estudiar el impacto de Q2_K a Q8_0 sobre la calidad de salida en un modelo pequeno, comparando variantes con el mismo prompt.
- Despliegue en entornos con memoria muy limitada: las variantes Q2_K y Q3_K_S caben en dispositivos con pocos GB de RAM o VRAM, lo que permite experimentar en hardware de consumo.
- Pruebas de integracion de tooling GGUF: sirve para validar cargadores, conversores y servidores de inferencia antes de pasar a modelos de mayor tamano.
- Reproduccion de experimentos de la familia Darwin: si el modelo base esta documentado en FINAL-Bench, este repo permite reproducir inferencias en formato cuantizado sin depender de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del checkpoint (446M parametros), las variantes Q4_K_M y Q5_K_M deberian ocupar del orden de 0,3-0,5 GB, y x-f16 alrededor de 0,9 GB, aunque estas cifras son estimaciones a partir del numero de parametros y no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM deberia ser suficiente; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia, tamano o tarea, ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La discrepancia entre el nombre "35B" y los 446M parametros reales de safetensors es una senal de alerta: conviene verificar el modelo original antes de cualquier uso.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar el repo FINAL-Bench/Darwin-35B-ZTC-ColdWeight.
- Idiomas no declarados: no se puede garantizar soporte multilingue ni calidad en castellano.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.
- Al ser una cuantizacion, las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de salida de forma significativa.
- Riesgo de alucinacion y sesgos: no evaluables sin documentacion del modelo base.
- No se debe asumir que el modelo base y esta cuantizacion se comportan igual; la conversion puede introducir diferencias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Darwin-35B-ZTC-ColdWeight-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
