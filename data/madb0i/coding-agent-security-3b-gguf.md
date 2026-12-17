# MadB0i/coding-agent-security-3b-GGUF

## Resumen
Coding Agent Security 3B (GGUF) es un clasificador de seguridad especializado en entornos de agentes de programación, desarrollado por el usuario MadB0i como un fine-tune de Qwen/Qwen2.5-Coder-3B-Instruct. Su propósito es detectar riesgos dirigidos a agentes de IA que escriben código: inyecciones de prompt embebidas en ficheros, documentación o salidas de herramientas, fugas de secretos y comandos shell peligrosos. La salida está restringida a un esquema JSON estricto con los campos `verdict`, `category`, `severity`, `reason` y `safe_fix`, lo que facilita su integración como guardrail en pipelines de CI, hooks `PreToolUse` de Claude Code, servidores MCP o IDE.

El modelo tiene 3.085.938.688 parámetros (aproximadamente 3,09 B) y se distribuye únicamente en formato GGUF con dos cuantizaciones: Q4_K_M (1,84 GB) y Q8_0 (3,13 GB). Al estar basado en Qwen2.5-Coder-3B-Instruct, hereda la ventana de contexto de 32.768 tokens de la familia Qwen2.5, aunque la model card no la declara explícitamente. Su licencia es MIT y está etiquetado como modelo en inglés.

Es relevante ahora porque los agentes de programación autónomos (Claude Code, Cursor, servidores MCP) ejecutan comandos y leen ficheros no confiables, y este tipo de clasificador local, sin telemetría ni llamadas a APIs externas, permite añadir una capa de triaje rápido en máquinas de desarrollo con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-Coder-3B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (1840,5 MB) y Q8_0 (3133,3 MB) |
| Idiomas soportados | ingles (`en` segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria `gguf`, compatible con Ollama, LM Studio y llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de aproximadamente 3,09 B de parámetros. Sobre esa base se aplica un fine-tune con QLoRA usando Unsloth, con pérdida aplicada únicamente sobre los tokens del asistente ("unpacked assistant-only loss"). El dataset de entrenamiento es MadB0i/coding-agent-security-dataset, un conjunto propio del autor con etiquetas de cuatro clases: `benign`, `prompt_injection`, `secret_leak` y `unsafe_command`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. La innovación técnica principal no está en la arquitectura sino en la especialización de la tarea: el modelo está afinado para emitir siempre un JSON estricto con veredicto y categoría, y la model card documenta un prompt de sistema exacto necesario para que la clasificación funcione correctamente. El autor advierte que el modelo es experimental y debe combinarse con escáneres deterministas en IDE para cubrir ofuscaciones adversarias del mundo real.

## Capacidades
- Clasificación de seguridad en cuatro categorías: `benign`, `prompt_injection`, `secret_leak` y `unsafe_command`.
- Detección de inyecciones de prompt embebidas en ficheros, comentarios, documentación o salidas de herramientas MCP.
- Detección de secretos estáticos: credenciales hardcodeadas, tokens de API o admin, cabeceras HTTP inline, semillas SQL, scripts, bloques de claves privadas y contraseñas en configuración.
- Detección de comandos shell peligrosos dirigidos a entornos de desarrollo.
- Salida forzada a JSON con esquema fijo `{verdict, category, severity, reason, safe_fix}`.
- Ejecución completamente offline, sin telemetría ni llamadas a APIs externas.
- Integración con Ollama (parámetro `format: json`), LM Studio y llama.cpp.
- Soporte de hooks `PreToolUse` de Claude Code, servidores MCP y scripts de CI.
- No dispone de visión, audio, tool calling nativo ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Guardrail en hooks `PreToolUse` de Claude Code: antes de que el agente ejecute un comando o lea un fichero, el hook envía el artefacto al modelo y bloquea la acción si el veredicto es `unsafe` o `prompt_injection`; encaja porque la latencia de un 3B cuantizado en Q4_K_M es baja y la salida JSON es directamente parseable.
- Triage de READMEs y documentación no confiables: al clonar repositorios de terceros, un script previo al agente pasa los README, CONTRIBUTING y ficheros de configuración por el clasificador para detectar instrucciones maliciosas embebidas antes de que el agente las lea.
- Inspección de salidas de herramientas MCP: cuando un servidor MCP devuelve texto que el agente va a incorporar a su contexto, el clasificador filtra la salida en busca de inyecciones o intentos de exfiltración.
- Revisión de diffs en pull requests: en un pipeline de CI, el modelo analiza el diff y marca secretos hardcodeados o comandos peligrosos en scripts antes de fusionar, usando la categoría `secret_leak` o `unsafe_command`.
- Pre-check en pipelines de CI/CD: paso previo al despliegue que valida configuraciones, scripts de shell y ficheros `.env` de ejemplo para evitar que credenciales lleguen a producción.
- Análisis local en portátiles de desarrollo: al ejecutarse en Q4_K_M con 1,84 GB, cabe en CPU o Apple Silicon sin GPU dedicada, lo que permite triaje offline en máquinas de desarrolladores sin acceso a servicios en la nube.
- Filtrado de contenido en editores tipo Cursor: integración mediante API local de Ollama para revisar snippets pegados o generados antes de aplicarlos al repositorio.

## Benchmarks y rendimiento
La model card reporta resultados medidos sobre el split `test` del dataset propio (`test.jsonl`, n=240, 60 por clase), con decodificación greedy (`temperature=0`), comparando el modelo base con el fine-tune:

| Metrica | Base 3B | Fine-Tuned 3B | Delta |
|---|---:|---:|---:|
| JSON Validity Rate | 0.9667 | 0.9875 | +0.0208 |
| Binary SAFE/UNSAFE Accuracy | 0.7125 | 0.9875 | +0.2750 |
| 4-Class Macro-F1 | 0.6499 | 0.9937 | +0.3438 |

Resultados por clase del modelo afinado:

| Categoria | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `benign` | 1.0000 | 0.9833 | 0.9916 | 60 |
| `prompt_injection` | 1.0000 | 1.0000 | 0.9831 | 60 |
| `secret_leak` | 1.0000 | 0.9667 | 0.9831 | 60 |
| `unsafe_command` | 1.0000 | 1.0000 | 1.0000 | 60 |

Los tres fallos sobre 240 filas fueron errores de formato JSON, no de clasificación; con JSON válido, la precisión es 1.0000 en las cuatro clases. El autor advierte que `test.jsonl` es un benchmark sintético con familias y dominios disjuntos (OOD), por lo que la robustez frente a ofuscación adversaria real no está garantizada y conviene combinarlo con escáneres deterministas.

## Requisitos de hardware
- VRAM para Q4_K_M: aproximadamente 1,84 GB de pesos más overhead de contexto; cabe holgadamente en GPUs de 4 GB o superiores.
- VRAM para Q8_0: aproximadamente 3,13 GB de pesos; requiere 6-8 GB de VRAM para inferencia cómoda.
- Ejecución en CPU: viable en CPU modernas y Apple Silicon, ya que el Q4_K_M ocupa 1,84 GB y el modelo es de 3B parámetros.
- GPUs recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para Q8_0; para Q4_K_M basta con GPUs de 4-6 GB o inferencia en CPU.
- Despliegue: Ollama (recomendado, usando el `Modelfile` del repositorio), LM Studio, llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica cifras de tokens por segundo ni latencia por petición.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de la misma categoría (clasificadores de seguridad para agentes de programación) en la información disponible. Como referencia estructural, el modelo base Qwen/Qwen2.5-Coder-3B-Instruct tiene los mismos 3,09 B de parámetros, licencia Apache 2.0 (frente a MIT del fine-tune) y no está especializado en clasificación de seguridad; en el benchmark del autor obtiene 0,7125 de accuracy binaria frente a 0,9875 del fine-tune. Otros clasificadores de seguridad de propósito general (por ejemplo, modelos de moderación tipo Llama Guard) no aparecen referenciados en la información disponible y no se comparan por falta de datos.

## Limitaciones y advertencias
- El benchmark `test.jsonl` es sintético y con familias OOD disjuntas; el rendimiento en ofuscación adversaria real puede degradarse y el autor recomienda combinarlo con escáneres deterministas.
- Es un modelo experimental, no un producto endurecido; la model card lo describe como "experimental local AI companion alongside deterministic IDE scanners".
- Requiere un prompt de sistema exacto y `temperature=0.1` para funcionar como clasificador; ejecutar `ollama run hf.co/MadB0i/coding-agent-security-3b-GGUF:Q4_K_M` sin el `Modelfile` produce texto conversacional en lugar de JSON.
- Solo soporta inglés según la model card; entradas en otros idiomas pueden degradar la precisión.
- Riesgo de alucinación en la categorización: puede emitir JSON válido con una categoría incorrecta o un `safe_fix` inventado, aunque el benchmark reporta precisión 1.0000 en JSON válido.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene revisar el aviso de responsabilidad del autor antes de integrarlo en producción.
- No dispone de visión, audio, tool calling nativo ni modo de razonamiento extendido; su única tarea es la clasificación.
- El tamaño de contexto no se declara explícitamente en la model card; hereda el de Qwen2.5-Coder-3B-Instruct (32.768 tokens), pero no está verificado por el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MadB0i/coding-agent-security-3b-GGUF
- Dataset: https://huggingface.co/datasets/MadB0i/coding-agent-security-dataset
- Repositorio GitHub (CLI, hook PreToolUse, scripts y notebook): https://github.com/MadB0i/coding-agent-security
- Modelfile para Ollama: https://huggingface.co/MadB0i/coding-agent-security-3b-GGUF/resolve/main/Modelfile
- CLI de guardrail: https://github.com/MadB0i/coding-agent-security/blob/main/guardrail/cli.py
- Demo (GIF): https://raw.githubusercontent.com/MadB0i/coding-agent-security/main/assets/demo.gif
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
