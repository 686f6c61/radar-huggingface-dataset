# Linyang787878/Qwen4-35B-A3B-Strata-M5-16GB

## Resumen

Qwen4-35B-A3B-Strata-M5-16GB es un conjunto de ficheros de pesos y artefactos de despliegue, publicado por el usuario Linyang787878, que permite ejecutar el modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE, 35B parametros totales y 3B activos) en un MacBook Air con Apple Silicon M5 de 16 GB de memoria unificada. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado del modelo base Qwen/Qwen4-35B-A3B, con los expertos enrutados cuantizados y almacenados en un formato propietario (`.strata`) que el motor Metal Strata va transmitiendo desde el SSD interno durante la inferencia.

El paquete incluye los expertos "Balanced" (21,1 GiB), embeddings por capa en Q8_0, pesos densos en Q5_0/Q6_K con rotacion Hadamard, el proyector de vision y un drafter de decodificacion especulativa DFlash2 en Q4_0. Segun la model card, el conjunto completo ocupa unos 50 GB en disco y permite mantener un contexto de 196.608 tokens con entrada de imagen, algo inusual en un equipo de 16 GB sin GPU dedicada.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de streaming de expertos MoE desde almacenamiento para reducir el requisito de VRAM/RAM; por otro, advierte de que se trata de un artefacto de terceros con cero descargas y sin validacion independiente, por lo que sus cifras deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision; motor de inferencia Strata sobre Metal |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado por el sufijo A3B del modelo base) |
| Longitud de contexto | 196.608 tokens (192K) + entrada de imagen |
| Tipos de cuantizacion | Expertos en formato `.strata` (Balanced); densos en Q5_0 + Q6_K (LM head); embeddings por capa en Q8_0; drafter en Q4_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (expertos), GGUF (densos, embeddings, vision), `.pack` (drafter DFlash2), `.bin` (perfil de enrutamiento) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Esta ficha no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida aqui.

La innovacion de este empaquetado no esta en el entrenamiento sino en el despliegue: los expertos enrutados se almacenan en un fichero `.strata` de 21,1 GiB y se transmiten desde el SSD interno a una "arena" de expertos en la GPU segun el perfil de enrutamiento (`profile.bin`) y un perfil de expertos calientes (`.sxhot`) que precarga los mas usados. Los pesos densos se han rotado con una transformacion Hadamard y cuantizado a Q5_0 (con LM head en Q6_K) para reducir el error de cuantizacion. La decodificacion especulativa usa un drafter DFlash2 de 212 MiB repackado a Q4_0 con un vocabulario reducido de 40K tokens. El autor afirma que la decodificacion especulativa es "exacta (zero-loss)" respecto a la build de referencia v12.1.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico: la model card reporta AIME 2025-I con 13/15 aciertos.
- Generacion y edicion de codigo: LiveCodeBench 80,0% y tareas de edicion de codigo en el benchmark propio.
- Entrada de imagen (pipeline image-text-to-text) mediante proyector de vision dedicado de 0,84 GiB.
- Contexto largo: 196.608 tokens, con pruebas de "needle" y QA sobre graficos al 100% segun el autor.
- Capacidades de agente e ingenieria: 88,9% en el eje agent/eng del benchmark de 6 ejes.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente local en portatil Apple Silicon: ejecutar un MoE de 35B con contexto de 192K en un MacBook Air M5 de 16 GB permite tener un asistente privado sin conexion, adecuado para quienes no quieren enviar datos a la nube.
- Analisis de documentos largos con imagenes: el contexto de 196.608 tokens junto con la entrada de vision permite procesar informes extensos con graficos, tablas o capturas, y hacer preguntas sobre ellos en una sola pasada.
- Edicion de codigo en el editor: la velocidad de decodificacion declarada (26-28 tok/s en edicion de codigo) y el rendimiento en LiveCodeBench lo hacen util para autocompletado y refactorizacion en un IDE local.
- Razonamiento matematico y cientifico asistido: con AIME 2025-I en 13/15 y GPQA Diamond en 86,7%, sirve para resolver problemas de nivel universitario en un entorno offline.
- Prototipado de agentes con API compatible OpenAI: el launcher expone `http://127.0.0.1:8080/v1` con el identificador `qwen4-35b-a3b-balanced`, lo que permite conectar frameworks que esperan la API de OpenAI sin modificar el codigo.
- Investigacion sobre inferencia eficiente: el conjunto de artefactos (perfil de enrutamiento, `.sxhot`, drafter DFlash2) sirve como banco de pruebas para estudiar streaming de expertos MoE y decodificacion especulativa en hardware de consumo.
- Despliegue en entornos con restricciones de memoria: util para equipos que necesitan un modelo grande pero solo disponen de 16 GB de memoria unificada, aceptando el coste de latencia por streaming desde SSD.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Referencia BF16 (segun autor) |
|---|---|---|
| GPQA Diamond | 86,7% | 86,9% |
| AIME 2025-I | 13/15 | no disponible |
| LiveCodeBench | 80,0% | 76,3% |
| LiveBench R+L | 100% | no disponible |
| Agent/eng (eje propio) | 88,9% | no disponible |
| 192K needle + chart QA | 100% | no disponible |
| Media de 6 ejes | 90,4% | no disponible |
| Fidelidad vs build v12.1 (697 tokens) | KL = 0,00000000; Top-1 100%; Top-5 100% | no disponible |

Rendimiento medido en MacBook Air M5 (16 GB, GPU de 10 nucleos, sin ventilador): decodificacion con DFlash2 de aproximadamente 27 tok/s en matematicas, 26-28 tok/s en edicion de codigo y 18-19 tok/s en codigo nuevo; prefill de 4K a 260-270 tok/s; 531 MiB de memoria de GPU libres tras la carga.

## Requisitos de hardware

- Memoria: 16 GB de memoria unificada en Apple Silicon como minimo declarado; los expertos se transmiten desde el SSD, por lo que no es necesario cargarlos completos en RAM/VRAM.
- Almacenamiento: aproximadamente 50 GB en el SSD interno; el autor advierte que la velocidad de decodificacion depende del ancho de banda de lectura del SSD interno, por lo que no recomienda discos externos.
- GPU: probado en Apple M5 con GPU de 10 nucleos; no hay datos para M1, M2, M3, M4 ni para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en el sentido de que el diseno esta pensado para un portatil de 16 GB; no aplica a GPUs discretas con VRAM limitada porque el motor es especifico de Metal.
- Opciones de despliegue: motor Strata (fork de GORXE111) sobre Metal, con launcher `run-qwen4.sh` que expone una API compatible con OpenAI en el puerto 8080. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 260-270 tok/s a 4K y decodificacion de 18-28 tok/s segun la tarea, segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-M5-16GB (esta ficha) | 35B totales / 3B activos | 196.608 | Apache-2.0 | Repo de terceros, 0 descargas | Empaquetado para Apple Silicon M5 de 16 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible en esta ficha | Apache-2.0 | Repo oficial de Qwen | Pesos originales; requiere mas memoria que 16 GB para ejecucion completa |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales / 3B activos | no disponible | Apache-2.0 | Repo de terceros | Origen de los expertos y pesos densos de este paquete |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Apache-2.0 | Repo de terceros | Drafter de decodificacion especulativa reutilizado aqui |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- Artefacto de terceros: el repositorio tiene 0 descargas y 0 likes, y el autor no es el desarrollador del modelo base; no hay validacion independiente de las cifras declaradas.
- Repo de 0,0 GB segun Hugging Face: los pesos no parecen estar alojados en el repositorio, sino descargados por el script de instalacion, lo que anade dependencia de un instalador externo.
- Hardware muy especifico: el motor es un fork de Strata sobre Metal y solo se ha probado en un MacBook Air M5 de 16 GB; no hay garantias en otros chips Apple ni en GPUs NVIDIA.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Rendimiento dependiente del SSD: la decodificacion depende del ancho de banda de lectura del almacenamiento interno, lo que puede degradar la experiencia en discos lentos o con poca cache.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de sesgos; como todo modelo generativo, puede producir contenido incorrecto con apariencia de certeza.
- Dependencia de la build de referencia v12.1: la afirmacion de fidelidad "zero-loss" se basa en un conjunto de 697 tokens, una muestra pequena que no cubre todos los dominios.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio y las licencias de los componentes upstream.
- El paquete incluye un drafter de decodificacion especulativa de un tercero (RadixArk) y pesos de strata-engine; cualquier problema de licencia o de calidad en esos componentes afecta al conjunto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Linyang787878/Qwen4-35B-A3B-Strata-M5-16GB
- Repositorio del motor y del launcher: https://github.com/GORXE111/strata-qwen4-m5
- Motor Strata original: https://github.com/Niko1221/Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expertos y pesos densos de origen: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
