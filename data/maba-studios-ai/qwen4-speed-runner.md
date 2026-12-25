# MABA-Studios-AI/Qwen4-Speed-Runner

## Resumen

Qwen4-Speed-Runner es un motor de inferencia local para Windows desarrollado por MABA-Studios-AI, empaquetado junto con los pesos cuantizados `UD-IQ1_S` del modelo Qwen4-35B-A3B (un Mixture of Experts de 35.000 millones de parametros con aproximadamente 3.000 millones activos). No es un modelo nuevo en sentido estricto, sino una distribucion combinada de modelo y runtime orientada a ejecutar un MoE grande en GPU de consumo con 8 GB de VRAM (minimo 6 GB).

El componente diferenciador es el motor propietario en C++/CUDA, que aplica decodificacion especulativa con la cabeza MTP (multi-token prediction) residente en memoria y un esquema de streaming de expertos desde NVMe con mirror en RAM paginada. Segun el autor, esto permite alcanzar hasta 65 tok/s de pico y unos 49-50 tok/s de media en una RTX 5050 de 8 GB, frente a los 7-9 tok/s de `llama.cpp` con el mismo equipo y el mismo archivo de modelo.

Es relevante ahora porque demuestra una ruta viable para inferencia local de modelos MoE de gran tamano con hardware modesto, expone una API compatible con OpenAI en el puerto 8080 (integrable con Cline, Continue, OpenCode o Aider) y funciona como agente de codigo local con herramientas de ficheros, sin Python, Docker ni CUDA Toolkit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 35 000 millones (35B-A3B) |
| Parametros activos | 3 000 millones (denominacion A3B) |
| Longitud de contexto | 65 000 tokens confirmados en benchmarks del autor (maximo no disponible) |
| Tipos de cuantizacion | `UD-IQ1_S` (unica incluida en el paquete); sub-1 bit |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario del motor (no se indica GGUF/Safetensors del modelo base); el repo ocupa 44,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos por token. La model card no documenta datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo RLHF/DPO o preferencia posterior: esa informacion corresponde al modelo Qwen4 original y no está disponible en esta fuente.

La innovacion tecnica reside en el motor de inferencia. La cabeza MTP residente en memoria propone el siguiente token mientras el tronco lo verifica; a temperatura 0 el autor afirma que la salida es bit a bit identica al decodificado sin especulacion, y con muestreo la regla de aceptar o remuestrear preserva la distribucion objetivo. Los pesos densos (unos 1,5 GB) permanecen en VRAM, los expertos calientes residen en VRAM con un mirror en RAM paginada y los expertos frios se cargan por streaming desde un SSD NVMe. La tabla de embeddings por capa de 11 GB permanece en disco y se recuperan las 16 filas aleatorias por token mediante una prefetch por lotes en lugar de 16 fallos de pagina seriales. El paquete es un ejecutable estatico con `kernels.fatbin`, sin dependencias de Python.

## Capacidades

- Generacion de texto en ingles con streaming y velocidad en tokens por segundo visible en la interfaz.
- Modo de razonamiento configurable con cuatro niveles de esfuerzo: `off`, `low`, `high` y `max` (equivalente a etiquetas think en la interfaz).
- Agente de codigo local con herramientas de ficheros integrado en la pestana Agent.
- Soporte de tool calling y function calling via API compatible con OpenAI.
- Compatibilidad con clientes de codigo: Cline, Continue, OpenCode y Aider, usando el identificador de modelo `qwen4-35b-a3b`.
- Capacidad multi-turno con contexto de hasta 65K tokens segun las mediciones del autor.
- Servidor API accesible en red local (`http://<IP>:8080/v1`) y desde telefonos.
- Ejecucion de tareas multi-paso mediante el bucle de agente local.
- Capacidades de vision o audio y otros idiomas distintos del ingles: no disponibles.

## Casos de uso

- Autocompletado y generacion de codigo en el editor: con la API OpenAI en `127.0.0.1:8080/v1`, Cline o Aider pueden consumir el modelo como backend local sin coste por token y sin enviar codigo a la nube; el soporte de tool calling permite editar ficheros y ejecutar comandos.
- Agente de refactorizacion sobre repositorios: la pestana Agent dispone de herramientas de ficheros y el contexto de 65K permite cargar varios ficheros de un modulo en una sola pasada; las velocidades de 49-50 tok/s reducen el tiempo de respuesta frente a la baseline de 7-9 tok/s.
- Automatizacion de scripts y tareas de shell asistidas: el endpoint `serve --no-window` funciona sin interfaz grafica, lo que permite lanzarlo desde un `.bat` en tareas programadas y consumir la respuesta en scripts de automatizacion.
- Prototipado de pipelines de IA generativa en local sin GPU de datacenter: el modelo ocupa unos 25 GB en disco (el repo pesa 44,5 GB por el empaquetado completo) y corre con 8 GB de VRAM, lo que permite validar prompts, plantillas y flujos antes de llevar la carga a produccion.
- Uso compartido en red domestica u oficina pequena: al exponerse en `8080`, varios equipos o moviles pueden apuntar sus clientes OpenAI-compatible a la misma instancia sin instalar nada adicional.
- Evaluacion comparativa de runtime frente a `llama.cpp`: las utilidades `bench` y `spec-test` permiten medir velocidad y verificar la correccion bit a bit de la decodificacion especulativa, util para decidir el stack de inferencia en trabajo de investigacion local.
- Chat con razonamiento ajustable: los niveles `off/low/high/max` permiten bajar el coste de computo en consultas simples y subirlo en tareas de analisis o depuracion, controlando la latencia esperada.

## Benchmarks y rendimiento

Mediciones del autor en un equipo con RTX 5050 de 8 GB, Ryzen 5 2600, 16 GB DDR4-2400, SSD NVMe y PCIe 3.0 x8:

| Carga | Resultado | Nota |
|---|---|---|
| Velocidad maxima de decodificacion (pico) | ~65 tok/s | Pico V2 en la GPU de prueba |
| Velocidad media de decodificacion | ~49-50 tok/s | Generacion habitual |
| Minimo con contexto de 65K | ~39 tok/s | Suelo con contexto largo |
| Procesamiento de prompt | ~500 tok/s | — |
| Time to first token | ~0,4 s | Chat corto |
| `llama.cpp` CUDA (mismo PC y fichero) | ~7-9 tok/s | Linea base de comparacion |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8 GB recomendados; minimo 6 GB con caches de expertos reducidas.
- Los pesos densos son ~1,5 GB en VRAM; el resto del presupuesto de VRAM se dedica a cache de expertos calientes, con mirror en RAM.
- GPU compatibles: NVIDIA RTX 20, 30, 40 y 50 series y GTX 16 series (arquitecturas `sm_75`, `sm_80`, `sm_86`, `sm_89`, `sm_120` mas PTX). No soportadas: AMD, Intel, macOS, Linux ni GTX 10 series o anteriores.
- RAM: 16 GB o mas; la RAM libre se usa automaticamente para el mirror de expertos paginada.
- Almacenamiento: ~25 GB libres en SSD NVMe (SATA funciona, pero el streaming es mas lento).
- SO: Windows 10/11 de 64 bits con controlador NVIDIA reciente (se recomienda 580 o superior); no hace falta instalar CUDA Toolkit.
- Despliegue: ejecutable estatico propio con `Run-App.bat`, `Qwen4-Speed-Runner.exe`, modo servidor `serve --no-window` y utilidades `bench` y `spec-test`. No hay soporte para vLLM, TGI, Ollama ni llama.cpp dentro de este paquete.
- Latencia y throughput: TTFT ~0,4 s en chat corto, procesamiento de prompt ~500 tok/s, decodificacion ~49-50 tok/s de media y ~39 tok/s con 65K de contexto.
- Primer arranque: 20-40 segundos mientras se cargan los pesos densos y se calienta el mirror de expertos en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Speed-Runner (Qwen4-35B-A3B, UD-IQ1_S) | 35B totales, 3B activos | 65K confirmados | ~65 tok/s pico en RTX 5050 8 GB segun autor | Apache 2.0 | Windows + NVIDIA CUDA, paquete propietario |
| Qwen4-35B-A3B en `llama.cpp` CUDA | 35B totales, 3B activos | 65K en la misma prueba | ~7-9 tok/s en el mismo equipo | Apache 2.0 | Multiplataforma, GGUF |
| Alternativas MoE de tipo y tamano comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion `UD-IQ1_S` es inferior a 1 bit por parametro: es previsible perdida de calidad frente al modelo en precision alta, aunque el motor no ofrece otras cuantizaciones en el paquete.
- No hay evaluaciones independientes de calidad ni benchmarks academicos publicados; las cifras de rendimiento son mediciones del autor en un solo equipo.
- Restricciones de plataforma estrictas: solo Windows 10/11 de 64 bits y GPU NVIDIA compatibles; sin soporte para AMD, Intel, macOS ni Linux.
- Requiere SSD NVMe para el streaming de expertos; un SATA reduce notablemente el rendimiento.
- El modelo base esta entrenado y etiquetado solo en ingles; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje; en tareas de agente de codigo con herramientas de ficheros conviene revisar los cambios antes de aplicarlos.
- La licencia Apache 2.0 permite uso comercial, pero no hay informacion sobre licencias de terceros en el codigo CUDA propietario incluido en el paquete.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- La salida es bit a bit identica a la no especulativa solo a temperatura 0; con muestreo depende de la implementacion de la regla de aceptar o remuestrear.
- El autor advierte de que cerrar aplicaciones con uso intensivo de GPU (fondos de video, pestanas de navegador con video) mejora el rendimiento de las ejecuciones en caliente al liberar VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MABA-Studios-AI/Qwen4-Speed-Runner
- Descarga directa del paquete V2: https://huggingface.co/MABA-Studios-AI/Qwen4-Speed-Runner/resolve/main/Qwen-4-Speed-Runner.zip
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
