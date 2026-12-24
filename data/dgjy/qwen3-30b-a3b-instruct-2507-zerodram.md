# dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

## Resumen
Qwen3 30B para ZeroDRAM es una version recompilada y cuantizada del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por el usuario dgjy. No se trata de los pesos originales, sino de un fichero de 10,7 GB (frente a los 61,1 GB del original) generado por el compresor del runtime ZeroDRAM que reajusta y redondea los pesos para poder ejecutarse con muy poca memoria, desde 4 GB hasta 1 GB, en equipos sin GPU dedicada.

El modelo conserva la arquitectura MoE del original (30B parametros totales, A3B activos) y se distribuye como un unico fichero `.zdram` que solo funciona con ZeroDRAM 2.1 o superior. Segun la model card, ofrece 17,6-18,7 tokens/s con limite de 4 GB y 2,9 tokens/s con 1 GB en un MacBook Air M4, y unos 88 tokens/s en una NVIDIA A100 con `--gpu`.

Su relevancia actual es la ejecucion local de un modelo de 30B en memoria reducida mediante offload a SSD, con una divergencia de probabilidades de 0,054 frente al original y un 77,9% de acierto en 979 preguntas de MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 6.144 expertos, derivada de Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30B (base) |
| Parametros activos | A3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Recompresion propietaria ZeroDRAM en fichero `.zdram`; no compatible con GGUF |
| Idiomas soportados | en, zh, it, fr, de, es, pt, ru, ja, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (unico fichero, 10,7 GB), exclusivo de ZeroDRAM >= 2.1 |

## Arquitectura y entrenamiento
El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer con mezcla de expertos de 30.000 millones de parametros totales y A3B activos, con 6.144 expertos. Esta version no ha sido reentrenada: los pesos originales han sido redondeados y reajustados por el compresor de ZeroDRAM (carpeta `large` del repositorio), de modo que las respuestas difieren de las del original.

El runtime ZeroDRAM lee del SSD solo los expertos necesarios por token, anticipa los siguientes y mantiene en memoria los de uso mas frecuente. Segun la model card, la reduccion de memoria es de 61,1 GB a 10,7 GB en un unico fichero, con una divergencia de 0,054 respecto al original y un rendimiento del 77,9% en 979 preguntas de MMLU. No se detalla en la informacion disponible el dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones adicionales del modelo base.

## Capacidades
- Generacion de texto conversacional multilingue en 11 idiomas (en, zh, it, fr, de, es, pt, ru, ja, ko, ar).
- Escritura de codigo, segun la model card ("writes code").
- Razonamiento y respuesta a preguntas tipo MMLU (77,9% en 979 preguntas).
- Ejecucion con limite de memoria configurable (`--memory`), que afecta solo a la velocidad y no a la respuesta.
- Interfaz OpenAI-style mediante `serve qwen3-30b --open`.
- Aceleracion opcional en GPU NVIDIA con `--gpu`.
- No se indica en la informacion disponible soporte de tool calling, agentes, vision ni audio.

## Casos de uso
- Asistente de chat local en portatiles sin GPU: con `--memory 4000` se obtienen 17,6-18,7 tokens/s en un MacBook Air M4, suficiente para uso interactivo sin tarjeta grafica.
- Despliegue en equipos con 1 GB de RAM asignable: a 2,9 tokens/s permite procesos por lotes o tareas no interactivas en hardware muy limitado.
- Servidor local con API compatible OpenAI: `serve qwen3-30b --open` expone una interfaz que otros programas pueden consumir para integrar el modelo en aplicaciones existentes.
- Generacion de codigo en entornos aislados: el modelo escribe codigo y puede ejecutarse localmente sin conexion, lo que resulta util en entornos con restricciones de privacidad.
- Traduccion y atencion multilingue: cubre 11 idiomas, incluido espanol, lo que permite atender consultas en varios idiomas con un unico modelo local.
- Evaluacion comparativa de cuantizaciones: su divergencia (0,054) y MMLU (77,9%) documentados permiten comparar el coste en calidad frente a GGUF Q4_K_M o UD-IQ2_M.
- Inferencia acelerada en servidor: con `--gpu` alcanza unos 88 tokens/s en una A100, apto para procesado por lotes.

## Benchmarks y rendimiento

| Fichero | Tamano | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| Original | 61,1 GB | 0 | 78,8% |
| Q4_K_M | 18,6 GB | 0,014 | 78,5% |
| UD-Q3_K_XL | 13,8 GB | 0,035 | 78,5% |
| Este fichero | 10,7 GB | 0,054 | 77,9% |
| UD-IQ2_M | 10,8 GB | 0,072 | 76,3% |
| UD-Q2_K_XL | 11,8 GB | 0,073 | 76,7% |

Rendimiento en MacBook Air M4 (16 GB, sin ventilador):

| Limite | Memoria usada | Tokens/s | Primer token | Lectura SSD por token |
|---|---|---|---|---|
| 8 GB | 5,1-5,7 GB | 27-31 | 0,9-1,1 s | 46-55 MB |
| 4 GB | 4,0 GB | 17,6-18,7 | 1,3 s | 104 MB |
| 2 GB | 1,8 GB | 7,2 | 1,7 s | 302 MB |
| 1 GB | 0,9 GB | 2,9 | 1,9 s | 686 MB |

En NVIDIA A100 con `--gpu`: aproximadamente 88 tokens/s.

## Requisitos de hardware
- VRAM/RAM: funciona desde 1 GB (0,9 GB reales) hasta 8 GB; con `--memory 4000` usa 4,0 GB.
- GPU recomendadas: NVIDIA A100 para maximo rendimiento (~88 tokens/s); en Mac Apple Silicon (M4) se obtiene 17,6-31 tokens/s segun limite de memoria.
- Cabe en equipos consumer sin GPU dedicada, incluido un MacBook Air M4 de 16 GB; no se indica soporte en GPU consumer NVIDIA.
- Almacenamiento: fichero de 10,7 GB; se recomienda SSD por la lectura continua (104-686 MB por token segun limite).
- Despliegue: exclusivamente mediante ZeroDRAM >= 2.1 (CLI `chat`, `serve`, app de Mac); no compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia: primer token entre 0,9 s (8 GB) y 1,9 s (1 GB) en M4.

## Comparativa con modelos similares

| Modelo | Tamano | Memoria minima | MMLU | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| Este fichero (ZeroDRAM) | 10,7 GB | 1 GB | 77,9% | Solo ZeroDRAM | Apache-2.0 |
| Qwen3-30B-A3B-Instruct-2507 GGUF Q4_K_M | 18,6 GB | no disponible | 78,5% | llama.cpp y derivados | Apache-2.0 |
| Qwen3-30B-A3B-Instruct-2507 GGUF UD-IQ2_M | 10,8 GB | no disponible | 76,3% | llama.cpp y derivados | Apache-2.0 |
| Qwen3-30B-A3B-Instruct-2507 original | 61,1 GB | no disponible | 78,8% | Transformers, vLLM | Apache-2.0 |

## Limitaciones y advertencias
- No son los pesos originales: el redondeo y reajuste del compresor provoca respuestas distintas a las de Qwen3-30B-A3B-Instruct-2507.
- Compatibilidad restringida: el fichero `.zdram` solo funciona con ZeroDRAM 2.1 o superior; no carga en llama.cpp, Transformers ni otros runtimes.
- Rendimiento muy dependiente del limite de memoria: con 1 GB se degrada a 2,9 tokens/s y 686 MB de lectura de SSD por token.
- No esta fabricado ni verificado por el equipo de Qwen; el autor es un usuario individual (dgjy) con 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinacion habitual en modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- Longitud de contexto no disponible en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de que no es el modelo oficial.
- Verificar la integridad del fichero con el SHA-256 publicado: `d05cc71ca2b3751bdfe7892e8ae6f15c418c1fce281216ea5a2ed061a7a56d92`.

## Enlaces
- Hugging Face: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados de mediciones: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
