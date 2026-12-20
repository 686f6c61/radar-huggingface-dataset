# kn0sti/codemini

## Resumen

CodeCunt (publicado en el Hub como `kn0sti/codemini`) es un modelo de lenguaje de 148.264.704 parámetros entrenado desde cero —tokenizador propio, preentrenamiento propio y ajuste de instrucciones propio— para convertir peticiones cortas en inglés en fragmentos de CSS o comandos de Bash. Lo desarrolla un equipo de cuatro personas como proyecto escolar en la Berufsbaud Akademie Passau, con kn0sti como responsable del proyecto. Emplea una arquitectura decoder de estilo Llama (`LlamaForCausalLM`) de 14 capas, dimensión oculta 768, 12 cabezas de atención, MLP de 2048 y RoPE, con una ventana de contexto de 1.024 tokens.

Su relevancia no está en competir con modelos generalistas, sino en demostrar que un modelo de 148M puede ejecutarse con fluidez en CPU (unos 230–260 tokens/s con el GGUF Q8_0 en 8 hilos) y resolver una tarea acotada de generación de CSS y Bash. El preentrenamiento consumió 3.000 millones de tokens en 377 minutos sobre una única RTX 4090 alquilada, con una mezcla por lote de 50 % CSS y 30 % Bash procedentes de The Stack (deduplicado) y 20 % texto en inglés de FineWeb-Edu.

El autor lo describe explícitamente como un proyecto de aprendizaje y no como un asistente de producción: recomienda verificar cada respuesta antes de usarla. Se distribuye bajo licencia Apache 2.0, solo en inglés, en formato `safetensors` float32 y en GGUF (`f16` y `q8_0`), con un `Modelfile` para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (`LlamaForCausalLM`), 14 capas, hidden size 768, 12 cabezas, MLP 2048, RoPE |
| Parametros totales | 148.264.704 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | float32 (`model.safetensors`), GGUF `f16`, GGUF `q8_0` (158 MB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors`, GGUF, `Modelfile` de Ollama |
| Tokenizador | SentencePiece BPE propio, 32.000 tokens, con byte fallback |
| Tokens especiales | `<\|system\|>`, `<\|user\|>`, `<\|assistant\|>` |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo Llama con 14 capas, dimensión oculta de 768, 12 cabezas de atención, capa MLP de 2048 y codificación posicional rotatoria (RoPE). El tokenizador es un SentencePiece BPE entrenado desde cero con 32.000 tokens y byte fallback, lo que evita fallos ante bytes fuera del vocabulario. El formato de prompt empleado en el ajuste de instrucciones es el de etiquetas de chat `<|system|>`, `<|user|>` y `<|assistant|>`, con un mensaje de sistema fijo que describe al modelo como un pequeño asistente que escribe CSS y Bash.

El preentrenamiento se realizó sobre 3.000 millones de tokens durante 377 minutos en una RTX 4090 alquilada, con una pérdida de validación final de 1,50. La mezcla por fila de lote fue 50 % CSS y 30 % Bash de The Stack deduplicado, más 20 % de texto en inglés de FineWeb-Edu; casi todos los documentos se vieron una sola vez. El ajuste de instrucciones usó unas 18.500 parejas pregunta/respuesta durante 2 épocas con tasa de aprendizaje 1e-4 y decaimiento coseno. Los pesos publicados son el promedio de 8 ejecuciones de ajuste con semillas distintas, una técnica que el autor señala como mediblemente superior a cualquier ejecución individual. Las parejas provienen de un generador de plantillas (15.238), de pares comentario/código derivados de The Stack (2.497), de explicaciones breves escritas por el equipo (337) y de explicaciones adicionales redactadas con Claude (450).

## Capacidades

- Generación de CSS a partir de peticiones cortas en inglés (por ejemplo, "Make the button blue" produce una regla `button { color: blue; }`).
- Generación de comandos y scripts de Bash (por ejemplo, borrar todos los archivos `.log` de una carpeta con `find`).
- Explicaciones breves en inglés sobre temas incluidos en el ajuste, como permisos de `chmod` o porcentajes.
- Respuestas de rechazo ante peticiones fuera del ámbito entrenado.
- Conversación de un solo turno efectivo: el formato de chat incluye los tres roles, pero la ventana de 1.024 tokens limita el diálogo multi-turno.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no hay soporte declarado de español.

## Casos de uso

- Generación rápida de reglas CSS en prototipado: para utilidades de estilo sencillas (centrar un `div` con flexbox, aplicar color o tipografía) el modelo devuelve código válido en milisegundos en CPU, lo que permite iterar sobre maquetas sin depender de un modelo grande.
- Autocompletado de comandos de shell en entornos didácticos: con 230–260 tokens/s en 8 hilos de CPU, puede sugerir comandos `find`, `chmod` o de gestión de archivos en terminales de aprendizaje, donde el coste de un error es bajo y el usuario revisa la salida.
- Asistente embebido en una herramienta interna de administración: el GGUF Q8_0 ocupa 158 MB y cabe en cualquier portátil, por lo que puede integrarse como ayuda contextual en un panel web interno para tareas repetitivas de CSS y shell.
- Docencia y formación en sistemas: sirve como ejemplo reproducible de entrenamiento completo desde cero (tokenizador, preentrenamiento y ajuste de instrucciones) con un presupuesto de una sola GPU y menos de 7 horas de cómputo.
- Filtro o generador de snippets en pipelines de revisión: puede producir borradores de comandos de limpieza de archivos o reglas CSS que después pasan por un linter (`shellcheck`, `stylelint`) antes de aplicarse, aprovechando que el modelo es pequeño y determinista con decodificación voraz.
- Demostraciones en entornos sin GPU: al ejecutarse en CPU y con un GGUF `q8_0` de 158 MB, es viable en contenedores ligeros, aulas con equipos modestos o incluso dentro del visor de PDF de Chrome (el autor menciona una versión que corre ahí a unos 5 tokens/s).

## Benchmarks y rendimiento

Resultados medidos con el GGUF Q8_0 en Ollama y decodificación voraz, según la model card:

| Prueba | Resultado |
|---|---|
| 24 tareas fijas: sintaxis válida | CSS 12/12, Bash 8/8 |
| 24 tareas fijas: la respuesta termina por sí sola | 24/24 |
| Conjunto de prueba nuevo (60 tareas, medido una sola vez) | 54/60 |
| Conjunto de prueba ampliado (100 tareas) | 90/100 |
| Conjuntos de práctica (90 tareas) | 87/90 |
| Velocidad (Q8_0, 8 hilos de CPU) | 230–260 tokens/s |

Ninguna de las 24 tareas fijas aparece en los datos de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en float32 ocupa aproximadamente 593 MB de pesos (148M × 4 bytes); el GGUF Q8_0 ocupa 158 MB.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una RTX 4090, pero la inferencia está pensada para CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en CPU sin GPU dedicada.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), `transformers` con `AutoModelForCausalLM`, y GGUF en `llama.cpp` o servidores compatibles. El autor advierte que el archivo `Modelfile` debe llamarse exactamente así; si no, Ollama construye el modelo sin plantilla de prompt y las respuestas carecen de sentido.
- Latencia y throughput: unos 230–260 tokens/s con Q8_0 en 8 hilos de CPU; alrededor de 5 tokens/s en la variante que corre dentro del visor de PDF de Chrome.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeCunt (`kn0sti/codemini`) | 148M | 1.024 tokens | CSS y Bash, inglés | Apache 2.0 | Hugging Face (safetensors, GGUF, Modelfile) |
| SmolLM2-135M | 135M | 8.192 tokens | Lenguaje general, inglés | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 494M | 32.768 tokens | Código multilingüe | Apache 2.0 | Hugging Face |
| StableLM-2-1.6B | 1.600M | 4.096 tokens | Lenguaje general | Stability AI Community | Hugging Face |

La comparación con estos modelos no se ha medido en la información disponible; se listan como alternativas de la misma categoría por tamaño o tarea, no como resultado de una evaluación conjunta. CodeCunt es el más pequeño de la lista y el único especializado exclusivamente en CSS y Bash, a costa de una ventana de contexto muy reducida (1.024 tokens frente a 8.192 o más en los otros).

## Limitaciones y advertencias

- No calcula: puede copiar números pero no operar con ellos; por ejemplo, "smaller than 768px" puede convertirse en 719px en lugar de 767px.
- No detecta valores inválidos: acepta entradas como `chmod 888` o `150 %` sin avisar.
- Las explicaciones en inglés solo funcionan para los temas incluidos en el ajuste; las tareas desconocidas fallan.
- Entradas de 1.024 tokens o más no funcionan: Ollama recorta silenciosamente el inicio del prompt.
- Errores ocasionales de copia en nombres y rutas.
- Ventana de contexto de 1.024 tokens: insuficiente para conversaciones multi-turno largas o archivos extensos.
- Solo inglés; no hay soporte declarado de español.
- Es un proyecto escolar y el propio autor lo califica como no apto para producción; recomienda revisar cada respuesta.
- Los datos de preentrenamiento provienen de The Stack y FineWeb-Edu: se aplicaron filtros (eliminación de CSS y Bash inválidos, archivos minificados, copias de frameworks, datos binarios, archivos muy cortos o muy largos y duplicados, y sustitución de correos, IP y claves de acceso por marcadores), pero persisten los sesgos inherentes a esos corpus.
- Riesgo de alucinación en comandos de shell destructivos: cualquier salida debe validarse antes de ejecutarse.
- La licencia Apache 2.0 permite uso comercial, pero las licencias originales de los archivos de The Stack siguen vigentes y sus términos de uso aplican.
- El código y las ejecuciones de entrenamiento se realizaron con ayuda de un asistente de programación con IA (Claude Code), y 450 parejas de instrucciones fueron redactadas con Claude.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kn0sti/codemini
- Perfil del autor: https://huggingface.co/kn0sti
- Dataset de preentrenamiento de código: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Dataset de preentrenamiento de texto: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
