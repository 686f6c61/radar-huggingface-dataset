# Mihai-LeanZero/Ling-3.2-air-MLX-8bit-LeanZero

## Resumen

Ling-3.2-air-MLX-8bit-LeanZero es una cuantizacion en 8 bits para Apple Silicon del modelo inclusionAI/Ling-3.2-air, publicada por LeanZero (usuario Mihai-LeanZero) a partir de los pesos oficiales de inclusionAI en la revision `ff099487f6f57165e6fa9386ad61fddfafc78b76`. No hay fine-tuning, fusion ni calibracion: los pesos son los de inclusionAI, solo reempaquetados en el formato MLX affine quantization. El modelo base es un MoE hibrido con atencion lineal (KDA) y MLA, de 124.400 millones de parametros totales y 5.500 millones activos por token segun las cifras de inclusionAI, con 42 capas y hasta 262.144 tokens de contexto.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas builds de Ling-3.2-air para hardware Apple, y por otro advierte de una limitacion critica de disponibilidad. El propio autor indica que hoy no existe codigo publico que cargue esta build: mlx-lm en su main del 2 de diciembre de 2026 mapea la configuracion `bailing_hybrid` con `BailingMoeV3ForCausalLM` a su modelo `bailing_moe_v3`, que falla con un `kv_b_proj` cuantizado y espera nombres de proyeccion distintos (q, k, v, f y g separados, no fusionados). Ademas no lee las listas `expert_swiglu_limit_list` ni `share_expert_swiglu_limit_list`.

El build ocupa 132,25 GB (123,17 GiB) en disco, es solo texto y no cabe en un Mac de 128 GB. El autor lo ejecuto repartido entre dos Mac Studio M5 Max de 128 GB unidos por Thunderbolt 5. Existe una build de 4 bits del mismo autor que si cabe en un unico Mac de 128 GB, a costa de una divergencia KL entre 3,5 y 4,3 veces mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal KDA (35 capas) y MLA (7 capas), `BailingMoeV3ForCausalLM` |
| Parametros totales | 124.414.211.552 (124,4 B) |
| Parametros activos | 5,5 B por token (cifra de inclusionAI) |
| Longitud de contexto | 262.144 tokens (segun config) |
| Tipos de cuantizacion | 8 bits affine MLX, grupos de 64; tensores auxiliares en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), un fichero por capa mas embedding, norm final y cabeza de salida |
| Capas | 42 (7 MLA, 35 KDA) |
| Expertos por capa MoE | 512 enrutados, 8 activos por token, mas 1 experto compartido |
| Tamano en disco | 132,25 GB (123,17 GiB) |
| Libreria | mlx |
| Modelo base | inclusionAI/Ling-3.2-air |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 42 capas: 7 usan MLA (multi-head latent attention) y 35 usan KDA, una capa de atencion lineal. Cada capa MoE contiene 512 expertos enrutados, de los que se seleccionan 8 por token, mas un experto compartido. La configuracion permite 262.144 tokens de contexto. Las capas 0 y 1 tienen un MLP denso en lugar de MoE. Los expertos enrutados aplican un limite SwiGLU de 4 en las capas 35 a 41, y el experto compartido de 5 en las capas 34 a 39 y de 7 en las capas 40 y 41, segun las listas `expert_swiglu_limit_list` y `share_expert_swiglu_limit_list` de la configuracion.

Sobre el entrenamiento del modelo original no hay datos en la informacion disponible (numero de tokens, composicion del dataset, RLHF o DPO). Esta build concreta no introduce entrenamiento alguno: el conversor de LeanZero convierte cada tensor FP8 (e4m3, bloques de 128x128 con escalas float32) a float32 y lo recuantiza con cuantizacion affine de MLX (una escala y un offset por grupo). Las proyecciones que inclusionAI publico en FP8 (expertos enrutados, atencion MLA y KDA, expertos compartidos, MLP denso de las capas 0 y 1), el embedding de tokens y la cabeza de salida quedan en 8 bits con grupos de 64. Los tensores que inclusionAI dejo en BF16 (router, `b_proj` de KDA, `g_proj` de MLA, convoluciones cortas y normas) se mantienen en BF16. Los parametros de decaimiento de KDA (`A_log`, `dt_bias`) y el `expert_bias` del router pasan de float32 a BF16. Las escalas y offsets de cuantizacion se guardan en BF16.

Cambios de layout relevantes para portar el modelo: en capas KDA las proyecciones q, k y v se fusionan en `qkv_proj`, las f y g en `fg_proj`, y las tres convoluciones cortas en `qkv_conv1d`; los expertos enrutados de cada capa se apilan en `mlp.experts.gate_proj`, `up_proj` y `down_proj`. Quedan fuera de la build el codificador de vision y su proyector, y la capa de prediccion multi-token que inclusionAI guarda como `model.layers.42`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`), con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y contexto largo: la configuracion admite hasta 262.144 tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Capacidades de codigo y matematicas: no hay datos especificos en la informacion disponible; el modelo base es un LLM de proposito general, pero no se aportan evaluaciones que las cuantifiquen.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible; la model card no declara idiomas.
- Vision: no incluida en esta build (el codificador de vision y su proyector se han eliminado).
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Solo texto: el autor indica explicitamente que la build es text only.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo completas en un flujo sobre Apple Silicon, sin enviar datos a la nube.
- Asistente conversacional privado: la licencia MIT y la ejecucion local permiten desplegar un chatbot multi-turno sobre datos sensibles (sanidad, legal, interno de empresa) alli donde no se admite API externa.
- Investigacion en cuantizacion: la model card documenta divergencia KL frente a un port float32 propio, lo que convierte esta build en material de referencia para estudiar el impacto de la cuantizacion 8 bits en MoE hibridos.
- Analisis de repositorios de codigo: el contexto largo permite cargar arboles de proyecto y ficheros completos para tareas de explicacion o revision, siempre que se resuelva antes la integracion con mlx-lm.
- Generacion aumentada por recuperacion (RAG) local: el modelo puede consumir muchos fragmentos recuperados en un solo prompt, util en entornos de investigacion con hardware Apple de gama alta.
- Evaluacion comparativa de builds MLX: sirve para medir throughput y latencia de un MoE de 124 B repartido en dos Mac Studio M5 Max por Thunderbolt 5, frente a la build de 4 bits en un solo equipo.
- Prototipado de pipelines de texto en clústeres Apple distribuidos: el autor lo ejecuto con dos maquinas, lo que documenta un patron de despliegue replicable para laboratorios con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si aporta una evaluacion de fidelidad de la cuantizacion frente a un port float32 de referencia, verificado contra el codigo oficial de inclusionAI en float32 sobre cuatro capas (una KDA, una MLA con MoE y las capas 35 y 40 con los limites SwiGLU), con una diferencia maxima de 5e-5 en 256 tokens.

| Metrica | BF16 sin cuantizar | Esta build 8 bits | Build 4 bits |
|---|---|---|---|
| Texto 1 (512 tokens): mismo token top que float32 | 95,90% | 93,16% | 91,21% |
| Texto 1: divergencia KL media | 0,0068 | 0,0069 | 0,0295 |
| Texto 2 (1.024 tokens): mismo token top que float32 | 98,24% | 98,05% | 96,29% |
| Texto 2: divergencia KL media | 0,0034 | 0,0044 | 0,0152 |

Lectura de los datos segun el autor: en el texto 1 la KL media de esta build queda a 0,0001 de la de los pesos sin cuantizar en BF16 (0,00688 frente a 0,00679); en el texto 2 es 1,3 veces mayor. En generacion token a token (el camino de un chat), esta build obtiene 95,12% / 0,0070 en el texto 1 y 98,15% / 0,0044 en el texto 2. La build de 4 bits presenta una divergencia KL media entre 3,5 y 4,3 veces superior.

## Requisitos de hardware

- VRAM/ memoria unificada: la build ocupa 132,25 GB en disco; no cabe en un Mac de 128 GB. Se necesita al menos un equipo con mas de 132 GB de memoria unificada o repartirla entre varios.
- Configuracion validada por el autor: dos Mac Studio M5 Max de 128 GB cada uno unidos por Thunderbolt 5.
- GPU recomendadas: no hay datos de ejecucion en GPU NVIDIA u otras; la build es especifica de Apple Silicon (MLX).
- GPU de consumo: no cabe en ninguna GPU de consumo actual por tamano; la alternativa del mismo autor es la build de 4 bits, que si entra en un Mac de 128 GB.
- Opciones de despliegue: MLX exclusivamente. mlx-lm en su main del 2 de diciembre de 2026 no carga esta build (falla en `kv_b_proj` cuantizado y espera nombres de proyeccion separados); el autor la ejecuto solo con su propio codigo, no publico. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-air-MLX-8bit-LeanZero (esta build) | 124,4 B | 5,5 B | 262.144 | 8 bits MLX | MIT | Requiere codigo propio; no carga en mlx-lm stock |
| Ling-3.2-air-MLX-4bit-LeanZero | 124,4 B | 5,5 B | 262.144 | 4 bits MLX | MIT | Cabe en un Mac de 128 GB; mayor divergencia KL |
| inclusionAI/Ling-3.2-air (original) | 124,4 B | 5,5 B | 262.144 | FP8 e4m3 (bloques 128x128) | MIT | Pesos oficiales con codigo de inclusionAI |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No hay codigo publico que cargue esta build. mlx-lm stock falla con el `kv_b_proj` cuantizado y no interpreta los nombres de proyeccion fusionados ni las listas de limites SwiGLU; usarla en produccion exige escribir o adaptar un cargador.
- El modelo no cabe en un unico Mac de 128 GB; el despliegue validado requiere dos equipos con Thunderbolt 5, lo que limita su uso a laboratorios con ese hardware.
- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo de proposito general, cabe esperar los sesgos habituales de los datos de entrenamiento de inclusionAI, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion 8 bits introduce una divergencia pequena pero real frente a los pesos originales (KL media de 0,0069 y 0,0044 en los textos de prueba).
- Idiomas: no declarados; la evaluacion de fidelidad se hizo solo con textos en ingles.
- Sin vision ni prediccion multi-token: se han eliminado el codificador de vision y la capa `model.layers.42`, por lo que no admite entradas de imagen ni decodificacion especulativa con esa cabeza.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la correccion del conversor; la responsabilidad de validacion recae en quien lo despliega.
- El modelo base se publico en FP8; esta build parte de una recuantizacion a float32 y luego a 8 bits, de modo que acumula dos pasos de perdida de precision respecto al entrenamiento original.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Mihai-LeanZero/Ling-3.2-air-MLX-8bit-LeanZero
- Build de 4 bits del mismo autor: https://huggingface.co/Mihai-LeanZero/Ling-3.2-air-MLX-4bit-LeanZero
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- LeanZero: https://leanzero.net
- Revision de los pesos de origen: `ff099487f6f57165e6fa9386ad61fddfafc78b76` (repositorio de inclusionAI)
- Commit de mlx-lm citado por el autor: `3c5fda5c25` (main a 2 de diciembre de 2026)
