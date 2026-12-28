# Manas200/shellm-small

## Resumen

shellm-small es un modelo de ajuste fino (fine-tune) desarrollado por Manas200 (repo de GitHub `derpx06/shellm`) sobre la base Qwen/Qwen2.5-Coder-0.5B-Instruct, especializado en una única tarea: convertir una petición en inglés a una sola orden de shell de Linux (NL2Bash/NL2SH). Con 494.032.768 parámetros y aproximadamente 530 MB en cuantización Q8, está pensado para ejecutarse en la CPU de un portátil, sin GPU, sin nube y sin clave de API, de modo que el texto del usuario nunca sale de la máquina.

El modelo se distribuye como GGUF para `llama.cpp` e incluye integración con la herramienta `shellm`, que añade comprobaciones de seguridad (marca órdenes arriesgadas, verifica programas y flags, y no ejecuta nada por sí misma). La versión actual es la 0.6, entrenada sobre 265.724 filas del dataset abierto `Manas200/shellm-data` y con licencia Apache-2.0, la misma que el modelo base. Su interés ahora mismo reside en que un modelo de 0,5B supera en una prueba pública de shell a Llama 3.1 8B y empata con Qwen Coder 7B, lo que demuestra que una especialización estrecha y datos propios pueden compensar una diferencia de 14 veces en tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens en el ejemplo oficial de inferencia (`n_ctx=1536`); contexto máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q8 (`shellm-q8.gguf`); no se listan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo: 1,1 GB; archivo Q8 de ~530 MB) |
| Modelo base | Qwen/Qwen2.5-Coder-0.5B-Instruct |
| Dataset de entrenamiento | Manas200/shellm-data (265.724 filas) |
| Version | 0.6 (etiqueta anterior `v0.5.5`) |
| Descargas / likes | 919 descargas, 1 like a fecha de 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de los pesos públicos de Qwen2.5-Coder-0.5B-Instruct y aplica tres ajustes finos completos sobre versiones crecientes del conjunto de datos (244.497, 253.140 y 265.724 filas). Los pesos resultantes de los tres ajustes se promedian en un único modelo. El entrenamiento fue de una pasada por ajuste, con tasa de aprendizaje 2e-5 y planificador coseno, calculando la pérdida únicamente sobre la orden de salida. No se empleó DPO ni destilación desde un modelo profesor. La composición del dataset incluye tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT), entre otras fuentes.

El prompt debe respetarse de forma estricta: mensaje de sistema `Convert the request to one Linux shell command. Output only the command.` y mensaje de usuario con el formato `[tag] request`, donde la etiqueta identifica la familia de sistema (`posix`, `debian`, `rhel`, `arch`, `alpine` o `suse`). La salida esperada es una sola orden, sin explicación ni conversación. La herramienta `shellm` complementa al modelo con validaciones de seguridad: comprueba que el programa exista, que los flags sean reales, marca riesgos y añade `sudo` a las órdenes de gestor de paquetes cuando corresponde, ya que el modelo tiende a omitirlo.

## Capacidades

- Generacion de una unica orden de shell de Linux a partir de una peticion en ingles (NL2Bash / NL2SH).
- Reconocimiento de gestores de paquetes de distintas distribuciones: apt (Debian/Ubuntu), dnf (RHEL/Fedora), pacman (Arch), apk (Alpine) y zypper (SUSE), seleccionables mediante la etiqueta del prompt.
- Salida limpia: solo la orden, sin texto explicativo ni formato conversacional, lo que elimina postprocesado.
- Ejecucion en CPU mediante `llama.cpp`; no requiere GPU ni conexion a red.
- Inferencia de baja latencia: alrededor de un segundo por respuesta una vez cargado el modelo.
- Integracion con la herramienta `shellm` para marcas de riesgo y validacion de la orden generada.
- No dispone de modo de razonamiento explicito, vision, audio ni tool calling generico; su unica funcion es la traduccion a orden de shell.
- Multilingue limitado al ingles; no se declara soporte de otros idiomas.

## Casos de uso

- Aprendizaje y consulta interactiva en la terminal: un desarrollador escribe "muestra el uso de disco de cada carpeta ordenado de mayor a menor" y obtiene `du -sh * | sort -hr` sin recordar los flags, con la etiqueta de su distribucion para adaptar el gestor de paquetes.
- Asistentes de linea de comandos en local: integrar el modelo en una CLI propia que traduzca lenguaje natural a orden antes de ejecutarla, aprovechando el formato de salida de una sola orden y la cuantizacion Q8 en CPU.
- Generacion de scripts de administracion: producir ordenes concretas para copias de seguridad, permisos, procesos o redes en un pipeline que luego valide la orden con `shellm` antes de mostrarla o aplicarla.
- Formacion en Linux: herramienta docente que muestra la orden equivalente a una peticion descrita y permite comparar distribuciones cambiando la etiqueta (`debian`, `arch`, `alpine`, etc.).
- Automatizacion de tareas de mantenimiento en entornos sin GPU ni salida a internet: portatiles, servidores aislados o contenedores pequenos donde no es viable desplegar un modelo de 7B en API.
- Prototipado de interfaces conversacionales para operaciones: base para asistentes que sugieren comandos y delegan la ejecucion segura en la capa de herramienta, con marcas de riesgo para comandos destructivos.
- Evaluacion comparativa de modelos pequenos especializados: referencia para investigadores que miden el efecto de la especializacion en un dominio estrecho frente a modelos generalistas mucho mayores.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor (cifras de la version 0.6 frente a modelos generalistas; el tamano de muestra se indica en la primera columna):

| Prueba | shellm-small 0.5B | Qwen Coder 7B | Qwen Coder 3B | Llama 3.1 8B | Qwen Coder 1.5B | Llama 3.2 3B | Qwen Coder 0.5B | Llama 3.2 1B |
|---|---|---|---|---|---|---|---|---|
| Public test InterCode-ALFA (300) | 62% | 62% | 58% | 56% | 50% | 49% | 36% | 34% |
| Peticiones cotidianas del autor (676) | 84% | – | – | – | – | – | 37% | – |

Evolucion de la version 0.5.5 a la 0.6 en las pruebas propias del autor:

| Prueba | Version 0.5.5 | Version 0.6 |
|---|---|---|
| Peticiones cotidianas (676) | 64,2% | 82,8% |
| Conjunto cotidiano antiguo (394) | 72,6% | 86,3% |
| Ordenes simples, comprobacion automatica (777) | 85,3% | 94,3% |
| Conjunto de practica dificil (1.000) | 49,9% | 55,6% |
| Examen final bloqueado, dificil (1.910) | 54,8% | 59,5% |

Las pruebas de 676 y 394 peticiones se ejecutan a traves de la herramienta `shellm`; las otras tres evaluan el modelo de forma aislada. Los conjuntos de 676 y 394 peticiones se usaron tambien para seleccionar el modelo; el examen final no. No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere VRAM; se ejecuta en CPU con `llama.cpp`. El archivo Q8 ocupa aproximadamente 530 MB de memoria en carga.
- GPU recomendadas: innecesarias. Funciona en cualquier CPU moderna; no se proporcionan GPU recomendadas en la documentacion disponible.
- Cabe en portatiles de gama baja, Raspberry Pi y contenedores pequenos, ya que el peso en memoria es inferior a 1 GB.
- Opciones de despliegue: `llama.cpp` (via `llama-cpp-python` segun el ejemplo oficial) y la CLI `shellm` (`curl -fsSL https://shellm.derpx06.com/install.sh | sh`). No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: alrededor de un segundo por respuesta una vez cargado el modelo (dato declarado por el autor; no se detalla hardware de referencia ni tokens/s).

## Comparativa con modelos similares

Comparacion con los modelos incluidos por el autor en su prueba publica InterCode-ALFA (300 peticiones):

| Modelo | Parametros | Contexto | InterCode-ALFA (300) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| shellm-small 0.6 | 0,49B | 1.536 en inferencia | 62% | Apache-2.0 | GGUF en HF, herramienta shellm |
| Qwen2.5-Coder 7B | ~7B | No disponible en la informacion | 62% | No disponible en la informacion | No disponible en la informacion |
| Qwen2.5-Coder 3B | ~3B | No disponible en la informacion | 58% | No disponible en la informacion | No disponible en la informacion |
| Llama 3.1 8B | ~8B | No disponible en la informacion | 56% | No disponible en la informacion | No disponible en la informacion |
| Qwen2.5-Coder 0.5B (base) | 0,49B | No disponible en la informacion | 36% | Apache-2.0 (base declarada) | No disponible en la informacion |

La comparacion se limita a las cifras aportadas por el autor; no hay datos publicados en la informacion disponible sobre MMLU, HumanEval ni otros benchmarks generales de los modelos de la tabla.

## Limitaciones y advertencias

- Solo soporta Linux; el autor indica que las versiones de Windows y macOS estan pendientes.
- Solo entiende ingles: el prompt y las peticiones deben estar en ese idioma.
- Riesgo de alucinacion: puede generar ordenes incorrectas o peligrosas; el autor recomienda leer la orden antes de ejecutarla.
- Puntos debiles declarados: erratas, peticiones con dos tareas en una misma frase y solicitudes largas de varios pasos.
- Tiende a omitir `sudo` en ordenes de gestor de paquetes; la herramienta `shellm` lo anade automaticamente.
- El formato del prompt debe respetarse exactamente (mensaje de sistema y prefijo `[tag]`); desviarse empeora la salida.
- Las pruebas de 676 y 394 peticiones se usaron para elegir el modelo, por lo que sus cifras estan potencialmente optimistas; el examen final bloqueado arroja 59,5%, mas representativo en escenarios dificiles.
- La licencia Apache-2.0 permite uso comercial del modelo, pero el dataset incluye fuentes con atribucion (tldr-pages CC BY 4.0, NL2Bash MIT, NL2SH-ALFA MIT); revisar el archivo NOTICE del repositorio shellm antes de redistribuir.
- La salida es una unica orden sin explicacion: no es apta como asistente conversacional general ni para tareas fuera de NL2SH.
- No se dispone de datos de sesgos ni de evaluaciones de seguridad independientes en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Manas200/shellm-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Manas200/shellm-data
- Version anterior (etiqueta `v0.5.5`): https://huggingface.co/Manas200/shellm-small/tree/v0.5.5
- Codigo y herramientas: https://github.com/derpx06/shellm
- Documentacion del proceso de entrenamiento: https://shellm.derpx06.com/how-it-was-built/
- Instalador de la CLI: https://shellm.derpx06.com/install.sh
