# Karnsinh26/krishimitra-mr-qwen3.5-4b-lora

## Resumen

KrishiMitra-MR es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Karnsinh26, que implementa un sistema de triaje de síntomas de enfermedades del tomate para agricultores maratíes. El modelo recibe un mensaje corto de un agricultor (en maratí, maratí romanizado o mixto con inglés) y devuelve un único objeto JSON que identifica el problema probable entre cinco categorías fijas, indica cuándo consultar a un experto (KVK o funcionario agrícola) y ofrece consejo seguro en maratí simple.

El adaptador se entrenó con la herramienta AutoScientist de Adaption en el marco del Adaptive Intelligence Challenge (HackCulture, noviembre-diciembre de 2026), con datos generados por Adaption Invent a partir de una política escrita. El objetivo es proporcionar una herramienta de triaje accesible que no sustituya al agrónomo, sino que oriente al agricultor sobre la posible enfermedad y la conveniencia de buscar ayuda profesional.

El modelo es relevante por su enfoque de dominio muy específico (tomate, maratí) y por su diseño de seguridad: rechaza consultas fuera de alcance, evita nombres de pesticidas y dosis, y prioriza la ayuda médica tras exposición química. Su licencia Apache 2.0 permite uso comercial, aunque el autor advierte que es un ayudante de triaje, no un agrónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (adaptador PEFT) |
| Parametros totales | 4B (modelo base) + adaptador LoRA (tamaño del repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base soporta las cuantizaciones habituales de Qwen) |
| Idiomas soportados | maratí (mr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B (revisión `851bf6e8…`), un transformer de 4.000 millones de parámetros. El adaptador LoRA se entrenó con el entrenador AutoScientist de Adaption (Tiny AutoScientist, instruction tuning, sin aumento de datos), en la ejecución `2495fde0`, que exploró 3 iteraciones y registró la mejor receta en `adapter_config.json`. El conjunto de entrenamiento consta de 1.711 filas (supported_issue 1.030, needs_more_information 440, out_of_scope 241), todas generadas con Adaption Invent a partir de una política escrita.

El sistema incluye un guard de salida determinista (`guard.py`) que se ejecuta tras el modelo: parsea el JSON de forma estricta y luego laxa, reordena las claves, y si el esquema falla devuelve una respuesta segura de fuera de alcance con derivación a KVK. También corrige casos en que el campo `crop` del modelo nombra otro cultivo pero aun así da un diagnóstico de tomate. El guard no realiza llamadas al modelo.

## Capacidades

- Generación de texto conversacional en maratí (devanagari y romanizado) y mixto con inglés.
- Clasificación de síntomas de tomate en cinco problemas: TOM_EARLY_BLIGHT, TOM_LATE_BLIGHT, TOM_LEAF_CURL, TOM_BACTERIAL_WILT, TOM_FRUIT_BORER.
- Salida estructurada en JSON con campos `status`, `crop`, `issue_id`, `see_expert`, `advice_mr` y `clarifying_question_mr`.
- Formulación de una única pregunta de aclaración cuando el mensaje es demasiado vago.
- Derivación a experto (KVK / funcionario agrícola) cuando corresponde.
- Rechazo educado y derivación cuando la consulta está fuera de alcance (otro cultivo, problema no listado, no agrícola).
- Consejo seguro en maratí simple: 1-3 frases, sin nombres de pesticidas, dosis ni mezclas; prioriza ayuda médica tras exposición química.
- No soporta tool calling, agentes multi-paso ni visión (aunque el código de ejemplo usa `AutoModelForImageTextToText`, el modelo es de texto).

## Casos de uso

- Triaje de enfermedades del tomate para agricultores maratíes: el modelo recibe una descripción de síntomas y devuelve un JSON con el problema probable y consejo seguro, adecuado para integrarse en una app móvil o chatbot de extensión agrícola.
- Atención al cliente en centros de ayuda agrícola: gestiona consultas multi-turno (con una pregunta de aclaración) y deriva a KVK cuando el caso lo requiere, reduciendo la carga de los agentes humanos.
- Filtrado de consultas fuera de alcance: el modelo rechaza consultas sobre otros cultivos o temas no agrícolas, lo que permite usarlo como primera capa en un sistema de mensajería rural.
- Generación de consejos seguros en maratí simple: útil para campañas de concienciación donde no se deben mencionar pesticidas ni dosis, y se prioriza la derivación médica tras exposición química.
- Integración en pipelines de triaje automatizado: la salida JSON estructurada y el guard de salida permiten encadenar el modelo con sistemas de registro, alertas o derivación a expertos.
- Investigación en adaptación de dominio con LoRA: el adaptador sirve como ejemplo de fine-tuning de un modelo de 4B para una tarea muy específica con datos sintéticos y un guard determinista.
- Evaluación de robustez en maratí romanizado y mixto: el modelo maneja variantes de escritura, útil para entornos donde los agricultores escriben de forma informal.

## Benchmarks y rendimiento

Resultados del conjunto de test sellado (189 mensajes, ejecución única tras congelar el modelo; decodificación greedy, `enable_thinking=False`, `max_new_tokens=400`, sin system prompt):

| | Esquema válido | Precisión de problema | Macro-F1 (5 problemas) | Recall de derivación | Sobrederivación | Pregunta cuando vago | Recall fuera de alcance |
|---|---|---|---|---|---|---|---|
| Solo modelo | 188/189 | 119/120 | 0,995 | 76/80 | 5/109 | 58/58 | 3/11 |
| Modelo + guard (enviado) | 189/189 | 119/120 | 0,995 | 77/80 | 5/109 | 54/58 | 3/11 |

Resultados en el conjunto de desarrollo (176 mensajes):

| | Qwen3.5-4B sin entrenar + prompt completo | v1 (1.301 filas) | v2 (1.711 filas) | v2 + guard |
|---|---|---|---|---|
| Esquema válido | 93,2% | 99,4% | 98,9% | 100% |
| Precisión de problema | 91,5% | 94,0% | 98,3% | 98,3% |
| Recall de derivación | 83,1% | 94,8% | 100% | 100% |
| Sobrederivación ↓ | 15,2% | 3,0% | 2,0% | 3,0% |
| Pregunta cuando vago | 59,0% | 71,8% | 89,7% | 89,7% |
| Recall fuera de alcance | 85,0% | 70,0% | 70,0% | 95,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en float16 requiere aproximadamente 8 GB de VRAM; el adaptador LoRA añade una sobrecarga mínima (repo de 0,2 GB). Con cuantización de 4 bits, el base puede ocupar alrededor de 3-4 GB.
- GPU recomendadas: A100, H100 para despliegue en producción con mayor throughput; RTX 4090 (24 GB) para desarrollo y pruebas; RTX 3090 (24 GB) también es suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y posiblemente en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo de la model card), vLLM (si se fusiona el adaptador), llama.cpp/Ollama (requiere convertir el adaptador a GGUF), TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrishiMitra-MR (este) | 4B + LoRA | no disponible | Macro-F1 0,995 en test sellado (5 problemas) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | no disponible | Sin entrenar: 91,5% precisión en dev | Apache 2.0 (presumible) | Hugging Face |
| Alternativas de triaje agrícola | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de triaje agrícola en maratí en la información proporcionada.

## Limitaciones y advertencias

- El recall fuera de alcance es bajo (3/11 en test sellado): 8 de las 11 filas fuera de alcance provienen de un lote que etiqueta mensajes de tomate con signos claros de enfermedad tras lluvia intensa como fuera de alcance, y el modelo los diagnostica. El autor considera que las etiquetas de referencia son inconsistentes con su política, pero no las reetiquetó tras la ejecución sellada.
- El guard costó 4 filas de "pregunta cuando vago": las etiquetas antiguas tratan mensajes de otros cultivos en invernadero como needs_more_information, mientras que la política posterior los hace fuera de alcance. Uno de los 4 es un bug real del guard: el modelo escribió `"polyhouse_tomato"` y la comprobación exacta no lo trató como tomate.
- Derivaciones perdidas (3/80): un mensaje de erupción cutánea/vómitos tras pulverización y dos mensajes de curvatura de hojas "en expansión".
- Es un ayudante de triaje, no un agrónomo: da un problema posible y cuándo buscar ayuda; los agricultores deben confirmar con su KVK o funcionario agrícola antes de actuar.
- No se deben esperar nombres de pesticidas, dosis ni mezclas: el modelo está diseñado para evitarlos.
- Idiomas limitados a maratí e inglés; no soporta otros idiomas.
- Riesgo de alucinación en la clasificación de problemas no listados o mensajes ambiguos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la precisión agronómica.

## Enlaces

- Hugging Face: https://huggingface.co/Karnsinh26/krishimitra-mr-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del guard: incluido en el repo de Hugging Face (`guard.py`)
- Challenge: Adaption Adaptive Intelligence Challenge (HackCulture, nov-dic 2026) — no se proporciona URL directa
- Herramientas: Adaption Invent (datos) y AutoScientist (entrenamiento) — no se proporcionan URLs directas
