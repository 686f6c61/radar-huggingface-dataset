# BEG19/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo de generacion de texto desarrollado por NVIDIA, publicado originalmente en BF16 bajo el identificador `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. Esta ficha documenta la cuantizacion GGUF de la comunidad realizada por el usuario BEG19, que genera ficheros optimizados para llama.cpp con tamano reducido y divergencia KL medida frente al original. El modelo base parte de la arquitectura de Gemma 4 E4B, segun indican las etiquetas del repositorio, y cuenta con 7.518.069.290 parametros totales en safetensors.

La relevancia de esta publicacion reside en el trabajo de cuantizacion: los ficheros Q5_K_M y menores son entre 0,35 y 0,70 GB mas pequenos que las cuantizaciones estandar de llama.cpp del mismo tipo, manteniendo una divergencia KL igual o inferior. El Q4_K_M ocupa 4,63 GB frente a los 6,18 GB del Q4_K_M publicado por NVIDIA. Cada fichero fue validado antes de subirse con pruebas de divergencia KL, 60 problemas matematicos en turco, comprobaciones de imagen y audio, y verificacion de plantilla de chat identica a `transformers` en 60 de 60 prompts.

El modelo soporta texto, y de forma experimental imagen y audio a traves del proyector `mmproj`, aunque NVIDIA describe Bolt-E4B como un modelo text-in, text-out y lo sirve con imagen y audio desactivados. La licencia es OpenMDW-1.1 y los idiomas declarados son ingles, turco y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E4B (segun etiquetas del repositorio) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de memoria usan 8K de contexto) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en Q8_0 y BF16 |
| Idiomas soportados | en, tr, multilingual |
| Licencia | OpenMDW-1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la referencia a Gemma 4 E4B en las etiquetas del repositorio. El checkpoint contiene el codificador de imagen y audio de Gemma 4 E4B, lo que permite el uso experimental de entradas multimodales mediante el proyector `mmproj`, aunque NVIDIA no lo presenta como modelo multimodal. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con imatrix: cada fichero GGUF fue medido con `llama-perplexity --kl-divergence` frente al BF16 en texto reservado (soluciones de GSM8K-TR y GSM8K, codigo Python), con 40 secuencias de 512 tokens. La tabla de ficheros reporta divergencia KL media y porcentaje de coincidencia en el token superior, lo que permite elegir la cuantizacion segun el compromiso tamano-calidad.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones.
- Razonamiento matematico: resuelve problemas de palabras, incluyendo GSM8K-TR en turco con respuesta en formato `\boxed{}`.
- Generacion y analisis de codigo (las pruebas de divergencia KL incluyen codigo Python).
- Modo thinking con etiquetas think, desactivable en inferencia (las pruebas de GSM8K-TR se ejecutan con thinking off).
- Entrada de imagen experimental: lee problemas matematicos desde una imagen, cuenta formas de colores.
- Entrada de audio experimental: transcribe una frase en turco sintetizada por texto-a-voz de macOS.
- Soporte multilingue declarado: ingles, turco y multilingue.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento matematico en turco: el modelo resuelve problemas de palabras de GSM8K-TR con respuesta en `\boxed{}`, adecuado para tutoria automatizada o evaluacion de sistemas en ese idioma.
- Despliegue en equipos con poca RAM: el Q3_K_M de 4,16 GB permite ejecutar el modelo en maquinas de 8 GB de RAM junto al sistema operativo, con perdida de calidad visible pero funcional.
- Asistente conversacional local: el Q4_K_M de 4,63 GB con 5,5 GB de memoria pico en `llama-server` (Apple M5, contexto 8K, una ranura) encaja en portatiles de 16 GB para chat multi-turno.
- Generacion de codigo en local: el modelo maneja codigo Python en las pruebas de divergencia, por lo que puede integrarse en editores o pipelines de revision con llama.cpp sin depender de la nube.
- Procesamiento de documentos con imagen (experimental): cargando el proyector `mmproj` Q8_0 (0,56 GB adicionales), el modelo puede leer un problema desde una imagen y resolverlo, util para digitalizacion de ejercicios o formularios.
- Transcripcion de audio corta (experimental): con el mismo proyector, transcribe frases habladas, aprovechable en prototipos de dictado o notas de voz.
- Evaluacion de cuantizaciones: los ficheros con divergencia KL medida sirven como referencia para comparar tecnicas de cuantizacion en pipelines de investigacion.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la cuantizacion, no benchmarks generales del modelo. Se presentan a continuacion.

| Quant | Tamano | KLD media | Coincidencia token superior | GSM8K-TR (60) |
|---|---|---|---|---|
| Q8_0 | 8,01 GB | 0,002 | 98,8 % | 45/60 |
| Q6_K | 6,22 GB | 0,009 | 97,5 % | 45/60 |
| Q5_K_M | 5,40 GB | 0,024 | 95,7 % | 46/60 |
| Q4_K_M | 4,63 GB | 0,082 | 92,2 % | 47/60 |
| Q3_K_M | 4,16 GB | 0,221 | 86,7 % | 46/60 |
| Q2_K | 3,72 GB | 0,639 | 76,1 % | 39/60 |

El BF16 sin cuantizar obtiene 45/60 en el mismo conjunto de GSM8K-TR; con n = 60, las diferencias de mas o menos 3 son ruido. Las pruebas de imagen y audio son smoke tests de un ejemplo cada una, no benchmarks. No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q3_K_M 5,0 GB de memoria pico; Q4_K_M 5,5 GB; Q8_0 9,1 GB (medido en `llama-server` sobre Apple M5, contexto 8K, una ranura, todas las capas en GPU, sin proyector).
- Proyector multimodal: anadir aproximadamente 0,6 GB con `--mmproj`; contextos mas largos requieren mas memoria.
- GPU recomendadas: no se especifican modelos concretos de GPU en la informacion disponible. En Macs, la GPU puede usar por defecto entre dos tercios y tres cuartos de la RAM.
- Consumer GPU: el Q4_K_M (4,63 GB) y el Q3_K_M (4,16 GB) caben en GPUs de consumo con 8 GB o mas de VRAM; el Q8_0 requiere al menos 10 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), compatible con endpoints; Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BEG19/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | 7.518.069.290 | no disponible | OpenMDW-1.1 | GGUF, llama.cpp | Cuantizaciones comunitarias con KLD medida; Q4_K_M de 4,63 GB |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 7.518.069.290 | no disponible | OpenMDW-1.1 | BF16 | Modelo base original |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB | no disponible | no disponible | OpenMDW-1.1 | GGUF | Q4_K_M oficial de NVIDIA, 6,18 GB |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de la comunidad: no esta hecha ni respaldada por NVIDIA; para capacidades, entrenamiento y limitaciones hay que consultar la model card original.
- Perdida de calidad en cuantizaciones bajas: Q3_K_M muestra perdida visible (KLD 0,221, coincidencia 86,7 %) y Q2_K una perdida clara (KLD 0,639, coincidencia 76,1 %, 39/60 en GSM8K-TR).
- Imagen y audio experimentales: NVIDIA describe el modelo como text-in, text-out y lo sirve con imagen y audio desactivados; el soporte multimodal depende del checkpoint de Gemma 4 E4B y de un proyector no oficial.
- Idiomas: solo se declaran ingles, turco y multilingue; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Contexto: no se especifica la longitud maxima; las mediciones usan 8K y contextos mayores consumen mas memoria.
- Licencia OpenMDW-1.1: revisar los terminos del fichero LICENSE antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/BEG19/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Q4_K_M oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Licencia: https://huggingface.co/BEG19/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
