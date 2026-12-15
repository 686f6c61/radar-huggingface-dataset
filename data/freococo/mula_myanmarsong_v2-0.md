# freococo/Mula_MyanmarSong_v2.0

## Resumen

Mula_MyanmarSong_v2.0 es un modelo de generacion de musica texto-a-audio de 3.938 millones de parametros (bf16) desarrollado por el usuario freococo. Se trata de un ajuste fino completo (full-parameter fine-tuning) sobre HeartMuLa/HeartMuLa-oss-3B-happy-new-year, evolucionando directamente desde la version anterior Mula_MyanmarSong_v1.0. Su proposito es generar canciones completas en birmano con pronunciacion nativa y calidad de estudio a 48 kHz en estereo, abarcando generos tradicionales de Myanmar y generos globales.

El modelo resuelve la escasez de herramientas de generacion musical de alta calidad para el idioma birmano, un idioma de bajos recursos en el ambito de la IA generativa de audio. La version 2.0 amplia el entrenamiento a canciones completas sin cortar (5 veces mas datos que v1.0), con etiquetas auditadas de genero, instrumento, tempo y genero vocal. Ademas mantiene capacidades multilingues en ingles, chino, japones, coreano y espanol, y se distribuye bajo licencia Apache-2.0 con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion texto-a-audio basado en la arquitectura HeartMuLa; detalles de capas no disponibles) |
| Parametros totales | 3.938.113.536 (aproximadamente 3.94B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos); no se documentan otras cuantizaciones |
| Idiomas soportados | birmano (my), ingles (en), chino (zh), japones (ja), coreano (ko), espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, config.json, tokenizer.json en la raiz del repo) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura HeartMuLa, un sistema de generacion musical texto-a-audio que emplea un codec de audio (HeartCodec-oss-20260123) para representar el audio y un modelo de lenguaje para generar las secuencias correspondientes a partir de etiquetas de estilo y letras. Mula_MyanmarSong_v2.0 es un ajuste fino de parametros completos sobre HeartMuLa-oss-3B-happy-new-year, con 3.938B parametros en precision bf16. El repo ocupa 7.9 GB.

El entrenamiento de v2.0 se realizo sobre canciones completas de Myanmar sin cortar, con etiquetas auditadas de genero, instrumento, tempo y genero vocal, lo que representa un incremento de 5 veces en datos respecto a v1.0. La model card reporta una reduccion significativa de la perdida de validacion sobre datos no vistos: de 9.823 a 9.022 respecto al modelo base de 3B, y de 9.251 a 9.022 respecto a v1.0. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de canciones completas texto-a-audio a 48 kHz en estereo con calidad de estudio.
- Pronunciacion nativa de birmano con control limpio del genero vocal (masculino o femenino).
- Cobertura de generos: Myanmar Traditional, Bossa Nova, Cinematic Orchestral Ballad, Hard Rock, Swing Jazz, Reggae, 808 Hip-Hop/Rap y Piano Pop.
- Generacion puramente instrumental (dejando las letras vacias).
- Retencion multilingue en ingles, chino, japones, coreano y espanol.
- Control mediante etiquetas positivas de estilo (genero, instrumento, voz, estado de animo); no admite etiquetas negativas.
- Parametros de muestreo ajustables: cfg_scale, temperature, topk y seed.
- Generacion de secciones estructuradas mediante marcadores como [verse] y [chorus].

## Casos de uso

- Produccion musical para artistas birmanos independientes: el modelo permite generar maquetas completas a 48 kHz con voz en birmano y arreglos instrumentales definidos por etiquetas, reduciendo el coste de preproduccion.
- Creacion de contenido para redes sociales: generacion rapida de canciones cortas (hasta 60 segundos con --max_sec) en generos populares como 808 Rap o Piano Pop para videos y publicaciones.
- Localizacion musical multilingue: adaptacion de letras a ingles, chino, japones, coreano o espanol manteniendo el estilo instrumental deseado, gracias a la retencion multilingue del modelo.
- Bandas sonoras para cine y videojuegos: generacion de piezas orquestales cinematograficas (Cinematic Orchestral Ballad) o instrumentales acusticas para escenas concretas mediante etiquetas de estado de animo.
- Educacion y preservacion cultural: creacion de canciones en generos tradicionales de Myanmar (Myanmar Traditional) con pronunciacion nativa, util para materiales didacticos y archivo cultural.
- Prototipado rapido de ideas musicales: los desarrolladores pueden integrar el modelo en pipelines de generacion automatica de demos usando la CLI de infer.py o el notebook de Colab incluido.
- Investigacion en generacion musical de bajos recursos: el modelo sirve como referencia para estudiar ajuste fino de modelos de audio en idiomas con pocos datos, con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta metricas de perdida de validacion sobre datos no vistos:

| Metrica | Base-3B | v1.0 | v2.0 |
|---|---|---|---|
| Perdida de validacion (datos no vistos) | 9.823 | 9.251 | 9.022 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en bf16 para los pesos de 3.938B, mas el codec de audio y las activaciones; la model card indica que el script infer.py de baja VRAM funciona en una GPU Colab T4 gratuita de 16 GB.
- GPU recomendadas: NVIDIA T4 (16 GB) como minimo documentado; GPUs con 16 GB o mas de VRAM (RTX 4090, A100, H100) ofreceran mayor margen y velocidad.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM como la RTX 4090; no se documenta soporte para GPUs de 8 GB o menos.
- Opciones de despliegue: infer.py incluido en el repo, notebook Mula_MyanmarSong_v2_0.ipynb para Google Colab, y la libreria heartlib (clonada desde GitHub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo indica que las demos se generaron en una Colab T4 gratuita con --max_sec 60.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mula_MyanmarSong_v2.0 | 3.94B | no disponible | my, en, zh, ja, ko, es | Apache-2.0 | Hugging Face (freococo) |
| HeartMuLa-oss-3B-happy-new-year | aproximadamente 3B | no disponible | no disponible | no disponible en la informacion | Hugging Face (HeartMuLa) |
| Mula_MyanmarSong_v1.0 | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (freococo) |

El modelo base HeartMuLa-oss-3B-happy-new-year y la version previa v1.0 son los unicos comparables directos mencionados en la informacion disponible. No se dispone de datos de benchmarks comparativos entre ellos mas alla de la perdida de validacion reportada.

## Limitaciones y advertencias

- Riesgo de alucinacion en la generacion de letras y pronunciacion: aunque el modelo esta ajustado para birmano, pueden aparecer errores de pronunciacion o frases incoherentes, especialmente con letras largas o fuera de distribution.
- Las etiquetas de estilo son solo positivas; no se admite el uso de etiquetas negativas (por ejemplo, "no acoustic guitar"), lo que limita el control fino sobre lo que se excluye.
- La longitud de contexto no esta documentada, por lo que se desconoce el limite maximo de letras o duracion de cancion que el modelo puede manejar de forma fiable.
- El soporte multilingue en ingles, chino, japones, coreano y espanol es de retencion, no de ajuste especifico; la calidad en esos idiomas puede ser inferior a la del birmano.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de HeartMuLa-oss-3B-happy-new-year, cuyas condiciones de licencia no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa de su comportamiento en produccion.
- No se documenta soporte para cuantizaciones de menor precision ni para frameworks de despliegue estandar como vLLM u Ollama, lo que puede complicar la integracion en infraestructura existente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/freococo/Mula_MyanmarSong_v2.0
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Codec de audio: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
- Version anterior: https://huggingface.co/freococo/Mula_MyanmarSong_v1.0
- Dataset de letras de referencia: https://huggingface.co/datasets/freococo/tayawlay_myanmar_songs_lyrics
- Notebook de Colab: https://huggingface.co/freococo/Mula_MyanmarSong_v2.0/blob/main/Mula_MyanmarSong_v2_0.ipynb
- Repositorio heartlib: https://github.com/HeartMuLa/heartlib
