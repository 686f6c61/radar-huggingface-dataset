# heartandkarma/mcp-tool-auditor-1.5b-GGUF

## Resumen

mcp-tool-auditor-1.5b es un modelo de 1.5B parámetros especializado en auditar llamadas a herramientas (tool calls) emitidas por agentes que operan bajo el Model Context Protocol (MCP). Dado el registro de herramientas disponibles, la intención del usuario, la petición JSON-RPC `tools/call` y el contexto de reintentos, el modelo devuelve un veredicto en JSON estricto que clasifica la llamada en una de cuatro categorías: válida y segura, inválida por esquema, herramienta errónea o parámetro alucinado, o riesgo de reintento no idempotente.

Lo desarrolla el usuario heartandkarma como un fine-tuning LoRA de tres épocas sobre Qwen2.5-1.5B-Instruct (Apache-2.0), entrenado con 1024 filas sintéticas sin fuga de datos y publicado en formato GGUF para su ejecución en CPU mediante llama.cpp u Ollama. Su relevancia actual radica en que aborda un problema concreto de seguridad en agentes: la validación determinista de llamadas a herramientas antes de ejecutarlas, algo que los LLM generalistas hacen mal de forma sistemática.

El modelo no es un generador conversacional general, sino un clasificador de veredictos con salida estructurada. Su tamaño reducido (986 MB en Q4_K_M) permite desplegarlo como guardarraíl barato y de baja latencia en pipelines de agentes, sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tuning LoRA |
| Parametros totales | 1.5B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (según ejemplo de uso en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (986 MB), Q8_0 (1647 MB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros con licencia Apache-2.0. Sobre él se aplicó un fine-tuning LoRA de 3 épocas (192 pasos, 8,8 minutos en una NVIDIA A100, pérdida final 0,0502) con 1024 filas sintéticas de cero fuga de datos, tras lo cual se fusionó a bf16 y se cuantizó con llama.cpp build b13171. El entrenamiento está orientado a una tarea de clasificación de cuatro clases con salida JSON estricta, no a generación libre.

La innovación principal no reside en la arquitectura sino en el diseño de la tarea y los datos: el prompt de entrada incluye el registro completo de herramientas con sus JSON Schema, la intención del usuario, la petición JSON-RPC emitida y el contexto de intentos previos. El modelo aprende a contrastar argumentos contra el esquema declarado y a detectar patrones de riesgo de reintento (llamadas mutantes reemitidas sin clave de idempotencia o tras un intento ambiguo). El repositorio incluye artefactos de procedencia (`eval/provenance.json`) con SHA-256 canónico para demostrar que las filas de evaluación no se solaparon con las de entrenamiento.

## Capacidades

- Clasificación de llamadas a herramientas MCP en cuatro veredictos: `valid_schema_and_safe_call`, `missing_required_or_type_mismatch`, `wrong_tool_or_hallucinated_param` y `non_idempotent_retry_hazard`.
- Salida en JSON estricto con un único objeto `{"verdict": "<clase>"}`, con 100% de validez de esquema declarada.
- Validación de argumentos contra JSON Schema: campos requeridos, tipos, patrones, enumeraciones y límites.
- Detección de herramientas fuera del registro y de parámetros inventados.
- Detección de riesgos de idempotencia en reintentos de llamadas mutantes.
- Soporte de tool calling / function calling como objeto de análisis (audita llamadas, no las genera).
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Guardarraíl previo a la ejecución de herramientas en agentes MCP: interponer el modelo entre el agente y el servidor MCP para rechazar llamadas inválidas o peligrosas antes de que se ejecuten, con latencia baja al correr en CPU.
- Detección de reintentos no idempotentes: en pipelines con reintentos automáticos, clasificar llamadas mutantes reemitidas sin clave de idempotencia para evitar duplicados en operaciones de facturación, pedidos o pagos.
- Validación de esquema en producción: sustituir o complementar validadores JSON Schema rígidos con un clasificador que además detecta intención errónea de herramienta, reduciendo falsos negativos en llamadas semánticamente incorrectas pero sintácticamente válidas.
- Auditoría offline de trazas de agentes: procesar lotes de llamadas registradas para etiquetar incidentes y construir métricas de fiabilidad por herramienta o por agente.
- Evaluación de agentes en CI/CD: integrar el auditor en suites de pruebas que verifiquen que un agente no emite llamadas fuera de registro ni parámetros alucinados antes de desplegar una nueva versión.
- Filtrado en pasarelas de API para LLM: desplegar el modelo como microservicio en una gateway que inspecciona las peticiones `tools/call` de múltiples agentes y aplica políticas de seguridad centralizadas.
- Generación de datos etiquetados: usar el clasificador para anotar grandes volúmenes de trazas y alimentar el entrenamiento de modelos de agente más grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre las 200 filas retenidas publicadas en `heartandkarma/mcp-toolbench-schema-eval-200-sample`, con decodificación greedy bf16 (temperatura 0, max_new_tokens 64) en una NVIDIA A100. Métricas no verificadas de forma independiente.

| Metrica | Base Qwen2.5-1.5B-Instruct | mcp-tool-auditor-1.5b (LoRA 3 epocas) |
|---|---|---|
| Exact verdict accuracy | 27,0% | 94,0% |
| Macro-F1 (4 clases) | 0,1722 | 0,9394 |
| Veredicto extraído | 100,0% | 100,0% |
| JSON válido según esquema | 0,0% | 100,0% |
| Tasa de falso limpio en filas defectuosas | 71,5% | 3,3% |
| Tasa de falsa alarma en filas limpias | 18,4% | 12,2% |

F1 por clase (base → 3 épocas) y recall de la versión ajustada:

| Veredicto | F1 base | F1 3 epocas | Recall 3 epocas |
|---|---|---|---|
| `valid_schema_and_safe_call` | 40,6% | 88,7% | 87,8% |
| `missing_required_or_type_mismatch` | 0,0% | 92,0% | 90,2% |

El autor no publica en la información disponible el desglose de F1 y recall para las clases `wrong_tool_or_hallucinated_param` y `non_idempotent_retry_hazard`.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el autor indica ejecución en CPU mediante llama.cpp u Ollama.
- Memoria RAM: aproximadamente 1 GB para Q4_K_M (986 MB de pesos) y unos 1,7 GB para Q8_0 (1647 MB), más el overhead del contexto.
- GPU recomendadas: no aplica; cualquier GPU con suficiente memoria puede usarse, pero el diseño es para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (Q4_K_M) o 3 GB (Q8_0).
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante `Modelfile`), `llama-cpp-python` (API `create_chat_completion`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor reporta 8,8 minutos de entrenamiento en A100, pero no cifras de inferencia.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de auditoría de tool calls MCP con salida de veredicto estructurado. La comparación más directa disponible es con su modelo base, ya reflejada en la sección de benchmarks.

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| mcp-tool-auditor-1.5b | 1,5B | 4096 | Auditoría de tool calls MCP (4 clases) | Apache-2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32 768 (según modelo base) | Generación general y tool calling | Apache-2.0 | safetensors, GGUF |
| Alternativas de auditoría MCP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de cuatro clases, no un generador: no produce llamadas corregidas ni explicaciones, solo el veredicto.
- Solo soporta inglés; las entradas en otros idiomas pueden degradar la precisión.
- El contexto de ejemplo es de 4096 tokens; prompts con registros de herramientas muy extensos pueden truncarse.
- Las métricas son declaradas por el autor y no están verificadas de forma independiente; el conjunto de evaluación es una muestra publicada de 200 filas.
- Tasa de falsa alarma del 12,2% en filas limpias: puede rechazar llamadas válidas, lo que exige calibrar el umbral o combinar con validación determinista.
- Tasa de falso limpio del 3,3% en filas defectuosas: algunas llamadas peligrosas pueden pasar el filtro.
- Riesgo de alucinación en el veredicto si la entrada está mal formada o fuera de distribución respecto a los datos sintéticos de entrenamiento.
- Entrenado con datos sintéticos: puede no generalizar a esquemas de herramientas reales con convenciones distintas a las del dataset.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también debe cumplir su propia licencia Apache-2.0.
- No dispone de resultados publicados sobre las dos clases de veredicto restantes, lo que limita la evaluación de su comportamiento en esos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/mcp-tool-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/mcp-toolbench-schema-eval-200-sample
