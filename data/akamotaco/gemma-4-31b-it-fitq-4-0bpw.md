# akamotaco/gemma-4-31B-it-FITQ-4.0bpw

## Resumen

Gemma 4 31B-it FITQ 4.0bpw es un checkpoint cuantizado del modelo multimodal `google/gemma-4-31B-it`, publicado por el usuario akamotaco. Se trata de una transformer densa de 60 capas con 31 mil millones de parametros, contexto nativo de 256K tokens y torre de vision integrada, comprimida a 4.0 bits por peso mediante el formato propietario FITQ (Fewest-Instruction Trellis Quantization, version 1.0). El resultado es un unico contenedor de 18.076 GB que cabe en una GPU de 24 GB o se reparte limpiamente entre dos GPUs de 16-20 GB.

La relevancia de esta publicacion radica en que preserva el contexto nativo completo de 256K y la torre de vision en un espacio de memoria accesible para hardware de consumo, algo poco habitual en modelos multimodales de este tamano. Ademas, incorpora compatibilidad nativa con tensor parallelism (TP=1, 2 y 4) gracias al flag `--tp-safe 4`, que limita los bloques de rotacion Hadamard en las proyecciones con sharding por columnas para que el reparto multi-GPU nunca corte un bloque de rotacion.

El modelo base, Gemma 4 31B-it, es un modelo instruido de Google con 50 capas de atencion deslizante y 10 capas de atencion global con `k_eq_v`, orientado a conversacion, codigo, matematicas y tareas multimodales imagen-texto. Esta ficha describe el checkpoint cuantizado, no el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa multimodal (50 capas de atencion deslizante + 10 globales con `k_eq_v`) |
| Parametros totales | 31 mil millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | FITQ 1.0 a 4.0 bpw, con mezcla de precision guiada por Hessian (`t3`, `t3p5`, `t4`, `t5`, `t6`, `plain8`, `int8row`, `exact`, `signs`); torre de vision en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (contenedor unico FITQ 1.0), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una transformer densa de 60 capas con atencion hibrida: 50 capas de atencion deslizante y 10 capas de atencion global con la optimizacion `k_eq_v`. Incluye una torre de vision multimodal con 356 tensores, cuantizada a int8 en este checkpoint. El contexto nativo es de 256K tokens.

La cuantizacion se realizo con el conversor oficial `fitq` sobre los pesos BF16 del modelo original, con los flags `--bpw 4.0 --quality max --vision int8 --tp-safe 4 --effort 2x`. El proceso emplea calibracion con un corpus de 6 dominios (chat, code, math, multilingual, structured, tools) de 256 filas x 2.048 tokens (524.288 tokens en total) y redondeo guiado por Hessian de dos lados (`H_in` + `H_out`) mas Hessian en la cabeza de salida. Los 1.430 tensores resultantes se distribuyen en 410 `packed` (51 `t3`, 79 `t3p5`, 131 `t4`, 137 `t5`, 12 `t6`), 1 `plain8`, 192 `int8row`, 586 `exact` y 241 `signs`. La verificacion `fitq verify` pasa en los 1.430 tensores con 5.147.872 escalas FP16 finitas y 0 re-ejecuciones por truncamiento del codificador.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento, matematicas y generacion de codigo (heredadas del modelo base instruido).
- Vision imagen-texto: la torre de vision se conserva integra en int8, por lo que el checkpoint mantiene la capacidad multimodal del original.
- Soporte de tool calling y function calling (el corpus de calibracion incluye el dominio `tools`).
- Capacidad multilingue (dominio `multilingual` presente en la evaluacion).
- Salida estructurada (dominio `structured` en la calibracion).
- Compatibilidad nativa con tensor parallelism TP=1, TP=2 y TP=4.
- No se documenta modo thinking explicito ni soporte de audio en la informacion disponible.

## Casos de uso

- Despliegue multimodal en una sola GPU de 24 GB: el contenedor de 16,83 GiB en disco (16,275 GiB de pesos de texto) permite ejecutar el modelo completo con vision y contexto largo en una RTX 4090 o similar, algo inviable con el BF16 original.
- Servicio de atencion al cliente multi-turno: los 256K tokens de contexto nativo permiten mantener historiales largos, documentos de referencia y politicas internas en la misma ventana sin truncar.
- Analisis de documentos e imagenes: al conservar la torre de vision en int8, se puede usar para extraer informacion de capturas, formularios o diagramas junto con texto.
- Generacion de codigo en pipelines de CI/CD: el dominio `code` muestra un Top-1 del 91,29% frente al original y un KL bajo (0,2487), lo que lo hace adecuado para autocompletado y revision asistida.
- Razonamiento matematico y resolucion de problemas: es el dominio con mejor fidelidad de cuantizacion (Top-1 del 97,49%, KL 0,0258), apropiado para tutoria o verificacion de calculos.
- Despliegue multi-GPU economico: con TP=2 en 2x 16 GB (~8,14 GiB de pesos de texto por GPU) se puede servir el modelo con contexto completo en hardware de gama media-alta.
- Extraccion estructurada y function calling en agentes: el dominio `tools` mantiene un Top-1 del 94,43%, util para orquestacion de agentes que emiten JSON o llamadas a herramientas.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica una evaluacion de fidelidad de cuantizacion frente al BF16 original sobre un conjunto held-out de 6 dominios (48 documentos, 1.702 de longitud de secuencia, 33.087 tokens puntuados, 19.477 tokens de alta confianza `p>=0.90`, acumulacion FP32).

| Modo | Forward KL (media) | KL macro | KL mediana | Rev KL (media) | Top-1 | Top-5 | HC flips (`p>=0.90`) | Delta PPL vs orig |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FITQ 4.0 bpw A8 | 0,3515 | 0,3076 | 0,1502 | 0,3478 | 86,09% | 96,67% | 1,98% (386) | +1,94% |
| FITQ 4.0 bpw A16 | 0,3431 | 0,3007 | 0,1404 | 0,3441 | 85,99% | 96,58% | 1,87% (364) | +1,35% |

Desglose por dominio (A8, FP32):

| Dominio | Documentos | Tokens | KL media | Top-1 | HC flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,6379 | 76,36% | 3,55% (144) | +7,63% |
| code | 8 | 5.513 | 0,2487 | 91,29% | 1,82% (76) | -6,67% |
| math | 8 | 6.415 | 0,0258 | 97,49% | 0,04% (2) | -1,00% |
| multilingual | 8 | 6.093 | 0,5364 | 79,17% | 4,25% (112) | +1,79% |
| structured | 8 | 3.910 | 0,1981 | 88,31% | 1,66% (39) | +6,06% |
| tools | 8 | 2.225 | 0,1590 | 94,43% | 0,73% (13) | +3,90% |

Desglose por dominio (A16, FP32):

| Dominio | Documentos | Tokens | KL media | Top-1 | HC flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,5856 | 76,96% | 3,13% (127) | +4,09% |
| code | 8 | 5.513 | 0,1936 | 91,67% | 1,53% (64) | -1,39% |
| math | 8 | 6.415 | 0,0258 | 97,32% | 0,09% (4) | -0,96% |
| multilingual | 8 | 6.093 | 0,5691 | 77,93% | 4,10% (108) | +3,88% |
| structured | 8 | 3.910 | 0,2821 | 87,70% | 2,04% (48) | -1,90% |
| tools | 8 | 2.225 | 0,1427 | 94,61% | 0,73% (13) | +3,17% |

## Requisitos de hardware

- VRAM estimada: 16,275 GiB de pesos de texto mas la torre de vision int8; el contenedor completo ocupa 18,076 GB (16,83 GiB en disco). Con cache KV para contexto largo, prever margen adicional.
- GPU de una sola tarjeta: cabe en GPUs de 24 GB o mas (RTX 4090, RTX PRO 6000, A100 40 GB, H100).
- Multi-GPU: TP=2 en 2x 20 GB o 2x 16 GB (~8,14 GiB de pesos de texto por GPU); TP=4 soportado nativamente.
- Sistemas de memoria unificada: mencionados como compatibles en la model card.
- Despliegue: el checkpoint usa la libreria `fitq` (no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion). El conversor oficial es `fitq quantize` / `fitq verify` / `fitq eval`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La conversion original se realizo en una NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| akamotaco/gemma-4-31B-it-FITQ-4.0bpw | 31B (denso) | 256K | `model.fitq` 4.0 bpw | Apache 2.0 | Multimodal, TP-safe, 18,076 GB |
| google/gemma-4-31B-it | 31B (denso) | 256K | BF16 | Apache 2.0 | Modelo base, sin cuantizar; requiere ~62 GB en BF16 |
| Alternativas cuantizadas de 30-32B en GGUF/AWQ | 30-32B | variable | GGUF/AWQ | segun autor | No disponibles en la informacion proporcionada para comparacion directa |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto frente a otros modelos de la misma categoria; la unica comparacion publicada es la fidelidad frente al BF16 original.

## Limitaciones y advertencias

- El dominio `chat` muestra la mayor degradacion (KL 0,6379, Top-1 76,36%, +7,63% de perplejidad en A8), por lo que las respuestas conversacionales pueden desviarse mas que en otros dominios.
- El dominio `multilingual` tambien presenta fidelidad limitada (KL 0,5364, Top-1 79,17%), con riesgo de degradacion en idiomas distintos del ingles.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la model card.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- El checkpoint usa la libreria `fitq`, no safetensors ni GGUF; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- La licencia Apache 2.0 se aplica al checkpoint, pero conviene verificar los terminos del modelo base `google/gemma-4-31B-it` para uso comercial.
- El modelo tiene solo 9 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente (creado el 2026-12-11) sin validacion comunitaria amplia.
- Los benchmarks publicados son de fidelidad de cuantizacion (KL, Top-1, perplejidad), no de capacidad absoluta; no hay MMLU, HumanEval ni GSM8K.
- El SHA-256 del contenedor (`e992f659...`) y de los pesos (`bafefae6...`) permiten verificar integridad, pero no sustituyen una evaluacion en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akamotaco/gemma-4-31B-it-FITQ-4.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
