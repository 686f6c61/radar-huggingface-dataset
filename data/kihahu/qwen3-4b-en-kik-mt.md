# kihahu/qwen3-4b-en-kik-mt

## Resumen

`kihahu/qwen3-4b-en-kik-mt` es un adaptador LoRA de rango alto (r=64, alpha=128) entrenado sobre el modelo base `Qwen/Qwen3-4B` para traduccion automatica de ingles a kikuyu (gikuyu), una lengua bantu de Kenia con escasa representacion en los corpus de entrenamiento habituales. Lo desarrolla Samuel Kihahu, y el adaptador se publica bajo licencia Apache-2.0 con un peso de repositorio de aproximadamente 0,5 GB.

El modelo resuelve un problema concreto: la traduccion fiable a kikuyu con fidelidad diacritica (vocales `ĩ` y `ũ`), un aspecto que los modelos multilingues genericos y el propio Qwen3-4B en modo zero-shot apenas cubren. Segun los datos declarados por el autor, el adaptador alcanza 12,43 de SacreBLEU y 38,74 de chrF++ en un conjunto de test reservado de 300 pares, frente a 3,01 de BLEU y 19,70 de chrF++ de `facebook/nllb-200-distilled-600M`, con una cobertura diacritica del 100 % frente al 53,3 % de NLLB.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un LLM abierto de 4.000 millones de parametros puede superar a un modelo de traduccion dedicado de 600 millones en un par de lenguas de bajos recursos, manteniendo la licencia permisiva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT sobre todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible (modelo base Qwen3-4B; adaptador de 132M parametros entrenables, 3,18 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16; cuantizacion aproximada a 4-6 GB de VRAM mencionada por el autor, sin formatos concretos especificados |
| Idiomas soportados | Ingles (en) y kikuyu (ki) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B`, un transformer decoder-only de la familia Qwen3. La configuracion LoRA usa r=64, alpha=128 y dropout=0,05 en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, lo que suma 132M parametros entrenables (3,18 % del modelo base). El entrenamiento se realizo en BF16 con atencion SDPA en una GPU NVIDIA CUDA, con AdamW (lr=2e-4, scheduler coseno, 3 % de warmup), batch efectivo de 64, batching agrupado por longitud y 2 epocas (2.262 pasos). La perdida de validacion final fue 0,8870, frente a 6,90 en modo zero-shot.

El corpus paralelo de entrenamiento contiene 72.385 pares sin solapamiento: 42.418 pares conversacionales y tecnicos de kenia procedentes de African Next Voices (`MCAA1-MSU/anv_data_ke`) y 29.967 pares clasicos y literarios de `KnoxDevelopers/english_kikuyu_sentence_pair_dataset`. Se reservaron 3.337 pares de validacion y 4.299 de test, deduplicados frente al entrenamiento. El entrenamiento empleo `enable_thinking=False` y enmascaramiento de perdida solo en el turno del asistente, de modo que la traduccion se produce en un unico paso sin sobrecoste de tokens de razonamiento. El autor indica que la salida expande automaticamente los numeros a palabras habladas en kikuyu, lo que la hace apta para encadenarse a un sistema TTS.

## Capacidades

- Traduccion automatica de ingles a kikuyu (gikuyu) con fidelidad diacritica (`ĩ`, `ũ`) del 100 % segun el autor.
- Traduccion de prosa moderna conversacional y tecnica de Kenia, asi como de prosa literaria clasica en ingles (el autor menciona pruebas con el acto III, escena 1 de *Hamlet*).
- Generacion directa en un solo paso, sin modo de razonamiento ni tokens intermedios.
- Expansion automatica de numeros a palabras habladas en kikuyu, pensada para integracion con sintesis de voz.
- No dispone de tool calling, function calling, capacidades de agente ni vision; es un adaptador especializado exclusivamente en traduccion.
- Multilingue limitado al par en-ki; no se documenta soporte para otras lenguas.

## Casos de uso

- Traduccion de documentacion tecnica y guias de usuario al kikuyu: el adaptador traduce texto ingles de caracter tecnico y conversacional procedente de corpus de Kenia, por lo que encaja en la localizacion de manuales y contenidos de producto para ese mercado.
- Atencion al ciudadano y servicios publicos en Kenia: permite traducir comunicados, formularios y respuestas de atencion al cliente del ingles al kikuyu manteniendo los diacriticos, requisito para la legibilidad por hablantes nativos.
- Localizacion de contenido editorial y literario: el entrenamiento incluye 29.967 pares literarios, lo que permite abordar traduccion de prosa y textos clasicos con un registro mas cuidado que el de un modelo multilingue generico.
- Integracion en pipelines de sintesis de voz (TTS): la expansion de numeros a palabras habladas y la salida directa sin tokens de razonamiento facilitan encadenar la traduccion con un motor TTS de kikuyu, como el modelo complementario `kihahu/qwen3-tts-1.7b-kikuyu`.
- Generacion de subtitulos y doblaje para medios locales: la traduccion de frases cortas en un solo paso con baja latencia (sin modo thinking) es adecuada para procesar guiones y subtitulos por lotes.
- Investigacion en lenguas africanas de bajos recursos: sirve como linea base reproducible y como receta LoRA (codigo en `github.com/kihahu/kikuyu-tts`) para adaptar LLM abiertos a otros pares de lenguas con pocos datos.
- Traduccion de contenido educativo y sanitario: permite trasladar material divulgativo del ingles al kikuyu con terminologia moderna de Kenia, gracias a los 42.418 pares conversacionales del corpus ANV.

## Benchmarks y rendimiento

Resultados declarados por el autor en un conjunto de test reservado de 300 filas sin solapamiento con entrenamiento ni validacion (no verificados de forma independiente):

| Modelo | Licencia | BLEU | chrF++ | Cobertura diacritica (`ĩ`/`ũ`) |
|---|---|---|---|---|
| `Qwen/Qwen3-4B` (zero-shot) | Apache-2.0 | 0,64 | 13,97 | 4,0 % |
| `facebook/nllb-200-distilled-600M` | CC-BY-NC-4.0 | 3,01 | 19,70 | 53,3 % |
| `kihahu/qwen3-4b-en-kik-mt` (checkpoint-epoch-2) | Apache-2.0 | 12,43 | 38,74 | 100,0 % |

El adaptador obtiene 4,13 veces el BLEU de NLLB-600M y casi el doble de chrF++ (+19,04 puntos), con cobertura diacritica completa frente al 53,3 % de NLLB y el 4,0 % de Qwen3-4B zero-shot.

## Requisitos de hardware

- VRAM estimada: 10-12 GB en BF16 con el modelo base Qwen3-4B mas el adaptador; aproximadamente 4-6 GB en version cuantizada, segun el autor.
- GPU recomendadas: cualquier GPU NVIDIA CUDA con al menos 12 GB de VRAM para BF16 (por ejemplo RTX 3090, RTX 4090, A10, L4); A100 o H100 si se busca mayor throughput en lotes.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en BF16; en configuraciones cuantizadas puede ajustarse a tarjetas de 6-8 GB, aunque el autor no detalla el formato de cuantizacion.
- Opciones de despliegue: el quickstart oficial usa `transformers` + `peft` con `PeftModel.from_pretrained` y atencion SDPA. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre Qwen3-4B, seria necesario fusionar el adaptador con el modelo base para usar esos motores.
- Latencia y throughput: no disponibles; el autor solo indica que la inferencia es de un solo paso sin tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (en-ki) | chrF++ (en-ki) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kihahu/qwen3-4b-en-kik-mt` | Base 4B + LoRA 132M | No disponible | 12,43 | 38,74 | Apache-2.0 | Hugging Face (PEFT) |
| `facebook/nllb-200-distilled-600M` | 600M | No disponible | 3,01 | 19,70 | CC-BY-NC-4.0 | Hugging Face |
| `Qwen/Qwen3-4B` (zero-shot) | 4B | No disponible | 0,64 | 13,97 | Apache-2.0 | Hugging Face |

Frente a NLLB-600M, el adaptador es mas pesado en inferencia (requiere cargar el base de 4B) pero supera ampliamente su calidad en este par y usa una licencia permisiva para uso comercial, mientras que NLLB-600M es CC-BY-NC-4.0. Frente a Qwen3-4B zero-shot, el adaptador anade la capacidad de traduccion sin cambiar el modelo base ni la licencia.

## Limitaciones y advertencias

- Direccion unica: el adaptador esta entrenado solo para ingles a kikuyu; no se documenta traduccion inversa (kikuyu a ingles).
- Evaluacion no verificada: los resultados de BLEU y chrF++ son declarados por el autor (`verified: false`) sobre un test de 300 filas, un tamano reducido que limita la significancia estadistica.
- Cobertura limitada a dos idiomas: no traduce a otras lenguas de Kenia ni a otros pares; el prompt del sistema debe indicar explicitamente el par y los diacriticos.
- Riesgo de alucinacion: al ser un adaptador sobre un LLM generativo de 4B, puede producir traducciones fluidas pero incorrectas en terminos poco frecuentes o fuera del dominio de entrenamiento.
- Sesgos de dominio: el corpus procede de dos fuentes concretas (ANV y un dataset literario), por lo que el registro y la terminologia estan sesgados hacia esos dominios.
- Contexto no documentado: la model card no especifica la longitud de contexto efectiva del adaptador ni el comportamiento en entradas largas.
- Requisitos de despliegue: no hay pesos GGUF ni recetas para motores de inferencia habituales; usar vLLM, llama.cpp u Ollama exige fusionar el adaptador con el modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (ANV y KnoxDevelopers) si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kihahu/qwen3-4b-en-kik-mt
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo y recetas: https://github.com/kihahu/kikuyu-tts
- Perfil del autor en GitHub: https://github.com/kihahu
- Modelo TTS complementario: `kihahu/qwen3-tts-1.7b-kikuyu`
- Dataset ANV: `MCAA1-MSU/anv_data_ke`
- Dataset KnoxDevelopers: `KnoxDevelopers/english_kikuyu_sentence_pair_dataset`
- Baseline NLLB: https://huggingface.co/facebook/nllb-200-distilled-600M
