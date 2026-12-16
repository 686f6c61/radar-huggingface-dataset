# basyauma-tech/Haas-ja-v1.0-lite

## Resumen

Haas-ja-v1.0-lite es una version cuantizada y ligeramente destilada del modelo de reconocimiento automatico del habla (ASR) japones Haas-ja-v1.0 de Third Intelligence, publicada por Basyauma Technologies LLC (合同会社馬車馬テクノロジーズ). El modelo convierte voz en texto en japones de forma totalmente offline sobre macOS (Apple Silicon) y Linux (CPU ARM64), sin enviar audio a servicios externos. Se distribuye en formato MLX con pesos safetensors y ocupa 130,23 MB en disco (la edicion estandar), un 89,43 % menos que la conversion bf16 del original.

La propuesta es relevante para despliegues en local y en dispositivos: parte de una arquitectura FastConformer con decodificacion TDT, comprime 264 matrices del encoder de 24 capas mediante cuantizacion guiada por impacto en la salida y codificacion rANS de pesos ternarios, y mantiene una tasa de error de caracteres (CER) de 4,0006 % en el conjunto de test de Google FLEURS japones, frente al 3,6333 % del modelo original en bf16. El repositorio incluye tres variantes (Standard, Small y Accurate) con distintos compromisos entre tamano y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (encoder de 24 capas) |
| Parametros totales | 127.907.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta Hub); pesos ternarios mayoritarios con codificacion rANS en las variantes lite |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (model.safetensors, tokenizer.model, config.json) |

## Arquitectura y entrenamiento

El modelo deriva de third-intelligence/Haas-ja-v1.0, un sistema ASR japones basado en FastConformer con decodificacion TDT (Token-and-Duration Transducer). La variante lite conserva la arquitectura del modelo base pero comprime sus pesos: se cuantizan individualmente las 264 matrices del encoder de 24 capas y se mide el impacto de cada una sobre la salida de las capas posteriores, asignando pasos mas finos a las matrices mas sensibles. Despues se ajustan las escalas por capa y globalmente para aproximar la salida del modelo original.

En la edicion estandar, el 92,86 % de los pesos enteros resultantes son -1, 0 o +1; el resto conserva valores de magnitud 2 o superior, y la distribucion se codifica con rANS en lugar de fijar todos los pesos a ternario. Para la calibracion y destilacion se usaron 2.112 audios del split de train de Google FLEURS japones sin transcripciones de referencia; dev y test no se emplearon en el entrenamiento, aunque los resultados de test se consultaron durante la seleccion de candidatos. No se informa del numero de tokens de audio ni de si hubo RLHF o DPO, que en un modelo ASR no son aplicables de la misma forma que en LLM.

## Capacidades

- Reconocimiento automatico del habla en japones a partir de audio WAV.
- Funcionamiento completamente offline: una vez descargado el modelo y el entorno, el audio no sale del dispositivo.
- Ejecucion en Apple Silicon mediante MLX y en Linux sobre CPU ARM64 (se ha verificado en ambos).
- Decodificacion con busqueda por haz (beam width 6 en las mediciones publicadas).
- Tres variantes con distinto equilibrio precision/tamano: Standard, Small y Accurate.
- Pesos preparados para compilacion en arm64 de iOS y Android (se menciona la compilacion de la parte de decodificacion de pesos para movil).
- No se documentan capacidades de traduccion, vision, audio a audio, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio japones sin conexion, con un pico de memoria MLX de unos 840 MB y 1,01 GB de RSS maximo en las mediciones del autor, lo que permite ejecutarlo en portatiles Apple Silicon sin depender de la nube.
- Subtitulado y archivado de grabaciones: con una velocidad de proceso de aproximadamente 143 veces la duracion del audio en un Apple M5 Max, es adecuado para transcribir lotes de grabaciones historicas o podcasts japoneses en una sola pasada.
- Aplicaciones moviles de dictado: los pesos compilados para arm64 de iOS y Android y el tamano de 125-135 MB hacen viable integrar el reconocimiento en apps sin envio de datos.
- Sistemas de atencion al cliente con requisitos de privacidad: al no salir el audio del dispositivo, encaja en entornos sanitarios, legales o corporativos donde no se permite enviar grabaciones a terceros.
- Indexacion y busqueda de contenido audiovisual: la transcripcion offline permite generar texto buscable para archivos de audio japoneses en servidores Linux ARM64 sin GPU.
- Prototipado e investigacion en ASR japones: al ser una version ligera y con licencia Apache 2.0, sirve como punto de partida para experimentos de cuantizacion, destilacion o ajuste fino en entornos con recursos limitados.
- Pipelines de transcripcion en el borde (edge computing): su bajo consumo de memoria permite desplegarlo en dispositivos con CPU ARM64 y sin acelerador dedicado.

## Benchmarks y rendimiento

Resultados de CER (character error rate, menor es mejor) sobre Google FLEURS japones, medidos con jacer 1.2.0 (`cer_strict`), comparando las tres variantes lite con la conversion MLX bf16 del modelo original:

| Split | Utterances | MLX bf16 (base) | Standard | Small | Accurate |
|---|---:|---:|---:|---:|---:|
| test | 650 | 3,6333 % | 4,0006 % | 4,0588 % | 3,9272 % |
| dev | 266 | 2,9554 % | 2,9320 % | 3,0880 % | 2,8384 % |
| train | 2.292 | 3,2387 % | 3,1667 % | 3,2361 % | 3,1196 % |
| Todos (referencia) | 3.208 | 3,2974 % | 3,3202 % | 3,3943 % | 3,2638 % |

En test, el intervalo de confianza del 95 % para la diferencia entre Standard y la base bf16 es de +0,131 a +0,612 puntos porcentuales. El test contiene 8.511,12 segundos de audio y 32.670 caracteres de referencia; la variante Standard produce 1.307 errores (876 sustituciones, 257 eliminaciones, 174 inserciones) frente a 1.187 del modelo original.

Rendimiento medido en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15 y MLX 0.32.4, con lote 1 y beam width 6: 647 utterances (8.473,62 s de audio) procesadas en 59,33 s, es decir, unas 143 veces mas rapido que tiempo real, excluyendo la carga del modelo (2,95 s).

## Requisitos de hardware

- VRAM/ memoria: pico de asignacion MLX de unos 840 MB y 1,01 GB de RSS maximo en las mediciones del autor para la variante Standard.
- Almacenamiento: 130,23 MB (Standard), 125,07 MB (Small), 135,44 MB (Accurate); las tres variantes juntas ocupan unos 391 MB, mas el codigo y el entorno.
- GPU recomendadas: Apple Silicon (se ha medido en un M5 Max de 128 GB); en Linux se ejecuta sobre CPU ARM64. No se documenta soporte para GPU NVIDIA ni CUDA.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con MLX; en Linux funciona en CPU sin GPU.
- Opciones de despliegue: libreria MLX (mlx[cpu]==0.32.4 en Linux), entorno Python 3.12 con uv, y compilacion del codec movil (mobile_codec.cpp) con clang++ o g++. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: aproximadamente 143x tiempo real en Apple M5 Max con beam width 6; no se publican cifras para Linux CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER test FLEURS ja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-lite (Standard) | 127,9 M | no disponible | 4,0006 % | Apache 2.0 | Hugging Face, MLX |
| Haas-ja-v1.0-mlx (bf16, base) | 127,9 M | no disponible | 3,6333 % | Apache 2.0 | Hugging Face, MLX |
| Haas-ja-v1.0 (original, Third Intelligence) | no disponible | no disponible | 3,6333 % (referencia) | no disponible | Hugging Face |

No se dispone de datos de otros modelos ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta multilingue.
- El CER empeora entre 0,29 y 0,43 puntos porcentuales respecto al modelo original en bf16 segun la variante.
- El rendimiento puede degradarse con solapamiento de voces, ruido, dialectos y nombres propios; el autor recomienda contrastar transcripciones importantes con el audio original.
- Los resultados de test se consultaron durante la seleccion de variantes, lo que puede introducir un sesgo optimista en las cifras publicadas.
- En Linux solo se ha verificado la ejecucion en CPU ARM64; no hay datos de rendimiento en x86 ni en GPU NVIDIA.
- Es un derivado no oficial: no existe afiliacion, aprobacion ni patrocinio de Third Intelligence, Inc.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse el NOTICE y las atribuciones de Google FLEURS (CC BY 4.0) para los datos de calibracion y evaluacion.
- No se documentan sesgos especificos del modelo; al ser un ASR japones, hereda los sesgos del corpus de entrenamiento del modelo base, no detallado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Conversion MLX bf16 del autor: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Variante Small: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/tree/main/variants/small
- Variante Accurate: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/tree/main/variants/accurate
- Datos de evaluacion: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/tree/main/evaluation
- Hashes de verificacion: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/blob/main/SHA256SUMS
- Documentacion de evaluacion y reproduccion: docs/mobile.md (en el repositorio)
- Licencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/blob/main/LICENSE
- NOTICE: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite/blob/main/NOTICE
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- uv: https://docs.astral.sh/uv/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
