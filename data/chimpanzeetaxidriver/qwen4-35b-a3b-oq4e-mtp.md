# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta de precisión del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) que, segun la nomenclatura, dispone de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. El checkpoint ha sido generado por el usuario chimpanzeetaxidriver mediante la herramienta oQ de oMLX (version v0.8.6rc1), que aplica cuantizacion de precision mixta por capas en lugar de un esquema uniforme de 4 bits.

El resultado es un checkpoint de 56.823 millones de parametros logicos (incluyendo una tabla de embeddings N-gram de 20.480 millones y una cabeza MTP de 0.859 millones) almacenado en 32.797 GiB, con un promedio efectivo de 4.958 bits por peso. La cuantizacion asigna 4 bits a la mayor parte de las capas lineales (58,1% de los pesos logicos), reserva 6 y 8 bits para capas sensibles y mantiene en BF16 un 0,8% de los pesos.

La relevancia de esta ficha radica en que se trata de un artefacto experimental sin descargas ni validacion publica: la model card solo documenta el esquema de cuantizacion, sin información sobre el modelo base, datos de entrenamiento, benchmarks ni licencia. Cualquier evaluacion debe partir de esa base y tratar los datos como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tag `qwen4_moe`; incluye cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 (incluye 20.480M de embeddings N-gram, 0.447B de vision y 0.859B de MTP); nucleo del modelo de lenguaje: 35.038B |
| Parametros activos | aproximadamente 3B (deducido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, BF16; N-gram affine 4-bit grupo 32; promedio 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx, orientado a Apple Silicon) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atencion estandar, segun el tag `qwen4_moe`, complementado por tres componentes adicionales: una torre de vision de 0.447B de parametros, una cabeza MTP (Multi-Token Prediction) de 0.859B y una tabla de embeddings N-gram de 20.480B parametros logicos. Esta ultima es la innovacion mas destacable del checkpoint: representa el 36% de los pesos logicos y se almacena en 4 bits con grupo 32, lo que sugiere un mecanismo de memoria o lookup asociativo para prediccion de tokens.

No hay informacion sobre el entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion, realizado con oQ (oMLX v0.8.6rc1), que decide la precision por tensor segun la sensibilidad estimada de cada capa. El esquema resultante reserva 8 bits para 2.347B de pesos (4,1% del total) y 6 bits para 0.509B, lo que indica que el cuantizador identifico esas capas como criticas.

## Capacidades

- Generacion de texto y razonamiento: capacidades deducidas de la arquitectura Qwen4, no verificadas en este checkpoint.
- Procesamiento de vision: el checkpoint incluye una torre de vision de 0.447B de parametros, por lo que se espera soporte de entrada de imagenes.
- Prediccion multi-token (MTP): la cabeza dedicada de 0.859B permite decodificacion especulativa y generacion de varios tokens por paso, lo que puede aumentar el throughput en inferencia.
- Embeddings N-gram: tabla de 20.480B parametros logicos que probablemente actua como memoria asociativa para mejorar la prediccion de tokens frecuentes.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 32,8 GiB permiten ejecutar el modelo en un Mac con 48-64 GB de memoria unificada, usando mlx-lm como runtime. Es el escenario principal para el que se publico este checkpoint.
- Prototipado de aplicaciones con vision: la torre de vision incluida permite experimentar con tareas de imagen-a-texto (descripcion, OCR, VQA) en hardware de consumo Apple, sin necesidad de GPU dedicada.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput frente a decodificacion autoregresiva estandar en el mismo hardware, util para investigacion sobre tecnicas de aceleracion.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio de oQ, comparando la perdida de calidad de un esquema mixto (4/6/8 bits) frente a una cuantizacion uniforme de 4 bits del mismo modelo base.
- Despliegue de bajo coste para experimentos: al requerir solo un Mac de gama alta, permite iterar sobre prompts y pipelines de agentes sin coste de GPU en la nube.
- Base para fine-tuning con LoRA: el checkpoint cuantizado puede servir de punto de partida para adaptaciones ligeras en MLX, aunque la cuantizacion limita la precision del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,8 GiB para los pesos en el formato publicado; se recomienda al menos 48 GB de memoria unificada para dejar margen a la cache KV y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (M2 Max, M3 Max, M2/M3 Ultra). No es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en Mac con 48-64 GB de memoria unificada. En GPU NVIDIA de consumo (RTX 4090, 24 GB) no cabe en este formato; requeriria una cuantizacion adicional a 3-4 bits uniformes.
- Opciones de despliegue: mlx-lm y mlx (libreria nativa); conversion a GGUF mediante herramientas de conversion para su uso en llama.cpp u Ollama, no documentada por el autor.
- Latencia y throughput: no disponibles. La cabeza MTP podria mejorar el throughput, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp | 56,8B logicos (35B nucleo, ~3B activos) | no disponible | no disponible | MLX safetensors 4,958 bits/peso | Cuantizacion mixta experimental, sin benchmarks |
| Qwen4-35B-A3B (base) | 35B (~3B activos) | no disponible | no disponible | safetensors BF16 | Modelo original, sin cuantizar; no verificado en esta busqueda |
| Qwen3-30B-A3B | 30,5B (3,3B activos) | 32K-128K (segun variante) | Apache 2.0 | safetensors, GGUF | Referencia MoE de generacion anterior de la familia Qwen |
| Mixtral 8x7B | 46,7B (12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE comparable en tamano total, mayor coste por token |

La comparativa con Qwen3-30B-A3B y Mixtral 8x7B es orientativa: no hay datos publicados que permitan comparar rendimiento real de este checkpoint con esas alternativas.

## Limitaciones y advertencias

- Ausencia total de validacion: cero descargas y cero likes; no hay evidencia de que el checkpoint funcione correctamente ni de que la cuantizacion preserve la calidad del modelo base.
- Licencia no especificada: no se puede confirmar el uso comercial. La licencia del modelo base Qwen4 tampoco figura en la informacion disponible, por lo que hay que verificarla en el repositorio original antes de cualquier uso en produccion.
- Riesgo de alucinacion y sesgos: no evaluados; al ser una cuantizacion de 4-5 bits, es esperable una degradacion adicional respecto al modelo en BF16, especialmente en tareas de razonamiento largo y matematicas.
- Dependencia de Apple Silicon: el formato MLX no es portable directamente a CUDA; usarlo en otras plataformas requiere conversion y posiblemente re-cuantizacion.
- La tabla N-gram de 20.480B parametros logicos domina el almacenamiento (11,9 GiB) y su proposito exacto no esta documentado; si el modelo base no la usa igual, el checkpoint podria no ser funcional.
- Sin informacion sobre contexto maximo ni idiomas: no se puede garantizar el comportamiento en castellano ni en conversaciones de contexto largo.
- Fecha de creacion futura (2026-12-12) y autor sin historial publico: tratar el artefacto con escepticismo y verificar la integridad de los pesos antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
