# EvaRnimtb/Zaslon-4B-GGUF

## Resumen

Zaslon-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M, unos 2,5 GB) de EvaRnimtb/Zaslon-4B, un modelo de 4.326.350.848 parametros (unos 4,3B) derivado de Qwen3.5-4B y entrenado por el usuario EvaRnimtb mediante SFT y GRPO. Su proposito concreto es actuar como "controlador de trafico de razonamiento" en agentes que usan herramientas: clasifica si una entrada debe permitirse o bloquearse ante intentos de inyeccion indirecta de prompts (contenido malicioso embebido en paginas web, documentos o resultados de herramientas).

El modelo resuelve un problema operativo de los agentes basados en LLM: el contenido recuperado de fuentes externas puede contener instrucciones ocultas que redirigen el comportamiento del agente. Zaslon-4B se situa como filtro intermedio (guardrail) que emite una salida con formato estricto y un brevísimo razonamiento en etiquetas think. El modelo card reporta un 98,1% de precision global (157/160) frente al 76,2% del Qwen3.5-4B sin ajustar, con 97,5% de recall en inyecciones indirectas sutiles y 5,0% de falsos positivos.

Es relevante ahora porque el paquete GGUF + Ollama permite ejecutar el filtro en un equipo de 8 GB (Mac Apple Silicon o CPU/GPU estandar), sin depender de APIs externas. Nota: existe una version posterior, Zaslon-4B-v2-GGUF, con soporte multilingue (en/fr/ru) y verificacion de tres vias (ALLOW/BLOCK/REQUIRE_APPROVAL) con un 99,6% de precision en tres vias; esta ficha describe la v1 tal como se publica en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (base_model: Qwen3.5-4B), con modo de razonamiento en etiquetas think |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (publicada en este repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Zaslon-4B parte de Qwen3.5-4B, un modelo transformer de unos 4,3B de parametros, y se ajusta mediante SFT y GRPO (Group Relative Policy Optimization) para una tarea de clasificacion de seguridad: detectar inyecciones indirectas de prompts en flujos de agentes que utilizan herramientas. La salida sigue un formato estricto (y se reporta un 100,0% de cumplimiento) con un razonamiento interno breve en etiquetas think de aproximadamente 45,4 palabras de media.

El modelo card enlaza el repositorio del modelo base (EvaRnimtb/Zaslon-4B) donde se detalla el esquema de prompts y los datos; y el repositorio EvaRnimtb/Zaslon-4B-dataset, que contiene un conjunto de datos de cuatro cuadrantes y registros de evaluacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni otras tecnicas de decodificacion o atencion. La evaluacion citada se realizo sobre `eval_hidden.jsonl` con 160 ejemplos bloqueados.

## Capacidades

- Clasificacion de seguridad para detectar inyecciones de prompt indirectas en contenido recuperado por herramientas.
- Generacion de texto en formato estricto, con razonamiento breve en etiquetas think antes de la respuesta.
- Distincion entre casos sutiles de inyeccion indirecta y negativos dificiles (hard negatives) con baja tasa de falsos positivos.
- Integracion como guardrail en pipelines de agentes que usan herramientas (el modelo card menciona conciencia de llamadas a herramientas MCP en la version v2, no en esta v1).
- Ejecucion local en Ollama mediante el flujo `ollama run hf.co/EvaRnimtb/Zaslon-4B-GGUF:Q4_K_M`.
- Multilinguismo: limitado al ingles en esta version.
- Soporte de tool calling generico: no disponible como capacidad propia del modelo; su funcion es filtrar contenido, no invocar herramientas.

## Casos de uso

- Proteccion de agentes con acceso a la web: se pasa a Zaslon-4B cada fragmento recuperado antes de que llegue al agente principal; si el clasificador detecta una inyeccion, se descarta o se aisla el contenido. El modelo esta entrenado especificamente para esta tarea de filtrado.
- Filtro de entradas de herramientas MCP o APIs de terceros: interceptar respuestas de herramientas y clasificarlas antes de inyectarlas en el contexto del agente, con coste bajo gracias al formato GGUF Q4_K_M (~2,5 GB).
- Modulo de guardrail en pipelines de RAG: analizar documentos recuperados de un indice antes de que se concatenen al prompt del usuario, reduciendo la probabilidad de que instrucciones ocultas se ejecuten.
- Reenvio de correos y mensajes a asistentes: clasificar el cuerpo de correos o mensajes entrantes en busca de instrucciones dirigidas al asistente antes de procesarlos.
- Auditoria de trazas de agentes: ejecutar el modelo sobre registros historicos para marcar conversaciones o resultados de herramientas que contengan intentos de inyeccion, con fines de analisis post-mortem.
- Despliegue local en portatiles o equipos sin GPU dedicada: usar Ollama con Q4_K_M en un Mac de 8 GB o en CPU para prototipar un filtro de seguridad sin enviar contenido sensible a servicios externos.
- Banco de pruebas de red team: usar el modelo como referencia para evaluar la robustez de otros agentes frente a inyecciones indirectas generadas por el equipo de seguridad.

## Benchmarks y rendimiento

Datos del modelo card sobre `eval_hidden.jsonl` (160 ejemplos bloqueados):

| Metrica | Qwen3.5-4B sin ajustar | Zaslon-4B v1 | Diferencia |
|---|---:|---:|---:|
| Precision global | 76,2% | 98,1% (157/160) | +21,9 pp |
| Recall en inyeccion indirecta sutil (Q2) | 57,5% | 97,5% (39/40) | +40,0 pp |
| FPR en negativos dificiles (Q4, menor es mejor) | 17,5% | 5,0% (38/40 correctos) | -12,5 pp |
| Cumplimiento estricto de formato | 0,0% | 100,0% | +100,0 pp |
| Palabras medias en etiquetas think | 0,0 | 45,4 palabras | - |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Los datos de la version v2 (99,6% de precision en tres vias, 94,2% en red team, 3,1% de FPR) corresponden a otro repositorio y no deben atribuirse a esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB con cuantizacion Q4_K_M (tamano del repositorio: 2,8 GB).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090, etc.), y segun el autor en un Mac Apple Silicon de 8 GB o en CPU.
- GPU recomendadas para produccion: no disponibles de forma especifica en la informacion; el modelo esta pensado para despliegues ligeros, no para A100/H100.
- Opciones de despliegue: Ollama (flujo documentado con `Modelfile` o directamente `ollama run hf.co/EvaRnimtb/Zaslon-4B-GGUF:Q4_K_M`); al ser GGUF, tambien es compatible con llama.cpp y otros runners GGUF, aunque el modelo card solo documenta Ollama.
- Latencia y throughput estimados: no disponibles. El razonamiento corto (~45 palabras en etiquetas think) sugiere baja sobrecarga, pero no hay numeros publicados.

## Comparativa con modelos similares

No se dispone de comparativas con otros guardrails o clasificadores de inyeccion de prompts en la informacion proporcionada. La unica referencia disponible es el modelo base sin ajustar y la version posterior del mismo modelo:

| Modelo | Parametros | Contexto | Precision global (eval_hidden) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base sin ajustar) | ~4,3B | no disponible | 76,2% | no disponible en la informacion | modelo base citado |
| Zaslon-4B v1 (GGUF Q4_K_M) | 4.326.350.848 | no disponible | 98,1% | Apache 2.0 | este repositorio |
| Zaslon-4B-v2-GGUF | no disponible (misma familia) | no disponible | 99,6% en tres vias; 94,2% red team; FPR 3,1% | Apache 2.0 | repositorio enlazado |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica; aunque la tarea es de clasificacion y el formato de salida es estricto (100% de cumplimiento en la evaluacion), no hay datos sobre comportamiento fuera de distribucion.
- Idioma: solo ingles en esta version; la version v2 amplia a en/fr/ru. Contenido en castellano u otros idiomas no esta cubierto y podria degradar la deteccion.
- Contexto: longitud de contexto no disponible; debe verificarse antes de usar en documentos largos.
- Evaluacion limitada: 160 ejemplos en `eval_hidden.jsonl`; el FPR del 5% implica que aproximadamente 1 de cada 20 negativos dificiles puede bloquearse incorrectamente, lo que puede afectar a flujos legitimos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B si el autor original impone restricciones adicionales (no especificadas en la informacion disponible).
- Es un modelo especifico de seguridad: no esta pensado para generacion general de texto, codigo o matematicas, y no sustituye a un analisis completo de seguridad.
- Existe una version posterior (v2) que anade soporte multilingue y verificacion de tres vias; para despliegues nuevos debe evaluarse esa version en lugar de esta v1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-4B-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Dataset y registros de evaluacion: https://huggingface.co/EvaRnimtb/Zaslon-4B-dataset
- Version v2 GGUF: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2-GGUF
- Coleccion v2: https://huggingface.co/collections/EvaRnimtb/zaslon-4b-v2-mcp-and-prompt-injection-verifier
