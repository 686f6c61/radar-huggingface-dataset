# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF` es una cuantizacion en formato GGUF, generada con metodo imatrix (i1), del modelo `sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW`. Se trata de un ajuste fino (LoRA) orientado a roleplay conversacional en japones sobre una variante "abliterated" (sin censura) de un modelo Qwen4 de arquitectura MoE, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token segun la nomenclatura A3B del identificador.

El modelo esta pensado para conversaciones de rol sin filtros de contenido, con soporte principal de japones, ingles y chino. La cuantizacion i1-GGUF facilita su despliegue en entornos locales con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), reduciendo los requisitos de memoria frente a los pesos originales en safetensors. El repositorio ocupa 115,6 GB e incluye multiples niveles de cuantizacion, desde Q2_K hasta Q6_K, ademas de un fichero imatrix para generar cuantizaciones propias.

Es relevante para desarrolladores e investigadores interesados en modelos conversacionales sin censura en japones que necesiten ejecutar inferencia local con hardware de consumo o servidores modestos, aunque su naturaleza NSFW y su origen comunitario implican riesgos y limitaciones que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura qwen4_moe; detalles internos no disponibles) |
| Parametros totales | 35B (según identificador; recuento no verificado) |
| Parametros activos | 3B (según identificador A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-imatrix: Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | ja, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); fichero imatrix adicional |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de tipo MoE (etiqueta `qwen4_moe`), con 35B parametros totales y 3B activos segun el identificador. Sobre esa base se aplico un ajuste LoRA (etiquetas `lora`, `unsloth`) para especializarlo en roleplay conversacional en japones, partiendo de una variante "heretic" / "abliterated" que elimina los mecanismos de rechazo del modelo original. El dataset de ajuste es `Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted`, un conjunto sintetico de aproximadamente 20.000 ejemplos de roleplay NSFW en japones generado con DeepSeek-V3-0324.

La cuantizacion ha sido realizada por mradermacher con el metodo i1 (imatrix), que emplea una matriz de importancia para preservar mejor la calidad en niveles bajos de bits. El repositorio incluye un fichero `.imatrix.gguf` de 0,5 GB para que otros usuarios puedan generar sus propias cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones, ingles y chino.
- Roleplay multi-turno sin filtros de contenido (modelo "uncensored" / "abliterated").
- Conversacion con personajes y mantenimiento de persona (etiqueta `conversational`).
- Capacidad multimodal de vision segun la model card (menciona ficheros mmproj para el modelo estatico), aunque no se detallan las capacidades concretas.
- Soporte de cuantizacion GGUF para inferencia local con llama.cpp y compatibles.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta ajustado especificamente para mantener personajes y conversaciones multi-turno en japones sin rechazos, adecuado para aplicaciones de entretenimiento, novelas interactivas o chatbots de personaje.
- Generacion de ficcion y narrativa interactiva: su entrenamiento en roleplay NSFW permite generar dialogos y escenas narrativas sin las restricciones tipicas de modelos alineados, util para escritores que trabajan con contenido adulto.
- Investigacion sobre modelos abliterated: permite estudiar el efecto de la eliminacion de mecanismos de rechazo y del ajuste LoRA en el comportamiento conversacional y la calidad del japones.
- Evaluacion comparativa de cuantizaciones: al ofrecer multiples niveles (Q2_K a Q6_K) con imatrix, sirve para medir el impacto de la cuantizacion en la calidad de generacion en japones.
- Despliegue local en entornos con hardware limitado: las cuantizaciones bajas (Q2_K, IQ3_XXS) permiten ejecutar un modelo de 35B totales en equipos con menos VRAM, gracias a los 3B activos de la arquitectura MoE.
- Chatbot de personaje en aplicaciones de escritorio: integrable via llama.cpp u Ollama para asistentes de rol en japones sin dependencia de API externas.
- Prototipado de asistentes multilingues ja/en/zh: el soporte de tres idiomas permite experimentar con conversaciones mixtas, aunque el ajuste esta sesgado al japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el tamano de las cuantizaciones listadas, la Q2_K ocupa 25,7 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM) para cargarla; las cuantizaciones mayores (Q4_K_M, Q5_K_M, Q6_K) requieren progresivamente mas memoria, aunque no se proporcionan los tamanos exactos de cada una en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por el tamano de las cuantizaciones, una A100 80 GB o H100 permitirian cargar cuantizaciones altas con comodidad; una RTX 4090 (24 GB) no alcanza para la Q2_K de 25,7 GB sin offload a RAM.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos sin offload parcial a memoria del sistema; con offload a RAM es posible ejecutar cuantizaciones bajas en equipos con 32 GB o mas de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone del hardware adecuado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF (este) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF en HF | Ajuste LoRA NSFW en japones, abliterated |
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors en HF | Modelo base sin cuantizar |
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF (static) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF en HF | Cuantizaciones estaticas del mismo modelo, incluye mmproj de vision |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta ajustado para generar contenido para adultos y no es apto para todos los publicos (etiqueta `not-for-all-audiences`).
- Modelo abliterated: la eliminacion de los mecanismos de rechazo puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado en contextos no previstos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un ajuste comunitario sobre un modelo abliterated, la fiabilidad factual no esta garantizada.
- Sesgo de idioma: el ajuste se realizo sobre un dataset sintetico en japones, por lo que el rendimiento en ingles y chino puede ser inferior al del modelo base.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el contenido generado y el uso en produccion de un modelo NSFW pueden incumplir politicas de plataformas o normativas locales.
- Origen comunitario: el modelo no procede del desarrollador original de Qwen4; la calidad del ajuste LoRA y de la cuantizacion no esta auditada.
- Recuento de parametros no verificado: los 35B totales y 3B activos provienen del identificador y no han sido confirmados.
- Contexto no disponible: se desconoce la longitud de contexto soportada, lo que limita la planificacion de casos de uso con conversaciones largas.
- Vision: la model card menciona que es un modelo de vision, pero no se detallan capacidades ni se incluyen ficheros mmproj en este repositorio i1 (estan en el repositorio estatico).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
