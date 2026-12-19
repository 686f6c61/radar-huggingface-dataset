# basyauma-tech/Haas-ja-v1.0-lite

## Resumen

Haas-ja-v1.0-lite es una version cuantizada y ligeramente destilada del modelo de reconocimiento automatico del habla (ASR) en japones Haas-ja-v1.0 de Third Intelligence. La desarrolla la empresa japonesa Basyauma Technologies LLC (合同会社馬車馬テクノロジーズ) como derivado no oficial distribuido bajo licencia Apache 2.0. El modelo resuelve la transcripcion de voz japonesa en local, sin enviar audio a servicios externos, y esta empaquetado en formato MLX para ejecutarse en Apple Silicon (macOS) y en CPU ARM64 (Linux).

La arquitectura subyacente es FastConformer con decodificacion TDT (Token-and-Duration Transducer), con 127,9 millones de parametros totales. La version "lite" reduce el peso en disco a unos 130 MB (un 89,43 % menos que la conversion MLX bf16 de referencia de 1.232 MB) manteniendo una tasa de error de caracteres (CER) de 4,0006 % en el split test de Google FLEURS japones, frente al 3,6333 % del modelo original. El repositorio incluye tres variantes con distintos compromisos de tamano y precision (Standard, Small y Accurate).

Su relevancia actual radica en que demuestra que es posible comprimir un modelo ASR de calidad a un tamano compatible con movil (el autor compilo el decodificador de pesos para arm64 de iOS y Android) manteniendo una degradacion de precision inferior a medio punto porcentual, lo que habilita transcripcion offline en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer), 24 capas de encoder |
| Parametros totales | 127.907.302 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, procesa audio por segmentos) |
| Tipos de cuantizacion | 8-bit con codificacion rANS; 92,86 % de los pesos enteros son -1, 0 o +1 en la variante Standard |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tokenizer.model |

Variantes distribuidas en el mismo repositorio:

| Variante | Tamano en disco | CER test (FLEURS ja) | Diferencia vs. original |
|---|---:|---:|---:|
| Standard (raiz) | 130,23 MB | 4,0006 % | +0,367 puntos |
| Small (variants/small) | 125,07 MB | 4,0588 % | +0,425 puntos |
| Accurate (variants/accurate) | 135,44 MB | 3,9272 % | +0,294 puntos |
| MLX bf16 de referencia (otro repo) | 1.232,12 MB | 3,6333 % | linea base |

## Arquitectura y entrenamiento

El modelo original es un FastConformer, un transformer convolucional optimizado para audio, con 24 capas de encoder y decodificacion TDT, que predice de forma conjunta tokens y su duracion, lo que reduce el numero de pasos de decodificacion frente a un transducer convencional. La version lite no reentrena el modelo desde cero: parte de los pesos de third-intelligence/Haas-ja-v1.0 y aplica un proceso de cuantizacion y destilacion guiado por sensibilidad.

El procedimiento descrito por el autor cuantiza individualmente las 264 matrices del encoder y mide el impacto de cada una sobre la salida de las capas posteriores. A las matrices mas sensibles se les asigna una granularidad mas fina, y los factores de escala se ajustan primero capa a capa y despues de forma global para acercar la salida a la del modelo original. En lugar de fijar todos los pesos a tres valores, los pesos enteros se codifican con rANS segun su frecuencia de aparicion, conservando valores de magnitud 2 o superior. Para el proceso de destilacion se usaron 2.112 audios del split train de Google FLEURS japones sin las transcripciones de referencia; el split dev y test no se usaron para el ajuste, aunque el test se consulto para la seleccion de candidatos.

## Capacidades

- Transcripcion automatica de voz en japones (ASR) en modo offline, sin envio de audio a servicios externos.
- Decodificacion TDT con busqueda por haz (beam search); el autor reporta mediciones con beam width 6.
- Ejecucion local en macOS sobre Apple Silicon mediante MLX y en Linux sobre CPU ARM64.
- Decodificador de pesos compilado para arm64 de iOS y Android, orientado a integracion en aplicaciones moviles.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento: es un modelo exclusivamente de reconocimiento de voz.
- Capacidad multilingue limitada al japones unicamente.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio japones sin salida a red, adecuado para entornos con requisitos de privacidad o sin conectividad, con un consumo de memoria en ejecucion de aproximadamente 1 GB.
- Subtitulado y actas de video en japones: con una velocidad medida de unas 143 veces el tiempo real en Apple M5 Max, permite transcribir horas de grabacion en minutos en un portatil.
- Aplicaciones moviles de dictado offline: el decodificador de pesos esta compilado para arm64 de iOS y Android, y el peso de 130 MB cabe en el almacenamiento de un telefono sin comprometer la experiencia de usuario.
- Atencion al cliente con voz en japones en entornos regulados: al no requerir servicios en la nube, encaja en despliegues donde el audio no puede salir de la organizacion (sanidad, banca, administracion publica).
- Investigacion en ASR japones: el repositorio incluye scripts de evaluacion, resultados por split, intervalos de confianza y hashes SHA256, lo que facilita reproducir la comparativa frente al modelo original.
- Integracion en pipelines de transcripcion por lotes en Linux ARM64: la ejecucion en CPU con Python 3.12 y MLX CPU permite procesar ficheros WAV en servidores sin GPU.
- Prototipado de asistentes de voz embebidos: el modelo sirve como componente ASR en dispositivos IoT o edge con Apple Silicon o ARM64, donde el presupuesto de memoria es inferior a 1,5 GB.

## Benchmarks y rendimiento

Evaluacion sobre Google FLEURS japones (revision 70bb2e84b976b7e960aa89f1c648e09c59f894dd), metrica CER estricta con jacer 1.2.0:

| Split | Utterances | MLX bf16 (base) | Standard | Small | Accurate |
|---|---:|---:|---:|---:|---:|
| test | 650 | 3,6333 % | 4,0006 % | 4,0588 % | 3,9272 % |
| dev | 266 | 2,9554 % | 2,9320 % | 3,0880 % | 2,8384 % |
| train | 2.292 | 3,2387 % | 3,1667 % | 3,2361 % | 3,1196 % |
| Total (referencia) | 3.208 | 3,2974 % | 3,3202 % | 3,3943 % | 3,2638 % |

En el split test (8.511,12 segundos de audio y 32.670 caracteres de referencia), la variante Standard cometio 1.307 errores de caracter (876 sustituciones, 257 eliminaciones, 174 inserciones) frente a 1.187 del modelo bf16. El intervalo de confianza al 95 % de la diferencia, calculado mediante bootstrap emparejado por utterance, es de +0,131 a +0,612 puntos.

Rendimiento medido en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15 y MLX 0.32.4, con batch 1 y beam width 6: 647 utterances del split test (8.473,62 segundos de audio) procesados en 59,33 segundos, es decir, aproximadamente 143 veces el tiempo real, excluyendo la carga del modelo (2,95 segundos) y la lectura de los ficheros de audio. El pico de memoria asignada a MLX fue de unos 840 MB y el maximo residente del proceso de aproximadamente 1,01 GB.

## Requisitos de hardware

- VRAM/memoria en ejecucion: aproximadamente 840 MB de pico en MLX y 1,01 GB de maximo residente del proceso para la variante Standard en Apple M5 Max, segun el autor.
- Almacenamiento: 130,23 MB para Standard, 125,07 MB para Small y 135,44 MB para Accurate; los tres juntos ocupan unos 391 MB. El codigo y el entorno de ejecucion se suman aparte.
- GPU recomendadas: Apple Silicon (M1 y posteriores) mediante MLX; en Linux, CPU ARM64 con glibc 2.35 o superior. No se han publicado mediciones en GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: paquete propio `haas-ja-local` con MLX (macOS) o MLX CPU (Linux); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 143 veces el tiempo real en Apple M5 Max con batch 1 y beam width 6; la carga del modelo tarda 2,95 segundos.
- Entorno: Python 3.12, Xcode Command Line Tools y uv en macOS; Python 3.12, g++ y glibc 2.35+ en Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER test FLEURS ja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-lite (Standard) | 127,9 M | no disponible | 4,0006 % | Apache 2.0 | Hugging Face (MLX) |
| Haas-ja-v1.0-mlx (bf16) | 127,9 M | no disponible | 3,6333 % | Apache 2.0 | Hugging Face (MLX) |
| Haas-ja-v1.0 (original, Third Intelligence) | no disponible | no disponible | 3,6333 % (segun medicion del autor) | no disponible | Hugging Face |

No se han proporcionado datos de otros modelos ASR japoneses comparables en la informacion disponible; las cifras de la tabla proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Solo reconoce japones; no hay soporte multilingue.
- El CER empeora entre 0,29 y 0,43 puntos porcentuales respecto al modelo original segun la variante, con un intervalo de confianza al 95 % de +0,131 a +0,612 puntos en test.
- El autor advierte de que el rendimiento puede variar con solapamiento de voces, ruido, dialectos y nombres propios; recomienda contrastar grabaciones importantes con el audio original.
- El test se consulto durante la seleccion de candidatos, lo que introduce un sesgo potencial en las cifras reportadas.
- Es una version no oficial; no existe afiliacion, aprobacion ni patrocinio de Third Intelligence, Inc.
- La licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE debe revisarse para conocer las atribuciones exigidas.
- El despliegue esta orientado a MLX (Apple Silicon) y CPU ARM64 en Linux; no hay soporte documentado para CUDA ni para GPUs NVIDIA.
- El modelo es un componente de transcripcion, no un asistente conversacional: no dispone de tool calling, agentes ni generacion de texto libre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Conversion MLX bf16 de referencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Documentacion de evaluacion y reproduccion: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/blob/main/docs/mobile.md
- Resultados de evaluacion: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/tree/main/evaluation
- Hashes de verificacion: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/blob/main/SHA256SUMS
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Documentacion de uv: https://docs.astral.sh/uv/
