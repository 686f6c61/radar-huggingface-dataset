# Mustafa5645344/Caliskan-Bilge-9B-TR-GGUF

## Resumen

Caliskan-Bilge-9B-TR-GGUF es una cuantizacion en formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TUBITAK BILGEM. El repositorio lo publica el usuario Mustafa5645344 como trabajo de la comunidad y no constituye una version oficial ni esta avalado por TUBITAK. El modelo base es un transformer de 9.031.693.312 parametros (unos 9B) orientado a generacion de texto, con soporte declarado para turco e ingles.

El problema que resuelve esta publicacion es practico: ofrece pesos cuantizados en Q4_K_M, Q5_K_M y Q8_0 listos para ejecutarse con llama.cpp en hardware de consumo, algo que el modelo base en safetensors no facilita por su tamano. Es relevante para quien quiera experimentar con el modelo turco de BILGEM sin disponer de GPUs de datacenter.

Conviene subrayar que se trata de un modelo base (texto de completacion), no ajustado para instrucciones ni chat: para uso conversacional requiere un paso previo de SFT. La licencia bilge-community-1.0 (Apache-2.0 con clausulas adicionales de TUBITAK) condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 + clausulas adicionales de TUBITAK BILGEM) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: solo se confirma que es un transformer de aproximadamente 9B parametros y que se distribuye como modelo base de completacion de texto. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

El repositorio no aporta innovaciones tecnicas propias mas alla de la conversion a GGUF con tres niveles de cuantizacion. No hay datos sobre atencion lineal, decodificacion especulativa ni otras optimizaciones. El modelo base procede de BILGEM-AI/Bilge-9B-base, y esta publicacion es una derivacion de cuantizacion no oficial.

## Capacidades

- Generacion de texto por completacion (modelo base, no instruido).
- Redaccion y continuacion de texto en turco e ingles.
- Base para fine-tuning posterior (SFT) orientado a chat o instrucciones.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Experimentacion local con modelos turcos: cargar el Q4_K_M (5,53 GB) en llama.cpp u Ollama para probar la calidad del modelo base en tareas de completacion en turco sin infraestructura de datacenter.
- Punto de partida para fine-tuning: usar los pesos como base para SFT en tareas de chat o instrucciones en turco, dado que el modelo original no esta ajustado para ello.
- Generacion de texto asistida en turco: continuacion de articulos, resumenes o borradores donde se aproveche el conocimiento linguistico del modelo base.
- Evaluacion comparativa de cuantizaciones: medir la degradacion de calidad entre Q4_K_M, Q5_K_M y Q8_0 sobre el mismo prompt para decidir el equilibrio tamano/calidad en produccion.
- Prototipado de pipelines de texto en ingles y turco: integracion via llama.cpp en scripts de procesamiento por lotes con requisitos modestos de VRAM.
- Investigacion sobre modelos de soberania linguistica: estudiar el comportamiento de un modelo promovido por una institucion publica turca en tareas de comprension y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M unos 5,5-6 GB; Q5_K_M unos 6,5-7 GB; Q8_0 unos 9,6-10 GB (incluyendo overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4070/4080/4090 o A100/H100 para Q8_0 con contextos amplios.
- Cabe en GPU de consumo: si, todas las cuantizaciones caben en GPUs de 8-12 GB segun el nivel elegido.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Caliskan-Bilge-9B-TR-GGUF | 9,03B | no disponible | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | bilge-community-1.0 | safetensors |
| Otros modelos turcos de ~9B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion fiable es con el modelo base del que deriva: mismos parametros y licencia, pero en safetensors y sin cuantizar. No se dispone de datos de benchmarks para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no responde bien a formatos de chat o instrucciones sin un SFT previo.
- No es una version oficial de TUBITAK ni de TUBITAK BILGEM; la model card lo declara explicitamente.
- Riesgo de alucinacion y de generar contenido incorrecto, incompleto o sesgado, segun advierte el propio autor.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta garantizado.
- Licencia bilge-community-1.0: Apache-2.0 con clausulas adicionales de TUBITAK; revisar las condiciones antes de uso comercial.
- Prohibido el uso para generar malware o exploits y para desactivar comportamientos de seguridad.
- Ante vulnerabilidades o fugas de datos personales, el autor pide notificar a bilge@tubitak.gov.tr antes de divulgarlas.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, tratar los pesos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
