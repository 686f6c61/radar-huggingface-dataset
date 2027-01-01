# Jugan1996/ACE-Step-1.5-XL-Turbo-WarpBit-7.35b-GGUF

## Resumen

ACE-Step-1.5-XL-Turbo-WarpBit-7.35b-GGUF es una version cuantizada a 7.35 bits (7,34 bpw medidos) del modelo de generacion de audio y musica ACE-Step 1.5 XL Turbo, publicado por el usuario Jugan1996 en Hugging Face. El modelo base, ACE-Music/acestep-v15-xl-turbo-diffusers, es un Diffusion Transformer (DiT) de 4,17B parametros orientado a flow-matching de audio que genera pistas estereo de 48 kHz a partir de descripciones textuales. Esta derivada empaqueta los 632 tensores del DiT en un unico fichero GGUF mediante la tecnologia WarpBit de Lishu-Technologies, pensada para GPUs de consumo.

La relevancia de esta version radica en la reduccion de huella de memoria: el pico de VRAM baja de 7,80 GiB (BF16) a 3,70 GiB (-52,6%), lo que permite ejecutar el modelo en GPUs consumer de 6-8 GB, algo inviable con el checkpoint original. A cambio, la latencia por paso del DiT pasa de 87,77 ms a 111,92 ms (el 78,4% de la velocidad BF16), manteniendo una generacion de 20 segundos de audio en menos de un segundo (0,90 s con 8 pasos en una NVIDIA L4).

El modelo no es un LLM: su pipeline es text-to-audio y trabaja con prompts musicales, incluyendo voces en ingles y chino y pistas instrumentales. La licencia declarada es Apache-2.0 y el checkpoint es compatible con el runtime WarpBit para GPUs NVIDIA RTX 20/30/40/50 y AMD Radeon RX 7000/9000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow-matching para audio/musica |
| Parametros totales | 4.168.897.148 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion, no de texto) |
| Tipos de cuantizacion | WarpBit 7,35-bit (7,34 bpw medidos), fichero GGUF unico |
| Idiomas soportados | no disponibles a nivel de texto; prompts de voz evaluados en ingles y chino |
| Licencia | Apache-2.0 (checkpoint derivado); runtime WarpBit Apache-2.0 |
| Formato de pesos | GGUF (632 tensores, fichero ACE-Step-1.5-XL-Turbo-WarpBit-H-7.35b.gguf) |

## Arquitectura y entrenamiento

El checkpoint derivado comprime el DiT de ACE-Step 1.5 XL Turbo (4,17B parametros) mediante cuantizacion WarpBit de 7,35 bits, empaquetando los 632 tensores del modelo en un unico fichero GGUF. Los metadatos del Hub de la model card indican decodificacion mediante kernels GPU nativos con un 96-98% de ancho de banda STREAM medido en dequantizacion, `fallback_launches = 0` y `hot_path_mallocs = 0`, es decir, sin rutas de ejecucion alternativas que reintroduzcan precision completa en tiempo de ejecucion. El proceso de cuantizacion no altera la arquitectura subyacente: sigue siendo un DiT de flow-matching que genera audio estereo a 48 kHz.

No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento original, numero total de tokens, composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se especifica la longitud de contexto del modelo base ni el numero de pasos de difusion recomendado mas alla de los 8 pasos usados en las mediciones de rendimiento.

## Capacidades

- Generacion de audio a partir de texto: produce pistas estereo de 48 kHz desde prompts descriptivos, con generacion de 20 segundos en 8 pasos de DiT.
- Generacion de voz cantada en ingles y chino: la evaluacion del autor incluye pistas con voz en ambos idiomas (vocal pop/folk en ingles y guofeng en chino).
- Generacion instrumental: pistas sin voz como arpa y chelo neoclasicos, con evaluacion de colas de reverb.
- Preservacion de calidad audiofila: la cuantizacion mantiene inteligibilidad lirica (WER 1,9% vs BF16 en ingles, CER 7,4% en chino), campo estereo (delta de ratio M/S de 0,158 dB) y respuesta en altas frecuencias (ratio >8 kHz / >12 kHz de 1,031/1,044 frente al ideal 1,0).
- Generacion en tiempo real: 0,90 s para 20 s de audio estereo en NVIDIA L4, lo que habilita generacion interactiva o casi interactiva.
- Compatibilidad con GPUs de consumo: el modelo cabe en GPUs de 6-8 GB de VRAM con WarpBit, algo que no ocurre con el checkpoint BF16 original.
- Soporte de runtime dedicado: requiere los binarios nativos de WarpBit (libwarpbit_consumer_<arch>.so) publicados en GitHub Releases, con soporte para CUDA 12.x y ROCm 7.2+.
- Capacidades adicionales como tool calling, razonamiento multi-paso, agentes o vision: no disponibles (no aplican a un modelo text-to-audio).

## Casos de uso

- Generacion de musica para prototipado creativo: un disenador puede Introducir un prompt descriptivo y obtener una pista estereo de 20 segundos en menos de un segundo en una GPU de 8 GB, lo que permite iterar rapidamente sobre ideas musicales sin infraestructura de centro de datos.
- Produccion musical asistida en estaciones de trabajo locales: el modelo se puede integrar en un flujo de trabajo DAW en una workstation con RTX 3060/4060 (8 GB), generando bases instrumentales o vocales que luego se editan en el software de produccion.
- Generacion de bandas sonoras para videojuegos indie: con 0,90 s por track y picos de 3,70 GiB, un estudio pequeno puede generar variaciones de un tema musical en tiempo de ejecucion o pre-generar bibliotecas de audio sin depender de servicios en la nube.
- Creacion de contenido para redes sociales y publicidad: la generacion rapida en GPUs consumer permite producir jingles cortos, fondos musicales y pistas con voz cantada en ingles o chino a partir de briefs textuales.
- Evaluacion comparativa de cuantizacion en pipelines de audio: el repositorio incluye muestras A/B con la misma semilla (BF16 vs WarpBit) y metricas detalladas (CLAP, MR-STFT, MCD, SI-SDR), utiles para investigadores que quieran validar la fidelidad de tecnicas de cuantizacion en modelos generativos de audio.
- Despliegue en entornos con GPUs AMD: al soportar ROCm 7.2+ en Radeon RX 7000/9000, permite generar musica en estaciones de trabajo Linux con GPUs AMD que no pueden ejecutar el checkpoint original en BF16 por limites de memoria.
- Generacion de voces cantadas para demos en dos idiomas: util para artistas o productores que necesiten maquetas vocales en ingles o chino con inteligibilidad medida (WER 1,9% / CER 7,4% frente a BF16) sin acceso a modelos propietarios.

## Benchmarks y rendimiento

| Metrica | Oficial BF16 | WarpBit 7.35b | Cambio |
|---|---|---|---|
| Pico de VRAM | 7,80 GiB | 3,70 GiB | -52,6% |
| Latencia por paso de DiT (8 pasos, 20 s estereo) | 87,77 ms | 111,92 ms | 78,4% de la velocidad BF16 |
| Tiempo total de generacion de 8 pasos | 0,70 s | 0,90 s | Tiempo real |
| Diferencia maxima absoluta en recarga | — | 0,0 | Sin fallbacks silenciosos |

| Categoria | Metrica | Resultado vs BF16 |
|---|---|---|
| Inteligibilidad lirica (Whisper-large-v3-turbo) | WER vocal ingles (3 pistas) | 1,9% |
| Inteligibilidad lirica | CER vocal chino (3 pistas) | 7,4% |
| Semantica perceptual (clap_music) | Similitud coseno audio-audio CLAP | 0,9930 |
| Semantica perceptual | FAD-CLAP (N=16) | 0,0089 |
| Fidelidad espectral y timbrica | Coseno latente | 0,9839 |
| Fidelidad espectral y timbrica | Convergencia espectral MR-STFT a 4 escalas | 0,202 |
| Fidelidad espectral y timbrica | Distorsion cepstral de mel (MCD) | 5,82 dB |
| Fidelidad espectral y timbrica | SI-SDR alineado por lag | 11,95 dB |
| Fidelidad espectral y timbrica | Ratio de aire >8 kHz / >12 kHz (ideal 1,0) | 1,031 / 1,044 |
| Dinamica, armonia y campo estereo | Correlacion de envolvente RMS | 0,9890 |
| Dinamica, armonia y campo estereo | Coseno armonico croma 12 bins | 0,9995 |
| Dinamica, armonia y campo estereo | Delta de sonoridad LUFS (ITU-R BS.1770) | 0,259 dB |
| Dinamica, armonia y campo estereo | Delta de ratio de energia M/S estereo | 0,158 dB |
| Dinamica, armonia y campo estereo | Delta de coherencia de fase intercanal (ICPC) | 0,0092 |

El FAD-CLAP se reporta sobre un paquete ciego de N=16 y solo es valido como referencia relativa frente a BF16; el autor advierte explicitamente que no es comparable con tablas FAD de corpus grandes (N=5.000). Las mediciones se realizaron en una NVIDIA L4 de 24 GB con kernels GPU nativos y 96-98% de ancho de banda STREAM medido en dequantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,70 GiB de pico con la cuantizacion WarpBit 7.35b; 7,80 GiB con el modelo BF16 original. Cabe en GPUs de 6-8 GB.
- GPUs recomendadas: NVIDIA L4 (mediciones del autor), y por compatibilidad declarada NVIDIA RTX 20/30/40/50 series con CUDA 12.x; AMD Radeon RX 7000 y 9000 con ROCm 7.2+. No se especifican requisitos para A100 ni H100, aunque por arquitectura CUDA serian compatibles con el runtime si este los soporta.
- Opciones de despliegue: requiere el runtime de Lishu-Technologies/WarpBit con los binarios nativos preconstruidos libwarpbit_consumer_<arch>.so; se descargan desde GitHub Releases. No se indica compatibilidad directa con llama.cpp, vLLM, Ollama ni TGI, aunque al ser un GGUF podria existir soporte experimental no documentado.
- Verificacion local: el runtime incluye la herramienta warpbit-verify con opcion --check-bandwidth para validar el fichero GGUF y la biblioteca nativa.
- Latencia y throughput estimados: 111,92 ms por paso de DiT con 8 pasos y 20 s de audio estereo en NVIDIA L4; 0,90 s totales por pista. El rendimiento en GPUs consumer mas modestas (p. ej. RTX 3060 8 GB) no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL Turbo WarpBit 7.35b (este) | 4,17B DiT | 20 s estereo 48 kHz en 8 pasos | 3,70 GiB | Apache-2.0 | HF + runtime WarpBit |
| ACE-Step 1.5 XL Turbo BF16 (oficial) | 4,17B DiT | 20 s estereo 48 kHz en 8 pasos | 7,80 GiB | Apache-2.0 (segun derivado) | HF (ACE-Music) |
| Otros modelos text-to-audio comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye benchmarks ni comparaciones frente a modelos de la misma categoria (otras familias text-to-audio o text-to-music), por lo que no es posible ofrecer una comparativa tecnica con alternativas externas.

## Limitaciones y advertencias

- La evaluacion comparativa se basa en N=16 pistas frente a BF16; el autor advierte que el FAD-CLAP no debe contrastarse con tablas de corpus mayores.
- La cuantizacion a 7,35 bits implica una perdida de velocidad del 21,6% respecto a BF16 (111,92 ms/paso frente a 87,77 ms/paso), y puede introducir diferencias en la fidelidad espectral, timbrica y de reverb en pistas no cubiertas por la evaluacion.
- La inteligibilidad lirica se degrada mas en chino (CER 7,4%) que en ingles (WER 1,9%), por lo que el rendimiento vocal en idiomas distintos del evaluado es desconocido.
- No se especifican sesgos conocidos del modelo base ni del dataset de entrenamiento original.
- El modelo base ACE-Step 1.5 XL Turbo no es un modelo de lenguaje: no admite tool calling, razonamiento multi-paso, agentes ni instrucciones complejas en lenguaje natural extenso.
- El despliegue requiere el runtime propietario de Lishu-Technologies (si bien la licencia del adaptador es Apache-2.0); los binarios nativos se distribuyen solo para ejecutar modelos WarpBit publicados, lo que puede limitar usos en produccion privada sin servicios de adaptacion.
- La licencia Apache-2.0 del checkpoint derivado remite a la licencia del modelo original ACE-Step; debe verificarse la compatibilidad en pipelines comerciales antes de produccion.
- El repositorio tiene un uso muy bajo (97 descargas, 1 like en el momento de escribir la ficha), por lo que la comunidad de validacion independiente es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/ACE-Step-1.5-XL-Turbo-WarpBit-7.35b-GGUF
- Modelo base: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo-diffusers
- Runtime WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
- Matriz de soporte de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE_SUPPORT.md
- Servicios de adaptacion: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/SERVICES.md
- Releases del runtime: https://github.com/Lishu-Technologies/WarpBit/releases
- NOTICE de licencia: https://github.com/Lishu-Technologies/WarpBit/blob/main/NOTICE
