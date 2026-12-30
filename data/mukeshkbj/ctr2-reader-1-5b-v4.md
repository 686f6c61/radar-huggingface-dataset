# mukeshkbj/ctr2-reader-1.5b-v4

## Resumen

`ctr2-reader-1.5b-v4` es un ajuste fino (fine-tuning) del modelo base Qwen2.5-1.5B-Instruct desarrollado por el usuario mukeshkbj para el equipo 5 de la competición "Cut the Rework 2", ronda 2. Se trata de un modelo especializado en responder siete preguntas cerradas sobre una sola frase o una palabra de paso de los registros de una empresa, devolviendo siempre un único token como respuesta (etiquetas como `person`, `control`, `clear`, `judge`, `routine`, `1`, `2`, `proof`, `hours`, `growth` o `style`).

Técnicamente es un transformer Qwen2 con 1.543.714.304 parámetros (~1,5B), resultado de fusionar un LoRA de rango 16 sobre el checkpoint instruct de Qwen2.5. El prompt no usa plantilla de chat: recibe una letra de tarea seguida del texto (con nombres enmascarados como `<STEP1>`) y se selecciona el mejor primer token permitido para esa tarea. Es relevante como ejemplo de modelo ultraespecializado con vocabulario de salida restringido, pero el propio autor advierte explícitamente de que no es un modelo conversacional y no tiene otro uso.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y arquitectura compatible con transformers y text-generation-inference. Fue entrenado con 4.060 filas (frases reescritas por qwen3.5:9b y phi4:14b más sinónimos de palabras de paso), 400 pasos de 16 filas y learning rate 1e-4, en 8,5 minutos sobre un Apple M4 Pro. No se usó texto de las empresas ocultas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen2.5-1.5B-Instruct) con LoRA fusionado (rango 16) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión de entrenamiento; no se declaran cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repo | 3,1 GB |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2, y aplica un ajuste fino mediante LoRA de rango 16 que posteriormente se fusiona con los pesos base, dando lugar a un checkpoint único en safetensors. El entrenamiento empleó 4.060 filas procedentes de las 14 empresas de entrenamiento del kit de la competición, con frases reescritas por qwen3.5:9b y phi4:14b y sinónimos de palabras de paso. Se realizaron 400 pasos de 16 filas con learning rate de 1e-4, completados en 8,5 minutos en un Apple M4 Pro. El autor indica que no se utilizó texto de las empresas ocultas.

La innovación relevante no reside en la arquitectura, sino en el diseño de la interfaz: cada tarea se invoca con una letra (G, H, F, M, W, A u O) seguida del texto con nombres enmascarados (`<STEP1>`), sin plantilla de chat, y la salida se restringe a un único token seleccionado entre una lista cerrada de respuestas permitidas por tarea (por ejemplo, `person`/`control` para G, `clear`/`judge`/`routine` para H, `1`/`2` para F y M, `proof`/`hours`/`growth`/`style` para W, y una lista cerrada de acciones u objetos para A y O). Este formato de salida de un solo token reduce la latencia y evita la generación no deseada.

## Capacidades

- Clasificación de frases de registros empresariales en siete tareas cerradas (letras G, H, F, M, W, A y O).
- Respuesta con un único token perteneciente a un vocabulario restringido y predefinido por tarea.
- Interpretación de texto con nombres enmascarados mediante marcadores tipo `<STEP1>`.
- Selección del "mejor primer token permitido" como criterio de respuesta.
- Procesamiento de una sola frase o palabra de paso por invocación (no conversacional).
- Capacidades multilingües: únicamente inglés (`en`).
- No es un modelo de chat ni soporta tool calling, function calling ni razonamiento multi-paso más allá de la tarea puntual.

## Casos de uso

- **Clasificación de pasos normativos en registros de empresa**: dado un texto con nombres enmascarados, invocar la letra `G` para determinar si el paso se reserva a una persona o se protege como control (`person`/`control`). Es adecuado porque la salida binaria cabe en un token y la latencia es mínima.
- **Tipificación de instrucciones de trabajo**: usar la letra `H` para etiquetar una frase como `clear`, `judge` o `routine`. Se encaja en pipelines de extracción documental donde se necesita una etiqueta estándar y verificable.
- **Detección del primer proceso que cambia**: con la letra `F`, el modelo devuelve `1` o `2` indicando qué proceso se ve afectado primero. Útil en toma de decisiones sobre flujos de trabajo comparados por pares.
- **Identificación del rol que finaliza**: la letra `M` responde `1` o `2` indicando qué rol termina. Encaja en análisis de cambios de plantilla a partir de descripciones anonimizadas.
- **Clasificación de preferencias de aprobador de plantilla**: la letra `W` devuelve `proof`, `hours`, `growth` o `style` según lo que desea el nuevo aprobador. Sirve para encuestas y análisis de feedback de aprobadores.
- **Resolución de acciones o entidades conocidas**: las letras `A` y `O` resuelven una palabra de paso a una lista cerrada de acciones u objetos conocidos. Aplica a normalización de terminología en bases de datos internas.
- **Procesamiento masivo con baja latencia**: por su tamaño (1,5B) y la restricción a un token de salida, puede ejecutarse en lote sobre miles de frases en hardware modesto o en CPU para análisis internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite al repositorio de GitHub del proyecto (`https://github.com/mukeshkbj/cut-the-rework-round-2-team5`) para consultar los resultados, pero no se incluyen cifras en la model card proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 3,1 GB en precisión nativa (peso del repo) y del orden de 1 a 2 GB si se cuantiza a 8 o 4 bits; dado que la salida es un solo token, el coste de memoria dominante es el de los pesos.
- **GPU recomendadas**: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en precisión completa o cuantizada; GPU de datacenter como A100, H100 o L4 son válidas y muy sobredimensionadas.
- **Cabe en GPU consumer**: sí; cabría también en CPU con cuantización de 4 bits, dado el tamaño de 1,5B parámetros.
- **Opciones de despliegue**: transformers (librería declarada), text-generation-inference; también sería compatible con llama.cpp/Ollama si se convirtiera a GGUF, aunque el repositorio no declara cuantizaciones.
- **Latencia y throughput**: no disponible; con salida de un solo token y 1,5B parámetros, la latencia esperada es baja, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ctr2-reader-1.5b-v4 | 1,54B | No disponible | Apache 2.0 | Clasificación cerrada en 7 tareas (un token de salida) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | contexto estándar de Qwen2.5-1.5B-Instruct (no detallado aquí) | Apache 2.0 | Modelo chat generalista | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | contexto estándar de la familia Qwen2.5 | Apache 2.0 | Modelo chat generalista ligero | Hugging Face |

La comparativa estricta con modelos de la misma tarea no está disponible, ya que `ctr2-reader-1.5b-v4` está diseñado para un concurso cerrado y no existen alternativas públicas equivalentes con el mismo esquema de letras y salidas.

## Limitaciones y advertencias

- **No es un modelo conversacional**: el autor indica explícitamente que "no es un modelo de chat y no tiene otro uso". Usarlo fuera de las siete tareas y del formato de prompt especificado produce salidas sin garantía.
- **Formato de prompt estricto**: requiere una letra de tarea y el texto con nombres enmascarados, sin plantilla de chat; cambios en el formato pueden degradar la precisión.
- **Idioma**: solo inglés; no debe esperarse comportamiento fiable en español ni en otros idiomas.
- **Riesgo de alucinación**: aunque la salida se restringe a un vocabulario cerrado de tokens por tarea ("best allowed first token wins"), el modelo puede seleccionar un token permitido incorrecto; no existe verificación semántica automática.
- **Sesgos y dominio**: entrenado con 4.060 filas de 14 empresas del kit de competición, derivadas de reescrituras por qwen3.5:9b y phi4:14b más sinónimos; el rendimiento fuera de ese dominio no está garantizado y puede haber sesgos de los modelos generadores de datos.
- **Documentación escasa**: descargas 0 y likes 0 en el Hub al momento de la consulta; apenas hay métricas publicadas, por lo que no hay evidencia cuantitativa de precisión.
- **Licencia**: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen2.5-1.5B-Instruct conviene verificar las condiciones heredadas del modelo base.
- **Caveat de producción**: el autor remite a un repositorio de GitHub para código, frases de entrenamiento y resultados; revisar los resultados reales antes de cualquier uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mukeshkbj/ctr2-reader-1.5b-v4
- Repositorio de código y datos del proyecto: https://github.com/mukeshkbj/cut-the-rework-round-2-team5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
