# freococo/Mula_MyanmarSong_v1.0

## Resumen

Mula_MyanmarSong_v1.0 es un modelo de generacion de musica texto-a-audio de 3,94 mil millones de parametros, especializado en canto en birmano (Myanmar Unicode) y voces en ingles, desarrollado por el creador independiente freococo. Se trata de un ajuste fino de parametros completos sobre HeartMuLa/HeartMuLa-oss-3B-happy-new-year (arXiv:2601.10547), un modelo base de generacion musical bajo licencia Apache-2.0, acoplado al codec de audio HeartMuLa/HeartCodec-oss-20260123 que opera a 48 kHz en estereo.

El modelo resuelve un nicho poco cubierto por los sistemas comerciales de generacion musical: la sintesis de canciones con letra en birmano nativo, incluyendo estructuras completas de cancion (verso, estribillo, puente) y mezclas instrumentales puras en generos como jazz, rock, pop y baladas acusticas. Su relevancia practica radica en que cabe en una GPU T4 de 15 GB (Google Colab gratuito) y se distribuye en safetensors bf16 de 7,34 GB, lo que lo hace accesible para investigadores y desarrolladores sin infraestructura dedicada.

El modelo fue entrenado utilizando como referencia el dataset freococo/tayawlay_myanmar_songs_lyrics, con letras de canciones birmanas. En el momento de la ficha cuenta con 183 descargas y una version posterior (v2.0) ya publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HeartMuLa-oss-3B (modelo de generacion musical texto-a-audio) con codec HeartCodec-oss-20260123 a 48 kHz estereo |
| Parametros totales | 3.938.113.536 (~3,94B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor menciona conversion a formatos cuantizados/moviles permitida) |
| Idiomas soportados | birmano (my, Myanmar Unicode) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 7,34 GB) |
| Tamano del repositorio | 7,9 GB |
| Pipeline | text-to-audio |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos de HeartMuLa-oss-3B-happy-new-year, un modelo de generacion musical de 3,94B de parametros que se acompaña del codec neuronal HeartCodec-oss-20260123, responsable de la sintesis de audio a 48 kHz en estereo. El ajuste se realizo sobre el modelo base completo, no mediante adaptadores, lo que implica que los pesos resultantes son autonomos y no requieren cargar el modelo original por separado.

El entrenamiento tomo como referencia el dataset freococo/tayawlay_myanmar_songs_lyrics, compuesto por letras de canciones birmanas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo acepta prompts estructurados con etiquetas de estilo (tags) y letras con marcadores de seccion estandar (`[intro]`, `[verse]`, `[chorus]`, `[bridge]`, `[outro]`), y utiliza un parametro de guia `cfg_scale` (recomendado en 3.0) para controlar la adherencia al genero e instrumentacion.

## Capacidades

- Generacion de musica texto-a-audio a 48 kHz en estereo.
- Canto nativo en birmano con caracteres Myanmar Unicode.
- Voces en ingles.
- Pistas puramente instrumentales (por ejemplo, `instrumental, acoustic guitar, piano`).
- Control de estilo mediante etiquetas separadas por comas (1 a 3 descriptores enfocados funcionan mejor).
- Soporte de estructura de cancion por secciones mediante marcadores (`[verse]`, `[chorus]`, etc.).
- Generacion de generos variados: jazz, rock, pop, baladas acusticas, entre otros.
- Control de duracion mediante `max_sec` (ejemplo de la model card con 60 segundos).
- Control de adherencia al estilo mediante `cfg_scale`.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Produccion musical independiente en birmano: artistas y productores pueden generar maquetas de canciones completas con letra en Myanmar Unicode y estructura verso-estribillo para evaluar arreglos antes de grabar en estudio, gracias al control por etiquetas de genero e instrumentacion.
- Creacion de contenido para redes sociales: generacion de jingles, cortes de 30 a 60 segundos con `max_sec` ajustado, utiles para creadores birmanos que necesitan bandas sonoras originales sin coste de licencias.
- Investigacion en sintesis musical multilingue: el modelo sirve como punto de partida para estudiar el ajuste fino de modelos de generacion musical a idiomas de bajos recursos, dado que parte de un base Apache-2.0 y publica el dataset de referencia.
- Educacion y docencia: uso en asignaturas de procesamiento de audio o IA generativa para demostrar pipelines texto-a-audio completos en hardware asequible (T4 de 15 GB).
- Prototipado de aplicaciones moviles: el autor permite explicitamente la conversion a formatos cuantizados para movil, lo que habilita integrar generacion musical en apps de karaoke o composicion asistida.
- Generacion de fondos musicales instrumentales: mediante prompts `instrumental, piano, guitar` con `[intro]` y `[outro]`, se obtienen pistas sin voz para podcasts, videos o videojuegos.
- Localizacion de contenido musical: adaptacion de melodias y letras al birmano para doblaje o versiones locales de canciones en ingles, aprovechando el soporte bilingue my/en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es de inferencia: aproximadamente 17-20 frames por segundo en estado estacionario con `torch.compile` sobre una Google Colab T4 de 15 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en bf16 (pesos de 7,34 GB mas el codec y overhead de activaciones); el autor confirma ejecucion en T4 de 15 GB.
- GPU recomendadas: Google Colab T4, NVIDIA L4, RTX 3090, RTX 4090, A100.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y RTX 4090 (24 GB); en T4 de 15 GB funciona con `torch.compile`.
- Opciones de despliegue: script `infer.py` del repositorio HeartMuLa/heartlib, notebook de Google Colab (`Mula_MyanmarSong_v1_0.ipynb`), y el Space ZeroGPU del autor para la version v2.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~17-20 frames/s en estado estacionario con `torch.compile` en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mula_MyanmarSong_v1.0 | 3,94B | no disponible | my, en | Apache-2.0 | Hugging Face, 183 descargas |
| HeartMuLa-oss-3B-happy-new-year (base) | ~3B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Mula_MyanmarSong_v2.0 (mismo autor) | no disponible | no disponible | my, en | Apache-2.0 (presumible) | Hugging Face y Space ZeroGPU |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a alternativas. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es perfecto y cometera errores; se entrega "AS IS" sin garantia.
- No se documentan sesgos conocidos, pero al estar entrenado sobre un dataset especifico de letras birmanas, puede reflejar sesgos de ese corpus.
- Riesgo de alucinacion en la generacion de letras o pronunciacion cuando la letra proporcionada es ambigua o el prompt de estilo es contradictorio.
- La longitud de contexto no esta documentada, lo que limita planificar canciones muy largas con letras extensas.
- El soporte linguistico se restringe a birmano e ingles; otros idiomas no estan garantizados.
- Uso comercial permitido bajo Apache-2.0, con la peticion del autor de no emplearlo para causar dano (acoso, odio, fraude o uso malicioso).
- El autor no acepta responsabilidad por resultados en usos de alto riesgo (medico, legal, seguridad critica).
- Existe una version v2.0 posterior que el autor recomienda como alternativa; la v1.0 puede quedar sin mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/freococo/Mula_MyanmarSong_v1.0
- Version v2.0: https://huggingface.co/freococo/Mula_MyanmarSong_v2.0
- Space ZeroGPU v2.0: https://huggingface.co/spaces/freococo/Mula_MyanmarSong_v2.0
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Dataset de referencia: https://huggingface.co/datasets/freococo/tayawlay_myanmar_songs_lyrics
- Repositorio HeartMuLa/heartlib: https://github.com/HeartMuLa/heartlib
- Paper (arXiv:2601.10547): https://arxiv.org/abs/2601.10547
- Muestra de audio: https://huggingface.co/freococo/Mula_MyanmarSong_v1.0/resolve/main/sample/ba_tway_lae_jazz.mp3
