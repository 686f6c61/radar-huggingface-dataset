# barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-33B-A3B-Pruned-Uncensored-GGUF es una cuantizacion GGUF de un modelo Qwen4-35B-A3B al que se le han eliminado 26 de sus 256 expertos enrutados por capa (un 10,2 % menos), reduciendo el total a 32.540.702.592 parametros, y al que ademas se le ha aplicado una LoRA de eliminacion de rechazos (abliteration) del modelo AtomicChat/Qwen4-35B-A3B-Uncensored. Lo publica el usuario barozp en Hugging Face bajo licencia Apache 2.0, pensado para ejecutarse con llama.cpp en GPUs de consumo.

El modelo es de tipo MoE (mixture of experts) con 3B de parametros activos, heredado de la arquitectura Qwen4-35B-A3B, y esta orientado exclusivamente a generacion de texto. La poda de expertos y la abliteration buscan dos objetivos: reducir el peso del modelo para que quepa en tarjetas de 12-16 GB y eliminar los rechazos ante peticiones que el modelo original declinaria.

Es relevante ahora porque ofrece una via para ejecutar un MoE de ~33B en hardware modesto con cuantizaciones muy agresivas (IQ1_M a IQ2_S) y un componente opcional de n-gramas (engram) que se mapea en memoria desde disco sin consumir VRAM, una tecnica poco habitual en el ecosistema GGUF. La model card advierte explicitamente de que algunos niveles no alcanzaron el umbral de calidad predefinido por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) heredada de Qwen4-35B-A3B, con poda de 26 de 256 expertos enrutados por capa |
| Parametros totales | 32.540.702.592 (~32,54 B) |
| Parametros activos | ~3 B (denominacion A3B del modelo base) |
| Longitud de contexto | 16k y 32k verificados en las mediciones de VRAM de la model card; no se especifica el maximo nativo |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (backbone); engram en IQ4_NL y Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 62,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos en el que cada capa enruta los tokens hacia un subconjunto de expertos. En esta version se conservan 230 de los 256 expertos enrutados por capa, lo que elimina el 10,2 % de los expertos y deja el total en 32,54 B de parametros con unos 3 B activos por token. Sobre esa base podada se ha fusionado la LoRA de eliminacion de rechazos de AtomicChat/Qwen4-35B-A3B-Uncensored y se han recuantizado los tensores afectados.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es el uso de una tabla de n-gramas (engram, correspondiente a `per_layer_token_embd`) que se descarga aparte, se mapea en memoria desde disco con llama.cpp y se carga con `--ple`, de modo que no ocupa VRAM y se lee bajo demanda. Las cuantizaciones IQ1_M e IQ2_XXS/XS/S se han generado con imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones propias de un modelo de la familia Qwen4.
- Capacidad de operar con contexto de 16k y 32k tokens segun las mediciones publicadas.
- Componente de n-gramas (engram) opcional para mejorar la prediccion sin coste de VRAM.
- Respuestas sin rechazo ante peticiones que el modelo original declinaria (abliteration).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible; el autor indica que es un modelo solo de lenguaje.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizacion IQ2_XXS cabe en una GPU de 12 GB a 16k de contexto, lo que permite desplegar un MoE de ~33B en un equipo de sobremesa para pruebas de dialogo multi-turno.
- Investigacion sobre abliteration y seguridad: util para estudiar como cambia la tasa de rechazo tras fusionar una LoRA de eliminacion de rechazos y comparar con el modelo estandar del mismo autor.
- Evaluacion de poda de expertos: sirve para medir el impacto de eliminar el 10,2 % de los expertos en tareas de razonamiento, comparando con los repositorios hermanos de 29B, 31B y 33B sin podar.
- Generacion de texto en entornos con VRAM limitada: el engram mapeado desde disco permite anadir capacidad predictiva sin consumir memoria de GPU, util en portatiles con GPU de 12-16 GB.
- Despliegue en pipelines de llama.cpp: al ser GGUF compatible con llama.cpp, se integra en flujos de inferencia locales mediante la CLI o el servidor de llama.cpp.
- Experimentacion con contenido sensible en entornos controlados: al no tener filtro de seguridad propio, encaja en laboratorios de red teaming que aplican sus propias salvaguardas, nunca en servicios expuestos a terceros.

## Benchmarks y rendimiento

La model card no publica resultados absolutos de MMLU, HumanEval o GSM8K. Solo aporta referencias relativas a un umbral interno de MMLU-Pro y a conteos de rechazo:

| Metrica | Resultado |
|---|---|
| MMLU-Pro (29B IQ1_M) | −2,13 pts frente al estandar (no alcanza el umbral del autor) |
| MMLU-Pro (33B IQ1_M) | −1,73 pts frente al estandar (no alcanza el umbral del autor) |
| Rechazos ante 100 prompts daninos (33B IQ2_S) | 7 de 100 (regla del autor: ≤ 5) |
| VRAM pico IQ2_XXS (16k, KV q8_0) | 10.818 MiB |
| VRAM pico IQ2_XS (16k, KV q8_0) | 11.760 MiB |
| VRAM pico IQ2_S (16k, KV q8_0) | 12.654 MiB |

No se han publicado resultados de benchmarks absolutos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (medida en Colab CUDA, contexto 16k con KV q8_0): IQ1_M 9.904 MiB; IQ2_XXS 10.818 MiB; IQ2_XS 11.760 MiB; IQ2_S 12.654 MiB.
- GPU recomendadas por nivel: IQ1_M e IQ2_XXS caben en 12 GB; IQ2_XS e IQ2_S caben en 16 GB. La model card no cita modelos concretos de GPU (A100, H100, RTX 4090), solo capacidad de VRAM.
- Cabe en GPU de consumo de 12 GB y 16 GB con las cuantizaciones indicadas; no se confirma su encaje en tarjetas de 8 GB.
- El engram (IQ4_NL 11,52 GB o Q2_0 5,77 GB) no consume VRAM: se mapea desde disco y se lee bajo demanda.
- Opciones de despliegue: llama.cpp (libreria declarada), cargando el engram con `--ple`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-33B-A3B-Pruned-Uncensored (este) | 32,54 B (3 B activos) | 16k/32k verificados | Apache 2.0 | Poda de 26 expertos + abliteration + engram |
| barozp/Qwen4-33B-A3B-Pruned-GGUF (estandar) | ~32,5 B | 16k/32k | Apache 2.0 | Misma poda sin abliteration |
| barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF | ~29 B | 16k/32k | Apache 2.0 | Version menor para 10 GB; MMLU-Pro −2,13 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35 B | no disponible | Apache 2.0 | Modelo base sin poda del que deriva la LoRA |
| unsloth/Qwen4-35B-A3B-GGUF | 35 B | no disponible | Apache 2.0 | Cuantizaciones estandar del modelo original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin filtro de seguridad: responde a peticiones daninas, ilegales o peligrosas que el original rechazaria. El autor responsabiliza al usuario y desaconseja exponerlo a terceros sin salvaguardas propias.
- Algunos niveles no cumplen el criterio de calidad del autor: 29B IQ1_M y 33B IQ1_M quedan por debajo del umbral de MMLU-Pro; 33B IQ2_S rechaza 7 de 100 prompts daninos frente a la regla de ≤ 5.
- Las mediciones de VRAM se hicieron en Colab CUDA, no en las tarjetas reales; el margen asumido es de 768 MiB para sistema operativo y escritorio.
- La poda de expertos puede degradar el rendimiento en dominios poco representados; no hay evaluacion por dominio publicada.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue equilibrado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion de factualidad publicada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtro de seguridad traslada al desplegador toda la responsabilidad legal y etica.
- El engram debe descargarse aparte y cargarse con `--ple`; sin el, el modelo funciona pero pierde esa componente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Repositorio estandar 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Repositorio estandar 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Repositorio estandar 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repositorio uncensored 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Repositorio uncensored 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo uncensored de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
