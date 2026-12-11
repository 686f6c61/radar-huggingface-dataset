# Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Egzakta, publicado originalmente en su variante de pesos completos y distribuido aqui en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El objetivo declarado del modelo es reducir el coste de razonamiento: frente a su base Qwen4-35B-A3B, consigue un 46,8 % menos de tokens de razonamiento en la mediana manteniendo una precision muy cercana (71,6 % frente a 73,5 % en 313 problemas retenidos). Esta version GGUF incorpora la cabeza MTP (multi-token prediction) en todos los ficheros, lo que permite decodificacion especulativa y alcanza 4.785 tokens por segundo con MTP=3 en una H200, 1,62 veces la tasa de MTP=0.

El modelo es multimodal (pipeline image-text-to-text) gracias a un proyector de vision separado de 0,9 GB, y esta pensado para cargas de razonamiento eficiente en produccion, donde el ahorro de tokens de pensamiento se traduce directamente en latencia y coste. La arquitectura combina atencion QSA (10 capas), capas Gated DeltaNet y una tabla n-gram de 20,5 mil millones de parametros, con un total de 56.376.690.560 parametros segun los safetensors del modelo base y 35B-A3B en la denominacion comercial (35B totales, 3B activos).

La licencia es Apache 2.0, lo que facilita el uso comercial. El autor ya ha publicado una version 2.1 que cierra la brecha de precision respecto a la base manteniendo la reduccion de tokens, por lo que esta 2.0 debe considerarse una release previa con valor principalmente para evaluacion y para quienes necesiten la variante GGUF con MTP ya empaquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion QSA, capas Gated DeltaNet y tabla n-gram; cabeza MTP |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); denominacion comercial 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 262.144 tokens (segun tabla de KV cache); configuracion recomendada 65.536 en LM Studio |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (recomendada), IQ4_XS; tabla n-gram a IQ4_NL; mezcla de precisiones por tensor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj F16 |

## Arquitectura y entrenamiento

La arquitectura es una MoE hibrida: 10 capas de atencion QSA mas una capa MTP, capas Gated DeltaNet con estado recurrente de aproximadamente 60 MiB independiente del contexto, y una tabla n-gram de 20,5 mil millones de parametros almacenada a IQ4_NL (11,5 GB). La cuantizacion mantiene precisiones fijas por tipo de tensor: proyecciones de atencion, expertos compartidos, hiperconexiones del lado de atencion, embedding de tokens y capa de salida en Q8_0; hiperconexiones del lado FFN, parametros beta/alpha de Gated DeltaNet, la convolucion n-gram y las proyecciones del indexador QSA en BF16; normas en F32. La matriz de importancia (imatrix) se calculo sobre las trazas SFT propias del autor y se incluye en el repositorio.

Los detalles de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada; el autor remite a la model card principal del modelo base para esos datos. La innovacion tecnica destacable es la cabeza MTP integrada en todos los ficheros GGUF, que habilita decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp --spec-draft-n-max 3`, con un multiplicador de velocidad de 1,62x medido en una H200. El modelo soporta modo de razonamiento con `reasoning_effort` (xhigh, high, low, off) a traves de la plantilla Jinja de Qwen4.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (xhigh, high, low, off).
- Razonamiento eficiente: reduce los tokens de pensamiento un 46,8 % en la mediana frente a la base.
- Vision: procesa imagenes mediante el proyector mmproj F16 (pipeline image-text-to-text).
- Decodificacion especulativa con cabeza MTP integrada.
- API compatible con OpenAI chat completions, con el pensamiento devuelto en `reasoning_content`.
- Soporte de plantilla Jinja de Qwen4 con parametro `reasoning_effort`.
- Capacidades de codigo y matematicas inferidas por su base Qwen4 (no se detallan resultados especificos en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Razonamiento en produccion con coste controlado: el modelo reduce los tokens de pensamiento casi a la mitad en la mediana, lo que abarata cada consulta de razonamiento en terminos de tokens generados y latencia, manteniendo una precision del 71,6 % frente al 73,5 % de la base.
- Despliegue en hardware de consumo: con la cuantizacion Q4_K_M (33,4 GB, 21,9 GB sin la tabla n-gram) y lectura perezosa de la tabla n-gram desde disco, el modelo puede ejecutarse en GPUs de consumo de gran VRAM o en sistemas con memoria unificada, usando llama.cpp, Ollama o LM Studio.
- Servicio de chat multimodal: el proyector de vision permite responder preguntas sobre imagenes en un servidor compatible con la API de OpenAI, util para soporte tecnico con capturas de pantalla o analisis de documentos escaneados.
- Inferencia de alto throughput: la cabeza MTP con decodificacion especulativa (4.785 tokens/s en H200, 1,62x sobre MTP=0) lo hace adecuado para servir cargas concurrentes donde el coste por token es critico.
- Ajuste fino ligero: el autor publica un adaptador LoRA GGUF de 60 MB para la version 2.1, lo que sugiere un flujo de personalizacion sobre la base sin reentrenar el modelo completo.
- Evaluacion comparativa de tecnicas de razonamiento eficiente: util para investigadores que quieran medir el trade-off entre tokens de pensamiento y precision con un modelo ya cuantizado y con imatrix propia.
- Procesamiento por lotes de contexto largo: con 262.144 tokens de contexto y KV cache de 5,5 GiB en f16 (2,9 GiB en q8_0), admite analisis de documentos extensos en una sola pasada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la imagen de la model card, medidos sobre los pesos FP8 del modelo base, no sobre los GGUF:

| Metrica | Kvark-Sparkle-2.0-35B-A3B | Qwen4-35B-A3B (base) |
|---|---|---|
| Precision en 313 problemas retenidos | 71,6 % | 73,5 % |
| Diferencia de precision | -1,92 puntos (IC 95 %: -5,8 a +2,2) | referencia |
| Precision en panel de desarrollo de 160 items | 73,1 % | 73,1 % |
| Reduccion de tokens de razonamiento (mediana) | 46,8 % menos | referencia |
| Benchmarks con menos tokens de razonamiento | 10 de 10 | referencia |
| Throughput con MTP=3 (H200) | 4.785 tokens/s (1,62x sobre MTP=0) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion (sin tabla n-gram, que se lee de disco con `--lazy-mode auto`): Q4_K_M 21,9 GB; IQ4_XS 20,9 GB; Q5_K_M 26,0 GB; Q6_K 30,4 GB; Q8_0 38,4 GB; BF16 71,9 GB.
- KV cache adicional: 0,7 GiB a 32.768 tokens (f16) hasta 5,5 GiB a 262.144 tokens (f16); con q8_0 se reduce a la mitad. Estado de Gated DeltaNet: unos 60 MiB en cualquier contexto.
- Proyector de vision: 0,9 GB adicionales si se procesan imagenes.
- GPU recomendadas: H200 para el throughput medido (4.785 tokens/s con MTP=3); A100 o H100 para Q8_0 y BF16; RTX 4090 (24 GB) puede alojar Q4_K_M o IQ4_XS sin la tabla n-gram, con margen limitado para KV cache.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs con 24 GB o mas usando Q4_K_M o IQ4_XS y lectura perezosa de la tabla n-gram; requiere mmap.
- Opciones de despliegue: llama.cpp (build del 3 de diciembre de 2026 o posterior, que incluya el PR ggml-org/llama.cpp#33626), Ollama, LM Studio. No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: 4.785 tokens/s con MTP=3 en H200; no se han publicado cifras para otras GPUs ni para las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,4B (nominal 35B) | 3B | hasta 262.144 | Apache 2.0 | GGUF, FP8, BF16 | Razonamiento eficiente, MTP, vision |
| Qwen4-35B-A3B (base) | 35B (A3B) | 3B | no disponible | no disponible | no disponible | Base del modelo; 73,5 % de precision |
| Kvark-Sparkle-2.1-35B-A3B | 35B (A3B) | 3B | no disponible | Apache 2.0 | GGUF, LoRA GGUF | Cierra la brecha de precision manteniendo la reduccion de tokens |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La precision es 1,92 puntos inferior a la base Qwen4-35B-A3B en los 313 problemas retenidos, con un intervalo de confianza que llega a -5,8 puntos; en el panel de desarrollo de 160 items ambas versiones empatan al 73,1 %.
- Existe una version 2.1 que corrige la brecha de precision; la 2.0 es una release previa y el autor la marca como tal.
- El modelo puede alucinar; no se documentan tasas ni mitigaciones en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La tabla n-gram de 20,5B parametros requiere mmap y lectura desde disco si no se mantiene en memoria; con `--lazy-mode off` se necesita RAM adicional (11,5 GB).
- Requiere un build de llama.cpp del 3 de diciembre de 2026 o posterior con soporte Qwen4; Ollama y LM Studio necesitan un runtime con soporte Qwen4 y el autor indica que no los ha probado.
- Las cifras de memoria de KV cache son calculadas a partir de metadatos del GGUF, no medidas.
- Los benchmarks publicados se midieron sobre pesos FP8, no sobre los GGUF; el rendimiento en cuantizaciones inferiores puede diferir.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de la base Qwen4 si se redistribuye.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Pesos FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Version 2.1 GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Adaptador LoRA GGUF 2.1: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
