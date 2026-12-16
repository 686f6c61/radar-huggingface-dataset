# Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4

## Resumen

Qwen3-ASR-0.6B-zh-TW-W4 es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un fine-tune de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a code-switching mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para su despliegue en vLLM cuando la memoria de GPU es limitada. El modelo base tiene 0,6B de parametros y esta especializado en transcripcion de audio en chino tradicional y en situaciones de mezcla de idiomas.

La cuantizacion se aplica unicamente al decodificador de texto: las proyecciones q/k/v/o y gate/up/down de las 28 capas del decodificador (196 capas lineales, 112 grupos) se cuantizan con GPTQ, en su mayoria a 4 bits con el 20% de los grupos mas sensibles mantenidos a 8 bits, y se almacenan en formato compressed-tensors. El encoder de audio, los embeddings y el lm_head permanecen en BF16, ya que vLLM no cuantiza el encoder de audio de Qwen3-ASR. El archivo de pesos pasa de 1,9 GB a 1,3 GB.

Es relevante porque demuestra una cuantizacion mixta GPTQ especifica para un modelo ASR de Qwen3, con evaluacion detallada del impacto en tasa de error por conjunto de prueba y un compromiso explicito entre ahorro de memoria y precision. La perdida media de precision frente al fine-tune sin cuantizar es de 0,23 puntos porcentuales en el promedio de mandarin de Taiwan, code-switching y reuniones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decodificador de texto transformer de 28 capas); cuantizacion GPTQ mixta 4/8 bits en el decodificador |
| Parametros totales | 0,6B (modelo base); alcance del recuento sin verificar |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits con 20% de grupos de capas a 8 bits, formato compressed-tensors; encoder de audio, embeddings y lm_head en BF16 |
| Idiomas soportados | zh (mandarin de Taiwan y mandarin continental), en; soporte de code-switching mandarin-ingles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (compressed-tensors), pensado para vLLM |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de Maxkuo/Qwen3-ASR-0.6B-zh-TW, que a su vez es un fine-tune de Qwen3-ASR-0.6B para mandarin de Taiwan y code-switching mandarin-ingles. La cuantizacion se realizo con GPTQ escrito especificamente para Qwen3-ASR: simetrica, una escala por cada 128 canales de entrada, damping 0,01 y sin reordenacion de activaciones. Se calibraron 512 clips: 256 de mandarin de Taiwan de corpus comercialmente utilizables, 128 de mandarin continental y 128 de ingles (Common Voice English, con hablantes reservados respecto al conjunto de prueba en ingles). El modelo transcribe primero cada clip y despues el prompt junto con su propia transcripcion se pasa por el decodificador para recoger las entradas de cada capa.

La innovacion tecnica destacable es la precision mixta: un 20% de los grupos de capas se mantiene a 8 bits para limitar la perdida de precision, frente al 10% de una receta anterior. La revision del 15 de diciembre de 2026 se recuantizo desde la revision `d968d41` del modelo base, que ya no inventa frases ante silencio, ruido de sala y toses; la receta anterior aplicada a esa revision empeoraba 0,18 puntos, por lo que se aumento la proporcion de capas a 8 bits (el archivo crece 19 MB). Este build se eligio entre cuatro variantes de cuantizacion evaluadas sobre los mismos conjuntos de prueba.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mandarin de Taiwan con escritura en chino tradicional.
- Transcripcion de code-switching mandarin-ingles (conjunto ASCEND).
- Transcripcion de mandarin continental (GigaSpeechBench, 12 dominios).
- Transcripcion de ingles (promedio de 3 conjuntos, 2.513 enunciados).
- Transcripcion de reuniones multisesion (CER medio en 4 sesiones).
- Manejo de audio de 3 a 10 segundos por enunciado en el entorno de pruebas.
- Despliegue directo en vLLM sin flag de cuantizacion (vLLM detecta la cuantizacion desde `config.json`).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de audio en mandarin de Taiwan: el modelo esta ajustado especificamente para chino tradicional y mandarin de Taiwan, con una tasa de error del 4,67% en Common Voice 19 zh-TW, por lo que es adecuado para subtitulado y actas de audio en ese registro.
- Transcripcion de reuniones y actas: el modelo base incluye evaluacion en reuniones multisesion (CER medio 24,68% en 4 sesiones), aunque con margen de mejora; util para prototipos de transcripcion de reuniones con revision humana.
- Contenido con code-switching mandarin-ingles: el conjunto ASCEND (439 enunciados) evalua frases que mezclan ambos idiomas; el modelo obtiene 9,62% de error, adecuado para entornos bilingues de Taiwan.
- Despliegue con memoria de GPU limitada: al reducir los pesos de 1,9 GB a 1,3 GB, permite servir el modelo en GPUs consumer como la RTX 3060 Ti (probado en Ampere) cuando no hay memoria para la version sin cuantizar.
- Pipeline de ASR en servidor con vLLM: el modelo se sirve con `vllm serve Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4` sin flag de cuantizacion, integrándose en arquitecturas de inferencia basadas en vLLM.
- Transcripcion de clases y conferencias en mandarin: el conjunto NTUML2021 (2.000 enunciados de clases) muestra 6,00% de error, util para transcripcion de material docente con revision posterior.
- Procesamiento de audio en ingles: aunque no es su especialidad, el modelo obtiene 17,35% de error en el promedio de 3 conjuntos en ingles, por lo que puede usarse en entornos mixtos zh/en con expectativas moderadas en ingles.

## Benchmarks y rendimiento

Tasas de error en porcentaje; la precision con la que se ejecuto cada modelo figura en la cabecera de columna.

| Conjunto de prueba | Enunciados | TEA-ASR-1.1-mini (fp8) | Qwen3-ASR-0.6B (fp8) | Qwen3-ASR-0.6B-zh-TW (fp8) | Este modelo (4-bit) | Build 4-bit anterior (2026-12-13) |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 5,51 | 5,78 | 4,46 | 4,67 | 4,76 |
| NTUML2021 lectures | 2.000 | 8,72 | 9,66 | 5,78 | 6,00 | 6,04 |
| Legislative Yuan IVOD, sustituciones + deleciones | 947 | 8,97 | 7,01 | 6,82 | 7,00 | 6,95 |
| ASCEND test (code-switching) | 439 | 11,38 | 11,79 | 9,57 | 9,62 | 9,29 |
| GigaSpeechBench Mandarin, 12 dominios | 5.222 | 6,09 | 4,89 | 4,94 | 5,10 | 5,20 |
| Reuniones, 4 sesiones, CER medio | | 31,46 | 24,68 | 24,36 | 24,68 | 24,52 |
| Frases en ingles, media de 3 conjuntos | 2.513 | 22,06 | 18,48 | 16,96 | 17,35 | 17,79 |

Frente al Qwen3-ASR-0.6B base, el promedio de mandarin de Taiwan, code-switching y reuniones es 1,70 puntos menor (IC 95% 1,48 a 1,94; el fine-tune sin cuantizar es 1,93 menor) y en ingles es 1,13 menor (IC 95% 0,39 a 1,92; el fine-tune sin cuantizar: 1,52). Comparado enunciado a enunciado con el fine-tune sin cuantizar, el promedio de mandarin de Taiwan, code-switching y reuniones empeora 0,23 puntos (IC 95% +0,15 a +0,31) y el ingles empeora 0,39 (IC 95% −0,07 a +0,94). GigaSpeechBench (mandarin continental) empeora 0,21 respecto al modelo base (IC 95% +0,11 a +0,31). Un enunciado de todos los conjuntos cayo en un bucle de repeticion: un clip en ingles de AMI (1 de 913) donde el modelo repitio "yeah" hasta el limite de longitud; el fine-tune sin cuantizar y el build anterior no tuvieron ninguno.

Velocidad: un build de 0,6B de precision mixta con el 10% de los grupos de capas a 8 bits midio una mediana de 0,077 s por enunciado en una RTX 3060 Ti a traves de vLLM (100 enunciados de ASCEND de 3 a 10 s, una peticion a la vez), frente a 0,083-0,085 s en fp8; este build, con el 20% a 8 bits, no se volvio a cronometrar. El autor indica que la latencia fue un 7-9% menor en un build anterior, no re-medido en esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 1,3 GB (frente a 1,9 GB sin cuantizar), por lo que la huella de pesos es de aproximadamente 1,3 GB mas las activaciones y el encoder de audio en BF16.
- GPU recomendadas: el autor solo indica pruebas en una GPU Ampere (RTX 3060 Ti); no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, probado en RTX 3060 Ti (Ampere).
- Opciones de despliegue: vLLM con soporte de Qwen3-ASR (`vllm serve Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4`, sin flag de cuantizacion); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 0,077 s por enunciado en un build de precision mixta con 10% a 8 bits en RTX 3060 Ti via vLLM (100 enunciados de 3-10 s, una peticion a la vez); este build no fue re-cronometrado. El throughput con muchas peticiones concurrentes no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-W4 (este) | 0,6B (4-bit) | no disponible | CV19 zh-TW 4,67; ASCEND 9,62; GigaSpeechBench 5,10 | cc-by-sa-4.0 | Hugging Face, para vLLM |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW (sin cuantizar) | 0,6B | no disponible | CV19 zh-TW 4,46; ASCEND 9,57; GigaSpeechBench 4,94 | cc-by-sa-4.0 | Hugging Face |
| Qwen3-ASR-0.6B (base) | 0,6B | no disponible | CV19 zh-TW 5,78; ASCEND 11,79; GigaSpeechBench 4,89 | no disponible | Hugging Face |
| TEA-ASR-1.1-mini | no disponible | no disponible | CV19 zh-TW 5,51; ASCEND 11,38; GigaSpeechBench 6,09 | no disponible | no disponible |

El modelo cuantizado se situa entre el fine-tune sin cuantizar y el Qwen3-ASR-0.6B base: pierde 0,23 puntos frente al fine-tune en el promedio de mandarin de Taiwan, code-switching y reuniones, pero mejora 1,70 puntos respecto al base en ese mismo promedio. Frente a TEA-ASR-1.1-mini, el modelo cuantizado es mejor en mandarin de Taiwan (4,67 frente a 5,51) y en code-switching (9,62 frente a 11,38), pero peor en GigaSpeechBench (5,10 frente a 6,09) y en reuniones (24,68 frente a 31,46 en CER medio, donde es mejor).

## Limitaciones y advertencias

- La cuantizacion a 4 bits renuncia a aproximadamente una cuarta parte de la mejora en ingles del fine-tune y cuesta 0,2 puntos en mandarin continental (GigaSpeechBench) frente al modelo base.
- El promedio de mandarin de Taiwan, code-switching y reuniones empeora 0,23 puntos (IC 95% +0,15 a +0,31) frente al fine-tune sin cuantizar.
- Se observo un bucle de repeticion en 1 de 913 clips en ingles de AMI, donde el modelo repitio "yeah" hasta el limite de longitud; el fine-tune y el build anterior no lo tuvieron.
- El build se eligio entre cuatro variantes de cuantizacion evaluadas sobre los mismos conjuntos de prueba, por lo que las diferencias de unos 0,1 punto entre variantes pueden deberse en parte a suerte de seleccion.
- El throughput con muchas peticiones concurrentes no se midio.
- El modelo base inventaba frases ante silencio, ruido de sala y toses en revisiones anteriores; la revision actual no inventa frases en 0 de 153 silencios reales, 0 de 300 ruidos sinteticos modulados y 3 de 100 toses.
- La licencia cc-by-sa-4.0 impone atribucion y compartir igual; conviene revisar las obligaciones para uso comercial y para obras derivadas.
- Solo se probo en una GPU Ampere (RTX 3060 Ti); no hay datos de rendimiento en otras GPU ni en despliegues concurrentes.
- Para el detalle de datos de entrenamiento, conjuntos de prueba y limitaciones del fine-tune, el autor remite a la model card del modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4
- Modelo base sin cuantizar: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Revision del modelo base usada para la cuantizacion: `d968d416b7b5abd525fd61668fd9796d9fb1b046`
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
