# Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya es una cuantización de gran tamano (tier Maya) del modelo DeepSeek-V4.1-Flash-1214-UNCENSORED, una release de Lyber AI y DealignAI que parte de DeepSeek-V4.1-Flash-1214 con la abliteracion ya aplicada a nivel de pesos. El autor de este repositorio, Adolphsson, publica el paquete GGUF bajo el paraguas de Project Maya, un proyecto de cuantizacion y empaquetado orientado a llama.cpp.

El modelo resuelve el problema de ejecutar un modelo de aproximadamente 748.000 millones de parametros en hardware mas modesto mediante cuantizacion agresiva (Q4_K en expertos enrutados, IQ4_XS en `down_exps`, Q6_K en expertos compartidos y Engram, Q8_0 en atencion), manteniendo el comportamiento "uncensored" heredado del modelo base. Es relevante porque se trata del tier de cuantizacion mas grande publicado para esta generacion y porque documenta de forma transparente el proceso de build y las mediciones de compliance.

No se dispone de informacion sobre arquitectura interna, longitud de contexto ni idiomas soportados en la documentacion proporcionada; los metadatos del Hub indican 748.494.643.824 parametros totales en pesos y un tamano de repositorio de 477,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; el build menciona expertos enrutados y expertos compartidos) |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: expertos enrutados Q4_K, `down_exps` IQ4_XS, expertos compartidos y Engram Q6_K, atencion Q8_0, normas/indexer/gate_inp F32, `output`/`token_embd` F16; tambien se anuncia un pack Maya-Q8 |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (con MIT upstream) |
| Formato de pesos | GGUF (paquetes IQ4-MAYA y Maya-Q8) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base DeepSeek-V4.1-Flash-1214, mas alla de que es un modelo de texto con expertos enrutados y expertos compartidos, y de que el proceso de cuantizacion trabaja sobre esos componentes de forma diferenciada. El modelo base se distribuye en FP8 nativo y MXFP4 en 48 shards (555 GB), y la abliteracion fue realizada por DealignAI a nivel de pesos.

El proceso de este repositorio es exclusivamente de cuantizacion y empaquetado: parte del release de DealignAI, aplica un puente FP8 a Q8_0 manteniendo los expertos enrutados en MXFP4, y genera el tier Maya final. Se menciona una via alternativa descartada de aplicacion local de vectores de subspace de rechazo rank-2 (`attn.wo_b` y `ffn.shared_experts.w2`, 80 tensores, capas 0-39, s=1.6), que fallo su propia verificacion. El toolchain usado es llama.cpp pineado por Project Maya, con convertidor y cuantizador de upstream llama.cpp para soporte DeepSeek-V4.1.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Comportamiento "uncensored" heredado del modelo base abliterado, con mejoras de compliance medidas frente a la generacion anterior.
- Soporte de cuantizacion con imatrix, segun las etiquetas del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Sujecion de la cadena completa de inferencia verificada con un prompt de respuesta conocida a temperatura 1,0 y top_p 1,0.
- Capacidades de tool calling, agentes, razonamiento, vision, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en modelos abliterados: el modelo permite estudiar el comportamiento de una version sin filtros de rechazo heredada de DealignAI y comparar su compliance con ediciones anteriores mediante el arnes de 320 casos descrito en la model card.
- Evaluacion de cuantizacion extrema: es util para medir el impacto de Q4_K/IQ4_XS en modelos de gran tamano y comparar los resultados con el bundle FP8 de referencia.
- Despliegue en servidores propios con llama.cpp: el paquete IQ4-MAYA permite ejecutar un modelo de ~748B parametros en configuraciones con multiples GPU, usando los ficheros `ds4.txt`, la torre de vision y el drafter DSpark requeridos.
- Experimentos de generacion creativa sin restricciones editoriales: el caracter "uncensored" lo hace adecuado para prototipos de escritura, simulacion de personajes o generacion de contenido en dominios donde los filtros estandar son demasiado restrictivos.
- Pruebas de alineacion y seguridad: el repo documenta explicitamente las mediciones de refusals (246 frente a 250 en 320 casos a T=0), lo que permite usarlo como banco de pruebas para red-teaming.
- Banco de pruebas para comparaciones A/B de abliteraciones: puede contrastarse con `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated` para evaluar cual de las dos ediciones mantiene mejor la utilidad tras la abliteracion.
- Integracion en pipelines de agentes conversacionales en entornos controlados, siempre que se acepten las limitaciones de compliance documentadas por el autor.

## Benchmarks y rendimiento

| Evaluacion | Este build | Build de referencia | Generacion anterior |
|---|---|---|---|
| Set de 320 casos, T=0 | 246 | 250 | ~300 |
| Set de 320 casos, T=1.0 / top_p 1.0 | 234 | no disponible | no disponible |

El autor indica que este build y el de referencia se encuentran dentro del ruido a T=0, y que ambos estan por debajo del resultado de la generacion anterior en el mismo arnes. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 477,2 GB; el paquete IQ4-MAYA se distribuye en shards, y el modelo base original en FP8 ocupa 555 GB en 48 shards.
- GPU recomendadas: el autor menciona pruebas en un par de RTX 3090 con la cadena de Project Maya, sin que se indique que el modelo completo quepa en esas GPU. No se especifican A100, H100 ni otras GPU.
- Capacidad en GPU de consumo: no confirmada; el autor solo confirma que ejecuto el modelo de referencia de la herramienta en un par de 3090.
- Opciones de despliegue: llama.cpp (pineado por Project Maya y upstream `deepseek41`), con empaquetado y servido de Project Maya; etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya | 748.494.643.824 | no disponible | GGUF | dealignai-community-v0.3 + MIT upstream | Publicado; 167 descargas, 2 likes |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED | no disponible | no disponible | FP8 nativo + MXFP4, 48 shards | dealignai-community-v0.3 + MIT upstream | Release de referencia de la que deriva este build |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | no disponible | no disponible | Candidato A/B independiente; no esta integrado en este build |
| DeepSeek-V4.1-Flash-1214 (base sin abliterar) | no disponible | no disponible | no disponible | no disponible | Indicado unicamente como origen del modelo |

## Limitaciones y advertencias

- La model card advierte que el modelo es mas "uncensored" que generaciones anteriores, pero el nivel de compliance es inferior al de la revision previa: 246 frente a ~300 en el arnes de 320 casos.
- Este repositorio no aplica su propia abliteracion; hereda la de DealignAI. Cualquier sesgo o comportamiento del release base se mantiene.
- El autor declara explicitamente que no hay una rerun del build de referencia a T=1.0/top_p 1.0, por lo que la comparacion a esa temperatura no es equivalente.
- La arquitectura, el contexto y los idiomas no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la documentacion; debe considerarse dado que es un modelo de gran escala sin evaluaciones publicadas.
- Restricciones de licencia: la licencia es dealignai-community-v0.3 con MIT upstream; la model card pide dar credito a Lyber AI y DealignAI al alojar, cuantizar, hacer fine-tuning, benchmark o construir sobre el modelo. Debe revisarse el fichero LICENSE antes de uso comercial.
- El repositorio se describe como un "build log" en curso; algunas capacidades y resultados pueden cambiar hasta que los shards esten completos.
- Requiere ficheros adicionales (`ds4.txt`, torre de vision, drafter DSpark) para su funcionamiento completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Espejo de Lyber AI: https://huggingface.co/lyber-ai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Candidato A/B: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Project Maya: https://github.com/mw00/project-maya
- X de DealignAI: https://x.com/dealignai
- X de Lyber AI: https://x.com/LyberAI
