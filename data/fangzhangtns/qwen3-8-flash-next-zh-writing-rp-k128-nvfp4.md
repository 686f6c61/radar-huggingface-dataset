# FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4

## Resumen

Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4 es una version podada y cuantizada del modelo Qwen3.8-Flash-Next, publicada por el usuario FangZhangTNS en Hugging Face. Se trata de un ajuste vertical orientado exclusivamente a escritura creativa y roleplay (RP) en chino, obtenido mediante una poda de expertos del 75% (de 512 a 128 expertos en una arquitectura MoE con top-10) y una cuantizacion NVFP4 de 4 bits sobre los pesos de los expertos. El resultado es un checkpoint de aproximadamente 46.000 millones de parametros totales que ocupa 52,6 GiB en disco y unos 25,8 GiB de VRAM en GPU tras descargar el modulo PLE a memoria paginada.

El modelo parte de la base Qwen/Qwen3.8-Flash-Next, a la que se superpone un parche de "abliteracion" (eliminacion de rechazos) procedente de huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2 aplicado solo a los expertos no podados. La motivacion es clara: ofrecer un modelo especializado en prosa literaria y conversacion de personajes en chino que quepa en GPUs de consumo (16 GB en configuracion dual o 32 GB en una sola tarjeta), manteniendo la calidad de generacion del modelo original dentro de ese dominio estrecho.

Es relevante ahora porque demuestra un flujo de trabajo completo de compresion agresiva (poda estructurada de expertos + cuantizacion FP4 nativa para vLLM) sobre un modelo MoE grande, con auditoria de integridad de todos los tensores. El precio que paga es un deterioro severo de las capacidades fuera de dominio: codigo 0,0% en Pass@1, conocimiento enciclopedico chino del 11,7% y practicamente nula competencia en ingles. No es, por tanto, un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (transformer MoE, 48 capas, 128 expertos enrutados, top-10) |
| Parametros totales | 46.049.061.011 |
| Parametros activos | no disponible (top-10 sobre 128 expertos; el autor no publica el recuento activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 NVFP4 (group-16, E2M1 con escalas E4M3) en expertos; BF16 en capas sensibles; PLE NVFP4 nativo |
| Idiomas soportados | chino (zh); el autor declara el ingles como no utilizable |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (21 fragmentos, 75.388 tensores, 52,646 GiB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura MoE del Qwen3.8-Flash-Next original: 48 capas con 128 expertos enrutados tras la poda y un enrutador top-10, ademas de capas de atencion (self_attn y linear_attn), un modulo de conexion hipergrafica (hyper_connection), un shared_expert y un modulo PLE/Engram con su propia tabla de vocabulario. La poda se realizo con la metodologia REAP aplicando la mascara `v3_M2d`, que reduce de 512 a 128 expertos (75% de poda) preservando la topologia top-10. Sobre los expertos supervivientes se aplico una cuantizacion NVFP4 calibrada con estadisticas nativas del modelo ya podado, mientras que las capas sensibles (lm_head, embed_tokens, componentes visuales, atencion, enrutador y shared_expert) se mantienen en BF16 byte a byte.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo fases de RLHF o DPO especificas para este derivado; el autor describe el proceso como poda mas cuantizacion sobre el modelo base, no como un reentrenamiento. La innovacion tecnica principal es la combinacion de PLE NVFP4 nativo en vLLM 0.34.0 con offload a memoria paginada (UVA), lo que reduce la VRAM del backbone a unos 25,8 GiB, y la posibilidad de acoplar un modelo MTP512-BF16 independiente para decodificacion especulativa sin parches sobre vLLM. La integridad se verifico con auditoria completa de offsets, formas y SHA-256 de los 21 fragmentos.

## Capacidades

- Generacion de prosa literaria en chino: narrativa, descripcion, dialogo y estilos creativos.
- Roleplay multi-turno en chino con consistencia de personaje (Elo 1532, puntuacion 8,02 en la evaluacion del autor).
- Escritura creativa general en chino (Elo 1535, puntuacion literaria 7,16).
- Razonamiento logico basico en chino (LogiQA2 52,4%).
- Capacidades multimodales heredadas del modelo base (componentes visuales presentes en el checkpoint), aunque no se documenta su calidad tras la poda.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor desaconseja usos fuera de dominio.
- Capacidades multilingues: limitadas al chino; el ingles se declara no utilizable.
- Modo thinking: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante modelo MTP independiente.

## Casos de uso

- Escritura de ficcion por entregas: el modelo mantiene registro literario y coherencia estilistica en chino a lo largo de capitulos, adecuado para autores que necesitan borradores rapidos de narrativa.
- Roleplay de personajes en aplicaciones de entretenimiento: su puntuacion alta en RP en chino lo hace apto para chatbots de personajes con personalidad estable y sin filtros de rechazo gracias al parche abliterated.
- Generacion de dialogos para guiones y videojuegos: util para producir lineas de dialogo con tono y voz de personaje consistentes en chino.
- Asistencia a guionistas y novelistas: generacion de variantes de escenas, descripciones de ambiente y transiciones, aprovechando el ajuste fino hacia prosa literaria.
- Prototipado de narrativa interactiva: integrado en motores de ficcion interactiva donde el modelo responde a elecciones del lector manteniendo el tono de la historia.
- Investigacion sobre poda de expertos y cuantizacion FP4: el checkpoint sirve como caso de estudio reproducible de REAP mas NVFP4 sobre un MoE de 46B, con auditoria de integridad publicada.
- Despliegue local en hardware de consumo: escritura creativa en un equipo con dos GPUs de 16 GB o una de 32 GB, sin necesidad de infraestructura en la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Escritura creativa en chino (Elo, evaluacion ciega del autor) | 1535 | Misma mascara que el GGUF `v1c` |
| Puntuacion literaria en chino | 7,16 | Escala no especificada |
| Roleplay en chino (Elo) | 1532 | Misma mascara que el GGUF `v1c` |
| Roleplay en chino (puntuacion) | 8,02 | Escala no especificada |
| Codigo Pass@1 | 0,0% | Deterioro severo fuera de dominio |
| Chinese-SimpleQA (enciclopedia) | 11,7% | Deterioro severo fuera de dominio |
| LogiQA2 | 52,4% | Razonamiento logico en chino |
| Ingles | no utilizable | Declarado por el autor |

No se han publicado resultados de benchmarks comparativos con modelos de referencia en la informacion disponible; los datos anteriores son autoevaluaciones del autor sin detalle de metodologia ni intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 25,8 GiB de backbone en GPU tras descargar el PLE (26,822 GiB) a memoria paginada del sistema; el directorio completo pesa 52,646 GiB.
- GPU recomendadas: una GPU de 32 GB o mas (por ejemplo, A100 40 GB, H100, RTX 5090 de 32 GB) para ejecucion holgada; dos GPUs de 16 GB en configuracion dual tambien son viables.
- Cabe en GPU de consumo: si, en configuraciones de 32 GB o en dual de 16 GB; no cabe en una unica GPU de 16 GB ni de 24 GB sin offload adicional.
- Decodificacion especulativa: el modelo MTP512-BF16 independiente anade 7,2 GiB adicionales de VRAM.
- Opciones de despliegue: vLLM 0.34.0 (unica ruta documentada, con `--moe-backend marlin`), transformers >= 5.22.2 y compressed-tensors >= 0.17.0. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4 | 46,0B totales | no disponible | Escritura y RP en chino, poda 75% + NVFP4 | Qwen Community 1.0 | Hugging Face, ModelScope |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible en la informacion | no disponible | Proposito general multimodal | Qwen Community 1.0 | Hugging Face |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | no disponible en la informacion | no disponible | Base sin rechazos, uso general | no disponible | Hugging Face |

La comparativa cuantitativa con alternativas de la misma categoria (modelos de escritura creativa en chino de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Deterioro severo fuera de dominio: codigo 0,0% en Pass@1, conocimiento enciclopedico chino del 11,7% y LogiQA2 del 52,4%; no debe usarse para programacion, ciencia o consultas factuales.
- Ingles no utilizable segun el autor; el modelo esta pensado exclusivamente para chino.
- Riesgo de alucinacion elevado en cualquier consulta factual, agravado por la poda y la cuantizacion de 4 bits.
- El parche abliterated elimina los rechazos del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o danino; requiere moderacion externa en produccion.
- Licencia Qwen Community License 1.0: el uso comercial como MaaS o en asistentes comerciales de programacion u ofimatica requiere autorizacion adicional de Qwen; la redistribucion debe mantener los avisos de copyright.
- Dependencia estricta de vLLM 0.34.0 y de la ruta NVFP4; no hay soporte documentado para otros motores de inferencia, lo que limita la portabilidad.
- Longitud de contexto no documentada; no se debe asumir la ventana del modelo base sin verificacion.
- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre datos de escritura y RP en chino, es probable que herede sesgos culturales y estilisticos del corpus original.
- El checkpoint incluye componentes visuales heredados cuyo comportamiento tras la poda no se ha evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4
- Repositorio GitHub del proyecto: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- Documentacion tecnica en ingles: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP/blob/main/README_EN.md
- ModelScope (espejo para China): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Parche abliterated de referencia: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2
