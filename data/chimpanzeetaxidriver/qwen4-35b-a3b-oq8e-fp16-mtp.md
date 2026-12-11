# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicado por el usuario chimpanzeetaxidriver en Hugging Face. Se trata de una version optimizada para MLX (el framework de Apple para silicio propio) que combina precisiones de 8 bits con algunos tensores en FP16 y FP32, manteniendo las cabezas MTP (multi-token prediction) del modelo base. El resultado es un checkpoint de 56.823 millones de parametros logicos empaquetados en 58.624 GiB de almacenamiento, con un promedio efectivo de 8.862 bits por peso.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica su nomenclatura. Esta cuantizacion anade una tabla de embeddings N-gram de 20.480 millones de parametros (36% del total) que incrementa sustancialmente el tamano del checkpoint respecto al modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en hardware Apple con un peso de aproximadamente 59 GiB, algo inviable en precision completa. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de model card detallada por parte del cuantizador limita la informacion sobre el entrenamiento y las capacidades exactas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabezas MTP y vision |
| Parametros totales | 56.823.261.843 (incluye 20.480M de embeddings N-gram) |
| Parametros activos | Aproximadamente 3.000M (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit (grupo 128 y 64), N-gram affine 8-bit (grupo 32), FP16, FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamano. La cuantizacion anade una tabla de embeddings N-gram de 20.480 millones de parametros (36% del total) que probablemente actua como mecanismo de recuperacion o lookup para mejorar la eficiencia en la generacion, aunque la model card no detalla su funcion exacta.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion mixta que asigna precisiones distintas segun la sensibilidad de cada tensor: el 60,8% de los pesos usa affine 8-bit con grupo 64 (8,50 bits/peso), el 36% usa N-gram affine 8-bit con grupo 32 (9,00 bits/peso), y una fraccion menor se mantiene en FP16 (0,04%) y FP32 (0,79%). Las cabezas MTP (multi-token prediction) se actualizaron el 10 de diciembre de 2026, lo que sugiere que el autor corrigio o mejoro el mecanismo de prediccion especulativa del modelo base. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B esta disenado para tareas de comprension y generacion de lenguaje natural.
- Procesamiento de imagen: la pipeline image-text-to-text y la presencia de un modulo de vision de 0,447B parametros indican soporte multimodal de entrada de imagen.
- Prediccion multi-token (MTP): las cabezas MTP permiten decodificacion especulativa, acelerando la generacion al predecir varios tokens por paso.
- Capacidades de codigo y matematicas: presumibles en la familia Qwen4, aunque no confirmadas en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con silicio Apple: gracias al formato MLX y a los 58,6 GiB de checkpoint, el modelo puede ejecutarse en equipos con 64 GB o 96 GB de memoria unificada (Mac Studio, MacBook Pro M3/M4 Max), permitiendo generar texto y procesar imagenes sin conexion a la nube.
- Prototipado de asistentes multimodales: la pipeline image-text-to-text permite construir demos que reciben una imagen y un prompt de texto y devuelven una descripcion o respuesta, util para validar productos de vision-lenguaje antes de escalar a infraestructura GPU.
- Generacion de texto con decodificacion especulativa: las cabezas MTP permiten acelerar la generacion en entornos MLX, adecuado para aplicaciones interactivas donde la latencia por token es critica.
- Investigacion en cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de distintas precisiones (8-bit grupo 32/64/128, FP16, FP32) en la calidad de un MoE de 35B, comparando con el modelo base en FP16.
- Evaluacion de modelos MoE en hardware consumer: permite medir throughput y calidad de un MoE de 35B en un solo equipo Apple, sin necesidad de cluster GPU, para decidir si merece la pena desplegarlo en produccion.
- Fine-tuning ligero o adaptacion con LoRA: al estar en safetensors y con licencia Apache 2.0, se puede adaptar a dominios concretos (legal, medico, atencion al cliente) sobre la base cuantizada, aunque con las limitaciones propias de un checkpoint de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 59 GiB solo para los pesos; con overhead de inferencia (KV cache, activaciones) se recomienda un minimo de 64 GB de memoria unificada, y 96 GB para contextos largos.
- GPU recomendadas: no aplica GPU discreta convencional; el formato MLX esta pensado para silicio Apple (M1/M2/M3/M4 en variantes Max y Ultra).
- Cabe en consumer GPU: si, en equipos Apple con 64 GB o mas de memoria unificada (Mac Studio M2 Ultra, MacBook Pro M3/M4 Max con 64/128 GB). No cabe en GPUs consumer de 24 GB (RTX 4090) sin cuantizacion adicional a 4 bits.
- Opciones de despliegue: MLX (mlx-lm), oMLX; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput estimados: no disponibles; dependen del chip Apple concreto y del uso de las cabezas MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp | 56,8B (35B LM + 20,5B N-gram) | No disponible | Apache 2.0 | safetensors MLX | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen3-30B-A3B | 30,5B totales, 3,3B activos | 32K-128K (segun variante) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Mixtral 8x7B | 46,7B totales, 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa con Qwen3-30B-A3B y Mixtral 8x7B es orientativa: se trata de MoE de tamano similar, pero no se dispone de datos de rendimiento del modelo cuantizado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card del cuantizador no documenta el dataset de entrenamiento, los idiomas soportados ni los resultados de evaluacion, lo que impide verificar la calidad del checkpoint.
- La cuantizacion a 8 bits puede introducir degradacion en tareas de razonamiento matematico y codigo respecto al modelo base en FP16; no se han publicado metricas que lo cuantifiquen.
- El checkpoint incluye una tabla N-gram de 20,5B parametros que eleva el peso a 59 GiB, muy por encima de los 35B del modelo base; esto puede sorprender a quien espere un checkpoint de ~35 GB.
- El formato MLX limita el despliegue a hardware Apple; no es portable directamente a CUDA sin conversion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a los modelos de lenguaje de gran escala.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base Qwen4-35B-A3B mantiene la misma licencia y cumplir sus terminos.
- Las cabezas MTP se actualizaron el 2026-12-10; copias anteriores del checkpoint pueden tener un mecanismo de prediccion especulativa defectuoso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualizacion de cabezas MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
