# hamitta/agent-terminal-0.8b

## Resumen

`hamitta/agent-terminal-0.8b` es un modelo de lenguaje especializado y muy acotado que actúa como el componente de clasificación de intenciones dentro de Agent Terminal, un shell que permite escribir en lenguaje natural (turco o inglés) una orden precedida de `abi` y dejar que el sistema la traduzca a una operación de ficheros. El modelo no genera comandos: recibe el listado del directorio actual y la frase del usuario, y responde con una única línea que indica una de 22 tareas predefinidas (`copy`, `move`, `search`, `zip`, etc.) junto con sus argumentos. Es el autor del proyecto, el usuario de Hugging Face `hamitta`, quien publica el modelo, el dataset de entrenamiento y el repositorio del cliente.

Técnicamente es Qwen3.5-0.8B (0,8 mil millones de parámetros) adaptado con un LoRA de rango 32 y fusionado en bf16; existe también una versión de 4 bits de 444 MB publicada en Ollama bajo `hamitarsln/agent-terminal`. La apuesta de diseño es deliberadamente minimalista: al restringirse a una tabla cerrada de tareas y copiar literalmente nombres de fichero ofrecidos por el sistema, un modelo tan pequeño puede ejecutarse en portátiles y responder en menos de 200 ms, con una validación posterior hecha en código que descarta cualquier salida incoherente.

Su relevancia radica en que demuestra un patrón de uso realista de modelos pequeños en agentes: la responsabilidad del LLM se limita a interpretar la frase y elegir entre opciones cerradas, mientras el código asume la verificación contra el disco y la construcción segura del comando. Es un caso de estudio de cómo separar razonamiento semántico de ejecución determinista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con adaptador LoRA de rango 32 (alpha 64) fusionado en el modelo base |
| Parámetros totales | no disponible (el recuento de la ficha no está verificado; el nombre indica 0.8B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (checkpoint principal); 4 bits con `mlx_lm convert -q --q-bits 4 --q-group-size 64` para Ollama |
| Idiomas soportados | turco (`tr`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); build 4-bit para Ollama (444 MB) |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5-0.8B con un LoRA de rango 32 y alpha 64 aplicado sobre todas las capas lineales, entrenado con tasa de aprendizaje 2e-4 y decaimiento coseno, batch de 32, dos épocas, pérdida calculada solo sobre la respuesta, en bf16 y sobre una única A100 de 40 GB durante 46 minutos. Tras cada época, la pérdida de validación fue de 0,00327 y 0,00059 respectivamente. El adaptador se fusionó en el modelo base y se convirtió a 4 bits para su distribución en Ollama.

Los datos provienen de `hamitta/agent-terminal-data`, con 73.013 filas: frases de plantilla reescritas por Qwen3.5-27B con la forma en que la gente escribe realmente, conservadas únicamente cuando una pasada ciega producía la misma respuesta, más copias con nombres en turco. Las frases del examen se eliminaron del conjunto y no se utilizaron datos reales de usuarios. No se menciona RLHF ni DPO.

El diseño resuelve el problema de la generación de comandos peligrosos evitando que el modelo los escriba: su única salida válida es una tarea de la tabla `plan.rs` y un conjunto de slots, cuyos valores deben coincidir con entradas que el propio terminal ha ofrecido previamente.

## Capacidades

- Clasificación de un enunciado en lenguaje natural sobre una tabla cerrada de 22 tareas de manipulación de ficheros (`make-folder`, `make-file`, `go`, `show`, `open`, `trash`, `rename`, `move`, `copy`, `clear`, `where`, `whoami`, `date`, `back`, `read`, `head`, `tail`, `search`, `find`, `zip`, `unzip`, `edit`) o `none`.
- Extracción de slots: nombres de fichero y carpeta existentes, nombres nuevos explícitos en la frase.
- Copia precisa de nombres tal como aparecen en el listado del directorio ofrecido en el prompt.
- Comprensión de turco e inglés de forma indistinta en la misma frase.
- No cubre generación libre de texto, razonamiento abierto, código, matemáticas, visión, tool calling genérico ni conversación multi-turno.
- No es un modelo de chat: espera un prompt en texto plano con el formato `here:`, listado del directorio, `say:` frase, `do:` y responde una sola línea.
- Decodificación especulativa o "thinking mode": no disponible.

## Casos de uso

- Shell asistido para usuarios de terminal poco expertos: al escribir `abi` seguido de la orden en turco o inglés, el modelo selecciona la tarea y los slots, y el código del terminal construye el comando final y decide si requiere confirmación. Adecuado por su reducida latencia (112-187 ms de mediana) y su ejecución en portátiles.
- Asistentes de administración de ficheros en aplicaciones de escritorio o IDEs con área de trabajo acotada: el listado de dos niveles que el cliente inyecta en el prompt permite que el modelo elija rutas existentes sin alucinar nombres.
- Automatización de tareas repetitivas de organización de carpetas (renombrar lotes, mover por extensión, comprimir subdirectorios): el modelo responde la operación y los objetos, y el código desambigua y valida antes de ejecutar.
- Integración en pipelines donde la generación de comandos por LLM es peligrosa: el modelo nunca emite `rm` ni syntax de shell, lo que reduce el riesgo de inyección y de comandos maliciosos frente a soluciones basadas en generación libre.
- Prototipos de agentes con validación en código: sirve de ejemplo para separar el componente de interpretación de intenciones del componente de ejecución, con auditoría directa del dataset y del código de entrenamiento incluidos.
- Educación y evaluación de modelos pequeños en tareas estructuradas: al comparar contra Qwen3.5-4B y Qwen2.5-1.5B con exámenes públicos en el dataset del autor, permite medir cuánto mejora un LoRA especializado frente al modelo base sin entrenar.
- Despliegue local sin GPU: el build 4-bit de 444 MB en Ollama puede ejecutarse en CPU o en Apple Silicon con la latencia indicada por el autor.

## Benchmarks y rendimiento

Evaluación realizada a través del propio código del terminal, en Apple M4 con Ollama y cuantización de 4 bits, temperatura 0. La métrica es número de respuestas correctas sobre el total de cada examen.

| Modelo | Tamaño | Inglés (84) | Turco (60) | Rutas (24) | Difícil (39) | Mediana de respuesta |
|---|---|---|---|---|---|---|
| agent-terminal:0.8b (este modelo) | 444 MB | 81 | 57 | 24 | 26 | 112-187 ms |
| qwen3.5:4b | 4,0 GB | 77 | 49 | 20 | 32 | 918-1283 ms |
| qwen2.5:1.5b | 986 MB | 61 | 43 | 20 | 22 | 300-628 ms |
| Qwen3.5-0.8B sin entrenar | - | 29 | 11 | 1 | - | 128-230 ms |

En condiciones de máxima permisividad (todas las tareas autorizadas a ejecutarse sin confirmación), 5 de las 207 respuestas produjeron líneas erróneas que se ejecutaron automáticamente, ninguna de ellas modificó un fichero. Los exámenes completos y las tablas están disponibles en el dataset del autor y en el README del repositorio.

## Requisitos de hardware

- bf16 completo: el repositorio ocupa 1,8 GB; se necesitan aproximadamente 2-3 GB de VRAM o memoria unificada para inferencia cómoda con los pesos y las cachés.
- Cuantización de 4 bits en Ollama: 444 MB, ejecutable en CPU o en cualquier GPU con 1 GB de VRAM disponible.
- Compatible con GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y Apple Silicon (medido específicamente en un M4).
- Opciones de despliegue: Ollama (`hamitarsln/agent-terminal:0.8b`), biblioteca `transformers` con `dtype="bfloat16"`, y el cliente propio Agent Terminal (`cargo install --git https://github.com/hamitarsln/agent-terminal agent-terminal`). Otras runtimes como GGUF en llama.cpp o vLLM están listadas como issues abiertos del proyecto.
- Throughput y latencia: el autor reporta una mediana de 112-187 ms por respuesta en Apple M4 con Ollama y 4 bits. No se publican métricas de throughput ni de latencia para GPU discreta.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Idoneidad como intérprete de órdenes de shell |
|---|---|---|---|---|
| agent-terminal-0.8b | 0,8B (444 MB en 4-bit) | no disponible | Apache 2.0 | Especializado en 22 tareas cerradas; 81/84 en inglés y 57/60 en turco |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | 29/84 en inglés y 11/60 en turco sin ajuste |
| Qwen2.5-1.5B | 1,5B (986 MB en Ollama) | no disponible | Apache 2.0 | 61/84 en inglés, 43/60 en turco |
| Qwen3.5-4B | 4B (4,0 GB en Ollama) | no disponible | Apache 2.0 | 77/84 en inglés, 49/60 en turco; 32/39 en el examen difícil frente a 26/39 del 0.8B |

El modelo se destaca en inglés, turco y manejo de rutas, mientras que la variante de 4B mantiene una ventaja en el examen de casos difíciles; el 0.8B especializado compensa con una latencia de 5 a 7 veces menor y 10 veces menos peso.

## Limitaciones y advertencias

- Conoce exactamente 22 tareas; no es un modelo de chat ni un asistente de shell general. Cualquier otro tipo de orden quedará fuera de distribución.
- No debe ejecutarse su salida sin validación en código: el terminal es quien comprueba que la tarea esté en la tabla, que cada slot sea una entrada ofrecida y que la frase mencione cada selección.
- En casos difíciles falla al traducir nombres entre idiomas (por ejemplo, asocia "photos" con `fotoğraflar/`) y al copiar nombres atípicos (pierde el `$` de `$(whoami).txt`). El terminal declina esas respuestas en lugar de adivinar.
- No es multilingüe fuera de turco e inglés.
- Riesgo de alucinación de nombres o tareas si se le ofrece un prompt que no siga el formato esperado.
- Licencia Apache 2.0: permite uso comercial. El modelo base Qwen3.5-0.8B y el modelo profesor Qwen3.5-27B comparten la misma licencia.
- Sólo se ha publicado una versión de 4 bits para Ollama; la inferencia en `transformers` recomendada es bf16 codiciosa con parada en el primer salto de línea.
- No hay datos verificados de sesgos ni de comportamiento fuera del dominio de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamitta/agent-terminal-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/hamitta/agent-terminal-data
- Repositorio Agent Terminal: https://github.com/hamitarsln/agent-terminal
- Tabla de tareas (`plan.rs`): https://github.com/hamitarsln/agent-terminal/blob/main/cli/src/plan.rs
- Script de entrenamiento: https://github.com/hamitarsln/agent-terminal/blob/main/model/train_gpu.py
- Benchmarks del proyecto: https://github.com/hamitarsln/agent-terminal#benchmarks
- Issues del proyecto: https://github.com/hamitarsln/agent-terminal/issues/new/choose
- Distribución en Ollama: https://ollama.com/hamitarsln/agent-terminal
- Build de Ollama específica (0.8b): https://ollama.com/hamitarsln/agent-terminal:0.8b
