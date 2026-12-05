# iromu/LFM2.5-230M-tools-GGUF

## Resumen

LFM2.5-230M-tools-GGUF es la conversión a formato GGUF del modelo iromu/LFM2.5-230M-tools, un ajuste fino mediante LoRA de LiquidAI/LFM2.5-230M-Base orientado específicamente a la emisión de llamadas a herramientas (tool calling) en flujos de trabajo agénticos. Con 229.693.184 parámetros totales (aproximadamente 230 millones), se posiciona como una alternativa de huella mínima para despliegues en dispositivos de borde, donde el espacio de memoria y la latencia son restricciones críticas. El autor del ajuste y de la cuantización es el usuario iromu, mientras que la arquitectura subyacente procede de Liquid AI.

El modelo resuelve un problema muy concreto: generar llamadas a funciones estructuradas en un entorno de ejecución compatible con llama.cpp, sin necesidad de infraestructura de GPU de gran escala. Su relevancia actual radica en que permite incorporar capacidades de function calling en aplicaciones locales, sistemas embebidos o entornos con recursos limitados, manteniendo un formato de llamada propio que se aparta deliberadamente del envelope estándar de OpenAI.

La información disponible es limitada en cuanto a datos de entrenamiento, composición del dataset y benchmarks convencionales. La model card proporciona una tabla de validación interna generada automáticamente que mide la emisión de llamadas a herramientas sobre un split de 272 filas evaluables, lo que constituye el único dato de rendimiento verificable. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras pruebas estándar en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM2.5 de Liquid AI; arquitectura exacta no especificada en la informacion) |
| Parametros totales | 229.693.184 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q4_K_M, Q5_K_M, Q8_0 (no se incluye familia UD-* guiada por imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base original) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado mediante LoRA sobre LiquidAI/LFM2.5-230M-Base, una arquitectura de la familia LFM2.5 de Liquid AI. No se especifica en la información disponible si la arquitectura subyacente es un transformer denso, un modelo de espacio de estados (SSM) o una combinación híbrida; la model card únicamente identifica la familia y el tamaño. El ajuste se orientó a la emisión de llamadas a herramientas para flujos agénticos, y el dataset de entrenamiento referenciado es r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation, cuya composición y número de tokens no se detallan.

La innovación técnica más destacable no reside en la arquitectura sino en el formato de llamada: el template renderiza las llamadas como una lista entre corchetes delimitada por los marcadores de inicio y fin de tool call, con valores de argumentos en forma similar a Python. Este formato no coincide con el envelope `tool_calls` de OpenAI, lo que implica que un runtime que espere ese esquema encontrará cero llamadas en todas las filas y parecerá que el modelo no ha aprendido a invocar herramientas. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa en la información disponible.

## Capacidades

- Generación de llamadas a herramientas estructuradas en formato propio con marcadores de inicio y fin de tool call.
- Soporte de function calling para flujos agénticos de un solo paso y múltiples llamadas por turno (el ejemplo de la model card muestra dos llamadas concatenadas).
- Integración con runtimes compatibles con llama.cpp, incluidos llama-cli, llama-server y los bindings de Python de llama_cpp.
- Capacidad de razonamiento multi-paso limitada: el ajuste está orientado a la emisión de llamadas, no se documentan capacidades generales de razonamiento.
- Soporte multilingüe: únicamente inglés.
- No se documentan capacidades de visión, audio, modo thinking ni decodificación especulativa.

## Casos de uso

- Automatización de agentes locales en dispositivos de borde: el modelo puede desplegarse con llama.cpp en hardware de consumo y emitir llamadas a herramientas para orquestar tareas como búsqueda de archivos o lectura de ficheros, tal como ilustra el ejemplo de la model card con search_files y read_file.
- Asistentes de línea de comandos integrados en terminal: con 147 MB en Q4_K_M, puede incorporarse a herramientas CLI que necesiten interpretar intenciones del usuario y traducirlas a invocaciones de comandos del sistema.
- Enrutamiento de intenciones en pipelines de automatización: el modelo puede clasificar una petición y emitir la llamada a la función correspondiente, actuando como primera capa de un sistema mayor donde un modelo de mayor tamaño maneje el razonamiento complejo.
- Prototipado rápido de flujos agénticos: al ser un GGUF de 147-236 MB, permite iterar sobre el diseño de herramientas y prompts en una máquina de desarrollo sin necesidad de GPU dedicada.
- Despliegue en entornos con restricciones de memoria: aplicaciones embebidas o contenedores con límites estrictos de RAM pueden alojar el modelo en Q4_K_M y ejecutarlo en CPU.
- Filtrado y preprocesamiento de consultas: el modelo puede decidir si una consulta requiere invocar una herramienta o puede responderse directamente, reduciendo la carga sobre modelos mayores en arquitecturas de cascada.
- Pruebas de integración de parsers de tool calling: útil para validar que un runtime concreto interpreta correctamente el formato de marcadores propio antes de pasar a producción.

## Benchmarks y rendimiento

La model card incluye una tabla de validación interna generada automáticamente sobre un split de 274 filas (272 evaluables), con un límite de 384 tokens y decodificación greedy, servida mediante llama-server y puntuada con el mismo scorer y ruta de decodificación para todas las filas de ajuste fino. La fila del modelo base se evaluó mediante transformers.

| Modelo | Cuantizacion | Llamada emitida | Nombres coincidentes | Argumentos exactos | Delta exacto vs base |
|---|---|---|---|---|---|
| LiquidAI/LFM2.5-230M-Base | BF16 | 0/272 (0,0 %) | 0/272 (0,0 %) | 0/272 (0,0 %) | (sin predecesor) |
| LFM2.5-230M-tools | BF16 | 61/272 (22,4 %) | 36/272 (13,2 %) | 33/272 (12,1 %) | +12,1 pp |
| LFM2.5-230M-tools | Q4_K_M | 35/272 (12,9 %) | 16/272 (5,9 %) | 6/272 (2,2 %) | +2,2 pp |
| LFM2.5-230M-tools | Q5_K_M | 99/272 (36,4 %) | 71/272 (26,1 %) | 54/272 (19,9 %) | +19,9 pp |
| LFM2.5-230M-tools | Q8_0 | 75/272 (27,6 %) | 36/272 (13,2 %) | 28/272 (10,3 %) | +10,3 pp |

El autor advierte explícitamente de que las filas no forman una escalera monótona de cuantización: entre el fichero BF16 y cualquier cuantización, entre 54 y 92 de las 272 filas invierten su decisión de emitir o no emitir, en ambas direcciones, y solo 131 filas son decididas de la misma forma por los cuatro ficheros. Por ello Q5_K_M emite más que BF16 (36,4 % frente a 22,4 %) mientras que Q4_K_M emite menos (12,9 %). Cada cifra es el resultado neto de muchas inversiones de filas límite, no una función monótona de bits por peso.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones. BF16 ocupa 441 MB en disco, Q8_0 236 MB, Q5_K_M 164 MB y Q4_K_M 147 MB; el consumo en memoria es del mismo orden más la sobrecarga del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores. También puede ejecutarse íntegramente en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en sistemas integrados y dispositivos de borde.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), bindings de Python de llama_cpp, y cualquier runtime compatible con GGUF. No se documenta soporte explícito para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma familia o categoría en los datos proporcionados. El único punto de referencia documentado es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Llamada emitida (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-Base | ~230 M | No disponible | 0/272 (0,0 %) | No disponible | Hugging Face |
| LFM2.5-230M-tools (BF16) | ~230 M | No disponible | 61/272 (22,4 %) | Apache 2.0 | Hugging Face |
| LFM2.5-230M-tools-GGUF (Q5_K_M) | ~230 M | No disponible | 99/272 (36,4 %) | Apache 2.0 | Hugging Face |

No se han identificado en la información disponible alternativas de otros autores con las que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El formato de llamada no es el envelope `tool_calls` de OpenAI; un runtime que espere ese esquema no detectará ninguna llamada. Es imprescindible implementar un parser específico para los marcadores de inicio y fin de tool call.
- El modelo solo soporta inglés; no se documenta capacidad multilingüe.
- El rendimiento en emisión de llamadas es bajo en términos absolutos: incluso en la mejor cuantización (Q5_K_M) solo el 36,4 % de las filas emiten una llamada, y los argumentos exactos coinciden en el 19,9 %.
- La decodificación greedy se sitúa en un punto de equilibrio inestable: pequeñas perturbaciones en los logits debidas a la cuantización invierten la decisión de emitir en un número elevado de filas, por lo que el comportamiento observado con un fichero GGUF concreto no es extrapolable a otro.
- No se incluye familia de cuantización UD-* guiada por imatrix porque no existe una receta de importancia por tensor para esta familia.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo de 230 M de parámetros ajustado para una tarea concreta, es esperable una capacidad limitada de razonamiento general y de manejo de contextos complejos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y conservación del aviso de licencia.
- La model card advierte de que el modelo no es un reemplazo directo en runtimes que asuman el envelope de OpenAI.
- No se documenta la longitud de contexto, lo que impide planificar despliegues que requieran ventanas amplias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iromu/LFM2.5-230M-tools-GGUF
- Modelo base del ajuste: https://huggingface.co/iromu/LFM2.5-230M-tools
- Modelo base original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation
