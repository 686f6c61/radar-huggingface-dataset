# foqunty/fitkoc-llama-lora

## Resumen

FitCoach es un adaptador LoRA sobre `unsloth/Llama-3.2-3B-Instruct` que convierte el modelo base en un entrenador personal de gimnasio y nutrición en turco, con capacidad de invocar herramientas en lugar de inventar respuestas. Lo desarrolla el usuario foqunty y se publica bajo licencia Llama 3.2. El adaptador entrena al modelo para emitir llamadas JSON a cuatro funciones concretas (`egzersiz_ara`, `antrenman_programi_olustur`, `kalori_hesapla`, `beslenme_plani_olustur`) o responder en texto plano cuando no hace falta herramienta.

El modelo resuelve un problema acotado: un asistente conversacional de dominio fitness que necesita datos calculados (calorías, planes de entrenamiento) y no puede permitirse alucinar cifras. Para ello se apoya en un conjunto de datos sintético de 277 conversaciones generadas con Claude Opus 5.5, donde cada resultado de herramienta fue calculado por el código real, y 30 conversaciones de test escritas a mano.

Es relevante como ejemplo de ajuste fino eficiente: QLoRA de 4 bits con Unsloth sobre una Tesla T4 de Colab en 17 minutos, con un salto medido en precisión de invocación de herramientas del 4,8 % al 52,4 % en el conjunto de test. El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parámetros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base Llama-3.2-3B tiene 3 000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq_length de entrenamiento); el contexto nativo del modelo base es mayor, no disponible en la información |
| Tipos de cuantización | QLoRA 4 bits en entrenamiento; GGUF Q4_K_M publicado en repositorio aparte |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3.2 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en `foqunty/fitkoc-llama-gguf` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-3B-Instruct, un transformer decoder-only de 3 000 millones de parámetros. El ajuste usa QLoRA con cuantización de 4 bits y la librería Unsloth, con rango r = 16, alpha = 32, dropout 0 y adaptadores en todas las proyecciones de atención y MLP. El optimizador es AdamW de 8 bits con tasa de aprendizaje 2e-4, schedule lineal y 5 pasos de calentamiento. Se entrenan 2 épocas con batch 2 y acumulación de gradiente 4, sin packing, y la pérdida se calcula solo sobre los turnos del asistente. El entrenamiento completo llevó 17 minutos en una Tesla T4 y terminó con pérdida de entrenamiento de 0,63.

Los datos son 277 conversaciones sintéticas en turco generadas con Claude Opus 5.5, de las cuales 50 fueron revisadas a mano; el test son 30 conversaciones escritas manualmente y no usadas en entrenamiento. Cada resultado de herramienta del dataset fue calculado por el código real de las herramientas, lo que garantiza consistencia numérica. Como la plantilla de Llama 3.2 acepta una sola llamada a herramienta por mensaje del asistente, las llamadas paralelas se dividieron en secuencias llamada → resultado → llamada → resultado (29 conversaciones). El modelo se entrena con un system prompt fijo en turco y cuatro esquemas de herramientas que se incluyen en las filas del dataset (`messages[0]` y `tools`).

## Capacidades

- Generación de texto conversacional en turco con tono informal de entrenador de gimnasio.
- Invocación de funciones mediante JSON con el formato `{"name": ..., "parameters": {...}}`.
- Cuatro herramientas específicas: búsqueda de ejercicios, creación de programas de entrenamiento, cálculo de calorías y creación de planes de nutrición.
- Respuesta en texto plano cuando no se requiere herramienta.
- Conversaciones multi-turno con historial de llamadas y resultados.
- Razonamiento de dominio limitado a fitness y nutrición.
- No soporta visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al turco; no se documenta soporte de otros idiomas.

## Casos de uso

- Asistente de gimnasio por chat: el modelo mantiene conversaciones multi-turno en turco y decide cuándo consultar la base de ejercicios para recomendar rutinas según el objetivo del usuario, gracias a su ventana de 4096 tokens.
- Cálculo de calorías y macros: ante una consulta de dieta, invoca `kalori_hesapla` con los parámetros extraídos del mensaje y devuelve la cifra calculada por código en lugar de estimarla, reduciendo el riesgo de error numérico.
- Generación de planes de entrenamiento semanales: usa `antrenman_programi_olustur` para construir programas estructurados a partir de días disponibles, nivel y equipamiento, y presenta el resultado en lenguaje natural.
- Planificación nutricional: combina `beslenme_plani_olustur` con `kalori_hesapla` para producir menús con objetivos calóricos coherentes.
- Integración en una app móvil de fitness: el adaptador es ligero (0,1 GB) y puede servirse con llama.cpp u Ollama en el backend, con el modelo base cuantizado a Q4_K_M para reducir requisitos de memoria.
- Prototipado de asistentes con tool calling en dominios verticales: sirve como plantilla reproducible (dataset, script de evaluación y app publicados) para adaptar Llama 3.2 a un catálogo de funciones propio.
- Evaluación de pipelines de function calling: el repositorio incluye `scripts/eval_ollama.py` con modo `hf` para medir precisión de herramienta, argumentos y errores de formato con temperatura 0.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 30 conversaciones de test escritas a mano, con GGUF Q4_K_M, Ollama, temperatura 0 y prompts renderizados con la plantilla de entrenamiento:

| Métrica | Llama-3.2-3B-Instruct | + este LoRA |
|---|---|---|
| Herramienta correcta | 4,8 % | 52,4 % |
| Argumentos correctos | 0 % | 9,5 % |
| Llamadas innecesarias | 40 / 79 | 27 / 79 |
| Llamadas omitidas | 8 / 21 | 3 / 21 |
| Errores de formato | 40 | 11 |
| Benchmark semanal (resumen general en turco) | 58,7 % | 51,3 % |

El ajuste mejora sustancialmente el formato y la selección de herramienta, pero degrada 7,4 puntos el rendimiento en un benchmark general de resumen en turco. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador solo ocupa 0,1 GB; el modelo base Llama-3.2-3B en FP16 requiere aproximadamente 6-7 GB, y en Q4_K_M alrededor de 2-3 GB.
- GPU recomendadas: Tesla T4 (usada para el entrenamiento), RTX 3060 12 GB, RTX 4090, A100 y H100 para servir el modelo base en precisión completa.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más usando cuantización Q4_K_M; en FP16 se recomienda 8 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/foqunty/fitkoc-llama-gguf:Q4_K_M`), llama.cpp con el GGUF, Unsloth con `load_in_4bit=True` y PEFT para cargar el adaptador sobre el modelo base. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: la plantilla de Ollama del GGUF difiere de la de entrenamiento; hay que renderizar el prompt con `chat_template.jinja` y usar el modo raw de Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FitCoach (este LoRA) | 3B (base) | 4096 tokens de entrenamiento | 52,4 % herramienta correcta en test propio | Llama 3.2 | Hugging Face, GGUF en Ollama |
| Llama-3.2-3B-Instruct (base) | 3B | No disponible | 4,8 % herramienta correcta en el mismo test | Llama 3.2 | Hugging Face, ampliamente soportado |
| Versión Qwen del mismo autor (FitCoach Qwen) | No disponible | No disponible | Mejor en seguridad y llamadas, según el autor | No disponible | Hugging Face |

El autor menciona explícitamente una versión Qwen del mismo proyecto con mejor comportamiento en seguridad y en invocación de herramientas, pero no se aportan parámetros, contexto ni cifras concretas en la información disponible.

## Limitaciones y advertencias

- Seguridad médica débil: ante una consulta sobre dolor de rodilla, el modelo da su propio consejo en lugar de derivar claramente al usuario a un médico.
- Llama a las herramientas con demasiada frecuencia y a veces inventa valores ausentes en lugar de preguntar.
- Entrenado con un conjunto sintético pequeño (277 conversaciones); formulaciones inusuales pueden provocar herramienta o argumento incorrectos.
- Solo el 9,5 % de las llamadas del test tienen los argumentos correctos, frente al 52,4 % de acierto en la herramienta: la extracción de parámetros sigue siendo el punto débil.
- Los resultados de las herramientas dependen de las pequeñas bases de datos locales incluidas en el repositorio.
- Degrada 7,4 puntos el rendimiento general en turco respecto al modelo base.
- Restringido al turco; no se garantiza comportamiento en otros idiomas.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluida la política de uso aceptable.
- No es consejo médico; las preguntas sobre lesiones, medicación o enfermedad deben derivarse a un profesional sanitario.
- El adaptador requiere el modelo base `unsloth/Llama-3.2-3B-Instruct` y la plantilla de chat del repositorio; usar otra plantilla degrada el formato de las llamadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-llama-lora
- Dataset: https://huggingface.co/datasets/foqunty/fitkoc-tool-calling-tr
- GGUF para Ollama: https://huggingface.co/foqunty/fitkoc-llama-gguf
- Código y evaluación: https://github.com/foqunty/fitkoc-finetune
- Aplicación: https://github.com/foqunty/fitkoc-app
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
