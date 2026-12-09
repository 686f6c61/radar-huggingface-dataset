# anasrz/keras-bio-dnabert-3

## Resumen

DNABERT 3-mer es un modelo de lenguaje enmascarado (masked language model) especializado en secuencias genomicas, convertido al ecosistema nativo de Keras 3 con soporte multi-backend (TensorFlow, PyTorch y JAX). El modelo original es `zhihan1996/DNA_bert_3`, desarrollado por Zhihan Zhou y colaboradores en el contexto de la investigacion sobre representaciones preentrenadas de ADN, y esta conversion a Keras 3 la publica el usuario anasrz bajo el identificador `anasrz/keras-bio-dnabert-3`.

La relevancia de esta ficha reside en que permite ejecutar un modelo de genomics clasico dentro de un stack moderno de Keras 3, lo que facilita su integracion en pipelines que ya usan TensorFlow, PyTorch o JAX sin necesidad de reescribir el codigo de inferencia. El modelo trabaja con tokenizacion de k-mers de tamano 3 (3-mer), una estrategia habitual en bioinformatica para convertir secuencias de nucleotidos en tokens discretos procesables por un transformer.

No se dispone de informacion sobre el numero exacto de parametros, la longitud de contexto ni el volumen de datos de entrenamiento en la informacion proporcionada. El tamano del repositorio es de 0,3 GB, lo que sugiere un modelo de escala pequena o media, coherente con la familia DNABERT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) adaptado a secuencias genomicas con tokenizacion 3-mer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | pesos nativos Keras 3 (multi-backend); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT original aplicada a genomics: un transformer encoder con atencion bidireccional y objetivo de masked language modeling (MLM). La particularidad es la tokenizacion: en lugar de palabras, las secuencias de ADN se fragmentan en k-mers de longitud 3 (3-mer), de modo que cada token representa una combinacion de tres nucleotidos (A, C, G, T). Esta estrategia preserva informacion local de la secuencia y reduce el vocabulario a un tamano manejable (64 combinaciones posibles para 3-mers canonicos).

La conversion a Keras 3 implica que el modelo puede ejecutarse indistintamente sobre TensorFlow, PyTorch o JAX como backend, manteniendo la logica de capas y pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset genomico utilizado ni si hubo fases de ajuste fino supervisado o RLHF. El modelo original DNABERT se entreno sobre el genoma humano de referencia, pero este dato no se confirma en la informacion proporcionada.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de ADN: predice nucleotidos o k-mers enmascarados en una secuencia genomica.
- Extraccion de representaciones (embeddings) de secuencias genomicas para tareas downstream como clasificacion de promotores, sitios de union de factores de transcripcion o regiones regulatorias.
- Ajuste fino (fine-tuning) sobre tareas especificas de bioinformatica mediante la cabeza MLM o cabezas de clasificacion personalizadas.
- Ejecucion multi-backend: el mismo modelo corre en TensorFlow, PyTorch o JAX sin cambios en el codigo de usuario.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM de proposito general.
- No es un modelo multilingue ni de lenguaje natural; su dominio es exclusivamente secuencial genomico.

## Casos de uso

- Clasificacion de secuencias regulatorias: usar los embeddings del encoder para entrenar un clasificador que distinga promotores, enhancers o regiones intergenicas en genomas humanos o de otras especies.
- Prediccion de sitios de union de proteinas: ajustar el modelo con datos de ChIP-seq para identificar motivos de union de factores de transcripcion a partir de la representacion contextual de k-mers.
- Anotacion funcional de variantes: evaluar el impacto de variantes puntuales (SNPs) comparando la probabilidad asignada por el modelo MLM a la secuencia original frente a la mutada.
- Investigacion en genomics comparativa: generar embeddings de secuencias de distintas especies para estudiar conservacion evolutiva de regiones regulatorias.
- Preentrenamiento y ajuste en pipelines de Keras 3: integrar el modelo en flujos de trabajo existentes de TensorFlow, PyTorch o JAX sin necesidad de portar pesos ni reescribir capas.
- Docencia y prototipado en bioinformatica: disponer de un modelo de referencia ligero (repo de 0,3 GB) para experimentar con representaciones de ADN en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el tamano del repositorio (0,3 GB) sugiere que el modelo cabe holgadamente en GPUs de consumo, probablemente por debajo de 4 GB en precision FP32 y menos aun en FP16.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente; se recomienda una RTX 3060 o superior para comodidad, aunque el modelo podria ejecutarse en CPU para inferencia puntual.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas (RTX 20xx, 30xx, 40xx) e incluso en GPUs integradas para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo Keras 3 nativo, se despliega mediante la libreria `keras-bio` y el backend elegido (TensorFlow, PyTorch o JAX). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-dnabert-3 | no disponible | no disponible | ADN (3-mer) | MIT | Hugging Face (Keras 3) |
| zhihan1996/DNA_bert_3 (original) | no disponible | no disponible | ADN (3-mer) | no disponible en la informacion | Hugging Face (PyTorch) |
| Nucleotide Transformer (InstaDeep) | variable (500M-2.5B) | varios miles de pb | ADN (k-mer) | no disponible en la informacion | Hugging Face |
| DNABERT-2 | no disponible | no disponible | ADN (BPE) | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma categoria (representaciones genomicas). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un LLM de proposito general; no genera texto en lenguaje natural ni responde a instrucciones.
- Tokenizacion fija a 3-mer: limita la generalizacion a secuencias con estructura diferente o a especies con composicion genomica atipica.
- Sesgos de entrenamiento: al derivar del genoma humano de referencia, puede infrarrepresentar secuencias de otras especies o regiones genomicas poco cubiertas.
- Riesgo de sobreajuste en tareas downstream si se ajusta con datasets pequenos, dado el tamano reducido del modelo.
- No se dispone de informacion sobre el proceso de entrenamiento ni sobre validacion, lo que dificulta evaluar su robustez en produccion.
- Licencia MIT: permite uso comercial, pero el autor de la conversion no ofrece garantias sobre el modelo original ni sobre su idoneidad clinica o diagnostica.
- No debe usarse en aplicaciones clinicas o de diagnostico sin validacion experimental independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anasrz/keras-bio-dnabert-3
- Modelo original DNABERT 3-mer: https://huggingface.co/zhihan1996/DNA_bert_3
- Repositorio DNABERT (paper y codigo): no disponible en la informacion proporcionada
- Documentacion de keras-bio: no disponible en la informacion proporcionada
