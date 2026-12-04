# ajgazin/Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF

## Resumen

Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF es una coleccion de cuantizaciones GGUF del modelo ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP, que a su vez es una version "abliterated" (con la direccion de rechazo eliminada) del fine-tune Swift-Qwen3.8-27B de UkisAI sobre Qwen3.8-27B de Alibaba. El autor, ajgazin, publica estas cuantizaciones para su uso en llama.cpp, con el objetivo de ofrecer una variante sin censura que mantenga la eficiencia de razonamiento del modelo original. El modelo esta pensado para desarrolladores que necesitan un LLM local capaz de manejar contenido que los modelos alineados rechazan, con soporte de vision y decodificacion especulativa integrada.

La relevancia actual del modelo reside en su combinacion de tres factores: la eliminacion de la censura mediante abliteration (15/100 rechazos frente a 98/100 del modelo Swift original, con divergencia KL de 0,0634), el uso del layout de cuantizacion dinamica Unsloth Dynamic 3.0 con matriz de importancia, y la inclusion de la cabeza MTP (Multi-Token Prediction) en cada GGUF principal para decodificacion auto-especulativa en llama.cpp. El repositorio ocupa 243,9 GB e incluye desde cuantizaciones de 9,2 GiB (para GPUs de 12 GB) hasta BF16 de 50,9 GiB.

El modelo se distribuye bajo la licencia swift-open-license-1.0 (etiquetada como "other" en Hugging Face) y esta orientado a inferencia local en llama.cpp. No se dispone de informacion sobre los idiomas soportados ni sobre el numero exacto de parametros activos, aunque el dato de safetensors del modelo base indica 460.730.096 parametros totales, lo que sugiere una arquitectura MoE con un numero de parametros activos muy inferior al total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (Multi-Token Prediction) y proyector de vision; basado en Qwen3.8-27B, fine-tune de UkisAI, abliterated por ajgazin |
| Parametros totales | 460.730.096 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (arquitectura MoE inferida por la discrepancia con el nombre "27B") |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 32768`) |
| Tipos de cuantizacion | UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_S, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL, BF16 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); BF16 y cuantizaciones dinamicas Unsloth Dynamic 3.0 con imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer derivado de Qwen3.8-27B, un fine-tune de UkisAI orientado a eficiencia de razonamiento. Sobre esa base, ajgazin aplico abliteration: la eliminacion de la direccion de rechazo tomada de orcarouter/Qwen3.8-27B-Uncensored, lo que reduce los rechazos de 98/100 a 15/100 con una divergencia KL de 0,0634 respecto al modelo Swift original. La arquitectura incluye una cabeza MTP (Multi-Token Prediction) que permite decodificacion auto-especulativa en llama.cpp mediante `--spec-type draft-mtp`, sin necesidad de un archivo draft separado. Tambien incorpora un proyector de vision (`mmproj-BF16.gguf`, 0,9 GiB) que habilita entrada de imagen y video, lo que explica el pipeline `image-text-to-text`.

Las cuantizaciones siguen el layout Unsloth Dynamic 3.0: cada tensor recibe el tipo que Unsloth eligio para su cuantizacion del mismo tamano, usando su matriz de importancia. El autor publica mediciones de calidad por cuantizacion (divergencia KL media, KL del percentil 99 y porcentaje de mismo top-1) calculadas token a token contra el BF16 del propio repositorio sobre el conjunto de test wikitext-2 (36 × 8192 tokens, cache KV f16, llama.cpp `94659b076`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo "piensa" antes de responder por defecto (modo thinking con etiquetas think), heredado de Qwen3.8.
- Entrada de vision: soporta imagenes y video a traves del proyector `mmproj-BF16.gguf`.
- Contenido sin censura: 15/100 rechazos frente a 98/100 del modelo Swift original, orientado a contenido que los modelos alineados rechazan.
- Decodificacion auto-especulativa: cabeza MTP integrada en cada GGUF principal para acelerar la generacion en llama.cpp.
- Razonamiento eficiente: el fine-tune Swift de UkisAI esta disenado para reducir el coste de razonamiento respecto al Qwen3.8 base.
- Sampling recomendado: temperature 1.0, top_p 0.95, top_k 20, min_p 0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con UD-Q2_K_XL (9,2 GiB) o UD-IQ3_XXS (10,2 GiB) el modelo cabe en una GPU de 12 GB, lo que permite ejecutar un LLM de gran tamano en hardware asequible mediante llama.cpp.
- Generacion de texto creativo sin restricciones: la abliteration reduce los rechazos a 15/100, adecuado para ficcion, guiones o contenido adulto donde los modelos alineados bloquean respuestas.
- Procesamiento de imagenes y video en local: el proyector de vision permite describir imagenes, extraer texto de capturas o analizar fotogramas de video sin enviar datos a la nube.
- Aceleracion de inferencia con MTP: la cabeza de prediccion multi-token integrada permite decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`), reduciendo la latencia en generacion de texto largo.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: UD-Q4_K_XL (16,4 GiB) o UD-Q5_K_M (18,4 GiB) dejan espacio para contexto largo en una RTX 4090 o similar.
- Investigacion sobre alineacion y censura: el modelo permite estudiar el efecto de la abliteration (divergencia KL de 0,0634) y comparar comportamientos con el modelo Swift original.
- Prototipado de asistentes conversacionales locales: con temperatura 1.0 y modo thinking, sirve para construir chatbots multi-turno que requieren razonamiento previo a la respuesta.
- Evaluacion de cuantizaciones: el repositorio incluye `kld_results.csv` y `tensor_types.tsv`, utiles para investigar el impacto de la cuantizacion dinamica en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas de calidad de cuantizacion contra el BF16 del propio repositorio sobre wikitext-2:

| Cuantizacion | Tamano (GiB) | KLD media | KLD 99 % | Mismo top-1 |
|---|---:|---:|---:|---:|
| UD-Q2_K_XL | 9,2 | 0,1796 | 1,99 | 85,2 % |
| UD-IQ3_XXS | 10,2 | 0,1255 | 1,20 | 87,9 % |
| UD-IQ3_S | 11,2 | no medida | no medida | no medida |
| UD-Q3_K_XL | 12,2 | 0,0726 | 0,58 | 91,8 % |
| UD-IQ4_XS | 13,3 | no medida | no medida | no medida |
| UD-Q4_K_S | 14,3 | 0,0521 | 0,45 | 94,1 % |
| UD-Q4_K_XL | 16,4 | 0,0324 | 0,16 | 95,8 % |
| UD-Q5_K_S | 17,4 | 0,0272 | 0,11 | 96,4 % |
| UD-Q5_K_M | 18,4 | 0,0207 | 0,080 | 96,9 % |
| UD-Q6_K_XL | 23,6 | 0,0116 | 0,028 | 98,2 % |
| UD-Q8_K_XL | 29,3 | 0,0060 | 0,012 | 98,8 % |

Segun el autor, la calidad sigue el tamano del archivo sin excepciones; el punto de inflexion esta en UD-Q5_K_M (por encima, cada GiB aporta poco; por debajo, cada GiB ahorrado cuesta aproximadamente el doble). La KLD mediana es de 0,0002 en UD-Q8_K_XL y 0,003 en UD-Q4_K_XL, lo que indica que la mayoria de tokens apenas se ven afectados y la media la arrastra una minoria. Desde UD-Q3_K_XL hacia abajo el error se vuelve unilateral (0,4-1,3 % de probabilidad restada al token del BF16). Estas metricas miden solo cuantizacion, no calidad del modelo frente a otros LLM.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): 9,2 GiB (UD-Q2_K_XL), 10,2 GiB (UD-IQ3_XXS), 11,2 GiB (UD-IQ3_S), 12,2 GiB (UD-Q3_K_XL), 13,3 GiB (UD-IQ4_XS), 14,3 GiB (UD-Q4_K_S), 16,4 GiB (UD-Q4_K_XL), 17,4 GiB (UD-Q5_K_S), 18,4 GiB (UD-Q5_K_M), 23,6 GiB (UD-Q6_K_XL), 29,3 GiB (UD-Q8_K_XL), 50,9 GiB (BF16).
- GPU recomendadas: 12 GB (RTX 3060, RTX 4070) para UD-Q2_K_XL o UD-IQ3_XXS; 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super) para UD-Q3_K_XL o UD-IQ4_XS; 20 GB para UD-Q4_K_S; 24 GB (RTX 3090, RTX 4090) para UD-Q4_K_XL, UD-Q5_K_S o UD-Q5_K_M; 32 GB para UD-Q6_K_XL; 48 GB (A6000, A100 40 GB con margen) para UD-Q8_K_XL; A100/H100 80 GB para BF16.
- Cabe en GPU de consumo: si, desde una GPU de 12 GB con las cuantizaciones mas agresivas; UD-Q8_K_XL requiere offload parcial a CPU en una GPU de 32 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de vision via `--mmproj` y decodificacion especulativa via `--spec-type draft-mtp`. Para vLLM y SGLang el autor remite a la version NVFP4 del modelo base.
- Latencia y throughput estimados: no disponibles; la cabeza MTP esta pensada para reducir la latencia mediante decodificacion auto-especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF (este) | 460.730.096 totales (MoE) | no disponible | swift-open-license-1.0 | GGUF en Hugging Face | Abliterated, vision, MTP, cuantizaciones dinamicas Unsloth |
| ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP | mismos | no disponible | swift-open-license-1.0 | safetensors en Hugging Face | Modelo base sin cuantizar del que derivan estos GGUF |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF | mismos | no disponible | swift-open-license-1.0 | GGUF en Hugging Face | Version 1.5 con todos los layouts medidos, incluidos UD-IQ3_S y UD-IQ4_XS |
| ukisai/Swift-Qwen3.8-27b | mismos | no disponible | swift-open-license-1.0 | safetensors en Hugging Face | Fine-tune eficiente de Qwen3.8-27B, alineado (98/100 rechazos) |
| Qwen/Qwen3.8-27B | mismos | no disponible | no disponible | Hugging Face | Modelo base original de Alibaba |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo pero no garantiza la ausencia de contenido danino; el modelo puede generar respuestas inapropiadas, ofensivas o factualmente incorrectas sin advertir.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni benchmarks de factualidad; el modo thinking por defecto puede producir cadenas de razonamiento largas que no corrigen errores de hecho.
- Las metricas de calidad publicadas miden solo el efecto de la cuantizacion contra el BF16 del propio repositorio sobre prosa de wikitext-2; no se midieron codigo ni texto con formato de chat, por lo que el comportamiento en esos dominios puede diferir.
- Las cuantizaciones UD-IQ3_S y UD-IQ4_XS no fueron medidas en este repositorio; el autor remite a la version 1.5 para sus datos.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del ingles y el chino, idiomas tipicos de la familia Qwen.
- Longitud de contexto no disponible; los ejemplos de uso emplean 32768 tokens, pero no se confirma el maximo soportado.
- La licencia swift-open-license-1.0 esta etiquetada como "other"; es necesario revisar sus terminos en el enlace del autor antes de cualquier uso comercial.
- El uso de `--spec-type draft-mtp` requiere una build de llama.cpp con soporte MTP para `qwen35`; sin ella, la cabeza MTP no aporta aceleracion.
- El repositorio ocupa 243,9 GB; descargar todas las cuantizaciones no es practico y conviene seleccionar solo la variante adecuada al hardware.
- El modelo base tiene 460.730.096 parametros totales segun safetensors, muy por debajo de los "27B" del nombre; conviene verificar la arquitectura y los parametros activos antes de dimensionar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Modelo base (safetensors): https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP
- Version 1.5 con todos los layouts medidos: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Version NVFP4 para vLLM y SGLang: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Modelo Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la direccion de rechazo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Licencia swift-open-license-1.0: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
