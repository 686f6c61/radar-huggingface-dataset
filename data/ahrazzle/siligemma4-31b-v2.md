# ahrazzle/siligemma4-31b-v2

## Resumen

SiliGemma-4 31B v2 es un empaquetado cuantizado del modelo denso `google/gemma-4-31B-it` de Google, publicado por el usuario ahrazzle en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una recompresión del checkpoint original en un unico archivo binario propietario con extension `.slqw` (version 5), disenado para ejecutarse en un entorno de 8 GiB de VRAM y 31 GiB de RAM de sistema. El objetivo declarado es permitir la inferencia de un transformer denso de 31B parametros en hardware de consumo, a costa de una precision de pesos muy reducida.

El archivo ocupa 7.2410 GiB y utiliza una combinacion heterogenea de codecs de cuantizacion: proyecciones MLP a 1.5625 bits por peso, proyecciones de atencion a 2.125 bits por peso, embeddings y cabeza LM en MXFP8 (8.25 bits por peso) y algunos tensores auxiliares en FP32 sin comprimir. La arquitectura subyacente es la de Gemma 4: 60 capas, dimension oculta de 5376 y vocabulario de 262144 tokens. Los tensores de vision y el proyector multimodal fueron eliminados, por lo que el resultado es exclusivamente de texto.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el autor no ha publicado resultados de perplejidad, precision downstream ni rendimiento en tiempo de ejecucion sobre GPU de 8 GiB. Las comprobaciones realizadas se limitan a la integridad del archivo y a la relacion senal-ruido de cuantizacion (SQNR) en una muestra muy pequena de tensores. El modelo tiene cero descargas y cero likes en el momento de la consulta, y la libreria declarada (`custom-cuda`) no es estandar, lo que implica que no funciona con vLLM, llama.cpp, Ollama ni TGI sin herramientas propietarias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), 60 capas, hidden 5376, vocab 262144 |
| Parametros totales | 31B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE, es denso) |
| Longitud de contexto | 16384 tokens (objetivo de runtime, no verificado en Stage-2) |
| Tipos de cuantizacion | Codecs propietarios `.slqw v5`: D4_4D4STAR_H64 (1.5625 bpw), D4_SHIFT256_H64 (2.125 bpw), MXFP8_G32 (8.25 bpw), FP32_RAW, E8_H64 y E8_PLE_OFFLINE (4.125 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base, con licencia upstream de Gemma 4) |
| Formato de pesos | Binario propietario `.slqw v5` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it` (commit fijado `842da3794eaa0b77d5f08bae87a17459d91ff475`), un transformer denso de 31B parametros con 60 capas, dimension oculta de 5376 y un vocabulario de 262144 tokens. Esta ficha no aporta informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esos detalles corresponden a la model card oficial de Google, no incluida aqui.

El trabajo de ahrazzle consiste exclusivamente en el reempaquetado del checkpoint: 832 tensores empaquetados y 356 eliminados (vision y multimodal_projector). La asignacion de codecs es por tipo de tensor: MLP en D4_4D4STAR_H64 con 25 bytes por cada 128 pesos, atencion en D4_SHIFT256_H64 con 17 bytes por cada 64 pesos, y embeddings y cabeza LM atados en MXFP8_G32. No hay innovaciones de arquitectura ni de decodificacion; la unica "innovacion" es el esquema de compresion por bloques D4 con escalas, que busca minimizar el footprint a costa de una precision muy baja en las proyecciones MLP.

## Capacidades

- Generacion de texto en modo causal LM (text-only; sin vision, audio ni video).
- Razonamiento y conversacion multi-turno heredados del modelo base instruct, sujeto a la degradacion por cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: explicitamente eliminada (356 tensores de vision y proyector omitidos).

## Casos de uso

- Experimentacion con tecnicas de cuantizacion extrema: el modelo sirve como banco de pruebas para investigar el limite practico de compresion (1.5625 bpw) en un transformer de 31B y su impacto en la calidad de generacion.
- Investigacion sobre SQNR y codecs D4: util para validar metodologias de medicion de error de cuantizacion por bloques con escalas compartidas.
- Prototipado offline en portatiles con GPU de 8 GiB: permite probar un modelo de 31B en hardware de consumo, siempre que se acepte la perdida de calidad y se disponga de las herramientas de runtime del autor.
- Generacion de texto de baja criticidad en entornos con restricciones de memoria: borradores, resumenes o completado de texto donde la precision no sea critica.
- Evaluacion comparativa de robustez frente a cuantizaciones estandar (GGUF Q4, AWQ, GPTQ): referencia para medir cuanto degrada un esquema de 1.5-2 bpw frente a alternativas de 4 bits.
- Reproduccion de pipelines de empaquetado: el repositorio incluye recibos (`stage2_sqnr_receipt.json`) y sumas SHA-256 que permiten auditar el proceso de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de cuantizacion (SQNR) sobre una muestra muy reducida de tensores:

| Codec | Tensor | Muestra / Total | SQNR (dB) | RMSE | Max abs err |
|---|---|---|---:|---:|---:|
| D4_4D4STAR_H64 | layers.0.mlp.down_proj | 258.048 / 115.605.504 (0,22 %) | 7,1843 | 0,004900 | 0,026367 |
| MXFP8_G32 | embed_tokens | 258.048 / 1.409.286.144 (0,02 %) | 32,2749 | 0,000346 | 0,013672 |
| FP32_RAW | layers.0.self_attn.k_norm | 256 / 256 (100 %) | 99,0000 | 0,000000 | 0,000000 |
| D4_SHIFT256_H64 | layers.0.self_attn.k_proj | 258.048 / 22.020.096 (1,17 %) | 9,9553 | 0,005430 | 0,038574 |

SQNR medio solo de tensores cuantizados: 16,4715 dB (suelo calibrado >= 11,33 dB). SQNR global medio: 37,1036 dB. Perplejidad de lenguaje causal a modelo completo, recuperacion LoRA K=1 y ejecucion real en GPU Ampere de 8 GiB: `NOT_RUN_IN_STAGE2`.

## Requisitos de hardware

- VRAM estimada: 8 GiB (objetivo declarado del empaquetado; no verificado en runtime).
- RAM de sistema: 31 GiB (objetivo declarado).
- GPU objetivo: Ampere de 8 GiB (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti); el autor no confirma compatibilidad con Ada, Hopper ni otras arquitecturas.
- GPU de mayor capacidad: probablemente ejecutable, pero sin soporte declarado ni verificacion.
- Consumer GPU: si, en el rango de 8 GiB, condicionado a que el runtime propietario `custom-cuda` funcione correctamente.
- Despliegue: exclusivamente mediante la libreria `custom-cuda` del autor; no compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers estandar.
- Latencia y throughput: no disponibles; el autor no registro telemetria NVML y declara el perfil energetico como `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4 31B v2 | 31B denso | 16384 (no verificado) | `.slqw v5` propietario | Apache 2.0 | Repo HF, 0 descargas, runtime propio |
| google/gemma-4-31B-it | 31B denso | no disponible en esta ficha | safetensors | Gemma 4 license | Modelo base oficial |
| Cuantizaciones GGUF Q4 de modelos 30B | ~30B | depende del modelo | GGUF | depende del modelo | Amplia, compatible con llama.cpp/Ollama |
| Cuantizaciones AWQ/GPTQ 4-bit de modelos 30B | ~30B | depende del modelo | safetensors | depende del modelo | Compatible con vLLM/TGI |

La comparacion directa con alternativas de 4 bits es la mas relevante: SiliGemma-4 ofrece un footprint menor (7,24 GiB frente a ~18-20 GiB tipicos de un 30B en Q4) pero con un esquema de 1.5-2 bpw que degrada mucho mas la precision y sin ecosistema de herramientas estandar.

## Limitaciones y advertencias

- Calidad no verificada: no hay perplejidad de modelo completo ni evaluacion de tareas; el SQNR de 7,18 dB en las proyecciones MLP es muy bajo y sugiere degradacion significativa.
- Muestreo de validacion minimo: los checks de SQNR cubren entre el 0,02 % y el 1,17 % de los elementos de los tensores muestreados, insuficiente para garantizar la integridad de la cuantizacion.
- Sin vision ni audio: 356 tensores eliminados; el modelo es estrictamente text-only.
- Runtime no estandar: requiere la libreria `custom-cuda` del autor; no funciona con el stack habitual de inferencia.
- Compatibilidad de hardware limitada: el objetivo es Ampere de 8 GiB; no hay verificacion en otras arquitecturas.
- Idiomas no declarados: se desconoce que idiomas mantiene el modelo base tras la cuantizacion.
- Riesgo de alucinacion: no evaluado; la cuantizacion extrema puede agravarlo.
- Licencia: Apache 2.0 heredada, pero los pesos upstream estan sujetos a la licencia de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license), que puede imponer restricciones adicionales al uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes; sin comunidad que valide el funcionamiento.
- Telemetria energetica ausente: no se puede estimar consumo ni coste por token.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/siligemma4-31b-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
