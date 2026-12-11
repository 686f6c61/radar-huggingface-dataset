# myalla/ReflectLM-1.5B

## Resumen

ReflectLM-1.5B es un ajuste fino completo (full fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario myalla y orientado específicamente a la invocación de funciones (function calling) y al uso de herramientas en agentes locales. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros totales, y conserva el formato nativo de tool calling de Qwen, lo que permite usarlo directamente con el parámetro `tools=` de Transformers y con el parser de herramientas `hermes` de vLLM.

El problema que aborda es la fiabilidad de las llamadas a funciones en modelos pequeños: en lugar de recurrir a un modelo de mayor tamaño para tareas de selección y estructuración de herramientas, ReflectLM-1.5B busca mejorar la precisión de un modelo de 1.5B mediante entrenamiento supervisado sobre datos sintéticos de uso de herramientas, el dataset xLAM de Salesforce con trazas de razonamiento añadidas, OpenMathReasoning y OpenHermes-2.5. El resultado declarado por el autor es una mejora de 83,9 a 87,4 en la media de BFCL v3 non-live AST respecto al modelo base, con un 22 % menos de errores en esa métrica y un 26 % menos en llamadas paralelas.

Es relevante ahora porque los agentes locales y los pipelines de automatización necesitan modelos compactos que quepan en hardware de consumo y que emitan llamadas a herramientas bien formadas. ReflectLM-1.5B se posiciona en ese nicho con licencia Apache 2.0, pesos en safetensors y soporte directo en Transformers y vLLM, aunque su alcance está limitado a inglés y a un contexto heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 8192` y el entrenamiento usa longitud máxima 2.048 |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16, admite cuantización estándar vía herramientas externas (GPTQ, AWQ, GGUF) no documentadas por el autor |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ReflectLM-1.5B es un transformer decoder-only basado en Qwen2.5-1.5B-Instruct, sin cambios arquitectónicos documentados: el autor describe un full fine-tune con TRL `SFTTrainer`, con la pérdida calculada únicamente sobre los tokens del asistente. El entrenamiento consistió en 214.603 ejemplos, aproximadamente 72 millones de tokens por época, 1 época y 6.400 pasos, con learning rate 2e-5 con decaimiento coseno, 3 % de warmup, batch efectivo de 32, longitud máxima de 2.048 y precisión bf16. La pérdida de validación reportada es 0,447 y la precisión de tokens en validación del 85,5 %.

La composición del dataset es explícita: un 65 % son datos sintéticos de uso de herramientas sobre un catálogo de 500 herramientas, generados por un pool de profesores Qwen2.5-14B-Instruct; un 25 % corresponde a Salesforce/xlam-function-calling-60k con trazas de razonamiento añadidas; un 5 % a nvidia/OpenMathReasoning; y un 5 % a teknium/OpenHermes-2.5. No se documenta una fase de RLHF o DPO posterior al SFT. La innovación principal no es arquitectónica sino de formato y datos: el modelo conserva la plantilla nativa de herramientas de Qwen, lo que garantiza compatibilidad directa con el ecosistema existente y con el parser `hermes` de vLLM.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste fino de Qwen2.5-1.5B-Instruct.
- Function calling y tool use: emite llamadas en el formato nativo de Qwen (`<tool_call>{"name": ..., "arguments": ...}</tool_call>`), compatible con `tools=` en Transformers y con `--tool-call-parser hermes` en vLLM.
- Selección de herramientas y generación de argumentos estructurados, incluyendo llamadas simples, múltiples y paralelas.
- Razonamiento multi-paso orientado a la invocación de herramientas, reforzado con trazas de razonamiento en el dataset xLAM.
- Razonamiento matemático básico, por la inclusión de OpenMathReasoning en el entrenamiento.
- Conversación general y seguimiento de instrucciones, por la mezcla con OpenHermes-2.5.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Agentes locales de automatización: el modelo puede gestionar la selección de herramientas y la construcción de argumentos en un agente que corre en una máquina de desarrollo, gracias a su tamaño de 1.5B y a su soporte nativo del formato de tool calling de Qwen.
- Asistentes de atención al cliente con backend de APIs: se usaría para traducir la intención del usuario en llamadas estructuradas a funciones internas (consultar pedido, cambiar dirección, abrir incidencia), validando la llamada antes de ejecutarla como recomienda el autor.
- Orquestación de pipelines de CI/CD: el modelo puede emitir llamadas a herramientas de despliegue o consulta de estado dentro de un flujo automatizado, integrándose en vLLM con el parser `hermes` para procesar la salida de forma programática.
- Enrutamiento de consultas en sistemas RAG: seleccionar qué herramienta de recuperación o qué API de búsqueda invocar según la pregunta del usuario, aprovechando su rendimiento en las categorías de selección múltiple de BFCL.
- Prototipado rápido de agentes en investigación: al ser un modelo pequeño con licencia Apache 2.0, permite experimentar con bucles de razonamiento y tool use sin coste de infraestructura elevado.
- Evaluación comparativa de técnicas de ajuste: sirve como referencia reproducible para medir el impacto de un full fine-tune sobre un modelo base en tareas de function calling, dado que el autor publica pipeline, benchmarks y generaciones crudas en su repositorio.
- Extracción de parámetros estructurados: convertir lenguaje natural en objetos JSON de argumentos para APIs concretas, con la ventaja de que el formato de salida es el esperado por el ecosistema Qwen.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Categoría | Qwen2.5-1.5B-Instruct | ReflectLM-1.5B |
|---|---|---|---|
| BFCL v3 non-live AST | Simple (400) | 90,2 | 93,8 |
| BFCL v3 non-live AST | Multiple (200) | 86,5 | 89,0 |
| BFCL v3 non-live AST | Parallel (200) | 80,5 | 85,5 |
| BFCL v3 non-live AST | Parallel multiple (200) | 78,5 | 81,5 |
| BFCL v3 non-live AST | Media non-live AST | 83,9 | 87,4 |
| BFCL v3 non-live AST | Media con checker oficial `bfcl_eval` | 83,7 | 87,2 |
| NexusRaven API evaluation (318 consultas) | Exact call match | 50,3 | 53,1 |
| NexusRaven API evaluation (318 consultas) | Function selection | 84,3 | 84,6 |

El autor reporta un 22 % menos de errores que el modelo base en BFCL non-live AST y un 26 % menos en llamadas paralelas. Las condiciones declaradas son el mismo prompt (plantilla nativa de herramientas de Qwen), decodificación greedy y el mismo scorer para ambos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,8-1 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias por el tamaño del modelo, pero permiten mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser hermes`, Transformers con `AutoModelForCausalLM`, y herramientas estándar de cuantización (llama.cpp, Ollama, TGI) aunque el autor no las documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReflectLM-1.5B | 1,54B | no disponible (ejemplo vLLM con 8192) | BFCL non-live AST 87,4; NexusRaven 53,1 | Apache 2.0 | Hugging Face, vLLM, Transformers |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | BFCL non-live AST 83,9; NexusRaven 50,3 | Apache 2.0 | Hugging Face, amplio ecosistema |
| Modelos de 1-2B orientados a tool use de otros proveedores | no disponible | no disponible | no disponible | variable | no disponible |

La comparación directa más relevante es con su modelo base, Qwen2.5-1.5B-Instruct, del que hereda arquitectura, tokenizador y licencia. ReflectLM mejora la precisión en function calling a costa de un ajuste fino completo, sin cambios de tamaño. No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y documentado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la model card no declara la longitud de contexto soportada; el entrenamiento usó 2.048 tokens y el ejemplo de vLLM 8.192, por lo que contextos largos pueden degradar el rendimiento.
- Alucinación: como todo modelo generativo, puede inventar nombres de funciones, argumentos o valores; el autor recomienda validar las llamadas a herramientas antes de ejecutarlas.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; los datos de entrenamiento incluyen datasets de terceros con sus propias licencias y posibles sesgos.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento conservan sus licencias originales, lo que puede imponer condiciones adicionales según el caso.
- Especialización: el ajuste está orientado a function calling de un solo turno y selección de herramientas en agentes pequeños; no está pensado para tareas de razonamiento general complejo ni para contextos multilingües.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son declarados por el autor sin verificación independiente.
- Formato: depende del formato nativo de herramientas de Qwen; usarlo con otros formatos de tool calling requiere adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myalla/ReflectLM-1.5B
- Repositorio GitHub (código, pipeline y evaluación): https://github.com/Mahanth-Maha/ReflectLM
- Benchmarks y generaciones crudas: https://github.com/Mahanth-Maha/ReflectLM/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
