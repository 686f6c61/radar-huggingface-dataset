# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6h-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-fp16-ngram-mtp es una cuantizacion en formato MLX del hipotetico modelo base Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. Se trata de un checkpoint cuantizado con la herramienta oQ (oMLX v0.8.6rc2) en precision mixta, disenado para su ejecucion en Apple Silicon mediante la libreria MLX. El nombre indica un modelo de arquitectura MoE con 35B de parametros totales y aproximadamente 3B activos, aunque el repositorio contiene 56.823B de pesos logicos debido a una tabla de embeddings N-gram de 20.480B.

La relevancia de esta ficha radica en que el checkpoint combina varias tecnicas: cuantizacion mixta con trellis de 6 bits, pesos en FP16 y FP32 para capas sensibles, una cabeza MTP (multi-token prediction) para decodificacion especulativa y un modulo de vision. El repositorio ocupa 72.5 GB, con un promedio efectivo de 10.204 bits por peso en el checkpoint completo (6.938 bits/peso excluyendo la tabla N-gram). No hay informacion publica sobre el modelo original, su licencia ni sus idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con cabeza MTP y modulo de vision; inferencia via MLX |
| Parametros totales | 56.823B en el checkpoint (35.038B en el modelo de lenguaje; 20.480B en embeddings N-gram; 0.447B vision; 0.859B MTP) |
| Parametros activos | No disponible (el nombre sugiere ~3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Affine 6-bit (grupo 64), Trellis 6-bit (row scale), Affine 8-bit (grupos 64 y 128), FP16, FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), repo de 72.5 GB |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo de mezcla de expertos (MoE) identificado en los tags como `qwen4_moe`, con un modulo de vision (0.447B de parametros logicos) y una cabeza MTP de 0.859B que habilita decodificacion especulativa multi-token. La cuantizacion se realizo con oQ (oMLX v0.8.6rc2) en precision mixta: el 46.951% de los pesos logicos (26.679B) usa trellis de 6 bits con escala por fila, el 14.719% (8.364B) usa affine 8-bit con grupo 64, y el 36.083% (20.504B) se mantiene en FP16. La tabla de embeddings N-gram (20.480B) se almacena en FP16 y representa por si sola 38.148 GiB del repositorio.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones del modelo base. La unica innovacion documentada es la propia cuantizacion mixta con trellis y la inclusion de la cabeza MTP para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base, no verificadas en la model card.
- Vision: el checkpoint incluye un modulo de vision de 0.447B de parametros, lo que sugiere soporte multimodal, aunque no se documenta su funcionamiento.
- Decodificacion especulativa: la cabeza MTP (0.859B) permite multi-token prediction para acelerar la inferencia.
- Embeddings N-gram: tabla de 20.480B de parametros logicos, probablemente para mejorar la prediccion de tokens frecuentes o la recuperacion lexica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada alta (64 GB o mas), aprovechando la aceleracion nativa de MLX.
- Decodificacion especulativa en produccion: la cabeza MTP permite generar varios tokens por paso de verificacion, reduciendo la latencia en tareas de generacion larga como resumenes o generacion de codigo.
- Procesamiento multimodal: el modulo de vision incluido permite tareas de descripcion de imagenes o extraccion de informacion de documentos, aunque su rendimiento no esta documentado.
- Experimentacion con cuantizacion trellis: el checkpoint sirve como referencia para evaluar el impacto de la cuantizacion trellis de 6 bits frente a affine 8-bit en calidad y velocidad.
- Investigacion sobre embeddings N-gram: la tabla de 20.480B de parametros permite estudiar el efecto de la recuperacion lexica en la generacion.
- Prototipado de agentes con tool calling: si el modelo base soporta function calling, puede integrarse en pipelines de agentes, aunque esta capacidad no esta verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 72.5 GB en disco; en inferencia se necesita al menos esa cantidad de memoria mas overhead, por lo que se recomienda un Mac con 96 GB o 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No es compatible con GPU NVIDIA de forma nativa al estar en formato MLX.
- Cabe en consumer GPU: no en GPUs consumer convencionales (RTX 4090 con 24 GB no es suficiente). Si cabe en Macs de gama alta con memoria unificada.
- Opciones de despliegue: MLX (libreria nativa), oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas no disponibles: no se conoce el soporte multilingue.
- El modelo base Qwen4-35B-A3B no tiene ficha publica verificable en la informacion proporcionada; el checkpoint es una cuantizacion de terceros (chimpanzeetaxidriver), no una publicacion oficial.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del nombre.
- La cuantizacion trellis de 6 bits puede introducir degradacion de calidad frente al modelo en FP16, no cuantificada.
- El repositorio de 72.5 GB es muy grande para la mayoria de entornos; la tabla N-gram en FP16 consume mas de la mitad del espacio.
- Riesgo de alucinacion: no evaluado.
- Sesgos conocidos: no documentados.
- Compatibilidad limitada a MLX: no hay pesos en GGUF ni safetensors estandar para otros frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6h-fp16-ngram-mtp
- oQ / oMLX (herramienta de cuantizacion): https://github.com/jundot/omlx
