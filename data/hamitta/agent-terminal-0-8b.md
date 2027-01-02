# hamitta/agent-terminal-0.8b

## Resumen

agent-terminal-0.8b es un modelo de lenguaje especializado desarrollado por hamitta (usuario de Hugging Face) que convierte una instrucción en lenguaje natural (en turco o inglés) en una única tarea de shell de una lista fija de 22 comandos. No es un modelo de propósito general: es el componente de traducción de lenguaje natural a comandos del proyecto Agent Terminal (https://github.com/hamitarsln/agent-terminal), que verifica cada nombre contra el disco antes de ejecutar el comando.

Está construido sobre Qwen/Qwen3.5-0.8B mediante un LoRA de rango 32 fusionado con el modelo base en bf16. Se distribuye como safetensors y como GGUF (Q4_K_M, 541 MB), y también está disponible en Ollama (build de 4 bits, 444 MB). Su pipeline declarado es text-generation y admite los idiomas turco (tr) e inglés (en).

Su relevancia es de nicho pero clara: permite operar un terminal mediante frases como "say: notları projelere kopyala" devolviendo una línea estructurada ("do: copy | what=notlar.txt | to=projeler"). En los benchmarks del propio autor (exámenes internos del proyecto, no benchmarks públicos) obtiene 82/84 en inglés, 58/60 en turco, 24/24 en rutas y 37/39 en casos difíciles, con una latencia mediana de 123–209 ms en un Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B con LoRA de rango 32 fusionado (base transformer) |
| Parametros totales | 0,8B (según el nombre del modelo; recuento sin verificar según Hugging Face) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la documentación; el ejemplo de llama-server usa `-c 4096` |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_K_M (541 MB), 4 bits para Ollama (444 MB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (y build de Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B al que se aplica un LoRA de rango 32 (alpha 64) sobre todas las capas lineales, con lr 2e-4 y decaimiento coseno, batch 32, 2 épocas, pérdida calculada solo sobre la respuesta, en bf16. El entrenamiento se realizó en una única A100 de 40 GB en 54 minutos. La pérdida de validación fue 0,0129 tras la época 1 y 0,00306 tras la época 2. El adaptador se fusionó con el modelo base; para Ollama se convirtió con `mlx_lm convert -q --q-bits 4 --q-group-size 64`.

Los datos de entrenamiento corresponden a la rama `r8` del dataset hamitta/agent-terminal-data (90.676 filas). Incluye frases plantilla reescritas por Qwen3.5-27B para imitar habla real (conservadas solo cuando una pasada ciega daba la misma respuesta), nombres generados a partir de 8.751 palabras (diccionario Zemberek-NLP, Webster's Second y palabras inventadas) y unas 2.200 frases en turco de MASSIVE 1.1 (FitzGerald et al., 2022, Amazon, CC BY 4.0). Las frases de examen y los nombres de examen se eliminaron del entrenamiento y no se usaron datos reales de usuarios. Según el autor, la ronda 8 añade 6.000 filas centradas en los tipos de error detectados en un conjunto de desarrollo de 3.000 casos.

El formato de prompt es texto plano, sin plantilla de chat: `here:` seguido de una entrada por línea (carpetas con `/`, dos niveles de profundidad), `say:` con la frase y `do:` al final. La respuesta es una línea con una tarea de la lista fija: `make-folder make-file go show open trash rename move copy clear where whoami date back read head tail search find zip unzip edit`, o `none`, junto con los archivos o nombres implicados.

## Capacidades

- Traducción de lenguaje natural (turco o inglés) a un único comando de shell de una lista fija de 22 tareas.
- Generación estructurada en una línea con el formato `do: <tarea> | <clave>=<valor> ...` o `none`.
- Selección de entidades (nombres de archivo o carpeta, nuevos nombres) a partir de una lista de entradas del directorio proporcionada en el prompt.
- Manejo de rutas especiales (`..` y `~`) solo cuando la frase indica "subir" o "home".
- Capacidad limitada de detección de intención: declinar tareas fuera de la lista o de charla casual.
- Diseñado para funcionar con gramática restringida en llama.cpp que limita la salida a tareas, entradas listadas y palabras de la frase (565 de 578 casos del examen con gramática frente a 563 sin ella, según el autor).
- No tiene modo de razonamiento, visión, audio ni tool calling general: el único "tool calling" es la emisión de la línea de comando descrita.

## Casos de uso

- Copia, movimiento y renombrado de archivos desde lenguaje natural: el usuario escribe "copy notlar.txt to projeler" o su equivalente en turco y el modelo devuelve la tarea y los nombres; el terminal verifica los nombres contra el disco y ejecuta el comando o espera confirmación.
- Navegación por directorios y listado: tareas `go` y `show` para cambiar de directorio o listar contenido con una frase breve, útil en entornos sin interfaz gráfica.
- Búsqueda y localización de archivos: tareas `search` y `find`, entrenadas con datos de MASSIVE y con la corrección específica de distinguir `find` de `search` introducida en la ronda 8.
- Automatización de flujos simples en Demonios o scripts: el model card muestra un ejemplo de invocación con `AT_LLAMA` sobre llama-server, integrable en scripts de shell que reciben una frase y ejecutan la salida.
- Asistente de terminal embebido en aplicaciones de escritorio o web: el paquete se distribuye como GGUF y como modelo de Ollama, de modo que puede integrarse en herramientas locales sin depender de un servicio en la nube.
- Leer archivos grandes por partes: tareas `read`, `head` y `tail` para previsualizar contenidos con instrucciones cortas, útil para revisar logs o fichas de texto desde el terminal.
- Empaquetado y edición: tareas `zip`, `unzip` y `edit` para comprimir carpetas o abrir un archivo en el editor, con los nombres extraídos por el modelo y validados por el terminal.
- Filtrado previo de peticiones: dado que el modelo devuelve `none` en entradas fuera de su lista de tareas, sirve como paso barato (444 MB, latencia de 123–209 ms en M4) para separar comandos válidos de otros antes de delegar en un modelo mayor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Se midieron a través del código del propio terminal, en un Apple M4, con Ollama en 4 bits y temperatura 0. Las columnas indican aciertos entre el total de casos por categoría.

| Modelo | Tamano | Ingles (84) | Turco (60) | Rutas (24) | Dificil (39) | Respuesta mediana |
|---|---|---|---|---|---|---|
| agent-terminal, ronda 8 | 444 MB | 82 | 58 | 24 | 37 | 123–209 ms |
| agent-terminal, ronda 7 | 444 MB | 80 | 57 | 24 | 36 | 74–175 ms |
| agent-terminal, ronda 3 | 444 MB | 81 | 57 | 24 | 26 | 112–187 ms |
| qwen3.5:4b | 4,0 GB | 77 | 49 | 20 | 32 | 918–1283 ms |
| qwen2.5:1.5b | 986 MB | 61 | 43 | 20 | 22 | 300–628 ms |

El autor advierte que las rondas 8 y 7 se cronometraron seguidas en una máquina ocupada y las demás en una máquina inactiva (la ronda 7 sola midió 68–122 ms). En cuatro exámenes adicionales de 371 casos, la ronda 8 acierta 362, la ronda 7 357 y la ronda 3 294. En uno de esos exámenes, con 210 frases cuyos nombres provienen de palabras no vistas en entrenamiento, la ronda 8 acierta 208. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,6 GB en BF16 (0,8B parámetros a 2 bytes), 444 MB en la build de Ollama en 4 bits y 541 MB para el GGUF Q4_K_M.
- GPU recomendadas: el autor reporta ejecución local en Apple M4; para llama.cpp puede correr en cualquier GPU con 2 GB o más (RTX 3050 6 GB, RTX 4090, A100, H100 son válidas aunque sobradas). El fine-tuning se hizo en una A100 de 40 GB.
- Cabe en cualquier GPU de consumo actual: RTX 3060, RTX 4060, RTX 4090, integradas de Apple y, muy probablemente, en GPU de portátiles con 4 GB o más.
- Opciones de despliegue: Ollama (build `hamitarsln/agent-terminal`, 4 bits), llama.cpp con `llama-server -hf hamitta/agent-terminal-0.8b:Q4_K_M --port 8099 -c 4096` (y gramática opcional), y transformers con `AutoModelForCausalLM` en bf16 y decodificación greedy.
- Latencia y throughput: respuesta mediana de 123–209 ms en Apple M4 con Ollama 4 bits (ronda 8); el autor no publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-terminal-0.8b (ronda 8) | 0,8B | No disponible (ejemplo con `-c 4096`) | 82/84 inglés, 58/60 turco, 24/24 rutas, 37/39 difícil | Apache-2.0 | Hugging Face (safetensors, GGUF), Ollama |
| qwen3.5:4b | 4B | No disponible | 77/84 inglés, 49/60 turco, 20/24 rutas, 32/39 difícil | Apache-2.0 (Qwen) | Ollama |
| qwen2.5:1.5b | 1,5B | No disponible | 61/84 inglés, 43/60 turco, 20/24 rutas, 22/39 difícil | Apache-2.0 | Ollama |
| agent-terminal-0.8b (ronda 7) | 0,8B | No disponible | 80/84 inglés, 57/60 turco, 24/24 rutas, 36/39 difícil | Apache-2.0 | Rama `r7` en Hugging Face, Ollama `0.8b-r7` |

La comparación con modelos de propósito general no es estricta porque estos no están entrenados para la lista fija de 22 tareas del terminal; por eso el autor los evalúa con el mismo arnés del proyecto. No hay resultados publicados con modelos comparables fuera del conjunto de exámenes propio.

## Limitaciones y advertencias

- Solo conoce las 22 tareas de la lista fija; no es un modelo de chat ni de propósito general.
- Las salidas no se deben confiar por sí solas: el terminal verifica cada nombre contra el disco y contra la frase antes de construir el comando. El autor menciona que, por configuración predeterminada, algunas salidas erróneas no se ejecutan sin pulsar Enter (una cifra de "comandos erróneos ejecutados sin Enter" aparece en la tabla de rondas: 1 en la ronda 8, 3 en la ronda 7 y 10 en la ronda 3).
- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento usa nombres sintéticos y frases de MASSIVE, lo que puede dejar sin cubrir vocabulario de usuarios reales o nombres de archivo muy atípicos.
- Riesgo de alucinación de nombres: el modelo puede inventar rutas o palabras de la frase; la tarea `find` confundida con `search` y los casos con `..` y `~` fuera de contexto fueron corrigidos en la ronda 8, pero no se descartan errores similares.
- Alcance de idiomas: solo turco e inglés. Otras lenguas no están soportadas.
- El contexto se ha probado al menos con `-c 4096` en llama.cpp; la longitud máxima oficial del modelo base Qwen3.5-0.8B no está declarada en la información disponible.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial. El autor no publica una cláusula adicional.
- La información sobre el recuento de parámetros (0,8B) no está verificada por Hugging Face y no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese recuento.
- No se han publicado benchmarks estándar (MMLU, HumanEval, etc.); los datos de rendimiento son exámenes propios del proyecto y pueden no ser representativos de otros entornos.
- El autor indica que la ronda 8 es la predeterminada desde la tarde del 2026-12-30, y las rondas anteriores están en ramas (`r7`, `r4`, `r3`) y en etiquetas de Ollama (`0.8b-r7`, `0.8b-r4`, `0.8b-r3`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamitta/agent-terminal-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/hamitta/agent-terminal-data
- Rama r7: https://huggingface.co/hamitta/agent-terminal-0.8b/tree/r7
- Rama r4: https://huggingface.co/hamitta/agent-terminal-0.8b/tree/r4
- Rama r3: https://huggingface.co/hamitta/agent-terminal-0.8b/tree/r3
- Repositorio Agent Terminal: https://github.com/hamitarsln/agent-terminal
- Registro de rondas (ROUNDS.md): https://github.com/hamitarsln/agent-terminal/blob/main/model/ROUNDS.md
- Definición de tareas y slots: https://github.com/hamitarsln/agent-terminal/blob/main/cli/src/plan.rs
- Código de entrenamiento: https://github.com/hamitarsln/agent-terminal/tree/main/model
- Script de instalación: https://raw.githubusercontent.com/hamitarsln/agent-terminal/main/install.sh
- Build en Ollama: https://ollama.com/hamitarsln/agent-terminal
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset MASSIVE 1.1: https://github.com/alexa/massive (FitzGerald et al., 2022, Amazon, CC BY 4.0)
