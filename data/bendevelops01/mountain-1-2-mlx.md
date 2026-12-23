# BenDevelops01/mountain-1.2-mlx

## Resumen

Mountain 1.2 (3B Agentic) es un ajuste fino por LoRA de Mountain 1.1, que a su vez deriva de Qwen2.5-3B-Instruct, desarrollado por BenDevelops01 (QuarryLLM) como el modelo agéntico del CLI Quarry. Está entrenado para planificar brevemente y emitir llamadas a herramientas locales con un formato estructurado (`<tool_call>`), pensado para entornos de escritorio con Apple Silicon.

El modelo se distribuye en formato MLX de 4 bits (unos 1,7 GB y ~1,9 GB de memoria pico), lo que permite ejecutarlo en equipos con poca memoria unificada, como un Mac con 8 GB de RAM. Su relevancia radica en que mejora sustancialmente la fiabilidad de tool calling frente a la versión 1.1 (22/30 aciertos frente a 7/30 en 30 prompts no vistos), a costa de una ligera caída en razonamiento matemático y código.

Es un modelo pequeño, orientado a agentes de un solo paso y ejecución local, con licencia qwen-research y soporte únicamente en inglés. No es un modelo generalista de alto rendimiento: su valor está en la integración directa con el CLI Quarry y en el bajo consumo de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA sobre Mountain 1.1, cuantizado 4-bit MLX |
| Parametros totales | 3B nominales (según modelo base Qwen2.5-3B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research (qwen-research) |
| Formato de pesos | Safetensors MLX (4-bit) |

## Arquitectura y entrenamiento

Mountain 1.2 es un ajuste fino mediante LoRA (rango 8, 8 capas, escala 20) sobre Mountain 1.1, que parte de Qwen2.5-3B-Instruct. El entrenamiento utilizó 80 iteraciones con tasa de aprendizaje 1e-4 y enmascaramiento del prompt (prompt masking), sobre un conjunto pequeño de ejemplos de llamada a herramientas y respuestas directas.

El formato de interacción se define por convención: las herramientas se colocan en el prompt de sistema dentro de etiquetas `tools`, y el modelo emite opcionalmente un bloque de razonamiento en etiquetas `thought` seguido de una llamada `tool_call` con nombre y argumentos en JSON. Los resultados se devuelven como mensaje de usuario envuelto en etiquetas `tool_result`. No se documenta uso de RLHF ni DPO, ni datos sobre volumen de tokens o composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling con formato estructurado `<tool_call>`.
- Razonamiento de un solo paso con planificación breve en etiquetas `thought`.
- Respuesta directa cuando no se requiere herramienta (7/8 en la evaluación interna).
- Ejecución local en Apple Silicon mediante MLX.
- Integración nativa con el CLI Quarry.
- Capacidades multilingües limitadas al inglés.
- No incluye vision, audio ni modo de pensamiento extendido más allá del bloque `thought` breve.

## Casos de uso

- Agente de línea de comandos local: integrar el modelo en el CLI Quarry o en un wrapper propio para leer, editar y manipular archivos del proyecto mediante tool calling, aprovechando los ~1,9 GB de memoria pico en un Mac de 8 GB.
- Automatización de tareas de escritorio en Apple Silicon: ejecutar acciones sobre el sistema de archivos locales invocando `read_file`, `edit_file` y `run_shell` con confirmación de herramientas activada.
- Asistente de un solo paso para tareas de código acotadas: seleccionar el archivo correcto y generar una edición puntual, con un rendimiento de 15/20 en funciones Python evaluadas.
- Prototipado offline sin GPU dedicada: desplegar con `mlx-lm` en portátiles Mac sin depender de servicios en la nube.
- Evaluación de formatos de tool calling: usar el modelo como referencia compacta para probar parsers y pipelines de agentes que consuman bloques `tool_call`.
- Orquestación de herramientas con salida directa: cuando la tarea no requiere herramienta, el modelo responde de forma directa (7/8), útil en asistentes que mezclan consultas y acciones.
- Generación de borradores de shell modestos: el modelo puede emitir comandos, aunque se recomienda mantener confirmación humana por el riesgo de `sudo` o `sed` indebidos.

## Benchmarks y rendimiento

| Prueba | Mountain 1.2 | Mountain 1.1 |
|---|---|---|
| Tool calling, 30 prompts no vistos (aciertos) | 22/30 | 7/30 |
| Emite una llamada `tool_call` válida y parseable | 18/22 | 0/22 |
| Elige exactamente la herramienta correcta | 11/22 | 0/22 |
| Responde directo cuando no se necesita herramienta | 7/8 | 7/8 |
| Código, 20 funciones Python con tests unitarios | 15/20 | 18/20 |
| GSM8K (primeras 50 preguntas del test) | 29/50 | 37/50 |
| Velocidad de generación (M2 8 GB, greedy) | ~30–43 tok/s | ~30–43 tok/s |

Las muestras son pequeñas (aprox. ±7 puntos). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: ~1,7 GB de pesos y ~1,9 GB de memoria pico en formato 4-bit MLX.
- GPU/SoC recomendados: Apple Silicon (el autor reporta resultados en un M2 con 8 GB de memoria unificada).
- Cabe en equipos consumer: sí, en Mac con Apple Silicon, incluso con 8 GB de RAM unificada.
- Opciones de despliegue: `mlx-lm`, Quarry CLI (v1.2.3+) y cualquier runtime compatible con MLX. No se distribuye en GGUF, por lo que llama.cpp y Ollama no son una vía directa sin conversión.
- Latencia y throughput: ~30–43 tok/s en un M2 de 8 GB con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Mountain 1.2 (3B Agentic) | 3B (base Qwen2.5-3B-Instruct) | No disponible | 22/30 en prompts propios | Qwen Research | MLX 4-bit |
| Mountain 1.1 | 3B (misma base) | No disponible | 7/30 en prompts propios | Qwen Research | MLX |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | No evaluado aquí | Qwen Research | Safetensors/MLX/GGUF según distribución oficial |
| Otros agentes 3B para MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay benchmarks cruzados publicados frente a modelos comparables en la información disponible; las cifras de Mountain 1.2 provienen de una evaluación local propia del autor.

## Limitaciones y advertencias

- Mejor en tareas de un solo paso; las cadenas multi-paso y la elección entre herramientas similares son poco fiables.
- Puede recurrir a `run_shell` (a veces con `sudo` o `sed`) cuando bastaría `read_file` o `edit_file`. Mantener activadas las confirmaciones de herramientas.
- Entrenado con un conjunto pequeño de tool calling, por lo que puede inventar rutas de archivo. Conviene indicar el directorio actual en el prompt de sistema.
- Riesgo de alucinación en llamadas a herramientas y en argumentos JSON.
- Caída de rendimiento en matemáticas (GSM8K 29/50) y código (15/20) respecto a Mountain 1.1.
- Licencia qwen-research: restricciones para uso comercial; revisar los términos antes de desplegar en producción.
- Solo inglés; sin soporte multilingüe documentado.
- Contexto máximo no disponible; no existen recomendaciones del autor más allá de la ventana por defecto de la base.
- Requiere Apple Silicon para el formato MLX; no usable directamente en GPU NVIDIA sin conversión.
- Muestras de evaluación pequeñas (±7 puntos), por lo que las cifras deben interpretarse como orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BenDevelops01/mountain-1.2-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Versión anterior: https://huggingface.co/BenDevelops01/mountain-1.1-mlx
- CLI Quarry: https://huggingface.co/BenDevelops01/quarry-cli
