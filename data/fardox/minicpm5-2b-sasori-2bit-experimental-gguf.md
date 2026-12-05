# FardoX/MiniCPM5-2B-Sasori-2bit-experimental-GGUF

## Resumen

MiniCPM5-2B-Sasori-2bit-experimental-GGUF es una cuantizacion experimental de 2 bits del modelo base openbmb/MiniCPM5-2B, publicada por el usuario FardoX. El modelo original, desarrollado por OpenBMB, cuenta con 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y se distribuye bajo licencia Apache-2.0. Esta version comprime el modelo de 5,04 GB en bf16 a 0,63 GB mediante una tecnica de rotacion block-Hadamard de 512 elementos combinada con GPTQ vectorial sobre la rejilla IQ2_XXS, logrando 1,99 bits por peso en el modelo completo.

La relevancia de esta publicacion es fundamentalmente metodologica y negativa: el autor demuestra explicitamente que el metodo de cuantizacion a 2 bits que funciona bien en modelos grandes (preserva aproximadamente el 97% del rendimiento en Qwen3.8-27B) no mantiene la calidad en un modelo de 2B. Los resultados medidos muestran una caida drastica: GSM8K pasa de 0,91 a 0,32 (retencion del 35%) y MATH-500 de 0,56 a 0,13 (23%). El propio autor desaconseja su uso para calidad y lo posiciona como un experimento de tamano y velocidad.

El repositorio incluye dos variantes: un fichero principal con un tipo de peso nuevo denominado ECTV que requiere un parche especifico de llama.cpp, y un fichero secundario con pesos identicos en formato IQ2_XXS que carga en llama.cpp estandar. La fecha de creacion del repositorio es el 20 de noviembre de 2026 y la ultima actualizacion el 28 de noviembre de 2026, con 568 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (1,99 bits/peso en ECTV; 2,08 bits/peso en IQ2_XXS); block-Hadamard rotation 512 + GPTQ vectorial sobre rejilla IQ2_XXS, escala de 4 bits por cada 64 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base openbmb/MiniCPM5-2B, un transformer de aproximadamente 2,5 mil millones de parametros. Esta ficha no dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO; esos datos corresponden a la model card del modelo base y no se incluyen en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion post-entrenamiento. Se aplica una rotacion block-Hadamard de 512 elementos seguida de GPTQ vectorial sobre la rejilla IQ2_XXS, con una escala de 4 bits por cada 64 pesos y calibracion generada por el propio modelo. El tipo de peso ECTV es una nueva implementacion para CPU y CUDA introducida mediante un parche sobre un commit concreto de llama.cpp (ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e); segun el autor, es un reempaquetado sin perdida del fichero IQ2_XXS. El autor verifico que la perdida de calidad reside en los propios pesos de 2 bits y no en el lector: los mismos pesos cuantizados ejecutados a traves de un GGUF bf16 reconstruido en PyTorch dan GSM8K 0,29. Tambien probo mitigaciones parciales (embeddings y cabeza en Q8_0, primeras y ultimas 4 capas en Q4_0, todas las puertas FFN en Q4_0) sin acercarse al rendimiento en bf16.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base MiniCPM5-2B.
- Razonamiento matematico y resolucion de problemas: capacidad severamente degradada por la cuantizacion (GSM8K 0,32 frente a 0,91 en bf16).
- Razonamiento matematico avanzado: practicamente inutilizada en esta version (MATH-500 0,13 frente a 0,56 en bf16).
- Soporte de modo conversacional con plantilla jinja en llama.cpp (`--jinja`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante cuantizada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): el autor indica que las mediciones se hicieron sin modo thinking; no se detallan otras capacidades especiales.

## Casos de uso

- Experimentacion con tecnicas de cuantizacion extrema: el modelo sirve como banco de pruebas para investigar el limite practico de la cuantizacion a 2 bits en modelos pequenos, comparando la retencion de calidad frente a Q4_0 y bf16 con las cifras ya publicadas por el autor.
- Pruebas de integracion de nuevos tipos de peso en llama.cpp: el fichero ECTV permite validar el parche `ectv-cuda-mmq-llamacpp.patch` y el nuevo tipo de peso en CPU y CUDA dentro de un pipeline de compilacion propio.
- Despliegue en entornos con restricciones extremas de memoria: con 0,63 GB, el modelo cabe en dispositivos con muy poca VRAM o RAM, aunque la calidad resultante lo limita a tareas triviales de generacion de texto.
- Benchmarking de velocidad de inferencia: con 213,3 tok/s de generacion y 9606 tok/s de prompt en una RTX A5000 (batch 1), sirve para medir el rendimiento de llama.cpp con tipos de peso de 2 bits frente a IQ2_XXS (217,8 tok/s y 9654 tok/s).
- Docencia y demostraciones sobre el impacto de la cuantizacion: las cifras de perplejidad en wikitext-2 (31,53 frente a 14,42 en bf16) y las caidas en GSM8K y MATH-500 permiten ilustrar de forma cuantitativa el coste de comprimir en exceso.
- Pruebas de humo de servidores compatibles con la API de endpoints: el modelo se puede levantar con `llama-server` y validar la compatibilidad de la interfaz antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados medidos por el autor, 100 items por prueba, greedy, sin modo thinking, mismo script para todas las columnas:

| Metrica | bf16 (original) | Este modelo (ECTV) | Q4_0 |
|---|---|---|---|
| GSM8K | 0,91 | 0,32 | 0,78 |
| MATH-500 (100 muestreados) | 0,56 | 0,13 | 0,40 |
| bits/peso, modelo completo | 16,02 | 1,99 | 4,74 |
| Tamano | 5,04 GB | 0,63 GB | 1,49 GB |
| Perplejidad wikitext-2 (24 x 512) | 14,42 | 31,53 | 16,08 |

Rendimiento en NVIDIA RTX A5000, batch 1:

| Variante | Generacion (tok/s) | Prompt (tok/s) |
|---|---|---|
| ECTV | 213,3 (0,78x Q4_0) | 9606 (0,79x Q4_0) |
| IQ2_XXS en llama.cpp estandar | 217,8 (0,81x Q4_0) | 9654 (0,84x Q4_0) |

El autor advierte que 100 items implican aproximadamente +-5 puntos de ruido. Solo se probo NVIDIA CUDA; la velocidad en CPU no se midio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,63 GB para los pesos en el fichero ECTV; el fichero IQ2_XXS ocupa un tamano similar.
- GPU recomendadas: el autor valido el modelo en una NVIDIA RTX A5000. Cualquier GPU NVIDIA con soporte CUDA y al menos 1-2 GB de VRAM libre deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con memoria unificada, dado el reducido tamano de los pesos.
- Opciones de despliegue: llama.cpp con el parche `ectv-cuda-mmq-llamacpp.patch` sobre el commit ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e para el fichero ECTV; llama.cpp estandar (ese commit o posterior) para el fichero IQ2_XXS. Se usa `llama-server` con `-ngl 999 --jinja`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 213,3 tok/s de generacion y 9606 tok/s de prompt en RTX A5000 para ECTV; 217,8 tok/s y 9654 tok/s para IQ2_XXS. No hay mediciones de CPU.
- Muestreo sugerido por el autor (heredado de la model card original): temperature 1.0, top_p 0.95, min_p 0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/peso | Tamano | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| MiniCPM5-2B bf16 (original) | 2,52B | 16,02 | 5,04 GB | 0,91 | 0,56 | Apache-2.0 | Hugging Face |
| MiniCPM5-2B Q4_0 | 2,52B | 4,74 | 1,49 GB | 0,78 | 0,40 | Apache-2.0 | Derivado |
| MiniCPM5-2B Sasori 2-bit (este) | 2,52B | 1,99 | 0,63 GB | 0,32 | 0,13 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B con el mismo metodo 2-bit | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Referencia del autor |

La comparativa se limita al propio modelo base y sus variantes de cuantizacion, dado que la informacion proporcionada no incluye otros modelos de 2B comparables. El autor menciona Qwen3.8-27B como referencia del metodo, donde la cuantizacion a 2 bits preserva aproximadamente el 97% de la calidad, pero no aporta cifras concretas de ese modelo.

## Limitaciones y advertencias

- Calidad severamente degradada: el propio autor califica el modelo como experimental y no recomendado. GSM8K cae al 35% y MATH-500 al 23% del rendimiento en bf16.
- Perplejidad en wikitext-2 mas que duplicada respecto a bf16 (31,53 frente a 14,42), lo que anticipa generaciones menos coherentes.
- La perdida de calidad es intrinseca a los pesos de 2 bits, no al lector de llama.cpp: reconstruir los pesos en bf16 no recupera el rendimiento (GSM8K 0,29).
- Las mitigaciones probadas (embeddings y cabeza en Q8_0, capas extremas en Q4_0, puertas FFN en Q4_0) mejoran la perplejidad pero no se acercan al bf16.
- El fichero ECTV requiere un parche no oficial de llama.cpp sobre un commit concreto; no funciona en versiones estandar sin ese parche.
- Solo se probo en NVIDIA CUDA; no hay mediciones de velocidad ni validacion en CPU.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante; se heredan los del modelo base, no documentados aqui.
- Licencia Apache-2.0, que permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real.
- Ruido de medicion de aproximadamente +-5 puntos en los benchmarks, dado el tamano de muestra de 100 items.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/MiniCPM5-2B-Sasori-2bit-experimental-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de referencia para el parche: ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e
- Parche ECTV: `ectv-cuda-mmq-llamacpp.patch` (incluido en el repositorio)
