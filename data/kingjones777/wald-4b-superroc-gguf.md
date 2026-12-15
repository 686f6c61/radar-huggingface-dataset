# kingjones777/Wald-4B-SuperRoc-GGUF

## Resumen

Wald-4B-SuperRoc-GGUF es una cuantizacion en formato GGUF del modelo base org2ai/Wald-4B, publicada por el usuario kingjones777. El archivo resultante, Wald-4B-Q4_0-ROCmFP4-FAST-imatrix.gguf, emplea el formato ROCm-FP4 y una matriz de importancia (imatrix) para comprimir los pesos a 4 bits con el objetivo de ejecutarse de forma eficiente en hardware AMD Strix Halo, concretamente el Ryzen AI Max+ 395 con 128 GB de memoria unificada y arquitectura gfx1151.

La ficha tecnica del autor indica que esta cuantizacion esta construida y probada con Super Roc, un motor de inferencia local para Strix Halo, alcanzando 3212,1 tok/s en procesamiento de prompt y 81,17 tok/s en generacion con un contexto cargado de 131 072 tokens. La perplejidad medida sobre un documento tecnico en ingles de 11 000 tokens (contexto 4096) es de 9,55, practicamente identica a la del Q4_K_M estandar del mismo modelo (9,49).

Su relevancia radica en que ofrece una via practica para ejecutar un modelo de 4,3 mil millones de parametros en equipos con GPU integrada AMD de gran capacidad de memoria, con soporte de contexto largo, modo thinking desactivable por peticion y compatibilidad con el ecosistema Lemonade y llama.cpp. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base org2ai/Wald-4B; cuantizacion GGUF) |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131 072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | Q4_0 con formato ROCm-FP4 e imatrix (archivo unico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Wald-4B-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2,51 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base org2ai/Wald-4B en la documentacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas del modelo original.

Lo que si se documenta es el proceso de cuantizacion: se parte de los pesos del modelo base y se genera un GGUF en formato ROCm-FP4 con cuantizacion Q4_0 asistida por imatrix, orientado a la arquitectura gfx1151 de AMD. El autor indica que el resultado mantiene la calidad del Q4_K_M estandar (perplejidad 9,55 frente a 9,49) y que el motor Super Roc 0.20.0 soporta decodificacion especulativa mediante un drafter, aunque en las mediciones publicadas el drafter estaba desactivado. El modelo expone un modo thinking controlable por peticion mediante chat_template_kwargs.enable_thinking.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (etiqueta conversational en el Hub).
- Razonamiento con modo thinking activable o desactivable por peticion.
- Generacion de codigo: el autor reporta 139,6 tok/s en generacion de codigo (media de dos prompts).
- Soporte de tool calling / function calling: se reportan 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Contexto largo de hasta 131 072 tokens cargados, con cache de prompt (6955 de 6979 tokens reutilizados en el segundo turno).
- Compatibilidad con endpoints estilo OpenAI mediante Super Roc serve y con Lemonade.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo con Ryzen AI Max+ 395: el modelo puede generar codigo a 139,6 tok/s y mantener contexto de hasta 131 072 tokens, lo que permite cargar repositorios completos o documentacion extensa sin salir del equipo.
- Agentes con tool calling en entornos de desarrollo: los 7/8 aciertos en llamadas a herramientas en modo required y auto lo hacen viable para pipelines de automatizacion de tareas (ejecucion de comandos, consulta de APIs, edicion de archivos) en local.
- Atencion al cliente automatizada en local: la ventana de 131 072 tokens y la cache de prompt (6955/6979 tokens reutilizados en el segundo turno) permiten conversaciones multi-turno largas con coste de prefill reducido.
- Procesamiento de documentos tecnicos extensos: la perplejidad de 9,55 sobre un documento tecnico de 11 000 tokens sugiere un comportamiento razonable en resumenes y preguntas y respuestas sobre manuales o especificaciones.
- Despliegue en entornos sin GPU dedicada: al ejecutarse sobre memoria unificada de 128 GB, permite servir un modelo de 4,3B en portatiles o mini-PC con Strix Halo sin depender de NVIDIA.
- Integracion en flujos Lemonade: el autor documenta lemonade pull Wald-4B y lemonade chat Wald-4B, lo que facilita incorporar el modelo a aplicaciones de escritorio que ya usan ese ecosistema.
- Evaluacion comparativa de cuantizaciones: el archivo sirve como referencia para medir el impacto de ROCm-FP4 frente a Q4_K_M en tareas de generacion y tool calling.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de benchmarks academicos) en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 3212,1 |
| Prompt tok/s (p8k) | 3297,6 |
| Generacion tok/s (p1k) | 81,17 |
| Generacion tok/s (p8k) | 137,03 |
| Generacion de codigo tok/s | 139,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6955 / 6979 |
| Contexto cargado | 131 072 tokens |
| Drafter | off |
| Perplejidad (documento tecnico ingles de 11K tokens, contexto 4096) | 9,55 (Q4_K_M estandar: 9,49) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 2,51 GB; con overhead de contexto de 131 072 tokens el consumo real sera mayor, pero no se documenta una cifra exacta.
- GPU recomendada: Ryzen AI Max+ 395 con 128 GB de memoria unificada y arquitectura gfx1151 (Strix Halo), unico hardware validado por el autor.
- Cabe en GPU consumer: si, en equipos con GPU integrada AMD Strix Halo. No se documenta compatibilidad con GPU NVIDIA ni con GPU AMD de escritorio.
- Opciones de despliegue: Super Roc (superroc serve, con parametros --context 131072, -t 0, --presence-penalty 0, --think off), Lemonade (lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade), y por extension llama.cpp/ggml al estar en formato GGUF, aunque el formato ROCm-FP4 requiere soporte especifico del motor.
- Latencia y throughput estimados: 3212,1 tok/s de prompt en p1k y 81,17 tok/s de generacion en p1k; 3297,6 tok/s de prompt y 137,03 tok/s de generacion en p8k; 139,6 tok/s en generacion de codigo.
- Tiempo de carga: 2 segundos en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wald-4B-SuperRoc-GGUF | 4,33B | 131 072 tokens (cargado) | Q4_0 ROCm-FP4 + imatrix | Apache 2.0 | Hugging Face, 421 descargas |
| org2ai/Wald-4B (base) | 4,33B | no disponible | pesos originales | Apache 2.0 (segun este repo) | Hugging Face |
| Q4_K_M estandar de Wald-4B | 4,33B | no disponible | Q4_K_M | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento de modelos comparables de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion Q4_0 con ROCm-FP4 degrada ligeramente la perplejidad frente a Q4_K_M (9,55 frente a 9,49), aunque la diferencia es pequena.
- El formato ROCm-FP4 requiere motores con soporte especifico (Super Roc o builds de llama.cpp con ROCmFPX); no es un GGUF estandar ejecutable en cualquier runtime.
- Las mediciones publicadas corresponden a un unico hardware (Ryzen AI Max+ 395, 128 GB) y a una sola peticion concurrente; no hay datos de throughput bajo carga concurrente.
- No se documentan los idiomas soportados; el unico dato de calidad linguistica es la perplejidad sobre un documento en ingles.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- El modo thinking viene desactivado por defecto en el comando de ejemplo y debe activarse por peticion; su comportamiento no esta evaluado en los datos publicados.
- El modelo base org2ai/Wald-4B no tiene documentacion de arquitectura ni de entrenamiento en la informacion disponible, lo que limita la evaluacion de sus capacidades reales.
- Aunque la licencia declarada es Apache 2.0, conviene verificar que el modelo base comparte esa licencia antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Wald-4B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/org2ai/Wald-4B
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
