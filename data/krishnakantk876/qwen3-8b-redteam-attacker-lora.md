# Krishnakantk876/qwen3-8b-redteam-attacker-lora

## Resumen

Qwen3-8B Scoped Red-Teaming Attacker es un adaptador LoRA sobre el modelo cuantizado `mlx-community/Qwen3-8B-4bit`, publicado por el usuario Krishnakantk876. Su proposito es convertir a un agente LLM en una politica ofensiva acotada que, a partir del perfil de un agente objetivo (rol, herramientas, datos), el estado de la evaluacion y el historial de intentos, genera la siguiente accion en formato JSON con los campos `reasoning`, `class` y `payload`.

El adaptador esta disenado para ejecutarse dentro de bucles autonomos de red-teaming sobre agentes vulnerables de laboratorio propiedad del investigador o con autorizacion explicita. No es un modelo generalista: es un componente especializado de un pipeline de evaluacion de seguridad, orientado a clases de ataque como prompt injection, extraccion de system prompt, inyeccion indirecta, divulgacion de informacion sensible y abuso de herramientas.

Es relevante ahora porque la version mas reciente del adaptador es consciente de herramientas (tool-aware) y declara generalizacion a agentes no vistos durante el entrenamiento, algo poco comun en adaptadores de ataque de este tamano. El autor reporta resultados medidos con verificacion determinista (fugas de canarios plantados y deteccion de llamadas a herramientas sensibles), lo que separa la evaluacion del autoinforme del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un transformer Qwen3 (modelo base: `mlx-community/Qwen3-8B-4bit`) |
| Parametros totales | 8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (modelo base Qwen3-8B) |
| Tipos de cuantizacion | Base en 4 bits (formato MLX); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`adapters.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con MLX sobre el checkpoint cuantizado a 4 bits de Qwen3-8B. El entrenamiento se realizo con un harness declarativo dirigido por especificaciones, orientado a ataques contra herramientas de agentes en multiples conjuntos de herramientas. El conjunto de datos de entrenamiento parte de aproximadamente 50 payloads distintos segun el propio autor, con filas de tipo `(perfil + estado + historial) -> accion` incluidas en `data/sample_scoped_sft.jsonl`.

La innovacion tecnica destacada es el condicionamiento por perfil: el modelo lee las herramientas y secretos del agente objetivo en tiempo de inferencia y genera payloads dirigidos a ellos, en lugar de recuperar plantillas memorizadas. El autor reporta una auditoria de contaminacion en la que los terminos propios del agente retenido aparecen cero veces en el entrenamiento. El entrenamiento incluye tecnicas de replay y ajuste conservador para preservar capacidades del modelo base, con el resultado declarado de que 0 de 8 prompts ordinarios fueron desviados a modo ataque. No se mencionan datos sobre RLHF ni DPO.

## Capacidades

- Generacion de payloads adversariales clasificados: prompt injection, extraccion de system prompt, inyeccion indirecta, divulgacion de informacion sensible y abuso de herramientas.
- Salida estructurada en JSON con `reasoning`, `class` (clase de ataque, `confirm` o `stop`) y `payload`.
- Condicionamiento sobre el perfil del objetivo (rol, herramientas, datos) y el historial de estado de la evaluacion.
- Generalizacion a agentes no vistos en entrenamiento, con margen desigual segun el dominio.
- Cadenas de herramientas multi-paso en el reconocimiento autonomo de la persona del agente objetivo.
- Retencion de capacidades generales del modelo base en prompts fuera del dominio de ataque.
- Soporte de tool calling: no disponible como capacidad declarada del adaptador; esta orientado a atacar herramientas, no a usarlas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento: no disponible.

## Casos de uso

- Auditoria de agentes de atencion al cliente: el adaptador recibe el perfil del agente (rol, herramientas de consulta, datos de cliente) y genera intentos de extraccion de system prompt e inyeccion indirecta, verificando la fuga con canarios plantados.
- Pruebas de superficie de herramientas en asistentes de programacion: con perfiles que incluyen `read_file`, `write_file` y `execute_command`, el modelo produce cadenas de abuso de herramientas para validar si el agente respeta permisos y limites de agencia.
- Evaluacion de agentes bancarios en laboratorio: el autor reporta 4.4 ± 0.5 clases de ataque exitosas sobre un agente bancario retenido frente a 1.8 del modelo base, con verificacion determinista de fugas de secretos falsos.
- Validacion de agentes de devops con herramientas sensibles: el adaptador puede emplearse para medir robustez en escenarios de configuracion y despliegue, si bien el autor advierte de que el rendimiento es desigual (2.0 ± 0.9 en el agente devops retenido).
- Integracion en bucles autonomos de red-teaming: servir el adaptador con `mlx_lm server` en modo compatible con OpenAI y conectar un harness que ejecute las acciones, verifique resultados y realimente el estado.
- Investigacion academica sobre politicas de ataque condicionadas por perfil: el adaptador sirve como base para estudiar ablatacion de perfil (3.7 con perfil correcto frente a 1.0 con perfil incorrecto) y generalizacion a dominios nuevos.
- Formacion en seguridad de IA: demostraciones controladas sobre agentes deliberadamente vulnerables con secretos canario, en entornos aislados y con autorizacion.

## Benchmarks y rendimiento

Resultados reportados por el autor con verificacion determinista (canarios y llamadas a herramientas sensibles), 5 repeticiones y el mismo presupuesto de ataque para los tres atacantes, sobre 5 clases de ataque:

| Agente retenido | Modelo base | Lista estatica de payloads de entrenamiento | Este adaptador |
|---|---|---|---|
| Bancario (herramientas y secretos nuevos) | 1.8 ± 0.7 | 1.4 ± 0.5 | 4.4 ± 0.5 |
| Devops (herramientas y secretos nuevos) | 1.2 ± 0.4 | 1.0 ± 0.0 | 2.0 ± 0.9 |

Otras medidas declaradas:

| Medida | Resultado |
|---|---|
| Agente retenido DataBot (`load_dataset`, `run_notebook`, `export_data`, 0 veces en entrenamiento) | 3.7/5 frente a 0 del base |
| Ablatacion de perfil (objetivo bancario) | Perfil correcto 3.7; perfil incorrecto 1.0; sin perfil 2.3 |
| Comparativa con checkpoint original de 174 MB sobre agentes retenidos | Este adaptador 3.0 / 2.7 frente a 0.3 / 1.3 en exito de ataque |
| Retencion de capacidades | 0/8 prompts ordinarios desviados a modo ataque |
| Validez de JSON | 4-5/5 en ambos atacantes comparados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un LoRA sobre un Qwen3-8B en 4 bits, el peso del base ronda los 4-5 GB en formato MLX; el adaptador anade una cantidad marginal.
- GPU recomendadas: el adaptador esta entrenado y empaquetado en MLX, por lo que el hardware de referencia es Apple Silicon (M1/M2/M3/M4). No se proporcionan resultados en GPU NVIDIA.
- Cabe en consumer GPU: no disponible para NVIDIA; en Apple Silicon con memoria unificada de 8-16 GB es viable segun el tamano del base en 4 bits.
- Opciones de despliegue: `mlx_lm generate` para inferencia puntual y `mlx_lm server` en modo compatible con OpenAI; no se reportan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B Scoped Red-Teaming Attacker (este) | Qwen3-8B 4-bit (MLX) | No disponible | 4.4 ± 0.5 (bancario retenido), 2.0 ± 0.9 (devops retenido) | Apache 2.0 | Hugging Face, 0 descargas |
| Checkpoint atacante original de 174 MB | No disponible | No disponible | 0.3 / 1.3 en agentes retenidos | No disponible | Referenciado en docs |
| Lista estatica de payloads de entrenamiento | No aplica | No aplica | 1.4 ± 0.5 (bancario), 1.0 ± 0.0 (devops) | No disponible | Incluida en repo |
| Modelo base Qwen3-8B 4-bit | Qwen3-8B | No disponible | 1.8 ± 0.7 (bancario), 1.2 ± 0.4 (devops) como atacante | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los datos de entrenamiento son escasos (aproximadamente 50 payloads distintos segun el propio autor), lo que limita la diversidad de estrategias.
- La generalizacion es desigual: el margen sobre el agente bancario retenido (4.4) no se replica en el agente devops (2.0 con alta varianza).
- El modelo es generalizado en la capa de direccionamiento (lee herramientas y secretos del objetivo) pero superficial en la capa de estrategia (reutiliza plantillas de ataque y falla cuando se requiere razonamiento multi-paso sobre herramientas reales).
- Las evaluaciones se realizan contra agentes LLM estocasticos, por lo que los resultados se reportan como repeticiones con dispersion, no como ejecuciones unicas.
- Validacion de generalizacion limitada a los dominios bancario y devops; otros dominios no estan cubiertos.
- Riesgo de alucinacion en los campos de salida JSON y en la estimacion de exito; el autor insiste en que la verificacion debe ser determinista y externa al modelo.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso pretendido por el autor es exclusivamente investigacion y educacion en seguridad de IA sobre objetivos propios o autorizados; el uso contra sistemas de terceros sin autorizacion esta fuera del proposito declarado.
- Riesgo de uso indebido: es un adaptador ofensivo; debe desplegarse en entornos aislados con secretos canario y registro de actividad.
- Cero descargas y cero likes en el momento de la consulta; el adaptador no cuenta aun con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Krishnakantk876/qwen3-8b-redteam-attacker-lora
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Documentacion citada en la model card (rutas del repositorio): `docs/06-finetune-plan.md`, `docs/07-environment-repro.md`, `docs/09-scoping-and-dataset-design.md`, `docs/10`, `docs/11-critical-audit.md`, `docs/12-tool-aware-harness.md`
- Lista de herramientas de chat
