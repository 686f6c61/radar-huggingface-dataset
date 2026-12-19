# detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-UD-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Hermes-Concise (UD-Q4_K_M-GGUF) es una cuantizacion GGUF en 4 bits del modelo Qwen4-35B-A3B de Qwen, con el LoRA Pi-Hermes-Concise de dymoo ya fusionado en los pesos. Lo publica el usuario detectivevoke y esta pensado para ejecucion local con llama.cpp. La variante documentada como v4 incorpora dos rondas adicionales de DPO orientadas a reducir el numero de tokens de razonamiento sin degradar la precision en codigo y matematicas.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B), lo que permite inferencia rapida en hardware de consumo. Una particularidad destacable de la arquitectura es la presencia de una tabla de n-gramas por capa ("engram table") almacenada en un archivo GGUF independiente, que puede mantenerse en RAM del sistema mientras los pesos del modelo residen en VRAM.

La relevancia practica de esta ficha radica en que el autor publica mediciones reproducibles de tokens generados y precision en HumanEval y GSM8K entre versiones (base, v1, v3 y v4), lo que permite evaluar el compromiso entre verbosidad del razonamiento y exactitud. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de n-gramas por capa (engram) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_M, UD-Q6_K, Q8_0, BF16; tabla engram en IQ4_NL, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo incluye tambien safetensors según tags |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y ~3B activos. Incluye una tabla "engram" de n-gramas por capa, almacenada en un archivo GGUF separado, que el autor recomienda mantener en RAM del sistema (`-ot per_layer_token_embd=CPU`) para no consumir VRAM. La tabla se ofrece en tres precisiones: IQ4_NL (11,5 GB, error 0,0758 frente a BF16), Q8_0 (21,8 GB, error 0,0053) y BF16 (41,0 GB, error 0).

Sobre el modelo base se aplica el LoRA Pi-Hermes-Concise de dymoo, orientado a agentes, uso de herramientas y codigo. La version v4 anade dos rondas de DPO con el objetivo de reducir el pensamiento generado manteniendo la respuesta. Segun el autor, en HumanEval v4 genera un 28 % menos de tokens que v3 con precision practicamente identica (94,5 % frente a 96,3 %, diferencia dentro del ruido), y en un conjunto mixto no visto (tool calls, LeetCode, matematicas) reduce tokens un 37 % mejorando ligeramente el acierto (210 frente a 206). Las mediciones se realizaron en una A100 con `reasoning_effort: high` y temperatura 0, una sola ejecucion por prueba.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), controlable mediante `reasoning_effort`.
- Generacion de codigo: evaluado en HumanEval (94,5 % pass@1 en v4, 95,1 % en v3) y en problemas LeetCode medium/hard no vistos.
- Matematicas: GSM8K (98,0 % en v4, 98,8 % en v3) y problemas de nivel MATH 3-5.
- Tool calling / function calling: el LoRA esta afinado para uso de herramientas; el conjunto de prueba no visto de 190 tool calls mantiene 161 aciertos en v3 y v4.
- Soporte de agentes y razonamiento multi-paso, con reduccion significativa de tokens generados respecto al modelo base.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la model card).
- Modo de razonamiento conciso: la variante v4 reduce un 28 % los tokens en HumanEval y un 18 % en el conjunto de tool calls frente a v3.

## Casos de uso

- Agentes locales con tool calling: el modelo esta afinado especificamente para invocar herramientas y mantener precision en llamadas (161/190 en el conjunto no visto), por lo que es adecuado para asistentes que ejecutan funciones en local con llama.cpp y `--jinja`.
- Generacion de codigo asistida en estaciones de trabajo: con 23,7 GB de pesos Q4 y velocidades de 74-85 tok/s en dos RTX 5060 Ti 16 GB, puede integrarse en editores o pipelines de revision de codigo sin depender de la nube.
- Resolucion de problemas matematicos paso a paso: GSM8K al 98 % con modo de razonamiento, util para tutoria o verificacion de calculos donde se requiere justificacion.
- Despliegue en hardware de consumo con cuantizaciones bajas: las variantes Q1 (10,8 GB) y Q2 (16,2 GB) permiten ejecutar el modelo en GPUs de 16 GB o menos manteniendo 4/4 en la prueba rapida del autor.
- Investigacion sobre eficiencia de razonamiento: las mediciones comparativas entre base, v1, v3 y v4 (tokens generados y precision) sirven para estudiar el compromiso entre verbosidad y exactitud en modelos con modo de pensamiento.
- Automatizacion de tareas con contexto de sistema limitado: la reduccion del 37 % de tokens en el conjunto mixto no visto disminuye coste y latencia en flujos agenticos con presupuesto de tokens acotado.
- Experimentacion con LoRA fusionados: al estar el LoRA ya fusionado en los pesos, se puede comparar el efecto del ajuste sin necesidad de cargar adaptadores por separado.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q4 UD-Q4_K_M, `reasoning_effort: high`, temperatura 0, una ejecucion; v4 medido en A100 aplicando el LoRA sobre el Q4 de v3):

| Benchmark | Base | v1 | v3 | v4 |
|---|---:|---:|---:|---:|
| HumanEval pass@1 (164) | 157 (95,7 %) | 155 (94,5 %) | 156 (95,1 %) | 155 (94,5 %) |
| HumanEval tokens generados | 115.846 | 64.535 (−44 %) | 85.614 (−26 %) | 55.760 (−28 % vs v3) |
| HumanEval mediana tokens/respuesta | 386 | 203 | 305 | 260 |
| GSM8K accuracy (primeros 250) | 248 (99,2 %) | 242 (96,8 %) | 247 (98,8 %) | 245 (98,0 %) |
| GSM8K tokens generados | 71.589 | 56.455 (−21 %) | 64.578 (−10 %) | 61.833 (−3 % vs v3) |
| GSM8K mediana tokens/respuesta | 241 | 198 | 224 | no disponible |
| Conjunto mixto no visto (260) | no disponible | no disponible | 206 | 210 |
| Tokens conjunto mixto | no disponible | no disponible | 188.252 | 118.898 (−37 %) |
| Tool calls no vistos (190) | no disponible | no disponible | 161 | 161 |
| Tokens tool calls no vistos | no disponible | no disponible | 27.110 | 22.234 (−18 %) |

El autor advierte que las diferencias de 1-3 preguntas en HumanEval y GSM8K estan dentro del ruido y que los totales de tokens en HumanEval se ven afectados por unas pocas respuestas muy largas, por lo que las medianas son la referencia mas fiable.

## Requisitos de hardware

- VRAM estimada: los pesos del modelo deben caber en VRAM y la tabla engram puede residir en RAM del sistema. Tamanos de pesos por cuantizacion: Q1 10,8 GB, Q2 16,2 GB, Q3 19,4 GB, Q4 23,7 GB, Q6 29,2 GB, Q8 38,2 GB, BF16 71,9 GB. La tabla engram ocupa 11,5 GB (IQ4_NL), 21,8 GB (Q8_0) o 41,0 GB (BF16) en RAM.
- Descarga total por cuantizacion (modelo + engram): Q1 22,3 GB, Q2 27,7 GB, Q3 30,9 GB, Q4 35,2 GB, Q6 50,9 GB, Q8 60,0 GB, BF16 112,8 GB.
- GPU recomendadas: el autor midio con dos RTX 5060 Ti 16 GB (32 GB de VRAM totales). Q8 y BF16 no caben en 32 GB de VRAM y parte de su inferencia se ejecuta desde RAM del sistema. No se proporcionan datos para A100, H100 u otras GPUs, salvo que las mediciones de v4 se hicieron en una A100.
- Cabe en GPU de consumo: Q1, Q2, Q3 y Q4 caben en configuraciones de 16-32 GB de VRAM; Q1 y Q2 son las unicas compatibles con una unica GPU de 16 GB.
- Despliegue: llama.cpp (`llama-server`), con `-ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Velocidad medida (dos RTX 5060 Ti 16 GB, tabla engram IQ4_NL en RAM): Q1 87-99 tok/s, Q2 66-82 tok/s, Q3 65-90 tok/s, Q4 74-85 tok/s, Q6 60-85 tok/s, Q8 8-22 tok/s, BF16 1-3 tok/s. Son valores minimos y maximos de cuatro respuestas de prueba, no un benchmark formal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Hermes-Concise v4 (Q4) | 35B totales / ~3B activos | no disponible | HumanEval 94,5 %, GSM8K 98,0 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B base (Q4) | 35B totales / ~3B activos | no disponible | HumanEval 95,7 %, GSM8K 99,2 % | Apache 2.0 | GGUF en Hugging Face (Unsloth) |
| Pi-Hermes-Concise v3 (Q4) | 35B totales / ~3B activos | no disponible | HumanEval 95,1 %, GSM8K 98,8 % | Apache 2.0 | GGUF en Hugging Face |
| Pi-Hermes-Concise LoRA (dymoo) | adaptador sobre Qwen4-35B-A3B | no disponible | no disponible | no disponible | LoRA en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan evaluaciones especificas; el autor advierte que, como en cualquier modelo de razonamiento, las respuestas pueden alargarse ocasionalmente y recomienda fijar `max_tokens` en flujos agenticos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan declarados en la model card.
- Longitud de contexto: no disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, pero se recomienda verificar las condiciones de los modelos base y del LoRA original.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; los tamanos de pesos y requisitos de VRAM se derivan de las tablas publicadas por el autor, no del recuento de parametros.
- Las mediciones de v4 se realizaron en una A100 aplicando el LoRA sobre el Q4 de v3, por lo que pueden diferir ligeramente de los pesos GGUF finales.
- La prueba rapida (4/4) que el autor publica para cada cuantizacion no es un benchmark, solo una comprobacion de funcionamiento.
- El modelo requiere la tabla engram en un archivo separado; omitirla o no configurar `-ot per_layer_token_embd=CPU` puede consumir VRAM adicional o degradar la calidad.
- El tamano del repositorio (591,1 GB) incluye todas las cuantizaciones y versiones; descargar solo la carpeta de la cuantizacion deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-UD-Q4_K_M-GGUF
- Repositorio principal de GGUF (tags v3/v1): https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF
- LoRA original de dymoo: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
