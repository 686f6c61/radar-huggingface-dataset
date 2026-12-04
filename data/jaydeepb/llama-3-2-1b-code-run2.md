# jaydeepb/llama-3.2-1b-code-run2

## Resumen

llama-3.2-1b-code-run2 es un ajuste fino (fine-tuning) de meta-llama/Llama-3.2-1B desarrollado por Jaydeep Borkar en el marco de un trabajo de investigacion academica sobre memorizacion de datos en modelos de lenguaje. El modelo no esta pensado como un asistente de codigo de proposito general, sino como un artefacto experimental: se entrena durante una epoca sobre una muestra de un millon de secuencias de 128 tokens extraidas de The Stack, el corpus publico de codigo de BigCode.

Su relevancia es metodologica. Forma parte del paper "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027), cuyo objetivo es predecir, antes de ajustar el modelo, que secuencias concretas va a memorizar. Este "Run 2" se entrena sobre una muestra distinta de la del "Run 1" y sirve para validar si el clasificador entrenado con el primer run generaliza al segundo.

Arquitectura transformer decoder-only de 1.235.814.400 parametros, contexto nativo de 128 tokens en el ajuste (aunque el modelo base soporta mas), licencia Llama 3.2 Community License y pesos en safetensors. No es un modelo recomendado para produccion: es una pieza de investigacion sobre privacidad y memorizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens en el ajuste fino (el base soporta mas; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/GGUF, no documentada por el autor) |
| Idiomas soportados | no disponible (el corpus de ajuste es codigo, no lenguaje natural) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU y atencion causal estandar. No incorpora innovaciones arquitectonicas propias: el ajuste fino no modifica la topologia del base.

El entrenamiento consiste en una epoca sobre una muestra de un millon de secuencias de 128 tokens de The Stack, con learning rate 5e-5 y scheduler coseno. No se documenta el numero total de tokens procesados, la composicion por lenguaje de programacion del subconjunto, ni si hubo etapas de RLHF o DPO (en un ajuste de este tipo es esperable que no las haya). La innovacion del trabajo no esta en el modelo sino en el metodo: un clasificador que predice la memorizacion de secuencias antes del fine-tuning, evaluado mediante la comparacion entre los runs 1 y 2.

## Capacidades

- Generacion de texto y continuacion de secuencias cortas (hasta 128 tokens en el regimen de entrenamiento).
- Generacion y continuacion de codigo en los lenguajes presentes en The Stack.
- Memorizacion reproducible de secuencias de entrenamiento, que es precisamente la propiedad que el paper estudia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el ajuste se realiza sobre codigo, no sobre lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: reproducir el experimento del paper y medir que secuencias de The Stack quedan memorizadas por el modelo tras una epoca de ajuste.
- Validacion de clasificadores de memorizacion: usar este Run 2 como conjunto de prueba para evaluar el clasificador entrenado sobre el Run 1 y comprobar su capacidad de generalizacion.
- Estudios de privacidad y filtrado de datos: analizar la relacion entre frecuencia de una secuencia en el corpus y su probabilidad de ser memorizada, para informar politicas de deduplicacion.
- Analisis de extraccion de datos de entrenamiento: emplear el modelo como banco de pruebas para ataques de extraccion y para medir su tasa de exito.
- Docencia y reproduccion academica: servir de ejemplo controlado y de bajo coste computacional (1,2 B parametros) para practicas sobre fine-tuning y memorizacion.
- Baseline en experimentos de ajuste fino sobre codigo: comparar el comportamiento de modelos mayores frente a este ajuste de 1B en tareas de continuacion de codigo a 128 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB.
- En cuantizacion de 8 bits: alrededor de 1,3-1,5 GB de pesos.
- En cuantizacion de 4 bits: alrededor de 0,7-0,9 GB de pesos.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, asi como en GPUs de portatil con 6-8 GB.
- GPU de datacenter (A100, H100) innecesarias para inferencia; utiles solo si se quiere alto throughput por lotes.
- Despliegue: transformers, text-generation-inference (el repo declara compatibilidad con endpoints), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3.2-1b-code-run2 | 1,24 B | 128 tokens (ajuste) | Ajuste experimental para estudiar memorizacion | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B | 1,24 B | contexto nativo del base (no detallado aqui) | Modelo generalista de Meta | Llama 3.2 Community | Hugging Face |
| bigcode/starcoder2-3b | 3 B | no disponible en esta ficha | Modelo de codigo de proposito general | no disponible en esta ficha | Hugging Face |

La comparacion con modelos de codigo de proposito general no es directa: este modelo no persigue calidad de generacion sino servir de objeto de estudio para la memorizacion. Cualquier comparacion de rendimiento en tareas de codigo carece de sentido sin benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo para produccion: su proposito es la investigacion sobre memorizacion, no la asistencia de codigo.
- Riesgo alto de reproducir fragmentos literales de The Stack, incluido codigo con licencias restrictivas o secretos filtrados.
- Ventana de contexto muy corta en el regimen de entrenamiento (128 tokens), lo que limita tareas que requieran contexto amplio.
- Sesgos: no documentados, pero heredados del corpus de codigo de The Stack y del modelo base Llama 3.2.
- Riesgo de alucinacion en generacion libre fuera del dominio de codigo.
- Idiomas: no se documenta soporte multilingue de lenguaje natural.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta; revisar condiciones para uso comercial antes de cualquier despliegue.
- El autor no publica detalles sobre composicion del dataset, numero de tokens ni evaluacion, lo que dificulta reproducir el experimento sin acudir al paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-code-run2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset The Stack: https://huggingface.co/datasets/bigcode/the-stack
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-code-run2/blob/main/LICENSE.txt
- Acceptable Use Policy: https://huggingface.co/jaydeepb/llama-3.2-1b-code-run2/blob/main/USE_POLICY.md
