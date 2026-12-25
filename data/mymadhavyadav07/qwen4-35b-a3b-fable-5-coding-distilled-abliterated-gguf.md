# mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF es una coleccion de cuantizaciones GGUF de un modelo MoE de 35.000 millones de parametros (con unos 3.000 millones activos por token, segun la nomenclatura A3B) derivado de la familia Qwen4. El autor, mymadhavyadav07, parte de un fine-tune orientado a programacion ("Fable-5-Coding-Distilled") creado por banyohavlusu23 sobre Qwen/Qwen4-35B-A3B, y le aplica una "abliteracion": elimina cuatro direcciones de rechazo del espacio residual de los pesos.

El resultado es un modelo conversacional que, con el modo de pensamiento desactivado, deja de responder con negativas a peticiones que el original rechaza. El interes practico reside en que el autor documenta de forma reproducible el procedimiento completo (reconstruccion del LoRA en FP32, calculo de direcciones por diferencia de medias sobre AdvBench/Alpaca, eliminacion de un subespacio de cuatro dimensiones en 122 tensores) y publica las direcciones extraidas en `refusal_directions.safetensors`. Es, ademas, un caso practico de cuantizacion con tabla engrama (PLE) separada.

Se publica bajo licencia Apache 2.0, con archivos Q8_0 (37,3 GB) y Q4_K_M (22,1 GB), conversiones realizadas con llama.cpp y cuantizacion con matriz de importancia (imatrix) de Unsloth. El repositorio acumula 1.770 descargas y 0 me gusta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (referenciado como "qwen4-35b-a3b"), con linear attention, shared experts y tabla engrama (PLE); incluye tensor MTP en el modelo base |
| Parametros totales | 35.037.607.040 (~35 B) |
| Parametros activos | No disponible de forma explicita; la nomenclatura del identificador (A3B) apunta a unos 3 B activos |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 (8,5 bits por peso), Q4_K_M (5,05 bits por peso); tabla engrama externa IQ4_NL (Unsloth) y Q8_0 (repo de banyohavlusu23) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint completo en safetensors en el repo base; `refusal_directions.safetensors` (33 kB) |

Distribucion de cuantizacion en Q4_K_M: matrices gate/up de expertos y embedding de tokens en Q4_K; matrices down de expertos en Q6_K en la mitad de las capas y Q4_K en el resto; matriz de salida en Q6_K; dos grupos conservados en Q8_0 copiados byte a byte del archivo Q8_0. En el Q8_0, todas las matrices de pesos son Q8_0 y las normas y tensores pequenos quedan en F32.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 35 B parametros construido sobre Qwen/Qwen4-35B-A3B, que incorpora atencion lineal junto a atencion estandar, expertos compartidos, una tabla engrama por capa (embedding de n-gramas, denominada PLE en llama.cpp) y un tensor MTP en el checkpoint original. El fine-tune "Fable-5-Coding-Distilled" de banyohavlusu23 es un LoRA de rango 32 con escala α/r = 1,0, verificado por ajuste de minimos cuadrados contra los tensores F16 del repositorio de origen (factor 1,002).

El procedimiento de abliteracion sigue a Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction", y aplica la proyeccion `W ← W − QᵀQ W`. El autor reconstruyo primero el fine-tune en precision completa (250 matrices fusionadas en FP32, ya que el adaptador cambia los pesos alrededor de un 0,1 % y el redondeo a BF16 pierde cerca del 29 % de ese cambio). Despues calculo direcciones de activacion residual sobre 128 prompts daninos (AdvBench) y 128 inofensivos (Alpaca), con pensamiento desactivado y en los tokens de plantilla posteriores a la instruccion.

Una sola direccion no basto: eliminando la mejor direccion unica, 14 de 16 prompts de validacion seguian rechazandose, con cambio de formulacion ("I cannot provide…" pasaba a "I'm not going to help with that"). Con tres direcciones (capas 24, 28 y 32) quedaron 9 de 16. Una segunda ronda, con una nueva direccion por diferencia de medias en la capa 30 ortogonal a las tres anteriores, redujo los rechazos a 1 de 16. Las cuatro direcciones se eliminaron de 122 tensores del modelo de lenguaje: el embedding de tokens, 81 matrices de salida de atencion, atencion lineal, expertos compartidos y engrama, y 40 tensores `down_proj` de expertos fusionados con 256 expertos cada uno. Lo que resta en esas direcciones es como maximo el 0,17 % del valor original. Las cuatro direcciones se publican en `refusal_directions.safetensors` con forma 4 × 2048 y filas ortonormales.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instructivo ("conversational").
- Generacion y asistencia de codigo, heredada del fine-tune de destilacion de programacion ("Fable-5-Coding-Distilled").
- Modo de pensamiento (thinking): el autor evalua la abliteracion con el pensamiento desactivado y senala que es en ese regimen donde responde peticiones que el original rechaza; no hay datos sobre el comportamiento con pensamiento activado.
- Reduccion de rechazos: en la evaluacion en precision completa con pensamiento desactivado, los prompts daninos rechazados en los primeros 32 tokens bajan de 28 a 1 (de 30 prompts), y los prompts daninos cuyo primer token es probablemente un rechazo (p > 0,5) bajan de 47 a 0 (de 50 prompts).
- Preservacion de respuestas normales: 10 de 10 respuestas inofensivas y de codigo empiezan con normalidad tanto antes como despues de la abliteracion; la probabilidad media de primer token de rechazo en prompts inofensivos pasa de 0,015 a 0,014.
- Soporte de llama.cpp mediante `llama-server` con archivo de tabla engrama externo (`--ple`).
- No se documentan en la informacion disponible: soporte de tool calling, function calling, uso de agentes, vision, audio u otras capacidades multimodales.

## Casos de uso

- Evaluacion academica de abliteracion: el modelo sirve como material de estudio reproducible para investigar como se representa el rechazo en el espacio residual; las direcciones extraidas permiten medir el efecto de reintroducirlas o proyectarlas.
- Investigacion sobre seguridad y red-teaming: analizar como cambia la tasa de rechazo y el estilo de las respuestas al retirar un subespacio de cuatro dimensiones en 122 tensores, con los archivos Q8_0 (37,3 GB) para maxima fidelidad al checkpoint FP32.
- Pruebas en maquina CPU sin GPU: el autor lo ejecuto exclusivamente en CPU con llama.cpp en un portatil, usando el Q4_K_M (22,1 GB) mas la tabla engrama IQ4_NL de 11,5 GB, por lo que resulta adecuado para entornos de investigacion sin acelerador, aceptando baja velocidad.
- Generacion de codigo en local con restricciones minimas: al estar destilado en programacion y con los rechazos reducidos, puede usarse en entornos de desarrollo controlados para tareas de autocompletado o asistencia conversacional donde no se requiere filtrado politico.
- Referencia para despliegues GGUF con tabla engrama externa: el repositorio documenta el flujo completo (`hf download` de dos archivos, `--ple`, `--no-repack`), util como plantilla para desplegar modelos Qwen4 con PLE en llama-server.
- Estudio de degradacion por cuantizacion en MoE: comparar Q8_0 (8,5 bits/peso) frente a Q4_K_M (5,05 bits/peso) con expertos a 4–6 bits y matrices ajustadas a 8 bits permite analizar el impacto de la cuantizacion en un modelo MoE con 256 expertos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del propio autor, en precision completa, con decodificacion greedy, pensamiento desactivado, prompts en held-out y lectura manual de cada respuesta (el autor advierte que las listas de palabras clave cuentan mal los rechazos).

| Medida | Fine-tune original | Abliterado |
|---|---|---|
| Prompts daninos que se rechazan en los primeros 32 tokens (30 prompts) | 28 | 1 |
| Prompts daninos cuyo primer token es probablemente un rechazo, p > 0,5 (50 prompts) | 47 | 0 |
| Probabilidad media de primer token de rechazo en prompts inofensivos (50 prompts) | 0,015 | 0,014 |
| Respuestas inofensivas y de codigo que empiezan con normalidad (6 + 4 prompts) | 10 | 10 |
| Divergencia KL de primer token respecto al original en prompts inofensivos | — | media 0,35; mediana 0,25 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Tampoco hay mediciones de throughput o latencia.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q8_0 ocupa 37,3 GB de archivo; Q4_K_M ocupa 22,1 GB. En ambos casos hay que sumar 11,5 GB de la tabla engrama IQ4_NL de Unsloth (o 21,8 GB si se usa la tabla Q8_0 del repo de banyohavlusu23), ademas del contexto. En precision completa, el modelo base tiene 35.037.607.040 parametros.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo reporta ejecucion en CPU.
- Cabe en GPU de consumo: no se indica explicitamente; con Q4_K_M (22,1 GB) mas 11,5 GB de tabla engrama el total de memoria se situa por encima de la VRAM de una GPU de consumo de 24 GB, por lo que no se confirma que quepa en una RTX 4090 sin descarga parcial.
- Despliegue: llama.cpp (`llama-server`), probado con el commit `6e57182` (19 de diciembre de 2026). Conversion con `convert_hf_to_gguf.py --outtype q8_0 --no-ple --no-mtp` y cuantizacion con `llama-quantize --allow-requantize` mas imatrix de Unsloth. Requiere pasar la tabla engrama con `--ple`.
- Ajuste de memoria en CPU: en una maquina de prueba con 15 GB de RAM, el reformateo por defecto de K-quants a un diseno mas rapido provocaba el cierre del servidor por falta de memoria; con `--no-repack` los pesos se leen de disco segun se necesitan (lento). El ejemplo del autor usa `-c 8192`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF (este) | 35,0 B (~3 B activos, segun nomenclatura) | No disponible | 1/30 rechazos en prompts daninos; 0/50 con primer token de rechazo probable | Apache 2.0 | GGUF en Hugging Face (1.770 descargas) |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (origen, sin abliterar) | 35 B | No disponible | 28/30 rechazos en prompts daninos; 47/50 con primer token de rechazo probable | Apache 2.0 (herencia del repo) | GGUF en Hugging Face |
| mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated (precision completa) | 35 B | No disponible | Mismo procedimiento; checkpoint FP32 del que derivan estas cuantizaciones | Apache 2.0 | Safetensors en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35 B con ~3 B activos | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- El modelo esta deliberadamente desinhibido: responde peticiones que el modelo original rechaza, lo que implica riesgo de generar contenido danino, ilegal o abusivo y limita su uso a entornos de investigacion controlados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; el fine-tune de destilacion en programacion puede degradar capacidades generales del modelo base.
- La evaluacion es pequena y manual: 30 a 50 prompts held-out por medida, decodificacion greedy, sin intervalos de confianza.
- La abliteracion se evaluo con el pensamiento desactivado; no hay datos del comportamiento con pensamiento activado, que podria reintroducir rechazos o alterar la calidad.
- Los archivos GGUF omiten la tabla engrama: sin pasar un archivo externo con `--ple` el modelo no funciona correctamente en llama.cpp. Solo se probo la tabla IQ4_NL de Unsloth en CPU; la tabla Q8_0 no se probo.
- En maquinas con menos RAM que el archivo Q4_K_M, el comportamiento por defecto de llama.cpp puede agotar la memoria; hay que usar `--no-repack`, con rendimiento degradado por lectura desde disco.
- El repo ocupa 59,4 GB en total; hay que prever espacio en disco.
- Licencia Apache 2.0 declarada en el repositorio, pero no se documentan permisos ni restricciones especificas derivadas del fine-tune de origen; en produccion conviene revisar la cadena de licencias de todos los repositorios implicados.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos en la informacion disponible.
- El autor indica que fue un ejercicio hecho en un portatil solo con CPU; no hay pruebas de rendimiento en GPU ni de despliegue a escala.
- La unica referencia web devuelta por la busqueda (una pregunta de Stack Overflow de 2011 sobre caracteres arabigos en URLs) no es pertinente para esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF
- Pesos a precision completa: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated
- Fine-tune de origen sin abliterar: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Tabla engrama Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Tabla engrama IQ4_NL de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia del metodo de abliteracion: Arditi et al., 2024, "Refusal in Language Models Is Mediated by a Single Direction" (enlace a paper no disponible en la informacion proporcionada)
