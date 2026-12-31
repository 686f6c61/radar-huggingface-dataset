# Manas200/shellm-small

## Resumen

shellm-small (identificador `Manas200/nl2sh-shellm-small`) es un modelo de 0,5B parametros derivado de `Qwen/Qwen2.5-Coder-0.5B-Instruct` mediante ajuste fino completo, especializado en la traduccion de una peticion en ingles a un unico comando de shell de Linux. Lo publica el usuario Manas200 junto con el proyecto shellm, una herramienta de linea de comandos que interpreta la peticion, invoca al modelo y anade comprobaciones de seguridad antes de mostrar el comando al usuario.

El interes principal es su relacion tamano/rendimiento: con aproximadamente 494 millones de parametros reporta un 62 % de acierto en el test publico InterCode-ALFA (300 casos), cifra que el autor equipara al de Qwen Coder 7B y superior a los 56 % de Llama 3.1 8B, 16 veces mayor. Se distribuye en cuantizacion GGUF (fichero de 531 MB, Q8) pensada para ejecutarse en CPU de portatil sin GPU ni clave de API, lo que lo hace apto para uso en local y offline.

La ventana de contexto declarada en el ejemplo de uso es de 1536 tokens, suficiente para el formato de prompt cerrado que espera el modelo. La licencia es Apache-2.0, la misma que el modelo base, y el conjunto de datos de entrenamiento (265.724 filas) tambien es publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-0.5B-Instruct); detalles internos no disponibles |
| Parametros totales | 494.032.768 (metadatos de pesos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1536 tokens (declarada en el ejemplo de uso; no se documenta contexto nativo ni extension) |
| Tipos de cuantizacion | GGUF Q8 (fichero `shellm-q8.gguf`, 531 MB); no se listan otras cuantizaciones |
| Idiomas soportados | ingles (`en`); la salida es un comando de shell |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (junto a pesos sin cuantizar en el repositorio, 1,1 GB en total); no se indica si hay safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos publicos de Qwen2.5-Coder-0.5B-Instruct y se somete a tres ajustes finos completos (full fine-tune) sobre versiones crecientes del conjunto de datos: 244.497, 253.140 y 265.724 filas. Los pesos resultantes de los tres entrenamientos se promedian en un unico modelo. Cada pasada es de una sola epoca con learning rate 2e-5, schedule coseno y calculo de la perdida unicamente sobre los tokens del comando (no sobre el prompt ni la explicacion). El autor indica explicitamente que no se uso DPO ni modelo profesor (destilacion).

El conjunto de datos, `Manas200/nl2sh-shellm-small-data`, incorpora tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT), ademas de datos propios. El prompt tiene un formato estricto: mensaje de sistema con la instruccion "Convert the request to one Linux shell command. Output only the command.", mensaje de usuario con prefijo `[tag]` entre las opciones posix, debian, rhel, arch, alpine o suse, y rol assistant. El modelo aprende a emitir un unico comando, sin texto conversacional, y a adaptar los comandos de gestion de paquetes (apt, dnf, pacman, apk, zypper) segun la etiqueta indicada. Es habitual que genere comandos de paquetes sin `sudo`; la herramienta shellm lo anade.

## Capacidades

- Traduccion de lenguaje natural (ingles) a un unico comando de shell de Linux.
- Generacion con etiqueta de distribucion: posix, debian, rhel, arch, alpine o suse, por lo que elige las herramientas nativas de cada sistema.
- Salida restringida al comando, sin prosa ni markdown, pensada para copiar y pegar o ejecutar tras revision.
- Cobertura de tareas de terminal tipicas: listar ficheros por tamano, uso de disco, busqueda de archivos, operaciones sobre procesos, permisos, redes y gestion de paquetes.
- Integracion conversacional via plantilla de chat (etiquetas `im_start`/`im_end` de Qwen), aunque el uso previsto es una peticion por turno.
- Sin capacidades de vision, audio, tool calling, agentes multi-paso ni modo de razonamiento: no estan documentadas en la informacion disponible.

## Casos de uso

- **Asistente de terminal en local**: el modelo traduce una instruccion en ingles a un comando Linux y se ejecuta en CPU mediante llama.cpp (531 MB en Q8), sin GPU, nube ni clave de API. Adecuado para usuarios que no quieren enviar informacion de su sistema a servicios externos.
- **Automatizacion de scripts por linea de comandos**: dado un prompt fijo y `temperature=0.0`, produce una salida determinista que puede canalizarse a un lanzador o a una revision humana antes de ejecutar; la etiqueta de distribucion permite generar variantes para debian, rhel, arch, alpine o suse con la misma peticion.
- **Entorno con restricciones de hardware**: con 0,5B parametros y 531 MB cuantizado, cabe en portatiles modestos y en Raspberry Pi; el autor reporta respuestas en torno a un segundo una vez cargado el modelo.
- **Andamiaje de documentacion y onboarding**: generar comandos equivalentes a descripciones en lenguaje natural para tutoriales internos; el modelo emite solo el comando, por lo que el texto del documento no requiere limpieza.
- **Componente de alto nivel en pipelines de asistencia**: integrado mediante la libreria `llama-cpp-python` (o vLLM/TGI con los pesos sin cuantizar) junto con la herramienta shellm, que anade comprobaciones de programa conocido, flags reales y marcado de comandos riesgosos antes de la ejecucion.
- **Evaluacion comparativa de modelos pequenos de NL2Bash**: el test publico InterCode-ALFA y los conjuntos internos del proyecto permiten medir alternativas de 0,5B a 8B con la misma tarea y el mismo formato de prompt.

## Benchmarks y rendimiento

Comparativa declarada por el autor sobre dos conjuntos de evaluacion (porcentaje de peticiones resueltas correctamente):

| Conjunto | shellm-small 0.5B | Qwen Coder 7B | Qwen Coder 3B | Llama 3.1 8B | Qwen Coder 1.5B | Llama 3.2 3B | Qwen Coder 0.5B | Llama 3.2 1B |
|---|---|---|---|---|---|---|---|---|
| Test publico InterCode-ALFA (300) | 62 % | 62 % | 58 % | 56 % | 50 % | 49 % | 36 % | 34 % |
| Test propio de peticiones cotidianas (676) | 84 % | 81 % | 69 % | 70 % | 58 % | 49 % | 37 % | 28 % |

Evolucion frente a la version anterior (0.5.5), segun el autor:

| Test | Version 0.5.5 | Version 0.6 (este modelo) |
|---|---|---|
| Peticiones cotidianas naturales (676) | 64,2 % | 82,8 % |
| Conjunto cotidiano antiguo (394) | 72,6 % | 86,3 % |
| Comandos simples (777, comprobacion automatica) | 85,3 % | 94,3 % |
| Conjunto practico dificil (1.000) | 49,9 % | 55,6 % |
| Examen final bloqueado (1.910, dificil) | 54,8 % | 59,5 % |

Los conjuntos de 676 y 394 peticiones se evaluan a traves de la herramienta shellm; los otros tres solo con el modelo. El conjunto de 676 peticiones se uso tambien para seleccionar el modelo, mientras que el examen final no. No se han publicado resultados en benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/tamano en memoria para inferencia**: el fichero publicado `shellm-q8.gguf` ocupa 531 MB; con la ventana de 1536 tokens y buffers de llama.cpp, el consumo de RAM ronda el gigabyte o menos. Los pesos sin cuantizar en el repositorio suman 1,1 GB.
- **GPU recomendadas**: no se requieren; el autor lo plantea explicitamente para CPU de portatil. Cualquier GPU consumer (por ejemplo una RTX 4090 o una RTX 3060) puede alojarlo con holgura si se usa llama.cpp con offload, pero es una opcion, no un requisito.
- **Compatibilidad con GPU de consumo**: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre; no hay datos de despliegue en A100/H100 porque no aportan ventaja a este tamano.
- **Opciones de despliegue**: llama.cpp y `llama-cpp-python` (documentados por el autor), Ollama o LM Studio al ser GGUF, y vLLM/TGI con los pesos sin cuantizar no estan documentados en la informacion disponible.
- **Latencia y throughput**: el autor indica respuestas en torno a un segundo una vez cargado el modelo; sin tasa de tokens por segundo ni hardware de referencia. Temperatura 0.0 y `max_tokens=128` en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterCode-ALFA (300) | Test cotidiano (676) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shellm-small | 0,5B | 1536 tokens | 62 % | 84 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen Coder 0.5B (base) | 0,5B | no disponible en la informacion | 36 % | 37 % | Apache-2.0 | Hugging Face |
| Qwen Coder 1.5B | 1,5B | no disponible en la informacion | 50 % | 58 % | Apache-2.0 | Hugging Face |
| Llama 3.1 8B | 8B | no disponible en la informacion | 56 % | 70 % | licencia Llama 3.1 | Hugging Face |

Los datos de evaluacion de la tabla proceden del autor del modelo; no se han verificado de forma independiente en la informacion disponible.

## Limitaciones y advertencias

- **Riesgo de error en produccion**: el propio autor advierte que el modelo puede equivocarse y recomienda leer el comando antes de ejecutarlo. Los puntos debiles declarados son erratas en la peticion, dos tareas en una misma frase y peticiones largas de varios pasos.
- **Solo Linux**: la version 0.6 esta limitada a Linux; no hay soporte de Windows ni macOS.
- **Ambito restringido**: solo traduce idioma natural a comando; no mantiene conversaciones de proposito general, no explica el comando y carece de razonamiento multi-paso.
- **Prompt estricto**: fuera del formato documentado (mensaje de sistema fijo, prefijo de etiqueta de distribucion) la calidad empeora de forma notable segun el autor.
- **Comandos destructivos**: el modelo puede generar comandos peligrosos; no lleva `sudo` en comandos de paquetes de forma consistente y no incorpora evaluacion de riesgo. Es la herramienta shellm la que anade comprobaciones de programa y flags y marca riesgos; el modelo por si solo no ejecuta nada.
- **Idioma**: solo ingles; las peticiones en castellano no estan soportadas explicitamente.
- **Licencia y datos**: Apache-2.0 permite uso comercial, pero el entrenamiento mezcla datos CC BY 4.0 (tldr-pages) y MIT (NL2Bash, NL2SH-ALFA), por lo que conviene revisar el fichero NOTICE del repositorio shellm antes de redistribuir.
- **Evaluacion**: los benchmarks proceden del autor, con conjuntos propios y jueces LLM; no hay evaluacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manas200/nl2sh-shellm-small
- Dataset: https://huggingface.co/datasets/Manas200/nl2sh-shellm-small-data
- Repositorio de codigo (shellm): https://github.com/derpx06/shellm
- Web del proyecto e instalacion: https://shellm.derpx06.com/install.sh
- Explicacion del entrenamiento: https://shellm.derpx06.com/how-it-was-built/
- Version anterior (etiqueta v0.5.5): https://huggingface.co/Manas200/nl2sh-shellm-small/tree/v0.5.5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
