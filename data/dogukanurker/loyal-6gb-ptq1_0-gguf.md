# DogukanUrker/loyal-6gb-PTQ1_0-GGUF

## Resumen

Loyal 6GB PTQ1_0 GGUF es un repack del modelo ternario LoyalAI/loyal-6gb, derivado a su vez de Qwen3.8-27B, publicado por DogukanUrker. No se trata de una nueva cuantización ni de un fine-tuning: los pesos son identicos bit a bit al modelo original, pero el contenedor GGUF se ha reescrito para usar el tipo de tensor `PTQ1_0` que consumen los kernels CUDA ternarios del fork de llama.cpp de PrismML, en lugar del tipo `TQ1_0` original.

El cambio consiste en dividir cada bloque `TQ1_0` (trits empaquetados en base 3 con una escala fp16 cada 256 pesos) en dos bloques `PTQ1_0` (misma escala cada 128 pesos), duplicando la escala sin redondear ni recuantizar. El fichero crece de 6,16 GB a 6,35 GB. El beneficio medido por el autor en una RTX 3060 de 12 GB con contexto completo de 262.144 tokens es un aumento de velocidad de decodificacion de ~18 tok/s (parche oficial de Loyal) o ~27 tok/s (PR upstream de llama.cpp) hasta ~44 tok/s con el fork de PrismML y un parche de loader incluido en el repositorio.

La relevancia practica es que permite ejecutar un modelo ternario de clase 27B con contexto de 262K en una GPU de consumo de 12 GB a velocidades utilizables, a costa de requerir un runtime parcheado (fork de PrismML + patch de loader) y de no ser compatible con llama.cpp stock ni con los binarios oficiales de PrismML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (pesos del decoder en trits empaquetados, tipo `TQ1_0`/`PTQ1_0`), derivado de Qwen3.8-27B |
| Parametros totales | no disponible (el nombre del modelo indica ~6 GB en formato ternario; el modelo base se denomina loyal-6gb y deriva de Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto completo del modelo, segun la model card) |
| Tipos de cuantizacion | `PTQ1_0` (trits empaquetados en base 3 con una escala fp16 cada 128 pesos); KV cache en `q4_0` o `q8_0` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `loyal-6gb-PTQ1_0.gguf`, 6,35 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, LoyalAI/loyal-6gb, es una version ternaria de Qwen3.8-27B: los pesos del decoder se almacenan como trits empaquetados en base 3 con una escala fp16 por bloque de 256 pesos (`TQ1_0`). El repack de DogukanUrker no modifica los pesos ni el entrenamiento; unicamente reescribe cada bloque `TQ1_0` como dos bloques `PTQ1_0` que comparten la misma escala, de modo que el kernel CUDA de PrismML pueda procesarlos. El script `tq1_to_ptq1.py` decodifica cada tensor convertido y lo compara con el original antes de escribir, garantizando la equivalencia bit a bit. El resto de tensores (cabeza de salida, embeddings de tokens, normas) y todos los metadatos se copian sin cambios.

El runtime necesario es el fork de llama.cpp de PrismML (rama `prism`), que aporta el tipo `PTQ1_0` y su kernel CUDA, mas un parche de loader de 16 lineas en 5 ficheros (`runtime/loyal-explicit-post-prism.patch`) que anade el modo de signo `explicit-post` de la base rotada de Loyal, ausente en el fork. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base; la model card del repack no los detalla.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activado por defecto (`--reasoning on`, etiquetas think).
- Soporte de tool calling y function calling (etiqueta `tool-use` en los tags del repositorio).
- Razonamiento multi-paso y uso como modelo de agente, segun los tags `reasoning` y `tool-use`.
- Contexto largo de hasta 262.144 tokens, con atencion flash (`-fa on`) y KV cache cuantizada.
- Muestreo recomendado por el autor: `temp 1.0`, `top-p 0.95`, `top-k 20`, `min-p 0.0`, `presence-penalty 1.5`, `repeat-penalty 1.0`.
- Capacidades multimodales (vision, audio): no disponibles.
- Soporte multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Agentes con contexto largo en GPU de consumo: el modelo cabe en una RTX 3060 de 12 GB con 262K de contexto usando KV cache `q4_0` (11,46 GB de VRAM), lo que permite mantener conversaciones o documentos extensos en local sin GPU de datacenter.
- Asistentes de codigo con tool calling: los tags `tool-use` y `reasoning` indican soporte para invocar funciones y razonar antes de responder; puede integrarse en pipelines de edicion de codigo donde el modelo decide que herramienta llamar.
- Procesamiento de documentos largos en ingles: con 262K tokens de ventana se pueden pasar contratos, informes o bases de codigo completas en una sola peticion, con prefill medido de ~580 tok/s en RTX 3060 para un prompt de 15K.
- Razonamiento offline y privacidad: al ejecutarse integramente en local con llama.cpp, es adecuado para entornos donde los datos no pueden salir a la nube (sanidad, legal, analisis interno).
- Prototipado de modelos ternarios: el repositorio incluye el conversor `tq1_to_ptq1.py` y el parche de runtime, lo que lo convierte en una referencia para experimentar con kernels ternarios en CUDA.
- Evaluacion comparativa de runtimes: el autor publica mediciones de decode, prefill y VRAM entre tres configuraciones (fork de PrismML, PR upstream #31512 y parche oficial de Loyal), util para decidir que stack desplegar.
- Servidor local con `llama-server`: el comando documentado levanta un endpoint HTTP compatible con la API de llama.cpp, apto para integrarse en aplicaciones locales o en una red interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad en una RTX 3060 de 12 GB con 16 GB de RAM, a 262.144 de contexto y KV cache `q4_0`, medidas el 2026-12-16:

| Runtime | Fichero | Decode | Decode tras prompt de 15K | Prefill (prompt 15K) | VRAM |
|---|---|---:|---:|---:|---:|
| Fork de PrismML + parche de loader | este repack | ~44 tok/s | 35 tok/s | ~580 tok/s | 11,46 GB |
| llama.cpp + PR upstream #31512 + parche de loader | oficial | ~27 tok/s | 23 tok/s | ~330 tok/s | 11,79 GB |
| llama.cpp + parche oficial de Loyal | oficial | ~18 tok/s | 16 tok/s | ~270 tok/s | 11,78 GB |

El autor indica explicitamente que no ha probado un prompt completo de 262K, ni tool calls, ni otras GPU distintas de la RTX 3060.

## Requisitos de hardware

- VRAM estimada: 11,46 GB para el fichero de 6,35 GB con contexto de 262.144 y KV cache `q4_0` en la configuracion medida. Con KV cache `q8_0` la cache sola ocupa 8,7 GB a 262K, por lo que en 12 GB hay que usar `q4_0` o reducir el contexto.
- GPU recomendadas: el autor solo ha probado una RTX 3060 de 12 GB; no hay datos para A100, H100, RTX 4090 ni otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA con al menos 12 GB de VRAM (probado en RTX 3060 12 GB). El autor advierte que sin tarjeta NVIDIA hay que usar el fichero oficial de Loyal.
- Opciones de despliegue: exclusivamente llama.cpp en el fork de PrismML (rama `prism`) con el parche de loader incluido; llama.cpp stock y los binarios oficiales de PrismML no pueden cargar el fichero. Se compila con `cmake -B build -DGGML_CUDA=ON` y se sirve con `llama-server`. No hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: ~44 tok/s de decode y ~580 tok/s de prefill con prompt de 15K en RTX 3060 12 GB; tras un prompt de 15K el decode baja a 35 tok/s.
- RAM del sistema: 16 GB en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DogukanUrker/loyal-6gb-PTQ1_0-GGUF (este) | ~6 GB en trits, base Qwen3.8-27B | 262.144 | ~44 tok/s decode en RTX 3060 12 GB | Apache 2.0 | GGUF en HF, requiere fork de PrismML + patch |
| LoyalAI/loyal-6gb (oficial, `TQ1_0`) | mismo modelo base | 262.144 | ~18 tok/s con parche oficial; ~27 tok/s con PR #31512 | Apache 2.0 | GGUF en HF, funciona con llama.cpp parcheado |
| Qwen3.8-27B (modelo original en precision completa) | 27B | no disponible en esta ficha | no disponible | Apache 2.0 | pesos originales de Qwen |

El repack no mejora la calidad respecto al modelo oficial de Loyal porque los pesos son identicos; la diferencia es exclusivamente de rendimiento en el fork de PrismML. Frente al Qwen3.8-27B original, el modelo ternario reduce el tamano a ~6 GB a costa de una posible perdida de calidad no cuantificada en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: el campo `language` del repositorio es `en`; no hay soporte multilingue documentado.
- No es compatible con llama.cpp stock ni con los binarios oficiales de PrismML; requiere compilar el fork de PrismML en la rama `prism`, aplicar el parche de loader y usar `gguf-py` del fork para el conversor.
- El autor no ha probado tool calls, prompts de 262K completos ni otras GPU; las cifras de rendimiento son de una unica configuracion (RTX 3060 12 GB, 16 GB RAM, KV `q4_0`).
- Con KV cache `q8_0` a 262K la cache ocupa 8,7 GB, lo que impide usar el contexto completo en 12 GB.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas en la informacion disponible; el modelo base es ternario y las perdidas por cuantizacion ternaria no se cuantifican aqui.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La presencia de `presence-penalty 1.5` puede hacer que el modelo cambie nombres, IDs o codigo que deba repetirse literalmente; el autor recomienda bajarla hacia 0 en esos casos.
- Licencia Apache 2.0 heredada de Loyal 6GB y de Qwen3.8-27B; el parche de runtime deriva del parche de Loyal aplicado al fork MIT de llama.cpp. No se indican restricciones adicionales para uso comercial.
- El modelo se publica con 0 descargas y 0 likes en el momento de la ficha; es un repack de terceros, no una publicacion oficial de Loyal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DogukanUrker/loyal-6gb-PTQ1_0-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- PR upstream de llama.cpp #31512: https://github.com/ggml-org/llama.cpp/pull/31512
- Repositorio de Loyal (referenciado en la model card): no disponible como URL en la informacion proporcionada
