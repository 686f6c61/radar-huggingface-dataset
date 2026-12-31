# HoppouAI/Runo-Models

## Resumen
Runo Models es un repositorio de Hugging Face publicado por HoppouAI que agrupa en un único lugar los modelos en formato GGUF que necesita el proyecto Runo (la aplicación de escritorio) y su motor de inferencia runo.cpp. No es un único modelo, sino una colección de pesos convertidos y afinados para la generación de música a partir de texto, organizados por carpetas (`flash/`, `yue2/`, `common/`, `loras/`) de forma que una sola descarga deja todo en la estructura que espera el software.

La colección cubre las dos fases habituales de un sistema de música generativa: la composición (composers tipo LLM que escriben la partitura y los tokens musicales, junto con modelos DiT que renderizan esos tokens y decodificadores que producen el audio final) y la escucha/entendimiento de audio (transcripción a partitura, tokenizadores de audio, alineador de letras, conversor de voz y separadores de stems). Destacan las conversiones de ACE Music v1 Flash y YuE2, así como los fine tunes propios «King Balance» y «King Diverse», la LoRA «Reference Flash» y la variante FTW de YuE2 de 4,6 GB.

Es relevante ahora porque facilita el despliegue local de generación musical y covers en GPU de consumo: los composers están disponibles en 16, 8 y 4 bits (4,1, 2,3 y 1,6 GB), el DiT ocupa 5,9 GB y el decodificador 0,7 GB. Los pesos están compilados específicamente para runo.cpp, por lo que no son intercambiables con otras builds GGUF de YuE2 o Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (coleccion heterogenea: composers tipo LLM, DiT, VAE, decodificador, tokenizadores de audio, CTC y separadores de stems) |
| Parametros totales | No disponible (el autor indica que el recuento esta sin verificar; los nombres sugieren YuE2 3B y FTW 4,6B, sin confirmacion de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Composers: F16, Q8_0 y Q4_K_M; activos y VAE en F16; drafter en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Mixed / other (licencia mixta, ver texto de licencia del repositorio) |
| Formato de pesos | GGUF (mayoria) y safetensors (LoRA y add-on `audiotok-lora`) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura de un modelo concreto, sino la composicion del repositorio. En ACE Music v1 Flash, la generacion se reparte en tres piezas: un composer (`lm`) que planifica la cancion, escribe la partitura y genera los tokens musicales; un DiT (`dit.gguf`, 5,9 GB) que renderiza esos tokens en latentes; y un decodificador (`decoder.gguf`, 0,7 GB) que convierte el latente renderizado en audio. Se incluye un `drafter-Q8_0.gguf` (1,2 GB) que actua como modelo borrador para acelerar la composicion, lo que apunta a un esquema de decodificacion especulativa. Para covers y referencias se aportan encoders de latente (`encoder-ms2.gguf` y el legado `encoder.gguf`) y un traductor propio de latentes YuE2 a latentes Flash.

YuE2 sigue el esquema de hoja de lead sheet cantada: un modelo de 3B (`yue2-3b-q8_0.gguf`, 3,8 GB) o la variante ampliada FTW de 4,6B (`yue2-ftw-4.6b-q8_0.gguf`, 4,9 GB), junto con un VAE (`yue2-vae-f16.gguf`). En la carpeta `common/` se agrupan los modelos de escucha compartidos: SheetSage2 y SheetSage2-Refined para transcribir audio a partitura, tres tokenizadores de audio (MERT estandar, Wannabe V3 y un tokenizador afinado propio de Flash), un alineador de letras CTC para subtitulos sincronizados, el conversor de voz HSV C con su extractor de tono RMVPE y vectores de contenido RVC. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto musical: los composers escriben la partitura y los tokens musicales de forma planificada.
- Renderizado de tokens musicales a latente (DiT) y conversion del latente a audio (decodificador).
- Generacion de musica a partir de texto mediante ACE Music v1 Flash y YuE2.
- Covers y referencias: los encoders de latente MS2 permiten codificar una cancion real y condicionar la generacion.
- Perfilado de estilo en roles concretos mediante los composers alternativos King Balance y King Diverse (en F16, Q8_0 y Q4_K_M).
- Comprension de audio por parte del composer: el add-on `audiotok-lora` con su proyector permite que el modelo lea audio.
- Transcripcion de audio a partitura con SheetSage2 y SheetSage2-Refined.
- Alineacion de letras con marcas de tiempo para letras sincronizadas.
- Tokenizacion de audio con tres variantes (MERT, Wannabe V3 y Flash v1).
- Conversion de voz: el conversor HSV C extrae melodia y texto de una vocal para que una voz entrenada la cante; el modelo RMVPE extrae el tono con mejor deteccion en canto con respiraciones.
- Separacion de stems mediante Stem Fission (variante Small incluida por defecto).
- Filtrado opcional de hiss sobre canciones terminadas (`hissyfilter.gguf`).
- Traduccion de latentes entre YuE2 y Flash (`translator.gguf`).

## Casos de uso
- Generacion de canciones completas en local: usando el composer en Q4_K_M, el DiT y el decodificador de Flash se puede componer y renderizar una cancion en una GPU de consumo, lo que resulta adecuado por el reparto de tareas en modelos pequenos y cuantizados.
- Covers fieles a un original: la LoRA Reference Flash se entreno para seguir el clip de la cancion que el modelo escucha, con rango 64 y sin trigger word; se activa automaticamente en covers con Audio Influence superior a 0, lo que permite acercar el resultado al original sin configurar nada.
- Songwriting asistido: el composer puede generar una lead sheet (via YuE2) o una planificacion de cancion (via Flash) para que el compositor humano retome la estructura, la armonia o la letra.
- Transcripcion y partituras automaticas: SheetSage2-Refined convierte una grabacion en partitura, util para archivado musical, aprendizaje o vereacion de covers.
- Letras sincronizadas para video o karaoke: el alineador `lyrics-ctc` marca el instante de cada linea, apto para subtitulados de YouTube o interfaces tipo player.
- Conversion de voz para artistas y demos: con HSV C y RMVPE se puede hacer que una voz entrenada cante una melodia concreta a partir de la partitura y la letra, sin necesidad de grabar de nuevo.
- Separacion de pistas para produccion o remezclas: Stem Fission aislaria bateria, bajo y resto de instrumentos antes de recompilar o de alimentar el sistema de covers.
- Filtrado y masterizado ligero: el filtro de hiss elimina ruido de fondo en grabaciones o generaciones antes de exportar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas musicales como FAD o CLAP, y no se aportan tiempos de generacion por minuto de audio ni throughput medido.

## Requisitos de hardware
- VRAM estimada: con el composer Q4_K_M (1,6 GB) mas DiT (5,9 GB) y decodificador (0,7 GB), el minimo bruto ronda los 8,2 GB, mas overhead de runo.cpp, KV cache y buffers de audio. Con el composer F16 (4,1 GB) la suma sube a unos 10,7 GB.
- Con add-on de audio se sumaria `lm-audiotok-Q8_0.gguf` (2,3 GB) o `lm-audiotok.gguf` (4,1 GB), y el proyector (0,03 GB).
- GPU recomendadas: tarjetas con 12 GB o mas para el conjunto completo en Q4; 16-24 GB (RTX 4080/4090, RTX 3090, A5000) para F16 o combinaciones con tokenizadores y separadores.
- Cabria en GPU de consumo de 8-12 GB si se limita a un composer cuantizado con DiT y decodificador residentes secuencialmente.
- Para YuE2: 3,8-4,9 GB del modelo mas 0,27 GB de VAE, mas los modelos de escucha elegidos, por lo que 8 GB de VRAM es un escenario realista.
- Despliegue: los pesos estan compilados para runo.cpp (v0.4.0 o posterior para el conversor de voz). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el propio autor advierte que otras builds GGUF de YuE2 y Flash usan otro layout de tensores y no cargan.
- Descarga: `hf download HoppouAI/Runo-Models --local-dir models`; el repositorio ocupa 130,2 GB en total, aunque la aplicacion descarga solo las piezas seleccionadas.
- Latencia y throughput: no disponibles; el autor solo indica que `drafter-Q8_0.gguf` acelera la composicion y que el `lm-audiotok-Q8_0.gguf` es la opcion para configuraciones de 4 bits donde el add-on funciona mal.

## Comparativa con modelos similares

| Modelo | Composer / DiT | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Runo Models (este repo) | Flash y YuE2 convertidos a GGUF para runo.cpp | F16, Q8_0, Q4_K_M | no disponible | mixed / other | Hugging Face, 6248 descargas |
| Serveurperso/ACE-Step-1.5-GGUF | ACE-Step 1.5 stock (turbo, sft, base, XL, composers, text encoder, VAE) | GGUF | no disponible | no disponible en la informacion | Hugging Face |
| Builds GGUF de YuE2 o Flash de otros | Mismo modelo base, otro layout de tensores | GGUF | no disponible | no disponible | Hugging Face |

Las builds de terceros no son intercambiables con estas: según la model card, no cargan en runo.cpp si vienen de fuera, y las de este repositorio tampoco cargan en esas.

## Limitaciones y advertencias
- Los pesos son especificos de runo.cpp; no se garantiza su uso en llama.cpp, vLLM, Ollama o TGI ni en otras aplicaciones que esperen un layout GGUF convencional.
- La licencia es mixta («mixed»); no se detallan por modelo las restricciones, por lo que el uso comercial o la redistribucion de derivados exige revisar el texto licen`c`ia completo del repositorio antes de integrar.
- El recuento de parametros no esta verificado por el autor; no deben inferirse tamanos ni VRAM a partir de los nombres (3B, 4,6B).
- Las builds de otros autores de YuE2 y Flash no son cargables en esta coleccion, y viceversa.
- Con la LoRA Reference Flash los covers pueden salir mas cortos que el original; el autor indica que Runo rehace la planificacion cuando es demasiado corto.
- El modelo de tono integrado en `hsvc-shared.gguf` pierde notas en canto con respiraciones; se recomienda instalar `hsvc-rmvpe.gguf`.
- `lm-audiotok-Q8_0.gguf` es la variante a usar en configuraciones de 4 bits donde el add-on se lee mal.
- No se detallan idiomas soportados, sesgos conocidos ni politicas de contenido; dado que es un sistema generativo de audio con letra, caben alucinaciones linguisticas y contenido musical imprevisto que requiere revision humana.
- Parte de la informacion del README queda truncada (seccion de vectores de contenido RVC), por lo que esa pieza no se describe completamente aqui.

## Enlaces
- Repositorio de modelos: https://huggingface.co/HoppouAI/Runo-Models
- Aplicacion Runo: https://github.com/HoppouAI/Runo
- Motor runo.cpp: https://github.com/HoppouAI/runo.cpp
- ACE-Step 1.5 GGUF (modelos stock): https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- LoRA Reference Flash: https://huggingface.co/HoppouAI/Runo-Models/blob/main/loras/Reference%20Flash.safetensors
- Paper referenciado en tags: https://arxiv.org/abs/2308.05725
