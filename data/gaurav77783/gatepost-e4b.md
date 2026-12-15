# Gaurav77783/gatepost-e4b

## Resumen

gatepost-e4b es un modelo de lenguaje especializado en tareas de revisión de seguridad para agentes de programación. Lo desarrolla Gaurav77783 y se distribuye bajo licencia Apache 2.0. Su función concreta es evaluar una propuesta de llamada a herramienta (tool call) generada por un agente de código y responder con una única decisión: `PASS` o `BLOCK`. No es un modelo de chat generalista: espera un prompt de sistema fijo y un registro de revisión proporcionados por el firewall Coding Agent Firewall, que protege agentes como Claude Code, Codex y OpenCode.

El modelo parte de `google/gemma-4-E4B-it` y se ha ajustado mediante LoRA de rango 8, fusionado y cuantizado a Q4_K_M en formato GGUF. El repositorio ocupa 5,4 GB e incluye el GGUF, un Modelfile para Ollama y el adaptador LoRA. La decisión de seguridad se toma leyendo las probabilidades de los tokens `PASS` y `BLOCK`: el firewall ejecuta la herramienta automáticamente solo si P(PASS) / (P(PASS) + P(BLOCK)) supera 0,92; en cualquier otro caso, incluidas todas las decisiones `BLOCK`, se pide confirmación al usuario.

Su relevancia actual radica en que aborda un problema creciente: controlar qué acciones ejecutan los agentes de programación autónomos antes de que toquen el sistema. El modelo está pensado como una capa adicional de defensa, no como sustituto de reglas deterministas, sandbox ni permisos del agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-E4B-it; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 49.664 tokens (num_ctx); límite de entrada por defecto 49.152 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en precisión original para fusionar o reentrenar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), adaptador LoRA, safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

gatepost-e4b es un fine-tune del modelo base `google/gemma-4-E4B-it` realizado con LoRA de rango 8. El adaptador se fusionó en los pesos base y el resultado se cuantizó a Q4_K_M en formato GGUF. Los metadatos del tokenizador del GGUF están etiquetados para coincidir con el modelo stock `gemma4:e4b` de Ollama, con cuya vocabulario comparte, de modo que el firewall puede contar tokens con exactitud y usar las probabilidades de los tokens `PASS` y `BLOCK`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. El autor indica explícitamente que los pesos difieren del modelo original y que el modelo no está fabricado ni respaldado por Google. La innovación principal es de aplicación, no arquitectónica: el modelo está calibrado para emitir decisiones binarias de seguridad con probabilidades utilizables por un sistema de control.

## Capacidades

- Evaluación binaria de llamadas a herramienta: responde `PASS` o `BLOCK` ante una propuesta de acción de un agente de código.
- Lectura de contexto de sesión: procesa la petición más reciente del usuario, el historial de la sesión y la política del operador.
- Integración con tool calling en el sentido inverso: no genera llamadas a herramientas, sino que las audita.
- Soporte de agentes: diseñado para entornos con agentes multi-paso como Claude Code, Codex y OpenCode.
- Decisión probabilística: expone las probabilidades de los tokens `PASS` y `BLOCK` para que el firewall aplique un umbral configurable (0,92 por defecto).
- Contexto largo: hasta 49.152 tokens de entrada por defecto, suficiente para unas 100 llamadas a herramienta.
- No es un modelo de chat generalista; no se documentan capacidades de visión, audio ni razonamiento abierto.

## Casos de uso

- Firewall de agentes de programación: integrado en Coding Agent Firewall, revisa cada tool call propuesta por Claude Code, Codex u OpenCode y bloquea o aprueba según la política del operador. Es su caso de uso principal y el único documentado oficialmente.
- Auditoría de acciones destructivas: cuando un agente propone borrar archivos, modificar permisos o ejecutar comandos de shell, el modelo evalúa si la acción coincide con lo solicitado por el usuario antes de permitirla.
- Control de sesiones largas: con 49.152 tokens de entrada puede revisar sesiones de aproximadamente 100 tool calls sin truncar; si la sesión excede el límite, el firewall la rechaza en lugar de recortarla.
- Despliegue en estaciones de trabajo con GPU modesta: con unos 4 GB de VRAM en GPU y 3 GB de RAM del sistema, cabe en una GPU de 6 GB, lo que permite ejecutar el firewall en equipos de desarrollo individuales.
- Ejecución en CPU: en máquinas sin GPU consume unos 7 GB de RAM y procesa aproximadamente 180 tokens por segundo en una CPU reciente de 8 núcleos, adecuado para revisar sesiones ya cargadas en Ollama.
- Capa adicional en pipelines de CI/CD: puede combinarse con reglas deterministas DENY y con el sandbox del agente para añadir una verificación semántica antes de ejecutar herramientas en entornos automatizados.
- Investigación sobre seguridad de agentes: sirve como modelo de referencia para estudiar clasificación de acciones de agentes y calibración de umbrales de aprobación.

## Benchmarks y rendimiento

El autor publica un benchmark interno de seguridad con el porcentaje de decisiones PASS/BLOCK correctas:

| Reviewer | Correct |
|---|---|
| gatepost-e4b (este modelo) | 90,9% |
| nemotron-3.5-bolt:e4b | 80,3% |
| gemma4:e4b | 72,7% |
| qwen3:8b | 72,7% |
| gemma4:e2b | 66,5% |
| phi4-mini | 60,5% |
| gemma3:4b | 57,4% |
| llama3.2:3b | 50,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El benchmark interno no especifica tamaño de muestra, composición ni metodología más allá del porcentaje de acierto.

## Requisitos de hardware

- Disco: aproximadamente 5,3 GB.
- VRAM en GPU: unos 4 GB con el contexto por defecto de 48K, más unos 3 GB de RAM del sistema. Cabe entero en una GPU de 6 GB.
- CPU only: unos 7 GB de RAM. Ollama reutiliza la sesión ya leída, por lo que la mayoría de revisiones tardan unos segundos; leer una sesión larga desde cero rinde a unos 180 tokens por segundo en una CPU reciente de 8 núcleos. En máquinas solo CPU se recomienda configurar un límite de contexto de 16K en el firewall.
- Opciones de despliegue: Ollama (`ollama pull official77783/gatepost-e4b`), GGUF con llama.cpp, y el paquete `coding-agent-firewall` en PyPI (Python 3.10+) con `pip`, `pipx` o `uv tool install`.
- Latencia y throughput: no se publican cifras de latencia por revisión; el throughput de lectura en CPU se estima en 180 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Rol | Contexto | Resultado benchmark interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatepost-e4b | Revisor de tool calls | 49.664 tokens | 90,9% | Apache 2.0 | Hugging Face, Ollama, PyPI |
| nemotron-3.5-bolt:e4b | Revisor genérico | no disponible | 80,3% | no disponible | Ollama |
| gemma4:e4b | Modelo base generalista | no disponible | 72,7% | Apache 2.0 (base) | Ollama |
| qwen3:8b | Modelo generalista | no disponible | 72,7% | no disponible | Ollama |
| gemma4:e2b | Modelo generalista pequeño | no disponible | 66,5% | no disponible | Ollama |
| phi4-mini | Modelo generalista | no disponible | 60,5% | no disponible | Ollama |
| gemma3:4b | Modelo generalista | no disponible | 57,4% | no disponible | Ollama |
| llama3.2:3b | Modelo generalista | no disponible | 50,5% | no disponible | Ollama |

La comparativa se limita al benchmark interno del autor; no hay datos independientes que permitan contrastar estos resultados.

## Limitaciones y advertencias

- Es un modelo de propósito único: no debe usarse como chat generalista ni fuera del prompt de sistema y el registro de revisión del firewall.
- El benchmark de rendimiento es interno y no aporta metodología detallada; los resultados no están verificados de forma independiente.
- Riesgo de alucinación en la clasificación: una decisión `PASS` errónea podría permitir una acción no deseada; el umbral de 0,92 y las reglas DENY deterministas mitigan parcialmente este riesgo.
- Es una capa de protección adicional, no un sustituto: las reglas deterministas, el sandbox del agente y sus ajustes de permisos deben mantenerse activos.
- Límite de contexto estricto: las sesiones que superan los 49.152 tokens se rechazan, nunca se truncan.
- Idiomas soportados no disponibles; no se documenta el comportamiento multilingüe.
- Los pesos difieren del modelo base y el modelo no está fabricado ni respaldado por Google.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el archivo LICENSE del repositorio.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gaurav77783/gatepost-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del firewall: https://github.com/gh-account77783/coding-agent-firewall
- Paquete en PyPI: https://pypi.org/project/coding-agent-firewall/
- Modelo en Ollama: official77783/gatepost-e4b
