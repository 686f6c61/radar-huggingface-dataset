# huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-3bit-GGUF es una cuantizacion oficial del modelo Qwen4-35B-A3B publicada por el HUAWEI Computing Systems Lab (Huawei-CSL). Se trata de una version comprimida a 3 bits por peso mediante la tecnica MACaQ-R (Model Agnostic Calibrated Quantization with Refinement), que refina selectivamente los pesos de los expertos de la arquitectura Mixture-of-Experts del modelo base. El resultado es un unico fichero GGUF de 24,98 GB compatible con llama.cpp estandar.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 56.376.690.560 parametros totales segun los safetensors del repositorio base, del cual solo una fraccion (3B segun la nomenclatura A3B) se activa por token. Esta cuantizacion resuelve el problema practico de desplegar un MoE de gran tamano en hardware con VRAM limitada manteniendo una precision media de decodificacion inferior o igual a 3,00 bits por peso.

La relevancia actual radica en que MACaQ-R preserva los formatos nativos GGUF existentes y aplica un refinamiento calibrado que, segun el autor, ofrece una aceleracion de 3,99x en prefill y 1,48x en decode respecto a BF16. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 B) segun safetensors del modelo base |
| Parametros activos | 3 B (indicado por la nomenclatura A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192, no el maximo del modelo) |
| Tipos de cuantizacion | 3,00 bits por peso (precision media de decodificacion), formatos nativos GGUF mixtos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero, 24,98 GB) |
| Tamano del repo | 25,0 GB |
| Libreria | gguf / llama-cpp |
| Descargas | 5.399 |
| Likes | 12 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Esta cuantizacion no modifica la arquitectura: MACaQ-R actua sobre los pesos ya cuantizados en GGUF, refinando de forma calibrada un subconjunto de pesos de los expertos para reducir el error de cuantizacion a baja precision. La tecnica se describe en el paper "MACaQ: Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations" (arXiv:2611.10649, 2026).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de esta ficha es el propio metodo MACaQ-R: cuantizacion calibrada agnostica al modelo que mantiene los formatos nativos GGUF y permite refinar un modelo para una carga de trabajo concreta. Segun el autor, el proceso de refinamiento es reutilizable mediante la guia MACaQ-R del repositorio.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp estandar para CLI y servidor HTTP.

## Casos de uso

- Despliegue en servidor con llama.cpp: usar `llama-server` con `-ngl 99` para exponer una API HTTP en el puerto 8080, aprovechando el unico fichero GGUF de 24,98 GB y la aceleracion de prefill de 3,99x frente a BF16.
- Prototipado local en estaciones de trabajo: cargar el modelo con `llama-cli` y contexto de 8192 tokens para pruebas de generacion de texto sin necesidad de infraestructura de GPU de datacenter.
- Asistentes conversacionales: el tag conversational y la naturaleza MoE con 3B activos permiten servir conversaciones multi-turno con un coste computacional por token reducido.
- Evaluacion de tecnicas de cuantizacion: comparar el rendimiento de MACaQ-R 3-bit frente al modelo base en BF16 usando las metricas de speedup publicadas (3,99x prefill, 1,48x decode).
- Refinamiento para cargas concretas: emplear la guia MACaQ-R para reajustar los pesos a un dominio especifico manteniendo los formatos GGUF nativos.
- Integracion en pipelines de inferencia existentes: al ser GGUF compatible con llama.cpp, puede incorporarse a entornos que ya usan esta libreria sin cambios de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de velocidad relativas a BF16:

| Modelo | Aceleracion prefill | Aceleracion decode |
|---|---:|---:|
| BF16 | 1,00x | 1,00x |
| MACaQ-R 3-bit | 3,99x | 1,48x |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25 GB solo para los pesos (24,98 GB de fichero); anadir memoria para KV cache y contexto segun la longitud configurada.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPU con 32 GB o mas (A100 40 GB, H100, RTX 5090/A6000 de 48 GB) o en configuraciones multi-GPU.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o menos con todos los pesos en VRAM; es posible el offload parcial a CPU con llama.cpp, a costa de latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con soporte requerido de Qwen4 en una release reciente. Otras herramientas (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos; solo los speedups relativos a BF16 indicados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-3bit (este) | 56,4 B totales / 3 B activos | no disponible | Apache 2.0 | GGUF 3-bit, 24,98 GB | Cuantizacion MACaQ-R, 3,99x prefill / 1,48x decode vs BF16 |
| Qwen4-35B-A3B (base, BF16) | 56,4 B totales / 3 B activos | no disponible | Apache 2.0 | safetensors | Referencia de precision completa; mayor uso de memoria |
| Otras cuantizaciones GGUF del mismo base | 56,4 B totales / 3 B activos | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de otros autores para una comparativa mas amplia.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de precision respecto a BF16; no se publican evaluaciones de calidad que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto maxima no especificada; el ejemplo de uso fija 8192 tokens, que no debe interpretarse como el limite del modelo.
- Requiere una release reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar el fichero.
- El metodo MACaQ-R esta calibrado; su calidad depende de la calibracion empleada y puede variar segun la carga de trabajo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio incluye una peticion de star al proyecto MACaQ en GitHub; es contenido promocional del autor, no un requisito tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guia MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Paper MACaQ (arXiv): https://arxiv.org/abs/2611.10649
- Coleccion de modelos MACaQ en Hugging Face: https://huggingface.co/collections/huawei-csl/macaq
- Web del HUAWEI Computing Systems Lab: https://huawei-csl.com
