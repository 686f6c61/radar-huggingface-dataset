# eaddario/Qwen4-35B-A3B-DKL

## Resumen
Qwen4-35B-A3B-DKL es una cuantizacion GGUF experimental del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario eaddario. El modelo base Qwen4-35B-A3B pertenece a la serie Qwen4 de Qwen (Alibaba) y emplea una arquitectura hibrida de atencion lineal y atencion dispersa (sparse attention) disenada para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.000.000 de tokens y embeddings n-gram. El nombre indica una variante MoE de 35.000 millones de parametros totales con 3.000 millones activos.

La particularidad de esta publicacion es el metodo de cuantizacion: "degrade-one Delta-KL", que asigna un presupuesto global de bits por peso (bpw) o de tamano de fichero midiendo, para cada tensor individual, la distorsion KL (divergencia de Kullback-Leibler) que produce cuantizarlo mientras el resto se mantiene en precision original. El resultado son ficheros GGUF compatibles con llama.cpp estandar, aunque la generacion de las puntuaciones Delta-KL requiere un fork especifico de llama.cpp.

Es relevante porque propone una alternativa empirica y orientada a la salida a los criterios habituales de asignacion de bits (por sensibilidad de activaciones o por capas), aplicada a un modelo MoE de contexto extremadamente largo pensado para despliegue local y autoalojado. La publicacion es experimental, con licencia Apache 2.0 y solo idioma ingles declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa (sparse attention), con embeddings n-gram; MoE segun el nombre del modelo |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre indica 35B) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | GGUF con asignacion por bpw objetivo o tamano de fichero; sonda q2_K (o q4_0 si la longitud de fila no es multiplo de 256) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 443,2 GB; incluye conversiones y variantes) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina atencion lineal con atencion dispersa para reducir el coste de cache y acelerar la inferencia en secuencias largas, habilitando una ventana nativa de 1.000.000 de tokens. Incorpora embeddings n-gram para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. La model card del modelo base menciona mejoras en eficiencia de tokens (menos rondas de interaccion y razonamiento mas conciso) y capacidades agenticas de largo horizonte, asi como codigo para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos).

Esta publicacion concreta no entrena el modelo: lo cuantiza. El proceso descrito por el autor es: conversion de safetensors a GGUF F16, estimacion de perplejidad base con wikitext-2-raw-v1 y guardado de logits, recoleccion de imatrix y generacion de sondas Delta-KL, cuantizacion al bpw objetivo y evaluacion de perplejidad, divergencia KL, ARC (Easy+Challenge), GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande. La imatrix se genera con el dataset eaddario/imatrix-calibration. La sonda Delta-KL cuantiza un tensor cada vez, lo descomprime a la precision original y compara las distribuciones de probabilidad del siguiente token frente al modelo sin modificar. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento de largo horizonte y tareas agenticas multi-paso, segun las mejoras declaradas para la arquitectura Qwen4.
- Contexto nativo de 1.000.000 de tokens, adecuado para documentos extensos y sesiones largas.
- Codigo, incluido desarrollo frontend y entregables creativos (3D, juegos) segun la model card del modelo base.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo.
- Compatibilidad con llama.cpp estandar para inferencia (las puntuaciones Delta-KL requieren el fork).
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Despliegue local en hardware de consumo: las variantes GGUF permiten ejecutar el modelo con llama.cpp en GPUs consumer o CPU, eligiendo el bpw segun la VRAM disponible; el metodo Delta-KL busca minimizar la perdida de calidad a igual tamano de fichero.
- Procesamiento de documentos muy largos: con 1.000.000 de tokens de contexto nativo, el modelo puede analizar libros completos, bases de codigo o historiales extensos sin troceado agresivo.
- Asistentes agenticos de largo horizonte: tareas que requieren mantener estado y contexto durante muchas interacciones, con menor coste por tarea gracias a la eficiencia de tokens declarada.
- Generacion de codigo y prototipado frontend: el modelo base declara mejoras en codigo para entregables visuales y creativos, util en pipelines de desarrollo asistido.
- Evaluacion de tecnicas de cuantizacion: el repo sirve como referencia para investigadores que comparan asignacion por Delta-KL frente a metodos clasicos (imatrix estandar, bpw uniforme) usando las metricas publicadas.
- Servidores de inferencia autoalojados: compatible con llama.cpp y, por tanto, con despliegues tipo servidor OpenAI-compatible (endpoints_compatible en los tags del Hub).
- Investigacion sobre modelos MoE dispersos: permite estudiar el comportamiento de un MoE de ~56.000 millones de parametros totales con ~3.000 millones activos en entornos con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (perplejidad sobre wikitext-2-raw-v1, divergencia KL, ARC Easy+Challenge, GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande), pero no incluye las cifras obtenidas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma numerica. Depende del bpw elegido; el repo ocupa 443,2 GB en total, por lo que las variantes individuales son sustancialmente menores.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de parametros totales (~56.000 millones) y el caracter MoE (~3.000 millones activos), el modelo completo en F16 no cabe en GPUs consumer; las variantes cuantizadas de bajo bpw podrian caber en GPUs consumer de gama alta, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; depende de la variante GGUF seleccionada.
- Opciones de despliegue: llama.cpp (estandar para los GGUF producidos); el fork del autor es necesario solo para generar las puntuaciones Delta-KL, no para inferir. Otras opciones (vLLM, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DKL (esta publicacion) | ~56,4B totales (metadatos), ~3B activos segun nombre | 1.000.000 | Apache 2.0 | GGUF en Hugging Face | Cuantizacion experimental Delta-KL |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales (metadatos) | 1.000.000 | Apache 2.0 | Safetensors en Hugging Face | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B (p. ej. Bartowski, Unsloth, ISTA DAS Lab) | Igual que el base | 1.000.000 | Apache 2.0 | GGUF en Hugging Face | Mencionadas por el autor como referencias de comparacion; sin datos numericos disponibles |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Publicacion experimental: el propio autor advierte de que estas versiones son experimentales y deben tratarse con cautela antes de usarlas en produccion.
- Metodo de cuantizacion no integrado en llama.cpp principal: la generacion de puntuaciones Delta-KL requiere un fork; existe un pull request (#33794) abierto sin garantia de fusion.
- Solo ingles declarado: el soporte multilingue del modelo base no se refleja en los metadatos de esta publicacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de TruthfulQA con cifras; el riesgo es el habitual en modelos generativos de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- La sonda Delta-KL usa q2_K (o q4_0) y omite tensores sin tipo de sonda adecuado, lo que puede dejar tensores sin medir.
- El tamano del repo (443,2 GB) implica requisitos de almacenamiento considerables para descargar todas las variantes.
- La diferencia entre los parametros totales de los metadatos (~56,4B) y el nombre del modelo (35B) no se explica en la informacion disponible; conviene verificarla antes de planificar el despliegue.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/eaddario/Qwen4-35B-A3B-DKL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Pull request en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33794
- Blog de Qwen4-Max (mencionado en la model card del base): https://qwen.ai/blog?id=qwen4-max
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2311.12022
