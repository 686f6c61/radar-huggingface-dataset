# 1bit-MONSTER/Inkling-2-Mini-GGUF-quants

## Resumen
Inkling-2-Mini-GGUF-quants es un repositorio de cuantizaciones GGUF del modelo Inkling-2-Mini de Thinking Machines, publicado por el usuario 1bit-MONSTER. El modelo base es un transformer de tipo mixture-of-experts con 26.070.385.152 parámetros (unos 26 B) y licencia Apache-2.0, diseñado para ejecución conversacional y despliegue local mediante llama.cpp. Este repositorio distribuye las versiones cuantizadas en formato GGUF con mediciones de calidad (KLD y coincidencia top-1) frente a los pesos originales en BF16.

El interés actual de este lote radica en que ofrece una escalera de precisiones cuantizadas (Q8_0, Q5_K, Q4_K_M y una asignación mixta denominada alloc24) calibrada de forma homogénea: todos los ficheros derivan de una única conversión `q8_0` del checkpoint BF16, de modo que la única variable entre ellos es la asignación de bits. La tarjeta indica que el fichero recomendado es `Q5_K` (17,84 GiB, KLD medio 0,00651 y coincidencia top-1 del 97,13 %), mientras que `Q4_K_M` (16,28 GiB) no alcanza el umbral del 95 % de coincidencia top-1 fijado por el autor. No se dispone de datos de pipeline, idiomas ni arquitectura detallada más allá de lo citado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con ciclos (looped MoE); detalle interno no disponible |
| Parametros totales | 26.070.385.152 (26 B); 16,31 B en expertos gate/up y 8,15 B en expertos down (94 % de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones de calidad se hacen con ventanas de 512 tokens) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_K, Q4_K_M y asignación mixta alloc24; el repo base de Unsloth aporta UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (uso sujeto a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF para llama.cpp; el checkpoint original en BF16 usa safetensors (`model-00001-of-00001.safetensors`) |

## Arquitectura y entrenamiento
La model card describe Inkling-2-Mini como un modelo de Thinking Machines de 26 B parámetros con arquitectura looped MoE, según la colección upstream Inkling 2. La distribución de parámetros indica que el 94 % de los pesos corresponde a expertos (16,31 B en las proyecciones gate/up y 8,15 B en las proyecciones down), lo que concuerda con un diseño de mezcla de expertos dispersa. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otras técnicas de alineación.

En cuanto al procedimiento de cuantización, todos los ficheros del repositorio parten de una conversión `q8_0` del checkpoint BF16 original (27,8 GB, 704 tensores), de modo que las diferencias medidas entre cuantizaciones reflejan únicamente la asignación de bits. Las mediciones se han realizado con `llama-perplexity --kl-divergence` sobre CPU (payload de 1bit OS, `--no-repack`), usando como referencia logits de softmax de vocabulario completo (200.058 tokens) generados con transformers 5.24.0 sobre 16 ventanas de 512 tokens de wikitext-2 (4.080 posiciones puntuadas).

## Capacidades
- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y cuenta con endpoints compatibles.
- Ejecución local en llama.cpp: los pesos en GGUF permiten inferencia en CPU y GPU mediante el ecosistema llama.cpp.
- Razonamiento y mezcla de expertos dispersa: la arquitectura MoE permite activar un subconjunto de parámetros por token, aunque el número de parámetros activos no está disponible.
- Cuantización con calidad medida: cada fichero incluye métricas de divergencia KL y coincidencia top-1 frente a los pesos originales.
- Capacidades adicionales (visión, audio, tool calling, agentes, modo de razonamiento): no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso
- Despliegue local en estación de trabajo con GPU de 24 GB: el fichero `Q5_K` (17,84 GiB) deja margen para contexto en tarjetas como la RTX 4090 y mantiene una coincidencia top-1 del 97,13 % frente al modelo original, lo que lo hace adecuado para asistentes conversacionales de uso personal o de equipo.
- Inferencia en CPU con llama.cpp: los ficheros GGUF son directamente utilizables en llama.cpp y sus derivados, de modo que se puede ejecutar el modelo en servidores sin GPU cuando la latencia no es crítica.
- Evaluación comparativa de cuantizaciones: las mediciones homogéneas de KLD y top-1 permiten elegir el compromiso calidad/tamaño más adecuado a cada presupuesto de memoria sin repetir el proceso de evaluación.
- Prototipado de aplicaciones conversacionales: la etiqueta `conversational` y la compatibilidad con endpoints permiten integrar el modelo en demos y pruebas de concepto de chatbots antes de pasar a un despliegue con el checkpoint original.
- Investigación sobre cuantización de MoE: el repositorio documenta la derivación desde una única base `q8_0` y ofrece la metodología de medición, lo que sirve como referencia metodológica para estudios de cuantización en arquitecturas con mezcla de expertos.
- Servicio de generación de texto en entornos con restricciones de licencia permisiva: la licencia Apache-2.0 del modelo base facilita su incorporación en productos comerciales, siempre que se respete la Model Acceptable Use Policy de Thinking Machines.

## Benchmarks y rendimiento
La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí proporciona métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 (4.080 posiciones), frente a los logits de los pesos originales BF16:

| Fichero | Tamano (GiB) | KLD medio vs original | Coincidencia top-1 |
|---|---|---|---|
| `Inkling-2-Mini-Q8_0.gguf` | 25,91 | 0,00467 | 97,47 % |
| `Inkling-2-Mini-Q5_K.gguf` (recomendado) | 17,84 | 0,00651 | 97,13 % |
| `Inkling-2-Mini-alloc24.gguf` | 17,21 | 0,00823 | 96,45 % |
| `Inkling-2-Mini-Q4_K_M.gguf` | 16,28 | no disponible en el extracto | 94,90 % (no alcanza el umbral del 95 %) |

El umbral fijado por el autor para recomendar un fichero es KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 %. La versión `UD-Q4_K_XL` de Unsloth (16,42 GiB) se cita como mejor opción de 4 bits, aunque su valor de KLD no aparece en el extracto disponible.

## Requisitos de hardware
- VRAM estimada: entre 16,28 GiB (`Q4_K_M`) y 25,91 GiB (`Q8_0`) solo para los pesos; hay que añadir la memoria de la ventana de contexto, que no está cuantificada en la información disponible.
- GPU recomendadas: RTX 4090 u otras tarjetas de 24 GB para `Q5_K` y `alloc24`; tarjetas de 32 GB o superiores (A100 40 GB, H100, etc.) para `Q8_0` con contexto amplio.
- Compatibilidad con GPU de consumo: sí, mediante `Q5_K` (17,84 GiB) o `UD-Q4_K_XL` (16,42 GiB) en tarjetas de 24 GB; `Q4_K_M` (16,28 GiB) cabría pero queda por debajo del umbral de calidad marcado por el autor.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, servidores compatibles con GGUF); el repositorio está etiquetado como `endpoints_compatible`. Los paquetes Loom de 1bit-MONSTER mencionados en la tarjeta son alternativas específicas para ese motor.
- Latencia y throughput: no disponible para este repositorio. La tarjeta cita mediciones de otro paquete de la misma familia en Strix Halo (52-60 tok/s de decodificación con drafter y 2.085-2.094 tok/s de prefill a 16k tokens), que no deben extrapolarse directamente a estos GGUF.

## Comparativa con modelos similares
| Modelo / fichero | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini `Q5_K` (este repo) | 26 B (MoE) | no disponible | KLD 0,00651; top-1 97,13 % | Apache-2.0 | Hugging Face, 17,84 GiB |
| Inkling-2-Mini `Q8_0` (este repo) | 26 B (MoE) | no disponible | KLD 0,00467; top-1 97,47 % | Apache-2.0 | Hugging Face, 25,91 GiB |
| Inkling-2-Mini `UD-Q4_K_XL` (Unsloth) | 26 B (MoE) | no disponible | no disponible en el extracto | Apache-2.0 | Hugging Face, 16,42 GiB |
| Inkling-2-Mini `NVFP4-MXFP8-loom` (1bit-MONSTER) | 26 B (MoE) | no disponible | KLD 0,004583; top-1 97,99 % | Apache-2.0 | Hugging Face, motores Loom |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias
- La colocación HRX de esta arquitectura en el motor de 1bit está incompleta (issue #3491 del repositorio del motor), por lo que buena parte del grafo se ejecuta en CPU en esa ruta.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe homogéneo.
- No hay resultados de benchmarks estándar ni de parámetros activos, lo que dificulta estimar el rendimiento real en tareas de razonamiento, código o matemáticas.
- La cuantización introduce degradación: `Q4_K_M` cae al 94,90 % de coincidencia top-1, por debajo del umbral del 95 % fijado por el autor.
- El uso del modelo está sujeto a la Model Acceptable Use Policy de Thinking Machines, además de la licencia Apache-2.0.
- Las mediciones de KLD se han hecho en CPU con llama.cpp sobre wikitext-2; no garantizan el mismo comportamiento en otros corpus, idiomas o configuraciones de inferencia.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El tamaño del repositorio (82,9 GB) implica una descarga considerable si se quieren todos los ficheros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini
- Colección upstream Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Colección de variantes de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Paquete NVFP4-MXFP8-loom: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Paquete Loom: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Paquete NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Paquete MXFP8-experts: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Issue del motor sobre colocación HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de mediciones y gate prompt: https://github.com/1bit-MONSTER/engine/issues/3158
- Issue de cuantización NVFP4 de atención: https://github.com/1bit-MONSTER/engine/issues/3333
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
