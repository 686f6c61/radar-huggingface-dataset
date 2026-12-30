# FP8Enjoyer/Agent-Venus-35B-A3B-Basalt

## Resumen

Agent Venus 35B A3B Basalt es un pack autocontenido de cuantizacion publicado por el usuario FP8Enjoyer a partir del modelo Agent Venus, un ajuste fino orientado al uso de herramientas (tool calling y function calling) desarrollado por Venus Team sobre Qwen4-35B-A3B. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, y esta disenado para tareas agente de varios pasos.

La relevancia de esta publicacion concreta esta en el formato: el autor distribuye dos ficheros `.basalt` para el runtime Basalt, uno en NVFP4 (32,02 GiB) y otro en Q4_K_M (33,81 GiB), que integran en un unico archivo los pesos cuantizados, el tokenizer, el codificador de vision y un borrador de decodificacion especulativa DFlash 2. El entorno de referencia es un portatil con GPU RTX 5070 Ti (12 GB de VRAM) y 32 GB de RAM, con velocidades reportadas de 103,5 a 133,4 tokens/s en ventanas de 65.536 tokens.

Se trata de una publicacion comunitaria de conversion, verificacion y evaluacion local: el entrenamiento del modelo proviene de inclusionAI y del Venus Team, y los pesos GGUF de partida son la release comunitaria Sakura Q4_K_M. La licencia declarada es apache-2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion `--max-context 262144`); la model card no declara un contexto nativo distinto |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) y Q4_K_M nativo (bloques Q4_K y Q6_K); cache KV seleccionable con `--kv nvfp4` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (runtime Basalt); el base GGUF de origen es Q4_K_M; el modelo base usa safetensors |
| Tamano de los ficheros | NVFP4: 32,02 GiB; Q4_K_M: 33,81 GiB |
| Tamano del repositorio | 70,7 GB |
| Modalidades | Texto e imagen-entrada a texto (image-text-to-text); el codificador de vision va incluido en ambos packs |
| Runtime | Basalt 0.7.3 (Python 3.12+, CUDA 13, cuBLAS) |
| Decodificacion especulativa | DFlash 2, incluida en ambos ficheros |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos derivada de Qwen4-35B-A3B: aproximadamente 35.000 millones de parametros totales con 3.000 millones activos por token. Sobre esa base, el Venus Team aplico un ajuste fino orientado a uso de herramientas, function calling y flujos agente. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados, ni si se emplearon etapas de RLHF, DPO o refuerzo por verificacion.

La innovacion practica de esta publicacion es de formato e integracion, no de arquitectura. El pack `.basalt` empaqueta en un unico fichero los pesos del modelo, el tokenizer, el codificador de vision y un borrador especulativo DFlash 2 que acelera la generacion decodificando varios tokens y validandolos contra el modelo principal. La variante NVFP4 recuantiza unicamente los expertos enrutados en formato FP4 de NVIDIA, manteniendo el resto del modelo; la variante Q4_K_M conserva los 912 tensores originales y los bloques cuantizados nativos Q4_K y Q6_K. El runtime permite desacoplar la precision de la cache KV (`--kv nvfp4`) del fichero de pesos y fijar un presupuesto de expertos residentes en RAM (`--resident-budget-gib 9`), paginando el resto desde SSD.

## Capacidades

- Generacion de texto en ingles y chino con modo de razonamiento configurable (`reasoning_effort`, con valor `xhigh` en el ejemplo de la model card).
- Razonamiento de varios pasos orientado a agentes.
- Tool calling y function calling: la especialidad principal del ajuste fino respecto al Qwen4 original.
- Entrada multimodal de imagen y texto: el codificador de vision esta incluido en el pack y se activa con `--vision dynamic`.
- Decodificacion especulativa mediante el borrador DFlash 2 incluido.
- Interfaz compatible con la API de OpenAI (`/v1/chat/completions`) servida por el runtime Basalt.
- Contexto largo operativo: el ejemplo de despliegue fija 262.144 tokens y los benchmarks cubren hasta 258.048 tokens de entrada.
- No hay informacion disponible sobre capacidades de audio ni sobre soporte de enrutamiento nativo a herramientas por nombre.

## Casos de uso

- Automatizacion de flujos de trabajo empresariales: el modelo puede ejecutar cadenas de llamadas a herramientas en tareas de aprovisionamiento o revision de procesos. La evaluacion del autor en AutomationBench reporta 62 de 120 flujos superados por ambas variantes, con un 26,3% menos de tiempo por flujo en NVFP4.
- Agentes de atencion al cliente con contexto largo: el soporte de 262.144 tokens permite mantener historiales extensos y multiples documentos de referencia en una misma conversacion, con velocidades de 86,4 a 133,4 tokens/s segun variante y longitud.
- Asistentes de codigo con invocacion de funciones: el ajuste fino en tool calling permite conectar el modelo a herramientas de compilacion, ejecucion de tests o consulta de repositorios mediante la API compatible con OpenAI.
- Analisis documental con imagenes: al incluir codificador de vision y el perfil `--vision dynamic`, puede procesar capturas, diagramas o documentos escaneados junto con texto, aunque el reparto de VRAM debe calibrarse en el presupuesto de 12 GB.
- Despliegue local en portatil de desarrollo: con 12 GB de VRAM y 32 GB de RAM de sistema, el modelo funciona a velocidades aprovechables para prototipado de agentes sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: los dos packs permiten medir en el mismo hardware el compromiso entre velocidad (NVFP4, 133,4 tokens/s a 65K tokens) y fidelidad conductual (Q4_K_M supera a NVFP4 en 10 conversaciones BFCL).
- Generacion asistida en tubos de procesamiento por lotes: el servidor Basalt con `--max-running 1` y procesamiento de prompts de 1.024 tokens a 1.715-1.743 tokens/s en NVFP4 permite precalentamientos y tareas por lotes de longitud corta.

## Benchmarks y rendimiento

Todos los datos proceden de mediciones locales del autor en un sistema con GeForce RTX 5070 Ti Laptop (12 GB de VRAM), Core Ultra 9 275HX y 32 GB de RAM, ejecutando Basalt 0.7.3 con DFlash 2, vision dinamica, cache KV en NVFP4 y 9 GiB de presupuesto de expertos residentes.

Velocidad en prompts cortos (procesamiento de prompt / generacion, en tokens/s; mediana de tres ejecuciones en caliente, 512 tokens generados, decodificacion voraz, sin razonamiento):

| Tokens de entrada | Qwen4 NVFP4 | Venus NVFP4 | Venus Q4_K_M |
|---:|---:|---:|---:|
| 1.024 | 1.715 / 141,0 | 1.743,6 / 130,6 | 1.233 / 109,0 |
| 16.384 | 6.289 / 142,1 | 5.603,9 / 128,7 | 1.880,5 / 100,6 |

Barrido de contexto largo (tokens/s de generacion con 4.096 tokens de salida incluidos en el total; una ejecucion voraz por celda):

| Tokens totales | Tokens de entrada | Qwen4 NVFP4 | Venus NVFP4 | Venus Q4_K_M |
|---:|---:|---:|---:|---:|
| 32.768 | 28.672 | 153,3 | 124,6 | 104,3 |
| 65.536 | 61.440 | 142,4 | 133,4 | 103,5 |
| 131.072 | 126.976 | 135,2 | 116,8 | 101,5 |
| 262.144 | 258.048 | 115,5 | 112,2 | 86,4 |

Nota del autor: la fila de 32.768 tokens es ilustrativa, porque Venus NVFP4 se detuvo antes de tiempo con el prompt original y la repeticion se hizo con otro prompt de la misma longitud.

Evaluacion en tareas agente:

| Metrica | Venus NVFP4 | Venus Q4_K_M |
|---|---:|---:|
| BFCL (conversaciones) | 10 conversaciones menos que Q4_K_M | 10 conversaciones mas que NVFP4 |
| AutomationBench (flujos superados) | 62 de 120 | 62 de 120 |
| Tiempo medio por flujo | 26,3% inferior a Q4_K_M | referencia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM: el entorno validado dispone de 12 GB (RTX 5070 Ti Laptop) y funciona con vision dinamica, cache KV NVFP4 y 9 GiB de presupuesto de expertos residentes en RAM. Los modelos pesan 32,02 GiB (NVFP4) y 33,81 GiB (Q4_K_M), por lo que no caben completos en VRAM de consumo y dependen de Resident/paginacion desde SSD.
- GPU recomendadas: el autor solo ha probado GPU NVIDIA Blackwell en Windows x64, concretamente la RTX 5070 Ti Laptop. No hay datos publicados para A100, H100, RTX 4090 ni otras arquitecturas; el requisito de runtime es CUDA 13 con cuBLAS en `PATH`.
- RAM de sistema: el sistema probado tiene 32 GB (31,4 GiB utilizables). La RAM aloja los 9 GiB de expertos residentes mas el servidor, la cache y el sistema operativo.
- Almacenamiento: SSD practicamente obligatorio, porque Basalt lee la tabla de n-gramas directamente y puede paginar expertos desde disco.
- Opciones de despliegue: servidor Basalt (`basalt serve`) con API compatible con OpenAI. No hay informacion disponible sobre soporte en vLLM, llama.cpp, Ollama o TGI para el formato `.basalt`; el GGUF de origen Q4_K_M si es susceptible de usarse con runtimes GGUF, pero no se documenta en esta ficha.
- Latencia y rendimiento esperados: 133,4 tokens/s a 65.536 tokens totales en NVFP4 y 103,5 tokens/s en Q4_K_M; 86,4 a 104,3 tokens/s en Q4_K_M a contextos largos; procesamiento de prompts entre 1.233 y 6.289 tokens/s segun longitud y variante.
- Entorno de software: Windows x64, Python 3.12 o superior, CUDA 13 y Basalt 0.7.3. No hay informacion disponible sobre soporte en Linux o macOS.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| Agent Venus 35B A3B (NVFP4, este pack) | 35B | 3B | 262.144 tokens en configuracion | apache-2.0 | 133,4 tokens/s a 65K; 62/120 AutomationBench | Hugging Face, formato `.basalt` |
| Agent Venus 35B A3B (Q4_K_M, este pack) | 35B | 3B | 262.144 tokens en configuracion | apache-2.0 | 103,5 tokens/s a 65K; 62/120 AutomationBench; +10 BFCL sobre NVFP4 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B (referencia NVFP4) | 35B | 3B | 262.144 tokens en configuracion | apache-2.0 | 142,4 tokens/s a 65K; sin datos de BFCL ni AutomationBench | Hugging Face, via `jesdga/Qwen4-35B-A3B-Basalt` |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B | 3B | no disponible en esta ficha | apache-2.0 | no disponible | Hugging Face, safetensors |

No hay datos de benchmarks academicos publicados para ninguno de los cuatro en la informacion disponible, por lo que la comparativa se limita a velocidad medida en el mismo hardware y a las tareas agente evaluadas por el autor.

## Limitaciones y advertencias

- Benchmark con muestras pequenas y hardware unico: todas las cifras provienen de un solo portatil con RTX 5070 Ti y de una unica ejecucion por celda en el barrido largo; la fila de 32K se marca como ilustrativa por un fallo del prompt.
- Requisito de GPU Blackwell: el runtime Basalt solo se ha probado con CUDA 13 y GPU Blackwell, lo que excluye de facto tarjetas de generaciones anteriores sin validacion. No hay datos para A100, H100 ni RTX 4090.
- Q4_K_M supera a NVFP4 en 10 conversaciones BFCL: la variante mas rapida no es la mas fiel en la tarea de tool calling, y el autor no especifica el tamano total de muestra BFCL ni el margen absoluto.
- Vision no evaluada: la model card indica que todos los benchmarks usaron entradas de texto, por lo que el rendimiento con imagenes esta sin medir.
- Idiomas: solo ingles y chino. No hay informacion sobre calidad en castellano ni en otros idiomas.
- Contexto operativo condicionado: alcanzar 262.144 tokens exige cache KV NVFP4, paginacion de expertos desde SSD y un presupuesto de VRAM/RAM cuidadosamente fijado; en Q4_K_M la velocidad cae a 86,4 tokens/s a 262K.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad, ni datos de tasas de alucinacion o de sesgos. Siendo un modelo de tool calling en produccion, conviene validar las llamadas generadas antes de ejecutarlas.
- Licencia: apache-2.0 heredada del base. El autor declara que la release cubre conversion, verificacion y evaluacion local, no el entrenamiento. Conviene revisar las condiciones de inclusionAI y Qwen para uso comercial, aunque no hay restricciones adicionales documentadas en la model card.
- Infraestructura: dependencia fuerte de Windows x64, Python 3.12+ y del runtime Basalt; el rendimiento depende de la SSD por la tabla de n-gramas y la paginacion de expertos.
- Pico de popularidad bajo: 16.637 descargas y 4 likes en tres dias, con comunidad pequena y sin auditoria independiente de los pesos recuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FP8Enjoyer/Agent-Venus-35B-A3B-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-GGUF
- Runtime Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/fc721dec25adfb0ea7fb1dcbc2bd05c6508599af/docs/platforms.md#release-archives
- Pack de referencia Qwen4: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Resultados de prompts cortos: `./benchmarks/short-context.csv` (relativo al repositorio del modelo)
