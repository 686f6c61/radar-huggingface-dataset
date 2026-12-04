# Eureka-COM/MistralMosaic-24B-v2-GGUF

## Resumen

MistralMosaic-24B-v2-GGUF es la distribucion en formato GGUF del modelo base MistralMosaic-24B-v2, publicado por Eureka-COM. Se trata de un modelo de generacion de texto de aproximadamente 31.100 millones de parametros totales (segun los pesos en safetensors del modelo base), pese a la denominacion comercial "24B" del nombre. Incorpora una arquitectura propietaria denominada `mistral-mosaic`, que requiere un parche especifico sobre llama.cpp y no es cargable por el llama.cpp upstream.

El modelo se distribuye exclusivamente para inferencia con llama.cpp mediante binarios precompilados con el parche (rama `mosaic` del repositorio Eureka-COM/llama.cpp-mosaic). Los idiomas declarados son ingles y japones, la licencia es Apache 2.0 y el repositorio ocupa 92,2 GB, con cuatro cuantizaciones publicadas (Q8_0, Q6_K, Q4_K_M y Q3_K_M) generadas con importance matrix.

Es relevante ahora porque representa un caso poco habitual de arquitectura modificada sobre llama.cpp, con metricas de degradacion por cuantizacion publicadas de forma detallada (perdida por token, coincidencia top-1 y diferencias de log-probabilidad frente a bf16), lo que permite evaluar con rigor el coste de comprimir el modelo. Se trata de un modelo base, no ajustado a instrucciones, orientado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral-mosaic` (transformer, requiere parche sobre llama.cpp) |
| Parametros totales | 31.145.308.800 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 4.096 tokens en la configuracion por defecto del script de lanzamiento (variable `MOSAIC_CTX`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M (publicadas); IQ2_M e IQ3_M medidas pero no publicadas |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con importance matrix `imatrix.gguf`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `mistral-mosaic`, una variante no estandar que proviene de un parche incluido en el repositorio del autor (`patch/mistral-mosaic.patch`). El modelo base es Eureka-COM/MistralMosaic-24B-v2, del que no se detallan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El nombre sugiere una base Mistral con modificaciones internas, pero la model card no describe en detalle la estructura de capas ni las innovaciones de atencion.

El trabajo tecnico destacable de esta publicacion es el proceso de cuantizacion: las cuatro variantes GGUF se generaron con una importance matrix calculada sobre 128 fragmentos de 512 tokens procedentes de articulos de Wikipedia en ingles y japones, excluyendo los articulos usados para la evaluacion. El autor publica metricas de fidelidad frente al modelo bf16 (perdida por token sobre 8 articulos de Wikipedia, coincidencia top-1 sobre 20 prompts y maxima diferencia de log-probabilidad), lo que permite cuantificar la degradacion de cada nivel de compresion.

## Capacidades

- Generacion de texto autoregresiva en ingles y japones.
- Continuacion de texto y modelado de lenguaje puro (es un modelo base, no sigue instrucciones de forma nativa).
- Razonamiento de recall y recuperacion de informacion en contexto, segun los prompts de evaluacion usados por el autor (problemas de recall y aperturas de articulos de Wikipedia).
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues limitadas a ingles y japones.
- Capacidad especial: no se declara modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre arquitecturas modificadas de llama.cpp: el modelo permite estudiar el comportamiento de una arquitectura no estandar (`mistral-mosaic`) y comparar su salida con la de modelos Mistral convencionales, usando los binarios parcheados del repositorio del autor.
- Evaluacion de cuantizacion: las metricas publicadas (perdida por token, coincidencia top-1, diferencia de log-probabilidad) permiten usar el modelo como caso de estudio para medir el impacto de Q8_0, Q6_K, Q4_K_M y Q3_K_M en tareas de generacion, comparando la salida GGUF con la del modelo bf16.
- Generacion de texto en japones e ingles en entornos de investigacion: continuacion de articulos, redaccion asistida o generacion de borradores donde no se requiere seguir instrucciones estrictas, aprovechando el soporte bilingue declarado.
- Prototipado local en GPU de consumo: con Q4_K_M (18,7 GB) el modelo cabe completo en una GPU de 32 GB como la RTX 5090 y alcanza 54,1 tokens/s, lo que permite experimentar localmente sin infraestructura de datacenter.
- Pruebas de regresion de llama.cpp: util para validar el parche `mistral-mosaic` y detectar roturas en `llama-server` (el autor menciona la correccion de un fallo en peticiones que comparten solo parte del prompt anterior en la release mosaic-b2).
- Benchmarking de hardware: las velocidades publicadas por cuantizacion (Q3_K_M 58,6 tokens/s, Q4_K_M 54,1 tokens/s, Q6_K 9,9 tokens/s, Q8_0 2,7 tokens/s en RTX 5090) sirven como referencia para comparar el rendimiento de distintas GPU con llama.cpp.
- Generacion de corpus sinteticos bilingues: al ser un modelo base, puede emplearse para producir texto de continuacion a gran escala en ingles y japones con fines de aumento de datos, siempre con revision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion y velocidad de inferencia:

| Metrica | Q8_0 | Q6_K | Q4_K_M | Q3_K_M |
|---|---|---|---|---|
| Tamano del fichero | 33,1 GB | 25,6 GB | 18,7 GB | 14,8 GB |
| Perdida por token (cambio vs bf16, base 1,8243) | +0,0004 | +0,0011 | +0,0127 | +0,0482 |
| Coincidencia top-1 con bf16 (20 prompts) | 99,1% | 98,1% | 95,9% | 92,8% |
| Maxima diferencia de log-probabilidad | 0,103 | 0,184 | 0,456 | 1,931 |
| Velocidad en RTX 5090 (tokens/s) | 2,7 (28 de 40 capas en GPU) | 9,9 (36 de 40 capas en GPU) | 54,1 (todas en GPU) | 58,6 (todas en GPU) |

Referencia adicional del autor: el modelo en 4 bits con bitsandbytes (18,3 GB en GPU) cambia la perdida en +0,0417 y el de 8 bits (33,2 GB) en +0,0090, ambos peores que Q4_K_M y Q8_0 respectivamente en la misma metrica. Las variantes IQ2_M e IQ3_M, no publicadas, cambiaron la perdida en +0,4264 y +0,0583.

## Requisitos de hardware

- VRAM estimada: Q3_K_M 14,8 GB, Q4_K_M 18,7 GB, Q6_K 25,6 GB, Q8_0 33,1 GB (tamano del fichero; se necesita margen adicional para contexto y cache KV).
- GPU recomendadas: RTX 5090 (32 GB) permite ejecutar Q4_K_M y Q3_K_M con todas las capas en GPU; Q6_K y Q8_0 no caben completos y descargan capas a CPU. Para Q8_0 completo se requiere una GPU de mas de 33 GB (por ejemplo A100 40 GB o H100).
- Cabe en GPU de consumo: si, Q4_K_M y Q3_K_M en una RTX 5090 de 32 GB; el autor probo tambien el arranque en Windows con CUDA 13.5 (53,7 tokens/s) y en WSL con CUDA 12.8 (30,3 tokens/s).
- Opciones de despliegue: exclusivamente llama.cpp con el parche `mistral-mosaic` (binarios precompilados para Windows CUDA 13.5, CUDA 12.4, CPU x64, y Linux CUDA 12.8 y CPU x64). El llama.cpp upstream no puede cargar estos ficheros. No hay soporte declarado para vLLM, TGI u Ollama.
- Latencia y throughput: 54,1 tokens/s con Q4_K_M y 58,6 tokens/s con Q3_K_M en RTX 5090 con todas las capas en GPU; 9,9 tokens/s con Q6_K y 2,7 tokens/s con Q8_0 al descargar capas a CPU. Contexto por defecto de 4.096 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparacion de rendimiento con alternativas. Comparativa estructural:

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| MistralMosaic-24B-v2-GGUF | 31,1 B | 4.096 (por defecto) | Apache 2.0 | GGUF con llama.cpp parcheado |
| MistralMosaic-24B-v2 (bf16) | 31,1 B | no disponible | Apache 2.0 | safetensors (referencia del autor) |
| MistralMosaic-24B-v2-4bit (bitsandbytes) | 31,1 B | no disponible | Apache 2.0 | 4 bits, 18,3 GB en GPU |
| MistralMosaic-24B-Instruct-GGUF | no disponible | no disponible | Apache 2.0 | GGUF, modelo de chat del mismo autor |

## Limitaciones y advertencias

- Es un modelo base: en la pagina de chat continuara el texto en lugar de seguir instrucciones. Para uso conversacional el autor remite a MistralMosaic-24B-Instruct.
- No es compatible con llama.cpp upstream: requiere los binarios parcheados del repositorio Eureka-COM/llama.cpp-mosaic. Esto limita la portabilidad y el soporte de herramientas del ecosistema.
- Contexto por defecto de solo 4.096 tokens, insuficiente para tareas de contexto largo; puede ajustarse con `MOSAIC_CTX`, pero no se documenta la longitud maxima soportada.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion inherente a un modelo base de generacion de texto, sin filtros de seguridad declarados.
- La cuantizacion Q3_K_M degrada notablemente la fidelidad (perdida +0,0482, coincidencia top-1 del 92,8%, diferencia de log-probabilidad de hasta 1,931); para produccion sensible a la precision se recomienda Q6_K o superior.
- Q6_K y Q8_0 no caben completos en una GPU de 32 GB y descargan capas a CPU, con caidas severas de velocidad (9,9 y 2,7 tokens/s).
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork de llama.cpp y la ausencia de benchmarks estandar desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-GGUF
- Modelo base: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2
- Version 4 bits (bitsandbytes): https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-4bit
- Version Instruct GGUF: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct-GGUF
- Fork de llama.cpp con el parche: https://github.com/Eureka-COM/llama.cpp-mosaic
- Binarios precompilados (Releases): https://github.com/Eureka-COM/llama.cpp-mosaic/releases
- README en japones: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-GGUF/blob/main/README_ja.md
