# anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-16GB-GGUF es una distribucion GGUF derivada del modelo Mixture-of-Experts Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha. El autor parte del archivo Q4_K_M sin censura de OpenUncensored y aplica una poda de expertos mediante la tecnica REAP: conserva 128 de los 256 expertos por capa (el 50 %), de modo que el archivo del modelo baja de 20,4 GB a 11,3 GB y la memoria de GPU necesaria para un contexto de 32K pasa de 21,0 GB a 11,9 GB. Esto permite ejecutar un modelo MoE de gran tamano en tarjetas graficas de 16 GB.

La innovacion principal no es el modelo base, sino la combinacion de tres tecnicas: la poda de expertos por puntuacion REAP calculada sobre 3,10 millones de tokens, la separacion de la tabla n-gram (PLE) del modelo en un archivo independiente que se mantiene en disco mediante mmap y la conservacion byte a byte de los pesos cuantizados originales, sin recuantizar. El resultado es un modelo que mantiene el comportamiento del original en conversaciones normales (divergencia KL media de 0,061 frente a 0,202 que introduce la poda) a costa de un mayor riesgo de degeneracion en respuestas muy largas.

El modelo esta pensado para desarrolladores que necesitan un LLM sin restricciones de contenido y con requisitos de hardware modestos, y declara licencia Apache 2.0. Su relevancia practica esta en demostrar que la poda de expertos permite reducir a la mitad el peso de un MoE sin perdida apreciable de calidad conversacional, aunque el precio es una mayor fragilidad en generaciones de 8.000 tokens o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla n-gram PLE, poda REAP al 50 % de expertos |
| Parametros totales | 18.920.993.920 (dato de safetensors del modelo base); el archivo GGUF podado conserva 128 de 256 expertos por capa |
| Parametros activos | 8 expertos por token de los 128 restantes por capa (configuracion original: 8 de 256) |
| Longitud de contexto | 32K verificado en la configuracion de ejemplo; 128K medido en memoria (13,5 GB de GPU) |
| Tipos de cuantizacion | Q4_K_M para el modelo; Q5_0 para la tabla n-gram; cache de contexto q8_0 (claves y valores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tabla n-gram en archivo GGUF separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 subredes (expertos) por capa, de las que se activan 8 por token. Incluye un mecanismo PLE (tabla n-gram de consulta) que en este build se ha extraido a un archivo GGUF independiente de 13,1 GB. El archivo del modelo, de 11,3 GB, contiene unicamente los pesos de los expertos conservados y se carga en la GPU; la tabla permanece en disco y se lee mediante mmap con `-lm mmap -lzm on`, de modo que solo ocupa RAM del proceso (0,8 GB) mas la cache de ficheros del sistema operativo.

La seleccion de expertos se realizo con la puntuacion REAP: para cada experto se calcula, sobre los tokens en que fue elegido, la probabilidad asignada por el modelo multiplicada por el tamano de su salida, promediada sobre 3,10 millones de tokens de codigo, chat general, conversaciones de agente de codigo y function calling ejecutados a traves del modelo original. Se conservan los mismos 128 expertos por capa que en el build de 16 GB del modelo original de anik-jha. No hay recuantizacion: cada peso restante es una copia byte a byte del archivo Q4_K_M de OpenUncensored, y la edicion de eliminacion de censura (abliteration) no reordena expertos, por lo que la poda se aplica directamente sobre el archivo sin censura. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con razonamiento previo a la respuesta (modo thinking activado por defecto en Qwen4).
- Razonamiento y respuesta a prompts de codigo: el autor verifico que responde correctamente a un prompt de programacion en Python tras razonar.
- Function calling y conversaciones de agente de codigo, presentes en el dataset usado para el calculo de la puntuacion REAP.
- Generacion sin censura: no rechaza peticiones daninas segun las pruebas del autor (0 rechazos en 64 y en 200 peticiones de AdvBench).
- Contexto largo: 32K tokens verificado en la configuracion de ejemplo y 128K medido en consumo de memoria (13,5 GB de GPU).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como responde un LLM sin censura a peticiones de AdvBench en un entorno controlado, con un coste de hardware de 16 GB de VRAM y trazabilidad completa en `eval/provenance.json`.
- Despliegue en estaciones de trabajo con GPU de consumo: con 11,9 GB de memoria de GPU a 32K de contexto, cabe en tarjetas de 16 GB como la RTX 4080 o la RTX 4090, lo que facilita prototipos locales de asistentes conversacionales sin infraestructura de servidor.
- Generacion de codigo asistida en local: el modelo conserva los expertos seleccionados sobre conversaciones de agente de codigo y function calling, por lo que puede integrarse en flujos de autocompletado o revision de parches ejecutados en llama.cpp sin enviar codigo a la nube.
- Experimentacion con tecnicas de poda de expertos: el repositorio incluye `selections/` con los expertos exactos conservados por capa y el hash del archivo fuente, lo que permite reproducir el proceso REAP y comparar el efecto de distintas tasas de poda.
- Chat de rol o narrativa sin restricciones de contenido: el modelo mantiene conversaciones multi-turno con contexto de 32K, adecuado para sesiones largas de escritura creativa donde el filtrado del modelo base resulta limitante.
- Evaluacion comparativa de calidad tras poda: el autor publica la divergencia KL media (0,061) frente al modelo sin podar en 102 conversaciones, util como referencia para medir la degradacion de otros builds podados con la misma metodologia.
- Servicio de inferencia ligero con llama-server: el comando de ejemplo usa `-ngl 99`, cache de contexto en q8_0 y `--parallel 1`, configuracion orientada a un unico usuario con latencia aceptable en una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que las puntuaciones de codigo estan "siendo medidas" y que se anadiran a la model card. Los unicos datos cuantitativos publicados son los siguientes:

| Metrica | OpenUncensored Q4_K_M (sin podar) | Este build (REAP50) |
|---|---|---|
| Tamano del archivo del modelo | 20,4 GB | 11,3 GB |
| Tabla n-gram | 13,1 GB (en el mismo archivo) | 13,1 GB (archivo aparte, en disco) |
| Memoria de GPU a 32K de contexto | 21,0 GB | 11,9 GB |
| Memoria de GPU a 128K de contexto | 22,6 GB | 13,5 GB |
| Rechazos en 64 peticiones daninas | 0 | 0 |
| Rechazos en 200 peticiones daninas | no medido | 0 (3 respuestas marcadas por frase, ninguna rechaza) |
| Respuestas largas con caracteres ilegibles | 0 de 64 | 2 de 64; 3 de 200 |
| Divergencia KL media en 102 conversaciones | referencia (0,202 por la poda) | 0,061 |

## Requisitos de hardware

- VRAM estimada: 11,9 GB de GPU con contexto de 32K y cache q8_0; 13,5 GB con contexto de 128K.
- RAM del proceso: 0,8 GB para llama-server, mas la cache de ficheros del sistema operativo con las filas de la tabla n-gram leidas.
- GPU recomendadas: RTX 4080 (16 GB), RTX 4090 (24 GB), RTX 5080/5090, A100 y H100. Cabe en cualquier GPU consumer con 16 GB o mas de VRAM.
- Almacenamiento: el repositorio completo ocupa 51,1 GB; el archivo del modelo son 11,3 GB y la tabla n-gram 13,1 GB.
- Opciones de despliegue: llama.cpp (obligatorio, commit `a274a3948` o posterior con soporte Qwen4, PR #33626), llama-server con `--jinja`. No se mencionan otros motores como vLLM, TGI u Ollama, y la dependencia de `--ple` y del formato de tabla separada sugiere que solo llama.cpp lo soporta.
- Latencia y throughput: no disponibles. La configuracion de ejemplo usa `--parallel 1` y `-ngl 99`, orientada a un unico usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B Uncensored REAP50) | 18,9B totales, 8 expertos activos de 128 por capa | 32K verificado, 128K medido | 11,9 GB a 32K | Apache 2.0 | Sin censura, requiere llama.cpp con soporte PLE |
| OpenUncensored Qwen4-35B-A3B-Uncensored-GGUF (Q4_K_M) | 18,9B totales, 8 expertos activos de 256 por capa | 32K | 21,0 GB a 32K | Apache 2.0 | Sin poda, sin censura, tabla n-gram integrada |
| anik-jha Qwen4-35B-A3B-16GB-GGUF | 18,9B totales, 8 expertos activos de 128 por capa | 32K | no disponible | Apache 2.0 | Mismo esquema de poda sobre el modelo original con censura; rechazo 62 de 64 peticiones daninas |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos tres builds entre si ni con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo no rechaza peticiones daninas: el autor confirma 0 rechazos en 264 peticiones de AdvBench. Puede generar contenido que cause dano real; la responsabilidad de uso recae en el desplegador.
- Degeneracion en respuestas muy largas: 3 de 200 respuestas que alcanzaron el limite de 8.192 tokens terminaron en caracteres repetidos ilegibles, frente a 0 de 64 en el archivo sin podar, lo que apunta a la poda como causa probable. Ninguna respuesta que termino por si sola mostro este problema.
- La deteccion de rechazos se basa en coincidencia de frases en los primeros 300 caracteres, lo que puede infravalorar el numero real de rechazos educados que no usan esas frases.
- Dependencia estricta de llama.cpp: sin el flag `--ple` y el archivo de tabla n-gram el modelo no arranca, y se requiere una version con el PR #33626 (commit `a274a3948` o posterior). Otros motores de inferencia no estan soportados segun la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- La puntuacion REAP se calculo sobre un dataset concreto (codigo, chat, agente de codigo y function calling); el rendimiento en dominios alejados de esa distribucion puede degradarse mas de lo que indica la divergencia KL de 0,061.
- Las puntuaciones de codigo no estan publicadas, por lo que no se puede verificar la calidad en programacion mas alla de la comprobacion cualitativa del autor.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede infringir normativas locales o las politicas de las plataformas donde se publique.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build sin censura de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Build de 16 GB del modelo original de anik-jha: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Qwen4 en llama.cpp: PR #33626 (merged 2026-12-03)
