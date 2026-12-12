# groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations

## Resumen

MOSS-TTS v1.5 Argentina MLX Quantizations es un paquete de cuantizaciones para Apple Silicon del modelo de sintesis de voz MOSS-TTS v1.5, desarrollado originalmente por OpenMOSS-Team y adaptado al espanol rioplatense (Argentina) mediante un LoRA especifico. El autor del repositorio, groxaxo, publica aqui ocho checkpoints del generador con distintos esquemas de cuantizacion (Q4, Q5, Q6, 8-bit y variantes oMLX selectivas) junto con un codec de audio Q6 compartido, todo en formato MLX para ejecucion nativa en chips de Apple.

El modelo resuelve el problema de desplegar TTS de alta calidad en hardware de consumo Apple sin depender de CUDA ni de GPUs dedicadas. La adaptacion argentina cubre prosodia y variantes lexicas del espanol rioplatense, manteniendo soporte de ingles. El repositorio es un indice de variantes, no un checkpoint unico: clonar el repo completo supone unos 52 GB, mientras que el paquete mas reciente de 8 bits con todos los componentes ocupa 10,909 GB incluyendo el codec.

La relevancia actual reside en la combinacion de cuantizacion selectiva por componente (cabezas de voz, embeddings y tokenizador de audio con guardas de mayor precision), metricas de divergencia frente al BF16 de referencia y una licencia Apache 2.0 que permite uso comercial. La fecha de actualizacion del repositorio es el 14 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generador de 36 capas con 32 cabezas de voz y codec de audio RVQ (12 codebooks) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, 6-bit selectivo, 5-bit selectivo, Q4, Q5, Q6, Q6/Q8 mixto, oMLX Q3/Q4/Q6, Q4/Q5/Q6, Q5/Q6 |
| Idiomas soportados | es (argentino), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), codec Q6 compartido |
| Frecuencia de muestreo de salida | 48 kHz estereo (variante Local Transformer v1.5) |
| Libreria | mlx-audio |
| Tamano del repositorio | 67,1 GB (completo); ~52 GB por clonado plano |

## Arquitectura y entrenamiento

El modelo base MOSS-TTS v1.5 es un sistema de sintesis de voz neuronal con un generador autorregresivo de 36 capas y 32 cabezas de prediccion de tokens de voz, acoplado a un codec de audio con cuantizacion vectorial residual (RVQ) de 12 codebooks que produce audio a 48 kHz en estereo. La adaptacion argentina se aplica mediante un LoRA entrenado sobre el modelo original, fusionado antes de la cuantizacion en los paquetes oMLX de noviembre de 2026.

Los paquetes de cuantizacion se generan a partir del BF16 oficial con el adaptador argentino ya fusionado. La estrategia de cuantizacion es selectiva: los componentes sensibles (cabezas de voz, embeddings y tokenizador de audio) reciben guardas de mayor precision para limitar la degradacion. El repositorio incluye metricas de divergencia frente a la referencia BF16 medidas como KL en nats por prediccion (separando KL de voz y KL de texto) y MSE relativo del codec sobre decodificacion de forma de onda con codigos fijos. La variante Local Transformer v1.5 de noviembre de 2026 es una arquitectura separada sin LoRA argentino, con codec v2 de 8 bits y mediciones de memoria en arranque en frio.

## Capacidades

- Sintesis de voz (text-to-speech) en espanol argentino e ingles con salida a 48 kHz estereo.
- Clonacion de voz mediante codigos de referencia codificados con el codec original FP32 de OpenMOSS en un proceso separado.
- Control de prosodia y variantes lexicas rioplatenses gracias al LoRA argentino.
- Generacion condicionada por prompt de codigos de audio de referencia (no zero-shot arbitrario validado).
- Ejecucion nativa en Apple Silicon mediante MLX y la libreria mlx-audio.
- Multiples perfiles de calidad/tamano seleccionables por variante (desde 4,68 GB hasta 10,909 GB).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Audiolibros y narracion en espanol rioplatense: la variante q6-bf16 (7,28 GB, WER espanol del 3,1%) es la mas adecuada para lectura larga por su fidelidad al BF16 de referencia, con generacion en unos 8,3 segundos tibios por muestra en el conjunto de prueba.
- Prototipado de asistentes de voz en Mac: el paquete 8-bit de todos los componentes (10,909 GB) permite ejecutar el pipeline completo, incluido el codec, en un unico equipo Apple Silicon sin GPU dedicada.
- Localizacion de contenido para mercado argentino: el LoRA aporta prosodia y lexico local, reduciendo el WER en espanol frente a variantes sin adaptacion (q6-bf16: 3,1% frente a 50,8% de q6-8bit).
- Generacion de locuciones para videos y podcasts: la salida a 48 kHz estereo evita remuestreo posterior y el formato MLX permite integracion en flujos de edicion en macOS.
- Investigacion en cuantizacion de modelos de audio: el repositorio publica KL de voz y texto y MSE del codec por variante, lo que sirve como banco de pruebas reproducible de tecnicas selectivas.
- Integracion en aplicaciones macOS mediante mlx-audio: la API `mlx_audio.tts.utils.load_model` con ruta de codec configurable permite embeber el modelo en apps nativas.
- Evaluacion de robustez en frases cortas: util para comparar el comportamiento de EOS entre variantes (selective5 alcanzo el techo de 512 tokens en una prueba y fue rechazado por la guarda de EOS).

## Benchmarks y rendimiento

Metricas de divergencia frente a BF16 en los paquetes oMLX de todos los componentes (menor es mejor):

| Variante | Pesos con codec (GB) | KL voz | KL texto | MSE relativo codec |
|---|---:|---:|---:|---:|
| 8bit | 10,909 | 0,04038011 | 0,01353699 | 0,00015080 |
| 6bit-selective | 9,107 | 0,04643597 | 0,00645549 | 0,00138766 |
| 5bit-selective | 8,539 | 0,05103952 | 0,01501335 | 0,00552767 |

Resultados de las variantes unificadas anteriores (mediana en tibio y WER):

| Variante | Pesos (GB) | Mediana EN (s) | WER EN | WER ES |
|---|---:|---:|---:|---:|
| q4 | 5,55 | 20,958 | 37,3% | 13,8% |
| q5 | 6,80 | 26,756 | 9,8% | 38,5% |
| q6-8bit | 7,28 | 10,264 | 45,1% | 50,8% |
| q6-bf16 | 7,28 | 8,315 | 13,7% | 3,1% |
| omlx-m346 | 4,68 | 20,739 | 58,8% | 15,4% |
| omlx-m456 | 5,55 | 8,167 | 43,1% | 72,3% |
| omlx-m56 | 6,41 | 15,328 | 45,1% | 13,8% |
| omlx-q6 | 6,90 | 15,733 | 27,5% | 6,2% |

El autor advierte que los tiempos tibios no constituyen una comparacion justa de throughput porque las longitudes generadas difieren, y que la suite de regresion es pequena y no es un benchmark de calidad perceptual.

## Requisitos de hardware

- Memoria: las variantes van de 4,68 GB (omlx-m346) a 10,909 GB (8-bit con codec); se recomienda al menos el doble de RAM unificada que el tamano de pesos para margen de activaciones y codec.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no hay soporte CUDA en este repositorio.
- Equipos de consumo: cualquier Mac con 16 GB de RAM unificada puede ejecutar las variantes de 4,68 a 7,28 GB; las de 10,909 GB requieren 24-32 GB para comodidad.
- Despliegue: mlx-audio con `mlx_audio.tts.utils.load_model`, runtime incluido en `runtime/*` con `install_runtime.py` y requisitos fijados; el codec Q6 (1,56 GB) se descarga aparte.
- Latencia: en la suite del autor, q6-bf16 genero en 8,315 s de mediana tibia y el paquete 8-bit completo en 2,64 s para la frase de prueba; selective6 en 2,40 s. El codificador de referencia usa el codec FP32 original en un proceso separado.
- Almacenamiento: descargar solo la carpeta de variante elegida y `codec/q6`; el clonado completo del repo ocupa unos 52-67 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTS v1.5 Argentina MLX (este repo) | no disponible (36 capas) | no disponible | es, en | Apache 2.0 | Hugging Face, MLX |
| OpenMOSS-Team/MOSS-TTS-v1.5 (base) | no disponible | no disponible | no disponible en la informacion | Apache 2.0 (heredada) | Hugging Face |
| Otras variantes del mismo bundle (q4-q6, oMLX) | misma arquitectura | no disponible | es, en | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de modelos TTS de terceros (XTTS, Bark, Piper, Kokoro u otros) para una comparacion cuantitativa fiable; no se inventan cifras.

## Limitaciones y advertencias

- El repositorio es un indice de variantes: pasar el ID del bundle directamente a `mlx_audio.load_model` no funciona; hay que seleccionar una carpeta de variante.
- La clonacion de voz arbitraria no esta validada: la codificacion de referencia con el codec Q6 fallo en EOS en una de dos frases y el autor no la reclama como validada.
- selective5 alcanzo el techo de 512 tokens en una frase corta y la guarda de EOS rechazo la salida sin escribir WAV; se recomienda 8-bit cuando la robustez es prioritaria.
- La suite de regresion es pequena y no constituye un benchmark de calidad perceptual; el WER de algunas variantes es muy alto (hasta 72,3% en espanol para omlx-m456).
- selective6 produjo una muestra de cola larga de 17,36 segundos antes de EOS en una prueba.
- Los tiempos tibios no son comparables entre variantes por diferencias en longitud generada.
- No se distribuyen grabaciones de referencia privadas ni codigos de condicionamiento de voz privados.
- No se documentan sesgos especificos, riesgos de alucinacion en texto ni limitaciones de contexto mas alla de las tecnicas descritas.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion al modelo base de OpenMOSS-Team.
- La fecha de creacion del repositorio (9 de octubre de 2026) y la de actualizacion (14 de noviembre de 2026) indican un proyecto muy reciente con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5
- Variante Local Transformer v1.5 8-bit: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/tree/main/local-transformer-v1.5-8bit
- Paquetes oMLX de todos los componentes: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/tree/main/omlx-all-components
- Metodo y limitaciones oMLX: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/blob/main/omlx-all-components/evaluation/COMPARISON.md
- Resultados numericos oMLX: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/blob/main/omlx-all-components/evaluation/summary.json
- Instrucciones de runtime oMLX: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/blob/main/omlx-all-components/README.md
- Variantes unificadas anteriores: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/tree/main/variants
- Codec Q6 compartido: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations/tree/main/codec/q6
