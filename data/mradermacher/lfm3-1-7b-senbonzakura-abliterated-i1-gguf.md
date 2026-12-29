# mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF

## Resumen

LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated, una variante "abliterada" (sin los mecanismos de rechazo habituales) de un modelo de lenguaje de 1.7B parametros perteneciente a la familia LFM3 de Liquid AI. El modelo base emplea la arquitectura LFM (Liquid Foundation Model) con soporte para razonamiento y conversacion, y ha sido modificado mediante tecnicas de abliteration para eliminar restricciones de contenido.

La relevancia de esta publicacion reside en que ofrece decenas de variantes cuantizadas con imatrix (desde IQ1_S de 0.6 GB hasta Q6_K), lo que permite ejecutar un modelo de 1.7B parametros en hardware muy modesto, incluidos CPU y GPUs de consumo, con distintos compromisos entre tamano, velocidad y calidad. El repo incluye tambien el fichero imatrix para que otros usuarios puedan generar sus propias cuantizaciones.

El modelo soporta 16 idiomas segun la model card y se distribuye bajo licencia lfm1.0, con la particularidad de que al estar basado en un modelo abliterado, sus salvaguardas de seguridad han sido alteradas respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model), codigo personalizado (custom_code), transformer/liquid |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (other, con license_link a LICENSE) |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 (Liquid Foundation Model 3.0) de Liquid AI, identificada en los metadatos con los tags `liquid`, `lfm`, `lfm3` y `custom_code`, lo que indica que requiere codigo personalizado para su carga en transformers. Se trata de un modelo de 1.728.801.600 parametros totales en precision bf16, orientado a generacion de texto, conversacion y razonamiento.

La variante Senbonzakura-Abliterated ha sido modificada mediante abliteration, una tecnica que identifica y anula las direcciones del espacio de activaciones responsables del comportamiento de rechazo, produciendo un modelo "uncensored" o "decensored". Sobre esa variante, mradermacher ha aplicado cuantizacion con imatrix (importancia matrix) en version i1, que mejora la calidad de cuantizaciones de baja precision ponderando los tensores segun su importancia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en 16 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Razonamiento segun los tags del modelo (`reasoning`).
- Comportamiento sin restricciones de contenido derivado de la abliteration (etiquetado como `uncensored` y `decensored`).
- Formato de chat conversacional (`chat`, `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de multiple cuantizacion para despliegue ligero en CPU/GPU via llama.cpp.
- No se documentan tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Ejecucion local en portatiles y equipos sin GPU: las cuantizaciones IQ3-XS, IQ4_XS y Q4_K_M (~1.0-1.2 GB) permiten inferencia en CPU con llama.cpp o Ollama para prototipos y pruebas offline.
- Generacion de texto en aplicaciones de bajo recurso: el modelo de 1.7B en Q4_K_M cabe en menos de 2 GB de VRAM/RAM, ideal para Raspberry Pi, mini-PC o entornos edge.
- Chat multi-idioma para aplicaciones internas: al cubrir 16 idiomas, sirve para prototipar asistentes conversacionales en espanol, aleman, japones u otros sin depender de APIs externas.
- Razonamiento basico en tareas de extraccion o resumen: el tag `reasoning` y el tamano compacto permiten clasificacion, resumen y generacion de respuestas cortas en pipelines locales.
- Investigacion sobre seguridad y abliteration: util como referencia para estudiar el efecto de anular mecanismos de rechazo en modelos pequenos y evaluar el impacto en calidad.
- Evaluacion de cuantizaciones imatrix: el fichero imatrix y las 20+ variantes permiten comparar calidad frente a tamano en estudios de cuantizacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: IQ1_S ~0.6 GB, IQ2_XS ~0.7 GB, IQ3_XS ~0.9 GB, IQ3_S ~1.0 GB, IQ4_XS ~1.1 GB, Q4_K_S/Q4_K_M ~1.2 GB, Q5_K/Q6_K entre 1.3 y 1.6 GB (valores aproximados segun tamanos de fichero del repo).
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050) para cuantizaciones Q4; RTX 3060/4060/4090 o A100/H100 para ejecucion rapida en bf16 o Q6_K.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer actual y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con GGUF; el modelo base en safetensors requiere transformers con custom_code.
- Latencia y throughput: no disponibles; dependen de la cuantizacion y hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF | 1.7B | no disponible | lfm1.0 | GGUF (i1/imatrix) | Variante abliterada cuantizada por mradermacher; 16 idiomas |
| LFM3-1.7B-Senbonzakura-Abliterated (base) | 1.7B | no disponible | lfm1.0 | safetensors (bf16) | Modelo base sin cuantizar |
| LFM3-1.7B original (Liquid AI) | 1.7B | no disponible | lfm1.0 | safetensors | Modelo original sin abliteration; salvaguardas intactas |
| Otros modelos 1.7B abliterados | ~1.7B | variable | variable | GGUF | Existen variantes abliteradas de modelos 1-2B con caracteristicas similares |

## Limitaciones y advertencias

- Al ser una variante abliterada, se han anulado los mecanismos de rechazo: el modelo puede generar contenido sensible o inapropiado y no es recomendable para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion elevado por el tamano reducido (1.7B) y por la degradacion tipica que introduce la abliteration.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda usar al menos Q4_K_M o IQ4_XS para uso real.
- La licencia lfm1.0 y las condiciones aplicables al modelo abliterado deben revisarse antes de uso comercial; no esta claro si la licencia original de Liquid AI permite distribuir variantes modificadas sin autorizacion.
- El codigo personalizado (`custom_code`) exige versiones especificas de transformers y puede complicar el despliegue fuera de llama.cpp.
- No se documentan datos de tool calling, agentes, vision ni contexto extendido; no asumir estas capacidades.
- El rendimiento multilingue en algunos de los 16 idiomas puede ser debil al estar el modelo fuertemente orientado al ingles.

## Enlaces

- Modelo cuantizado (este repo): https://huggingface.co/mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Modelo base abliterado: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Cuantizaciones estaticas (GGUF sin imatrix): https://huggingface.co/mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Referencia sobre uso de GGUF (TheBloke README): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
