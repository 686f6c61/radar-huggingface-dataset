# CoBeDigger/krama-coder-1.5b

## Resumen

Krama Coder 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba, desarrollado por el usuario independiente CoBeDigger. Su objetivo no es competir en capacidad de generación de código, sino reestructurar la forma de respuesta del modelo base para convertirlo en un tutor de programación offline orientado a principiantes en Python y FastAPI. Para tareas de código responde en tres bloques (Plan, Code y Why), y para preguntas rápidas ofrece respuestas breves y directas.

El modelo se distribuye principalmente en formato GGUF cuantizado a 4 bits (Q4_K_M, 986 MB) para ejecutarse en CPU de portátil sin conexión a internet, con velocidades reportadas de 33-36 tokens por segundo en un Intel Core Ultra 7 155H. Es una versión preview (v0.1) que el propio autor califica como no lista para producción y no apta como modelo general de programación.

Con 1.543.714.304 parámetros, licencia Apache 2.0 y soporte exclusivo de inglés, su relevancia radica en el enfoque educativo y en el despliegue ligero: demuestra que un ajuste fino con LoRA sobre un modelo de 1.5B puede cambiar el estilo de respuesta de forma medible sin sacrificar demasiada corrección en tareas acotadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB); otros tipos no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribución principal); safetensors (pesos del modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only densa de Qwen2.5-Coder-1.5B-Instruct. La intervención del autor se limita a un ajuste fino con LoRA sobre todas las capas lineales (rank 16, alpha parcialmente documentado en la model card), sin modificar la arquitectura subyacente. Según el autor, toda la capacidad de programación procede del modelo base; Krama solo altera el formato y el tono de las respuestas.

El dataset de entrenamiento consta de 1.578 ejemplos: 776 de Python, 471 de FastAPI, 316 respuestas cortas y 15 sobre la autoría del modelo. La mayoría de las respuestas fueron generadas por Qwen2.5-Coder-7B-Instruct y se conservaron únicamente si su código superaba sus propias pruebas; 92 ejemplos fueron escritos a mano. Se eliminaron ejemplos que coincidían con las tareas de evaluación. El dataset no se ha publicado en esta versión preview. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de código Python con formato estructurado en tres bloques: Plan (pasos numerados), Code (bloque ejecutable) y Why (explicación en lenguaje llano).
- Generación de código FastAPI para principiantes, aunque con tasa de fallo elevada (6 de 12 tareas de evaluación).
- Respuestas breves y directas a preguntas conceptuales de Python (por ejemplo, diferencia entre `==` e `is`).
- Explicación pedagógica del código generado, orientada a quien aprende.
- Ejecución offline en CPU sin conexión a internet.
- Integración con Ollama (API local en `http://localhost:11434`) y con extensiones de VS Code compatibles con Ollama, como Continue.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Tutor de Python para principiantes: el modelo explica cada solución en tres bloques (plan, código y justificación), lo que facilita el aprendizaje autónomo sin conexión. Adecuado por su formato pedagógico y su tamaño reducido.
- Entorno de aprendizaje en aulas sin internet: al ejecutarse en CPU de portátil con Ollama, puede desplegarse en equipos modestos de laboratorios o aulas sin infraestructura de GPU.
- Asistente integrado en VS Code: mediante la extensión Continue y la API local de Ollama, el modelo ofrece sugerencias y explicaciones dentro del editor sin enviar código a servicios externos.
- Práctica de FastAPI: para ejercicios guiados de creación de endpoints sencillos, con la advertencia de que el modelo a veces añade modelos Pydantic innecesarios o interpreta mal el cuerpo JSON.
- Resolución de dudas conceptuales de Python: respuestas cortas y directas sobre semántica del lenguaje (igualdad vs identidad, tipos mutables, etc.), útiles como primer recurso de consulta.
- Prototipado educativo de ajuste fino: como ejemplo reproducible de cómo un LoRA sobre un modelo de 1.5B modifica el estilo de respuesta, sirve para cursos o talleres sobre fine-tuning y despliegue con Ollama.
- Generación de ejercicios resueltos: el formato Plan/Code/Why permite producir material de estudio con solución y justificación en un solo paso, siempre con revisión humana del código.

## Benchmarks y rendimiento

Datos publicados por el autor. Los tres sistemas comparados usan el mismo archivo Q4_K_M de 986 MB en Ollama a temperatura 0. "Base + instrucción" es el modelo base con una instrucción escrita para responder como Krama.

| Sistema | Python (12) | FastAPI (12) | Longitud media respuestas rápidas | HumanEval (164) |
|---|---|---|---|---|
| Modelo base | 9 | 6 | 273 tokens | 120 (73,2 %) |
| Base + instrucción | 9 | 5 | 218 tokens | 98 (59,8 %) |
| Krama v0.1 | 9 | 6 | 121 tokens | 112 (68,3 %) |

Calidad pedagógica (evaluación ciega con Llama 3.1 8B, media sobre 2 por criterio):

| Sistema | Plan | Why | Claridad | Longitud | Total código (de 8) | Respuestas rápidas (de 4) |
|---|---|---|---|---|---|---|
| Modelo base | 1,08 | 0,67 | 1,04 | 1,58 | 4,38 | 1,33 |
| Base + instrucción | 1,83 | 1,17 | 1,17 | 1,79 | 5,96 | 1,33 |
| Krama v0.1 | 1,92 | 1,17 | 1,21 | 1,96 | 6,25 | 2,00 |

El autor advierte que las ejecuciones en CPU no son exactamente repetibles y que las 30 tareas propias comparten temáticas con los datos de entrenamiento, por lo que HumanEval es la medida más fiable. Krama queda 8 tareas por debajo del modelo base puro en HumanEval.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo GGUF Q4_K_M ocupa 986 MB y cabe en RAM de sistema.
- GPU recomendadas: no aplica para el formato distribuido; cualquier GPU con al menos 2 GB de VRAM podría cargar el modelo cuantizado, aunque el caso de uso declarado es CPU.
- Cabe en cualquier portátil convencional: el autor reporta 33-36 tokens por segundo en un Intel Core Ultra 7 155H.
- Opciones de despliegue: Ollama (`ollama run hf.co/CoBeDigger/krama-coder-1.5b`), API local de Ollama, extensión Continue en VS Code. El repositorio incluye un `Modelfile` para reconstruir el modelo con `ollama create`.
- Latencia y throughput: 33-36 tokens/s en CPU según el autor; no se documentan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krama Coder 1.5B | 1,54B | no disponible | 68,3 % (Q4_K_M) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible en la información | 73,2 % (Q4_K_M, medición del autor) | Apache 2.0 | Hugging Face, múltiples formatos |
| Qwen2.5-Coder-7B-Instruct | 7,6B (aprox.) | no disponible en la información | no disponible en la información | Apache 2.0 | Hugging Face; usado por el autor para generar datos |

La comparación relevante es con su propio modelo base: Krama pierde 8 tareas de HumanEval pero gana en calidad pedagógica y reduce a la mitad la longitud de las respuestas rápidas. Frente al modelo de 7B, este último se usó solo como generador de datos de entrenamiento, no como referencia de rendimiento en la model card.

## Limitaciones y advertencias

- Versión preview v0.1: el autor la declara explícitamente no lista para producción y no apta como modelo general de programación.
- FastAPI: 6 de 12 tareas de evaluación fallan; el modelo a veces añade modelos Pydantic innecesarios o interpreta un cuerpo JSON como parámetro de tipo string.
- Las explicaciones del bloque Why son breves, a veces genéricas y no siempre precisas; deben tratarse como punto de partida.
- Solo inglés, y solo Python y FastAPI. No cubre otros lenguajes ni dominios.
- Con 1,5B parámetros comete errores lógicos que modelos mayores no cometerían.
- Riesgo de alucinación en código y explicaciones; el autor recomienda ejecutar siempre el código generado.
- El dataset de entrenamiento no se publica, lo que limita la reproducibilidad y la auditoría de sesgos.
- Las métricas propias se obtuvieron en CPU con variabilidad entre ejecuciones y sobre tareas que comparten temática con el entrenamiento; pueden favorecer al modelo.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y la naturaleza preview desaconsejan su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoBeDigger/krama-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo generador de datos de entrenamiento: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Ollama: https://ollama.com
- HumanEval: https://github.com/openai/human-eval
