# mradermacher/Clotho-4B-GGUF

## Resumen

Clotho-4B es un modelo multimodal de 4.326 millones de parametros desarrollado por ModaLeap, orientado a la comprension narrativa de contenido audiovisual: novelas, manga, anime y flujos de video y audio. Esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo y en Apple Silicon mediante MLX.

El modelo destaca por combinar capacidades de vision y audio con un enfoque especifico en narrativa, lo que lo diferencia de los modelos multimodales genericos. Su entrenamiento incluye tecnicas de GRPO (Group Relative Policy Optimization) y decodificacion especulativa, y soporta siete idiomas: chino, ingles, japones, frances, aleman, espanol y ruso.

La relevancia actual de esta publicacion radica en que ofrece cuantizaciones GGUF listas para usar (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), lo que permite desplegar un modelo multimodal de 4B en GPUs de consumo y portatiles con Apple Silicon, algo poco habitual en modelos con capacidades de audio y video simultaneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (detalles especificos no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | zh, en, ja, fr, de, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna con precision: se trata de un modelo multimodal de aproximadamente 4.300 millones de parametros, disenado para procesar simultaneamente texto, imagen y audio. Los tags de la model card indican el uso de tecnicas de GRPO para el ajuste de preferencias y de decodificacion especulativa para acelerar la inferencia. Tambien se menciona soporte para MLX y Apple Silicon, lo que sugiere compatibilidad con el ecosistema de inferencia de Apple.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales. La especializacion en comprension narrativa (novela, manga, anime) sugiere un dataset centrado en contenido narrativo multimodal, pero esta afirmacion no puede confirmarse con la informacion proporcionada.

## Capacidades

- Comprension narrativa de novelas, manga y anime.
- Procesamiento multimodal: texto, imagen y audio (audio-visual streaming).
- Generacion de texto conversacional en siete idiomas.
- Capacidades de razonamiento multimodal orientadas a contenido narrativo.
- Soporte de decodificacion especulativa para acelerar la generacion.
- Compatibilidad con el ecosistema transformers y GGUF.
- Soporte de MLX para Apple Silicon.
- No se menciona explicitamente soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Analisis de manga y anime: el modelo puede describir escenas, identificar personajes y resumir tramas a partir de imagenes o fotogramas, gracias a su entrenamiento especifico en contenido narrativo japones.
- Procesamiento de novelas ligeras: extraccion de resumenes, personajes y relaciones a partir de texto en japones o chino, aprovechando el soporte multilingue.
- Accesibilidad audiovisual: generacion de descripciones de video y audio para personas con discapacidad visual, usando las capacidades audio-visuales del modelo.
- Moderacion de contenido narrativo: deteccion de contenido inapropiado en manga, anime o novelas mediante comprension multimodal.
- Traduccion asistida de contenido narrativo: traduccion de manga o novelas entre los siete idiomas soportados con contexto visual.
- Investigacion en narrativa computacional: analisis de estructuras narrativas en corpus audiovisuales para estudios academicos.
- Despliegue en portatiles Apple Silicon: ejecucion local mediante MLX y cuantizaciones Q4_K_M (2,9 GB) para prototipos de comprension narrativa sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (2,9 GB de pesos + overhead), 5-6 GB con Q8_0 (4,7 GB), 9-10 GB con f16 (8,8 GB).
- El fichero mmproj (0,5-0,8 GB) anade requisitos para las capacidades multimodales.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 o A100 para f16 con margen amplio.
- Cabe en GPUs de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantizaciones Q4_K_M o Q5_K_M.
- Apple Silicon: soporte MLX indicado en los tags, adecuado para Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia |
|---|---|---|---|---|
| Clotho-4B (GGUF) | 4,3B | No disponible | Si (texto, imagen, audio) | Apache 2.0 |
| Qwen2-VL-2B | 2B | 32K | Si (texto, imagen) | Apache 2.0 |
| Llama 3.2 Vision 11B | 11B | 128K | Si (texto, imagen) | Llama 3.2 Community |
| Phi-3.5 Vision | 4,2B | 128K | Si (texto, imagen) | MIT |

Clotho-4B se diferencia por incluir audio ademas de imagen y por su especializacion en narrativa (manga, anime, novela), frente a los modelos comparables que son multimodales genericos sin audio. La comparacion de rendimiento no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos similares es desconocido.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con textos o videos largos.
- El sesgo especifico hacia contenido narrativo asiatico (manga, anime) puede reducir su rendimiento en otros dominios.
- Riesgo de alucinacion en descripciones de imagenes o audio no verificadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (ModaLeap/Clotho-4B) por si anade restricciones.
- Las cuantizaciones Q2_K y Q3_K presentan calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.
- El soporte de audio requiere cargar el fichero mmproj correspondiente; sin el, las capacidades multimodales no estan disponibles.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines agenticos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Clotho-4B-GGUF
- Modelo base: https://huggingface.co/ModaLeap/Clotho-4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Clotho-4B-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#Clotho-4B-GGUF
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
