# CastawayEGR/Qwen4-35B-A3B-IQ3_XXS-denseQ5K

## Resumen

CastawayEGR/Qwen4-35B-A3B-IQ3_XXS-denseQ5K es una cuantizacion GGUF no oficial del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. El archivo deriva de la cuantizacion intermedia ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (variante IQ3_XXS) y aplica una modificacion especifica orientada a iGPUs Intel Xe-LPG (serie Arc) mediante llama.cpp con backend Vulkan.

La modificacion consiste en recuantizar los tensores no-expertos que originalmente estaban almacenados en Q8_0, Q6_K o IQ4_XS a Q5_K, empleando la matriz de importancia publicada por Unsloth. Los tensores de expertos enrutados permanecen sin cambios. El objetivo es reducir el tamano del modelo para que encaje en memoria grafica compartida de iGPUs Intel sin degradar en exceso la calidad de los tensores densos.

Se trata de un artefacto de despliegue, no de un modelo entrenado: el autor no ha publicado resultados de benchmarks para este archivo y advierte explicitamente de que los benchmarks de la model card original no son aplicables. Su relevancia radica en permitir ejecutar un MoE de 35B en hardware Intel consumer con Vulkan, algo que las cuantizaciones estandar no contemplan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (deducida del nombre y del tipo de cuantizacion GSQ-RCO del modelo base) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS para tensores de expertos; Q5_K para tensores no-expertos (recuantizados desde Q8_0, Q6_K e IQ4_XS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de arquitectura Mixture of Experts con 35B de parametros totales y 3B activos por token, lo que implica un enrutamiento disperso que activa solo una fraccion de los expertos en cada paso de inferencia. El archivo aqui descrito no modifica la arquitectura ni los pesos entrenados de los expertos: solo altera la precision de almacenamiento de los tensores densos (embeddings, atencion, normalizaciones, cabezas de salida y similares), que pasan a Q5_K.

El proceso de cuantizacion parte de la variante IQ3_XXS de ISTA-DASLab, que a su vez emplea la tecnica GSQ-RCO (quantizacion con reconstruccion/optimizacion de errores, segun la nomenclatura del repositorio). Para la recuantizacion a Q5_K se utiliza la matriz de importancia generada por Unsloth a partir de Qwen4-35B-A3B-GGUF, lo que permite ponderar el error de cuantizacion segun la sensibilidad de cada tensor. No hay informacion disponible sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card de este archivo no la incluye.

Un detalle tecnico relevante: la tabla de n-gramas necesaria para la decodificacion especulativa (PLE, *prompt lookup encoding*) no esta incluida en este repositorio. El autor indica que debe descargarse `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` del repositorio original y pasarse con el flag `--ple`.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no verificadas en este archivo concreto.
- Soporte de decodificacion especulativa mediante la tabla de n-gramas externa (flag `--ple`), que acelera la generacion en hardware con ancho de banda de memoria limitado.
- Ejecucion en iGPUs Intel Xe-LPG (Arc) mediante backend Vulkan de llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles y mini-PC con iGPU Intel Arc: el modelo cabe en memoria grafica compartida gracias a la cuantizacion IQ3_XXS de los expertos y Q5_K de los tensores densos, permitiendo ejecutar un MoE de 35B en hardware sin GPU discreta.
- Asistentes de codigo en estaciones de trabajo con Vulkan: llama.cpp con backend Vulkan permite integrar el modelo en editores y terminales sin depender de CUDA, aprovechando los 3B de parametros activos para mantener latencia moderada.
- Prototipado de agentes con decodificacion especulativa: al cargar la tabla de n-gramas externa con `--ple`, se acelera la generacion en tareas de completado repetitivo, util en pipelines de generacion de codigo o plantillas.
- Educacion e investigacion en cuantizacion: el repositorio documenta un caso concreto de recuantizacion selectiva de tensores no-expertos con matriz de importancia, util como referencia para experimentos de compresion.
- Despliegue en entornos con restricciones de memoria: el tamano del repositorio (15,3 GB) permite almacenar el modelo en discos de portatiles o tarjetas SD de alta capacidad, facilitando distribucion offline.
- Evaluacion comparativa de cuantizaciones: sirve como punto de partida para medir el impacto de pasar tensores densos de Q8_0/Q6_K/IQ4_XS a Q5_K en tareas de generacion de texto, aunque el autor no haya publicado esas mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente en la model card que los resultados de benchmarks de la tarjeta original no son aplicables a este archivo y que la calidad no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,3 GB en disco; en inferencia se requiere aproximadamente esa cantidad de memoria mas el espacio de contexto (KV cache) y buffers de llama.cpp. Para iGPUs Intel Xe-LPG con memoria compartida, se recomienda al menos 16 GB de RAM asignables a la GPU.
- GPU recomendadas: iGPUs Intel Arc (Xe-LPG) con Vulkan; tambien deberia funcionar en GPUs discretas compatibles con llama.cpp (NVIDIA, AMD) si se dispone de 16 GB o mas de VRAM.
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas de VRAM (RTX 4060 Ti 16GB, RTX 4080, RTX 4090) y en iGPUs Intel Arc con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (backend Vulkan para Intel Arc, CUDA/ROCm para otras GPUs). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con `--ple` y la tabla de n-gramas externa puede mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CastawayEGR/Qwen4-35B-A3B-IQ3_XXS-denseQ5K | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Recuantizacion para Intel Arc Vulkan; sin benchmarks |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Modelo base de esta cuantizacion; incluye tabla de n-gramas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estandar; fuente de la matriz de importancia |

## Limitaciones y advertencias

- Calidad no verificada: el autor no ha publicado benchmarks ni evaluaciones de este archivo; la recuantizacion de tensores densos a Q5_K puede degradar la calidad respecto al modelo original.
- Los benchmarks de la model card original no son aplicables a este archivo, segun el propio autor.
- La tabla de n-gramas para decodificacion especulativa no esta incluida; sin ella, el flag `--ple` no funciona y se pierde la aceleracion.
- Licencia Apache 2.0: permite uso comercial, pero al ser una modificacion no oficial conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado para este archivo; inherente a los modelos de lenguaje de esta escala.
- Limitaciones de contexto e idioma: no disponibles.
- Compatibilidad: orientado a llama.cpp con Vulkan en Intel Xe-LPG; el rendimiento en otros backends no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CastawayEGR/Qwen4-35B-A3B-IQ3_XXS-denseQ5K
- Modelo base (cuantizacion): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones Unsloth (matriz de importancia): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
