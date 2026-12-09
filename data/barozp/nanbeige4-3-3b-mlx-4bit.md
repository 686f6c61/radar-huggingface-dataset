# barozp/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige. Este repositorio, publicado por el usuario barozp, no aplica una cuantización post-entrenamiento (PTQ) convencional, sino que reempaqueta sin pérdida el checkpoint oficial QAD + Online RL-QAT del autor (Nanbeige4.3-3B-INT4) al formato `affine` nativo de MLX. El objetivo es ofrecer una variante de 4 bits ejecutable en Apple Silicon con una degradación de calidad mínima.

El modelo base es un transformer con arquitectura "looped" (num_loops=2), según indica la propia model card al requerir soporte nativo de `nanbeige` en `mlx-lm`. Cuenta con 4.169.800.704 parámetros totales (aproximadamente 4,17 mil millones) y está orientado a generación de texto y conversación en inglés y chino. La licencia es Apache 2.0.

Su relevancia radica en la estrategia de cuantización: al partir del checkpoint QAT del autor en lugar de un BF16, el resultado mantiene una perplejidad en WikiText-2 de 43,1866 (inferior incluso al BF16 de referencia, 45,0083) con un tamaño de solo 2,965 GiB y un KLD de 0,086482 frente al BF16. Esto lo sitúa muy por delante de las alternativas PTQ de 4 bits en cuanto a fidelidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (num_loops=2), segun model card |
| Parametros totales | 4.169.800.704 (~4,17 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=32) en capas lineales estandar; 8-bit affine (group_size=128) en 32 proyecciones sensibles; 8-bit affine (group_size=64) en embed_tokens y lm_head |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con bucles (looped transformer), con `num_loops=2`, tal y como se deduce de la necesidad de soporte nativo `nanbeige` en `mlx-lm`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable de esta variante reside en el proceso de cuantizacion. En lugar de aplicar PTQ sobre BF16, todas las capas lineales del transformer se reempaquetan sin perdida desde el checkpoint oficial `compressed-tensors` QAD + Online RL-QAT de Nanbeige directamente al formato `affine` de MLX. Las capas lineales estandar usan 4 bits con `group_size=32` (equivalente exacto al INT4 asimetrico `g=32` del checkpoint original); 32 proyecciones sensibles (atencion de las capas 0 y 1, `layer.1.mlp.down_proj` y las proyecciones q/k/v de las capas 2, 3, 4, 6, 7, 8, 9 y 11) se mantienen en 8 bits con `group_size=128` (equivalente al INT8 simetrico `g=128`); y `model.embed_tokens` y `lm_head` usan 8 bits con `group_size=64`, lo que reduce el checkpoint en 0,89 GiB (de 3,857 a 2,965 GiB) con un KLD y una perplejidad ligeramente mejores que manteniendolos en BF16. El checkpoint base fue entrenado con QAD + Online RL-QAT, lo que explica que su perplejidad sea inferior a la del BF16 de referencia.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento basico y respuesta a preguntas; la model card incluye un ejemplo de comparacion numerica ("Which number is bigger, 9.11 or 9.8?").
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "thinking", vision o audio: no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo ocupa 2,965 GiB en disco y esta empaquetado en formato MLX, por lo que puede ejecutarse en equipos con memoria unificada moderada usando `mlx-lm`, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales en ingles y chino: adecuado para iterar rapidamente en local sobre dialogos multi-turno gracias a su tamano reducido y a su licencia permisiva.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar QAT frente a PTQ, ya que la model card documenta KLD y perplejidad frente a alternativas como `oQ4` y `oQ8`.
- Educacion e investigacion: su tamano (~4,17 mil millones de parametros) y su licencia Apache 2.0 permiten usarlo en entornos academicos para experimentos de ajuste fino o analisis de arquitecturas looped.
- Generacion de texto en aplicaciones de escritorio para macOS: al integrarse con `mlx-lm`, puede embeberse en herramientas nativas de Mac que requieran generacion de texto sin conexion.
- Despliegue de bajo coste en entornos con recursos limitados: al ser un modelo de 4 bits con 2,965 GiB, encaja en escenarios donde el presupuesto de memoria es la restriccion principal.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluacion de calidad de cuantizacion realizada por el autor sobre WikiText-2 test (32 x 512 = 16.352 tokens evaluados) con `mlx 0.32.5` + `mlx-lm` en Colab A100 CUDA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | Tamano (GiB) | KLD vs BF16 (menor es mejor) | Perplejidad WikiText-2 (menor es mejor) | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (BF16 ref) | 7,767 | 0,000000 | 45,0083 | 0,0000 |
| barozp/Nanbeige4.3-3B-MLX-8bit (QAT repack) | 4,204 | 0,024389 | 43,7290 | -1,2793 |
| niteg/Nanbeige4.3-3B-oQ8e (PTQ 8,50 bpw) | 4,126 | 0,008921 | 45,0984 | +0,0901 |
| Kagandi/Nanbeige4.3-3B-oQ8 (PTQ 8,50 bpw) | 4,126 | 0,013985 | 44,7958 | -0,2125 |
| barozp/Nanbeige4.3-3B-MLX-4bit (QAT repack) | 2,965 | 0,086482 | 43,1866 | -1,8217 |
| Kagandi/Nanbeige4.3-3B-oQ4 (PTQ 4,80 bpw) | 2,330 | 0,299643 | 51,8823 | +6,8740 |

La model card senala que, gracias al entrenamiento QAD + Online RL-QAT, la perplejidad del checkpoint INT4 es inferior a la del BF16 base, con un KLD 3,46 veces menor que el PTQ de 4 bits (`oQ4`).

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 2,965 GiB en disco; en ejecucion hay que anadir la memoria para el contexto y las activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: la evaluacion de calidad se realizo en una A100 de Colab (CUDA) mediante MLX; el destino principal del formato MLX es Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: si, en principio cabe en GPUs consumer con al menos 4-6 GB de memoria, aunque no se proporcionan mediciones de velocidad ni de memoria pico en Mac.
- Opciones de despliegue: `mlx-lm` (requiere la version con soporte nativo del transformer looped `nanbeige`, instalable desde el repositorio git de ml-explore); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponible; la model card indica explicitamente que no se midieron memoria ni velocidad en un Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano (GiB) | KLD vs BF16 | PPL WikiText-2 | Licencia |
|---|---|---:|---:|---:|---:|---|
| barozp/Nanbeige4.3-3B-MLX-4bit | ~4,17 B | 4-bit QAT repack (MLX) | 2,965 | 0,086482 | 43,1866 | Apache 2.0 |
| barozp/Nanbeige4.3-3B-MLX-8bit | ~4,17 B | 8-bit QAT repack (MLX) | 4,204 | 0,024389 | 43,7290 | Apache 2.0 |
| Kagandi/Nanbeige4.3-3B-oQ4 | ~4,17 B | PTQ 4,80 bpw | 2,330 | 0,299643 | 51,8823 | no disponible |
| Kagandi/Nanbeige4.3-3B-oQ8 | ~4,17 B | PTQ 8,50 bpw | 4,126 | 0,013985 | 44,7958 | no disponible |

No se dispone de informacion sobre modelos comparables de otros autores con la misma tarea o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de ~4,17 mil millones de parametros, es esperable que alucine en tareas de conocimiento factual, aunque no se aportan datos concretos.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (Nanbeige4.3-3B) y del checkpoint INT4 del que deriva.
- Requiere una version de `mlx-lm` con soporte nativo del transformer looped `nanbeige` (`num_loops=2`); versiones estandar pueden no cargar el modelo correctamente.
- La evaluacion de calidad se realizo en CUDA sobre una A100, no en Apple Silicon; no hay mediciones de rendimiento ni de memoria en Mac.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que carece de validacion comunitaria.
- No se documentan capacidades de tool calling, agentes o modo thinking; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint INT4 de origen (QAD + Online RL-QAT): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Repositorio de `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Variante 8-bit del mismo autor: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Alternativa PTQ 4-bit: https://huggingface.co/Kagandi/Nanbeige4.3-3B-oQ4
- Alternativa PTQ 8-bit: https://huggingface.co/Kagandi/Nanbeige4.3-3B-oQ8
- Alternativa PTQ 8-bit (niteg): https://huggingface.co/niteg/Nanbeige4.3-3B-oQ8e
