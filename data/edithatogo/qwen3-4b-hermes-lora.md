# edithatogo/qwen3-4b-hermes-lora

## Resumen

El repositorio `edithatogo/qwen3-4b-hermes-lora` contiene un adaptador LoRA experimental para el modelo base `Qwen/Qwen3-4B-MLX-4bit`, orientado a la generacion de llamadas a herramientas (tool calling) con formato estricto al estilo Hermes en entornos locales. Lo desarrolla el usuario edithatogo y se distribuye bajo licencia Apache-2.0, con un unico idioma declarado (ingles) y soporte para la libreria MLX de Apple.

El adaptador no es un modelo autonomo: requiere cargarse sobre el modelo base cuantizado a 4 bits en formato MLX y necesita un contrato de prompt muy concreto (prefijo `/no_think` en el primer turno del usuario y un prefill del asistente con etiquetas think vacias) para satisfacer la validacion de salida estricta. Se entrena sobre un dataset sintetico propio de llamadas a herramientas (`edithatogo/qwen3-hermes-strict-toolcall-synthetic-v4`) con 37.936 tokens de entrenamiento y un pico de memoria de 3,785 GB.

Su relevancia es limitada pero concreta: sirve como pieza de evaluacion local para integrar agentes que necesiten emitir JSON de tool calls valido en macOS con Apple Silicon, no como un modelo de proposito general ni como evidencia de rendimiento en benchmarks oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3 (modelo base `Qwen/Qwen3-4B-MLX-4bit`) |
| Parametros totales | No disponible (el adaptador es LoRA; el base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador se distribuye en formato MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria `mlx`; adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA sobre el modelo Qwen3 de 4.000 millones de parametros en su variante cuantizada a 4 bits para MLX. No se modifican los pesos completos del base: se anaden matrices de bajo rango para especializar la salida hacia llamadas a herramientas con formato estricto. El entrenamiento se realizo con la configuracion `gemma4/scripts/train_config.qwen3-4b.strict-toolcall-v4-targeted.yaml` sobre el conjunto `gemma4/data/strict_tool_call/expanded_splits_v4_targeted`, con 37.936 tokens y un pico de memoria de 3,785 GB.

La innovacion tecnica principal no esta en la arquitectura sino en el contrato de ejecucion: el modelo solo cumple la validacion de salida estricta si el primer turno del usuario lleva el prefijo `/no_think` y el asistente se prefija con etiquetas think vacias. Sin ese prefill, el modelo sigue emitiendo un envoltorio de razonamiento vacio al inicio y no supera la puerta de salida cruda estricta. El perfil de prompt reutilizable esta registrado como `qwen3-no-think-assistant-prefill` en `RUNTIME_PROMPT_PROFILES.yaml`. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de llamadas a herramientas en formato JSON estricto al estilo Hermes.
- Soporte de tool calling con validacion de argumentos y de nombres de herramienta invalidos.
- Razonamiento multi-turno dentro de un benchmark local de tool calling.
- Capacidad de codificacion basica verificada en un piloto local de sanidad (no es HumanEval ni MBPP).
- Seguimiento de instrucciones evaluado con un piloto local estilo IFEval (no es el benchmark oficial).
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido mas alla del contrato de prompt descrito.

## Casos de uso

- Agentes locales en macOS con Apple Silicon: el adaptador esta pensado para empaquetado de runtime de agentes en MLX, donde el modelo base de 4 bits cabe en memoria unificada y el adaptador anade la capa de formato de tool calls.
- Evaluacion de pipelines de tool calling: permite montar una puerta de validacion local (JSON valido, argumentos correctos, herramienta valida) antes de integrar un modelo mayor en produccion.
- Automatizacion de asistentes personales con herramientas: el modelo puede emitir llamadas estructuradas a funciones como notificaciones o consultas, siempre que se respete el contrato de prompt `/no_think` y el prefill del asistente.
- Generacion de codigo asistida en flujos de desarrollo: el piloto de sanidad de codigo obtuvo 1,000 en el conjunto local, por lo que puede usarse para tareas acotadas de generacion de fragmentos y llamadas a funciones dentro de un IDE o script.
- Prototipado de agentes multi-paso: el benchmark local de multi-turno obtuvo 1,000, lo que lo hace util para validar bucles de agente con varias llamadas encadenadas en un entorno controlado.
- Investigacion sobre formatos de tool calling: el repositorio documenta un dataset sintetico y auditorias de solapamiento, lo que permite estudiar como el formato del prompt condiciona la salida estructurada.
- Filtrado y enrutado de peticiones en un backend: con 4B de parametros y cuantizacion 4 bits, puede actuar como clasificador o generador de llamadas en un servidor pequeno antes de derivar a un modelo mayor.

## Benchmarks y rendimiento

| Suite | Pass | JSON valido | Argumentos | Herramienta invalida | Multi-turno |
|---|---:|---:|---:|---:|---:|
| `benchmarks/tool_call_local/heldout_suite.json` | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| `benchmarks/tool_call_local/suite.json` (regresion espejo) | 1,000 | no disponible | no disponible | no disponible | no disponible |

| Piloto nativo del repo | Pass | Notas |
|---|---:|---|
| Piloto estilo BFCL | 0,667 | piloto local, no es BFCL oficial |
| Piloto estilo IFEval | 0,667 | piloto local, no es IFEval oficial |
| Piloto de sanidad de codigo | 1,000 | piloto local, no es HumanEval ni MBPP |

No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K, BFCL oficial, IFEval oficial) en la informacion disponible. Todos los datos anteriores provienen de conjuntos locales del autor y no deben interpretarse como evidencia de rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento registro un pico de 3,785 GB, y el modelo base es de 4B en cuantizacion 4 bits, por lo que la inferencia deberia caber en memoria unificada de Apple Silicon de 8 GB o superior.
- GPU recomendadas: el adaptador esta en formato MLX, por lo que el despliegue natural es en Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se confirma en GPUs NVIDIA de consumo al no estar el adaptador en formato GGUF ni safetensors estandar.
- Opciones de despliegue: libreria MLX (`mlx`), con el modelo base `Qwen/Qwen3-4B-MLX-4bit` y el adaptador cargado encima. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `edithatogo/qwen3-4b-hermes-lora` | 4B (base) + LoRA | No disponible | Tool calling estricto en MLX | Apache-2.0 | Hugging Face, experimental |
| `Qwen/Qwen3-4B-MLX-4bit` | 4B | No disponible | Modelo base cuantizado 4 bits | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de tool calling | No disponible | No disponible | Tool calling | Variable | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- El benchmark de salida estricta es pequeno y local; no constituye evidencia amplia de BFCL ni de uso de herramientas en produccion.
- El adaptador es muy sensible al formato del prompt: sin el prefijo `/no_think` y el prefill del asistente con etiquetas think vacias, no cumple la puerta de salida estricta.
- El dataset de entrenamiento V4 no tiene solapamiento de prompts de usuario con el conjunto held-out segun la auditoria registrada, pero comparte un nombre generico de herramienta (`notify_care_team`).
- La revision de redistribucion de datos y fuentes se completo con reservas para la release del adaptador; la publicacion publica del dataset sigue bloqueada pendiente de aprobacion de alcance.
- El repositorio es experimental y publico; la disponibilidad publica no establece por si sola permisos de reutilizacion de fuentes ni completitud.
- La metadata revisada el 27 de octubre de 2026 no ejecuto los pesos ni reprodujo el entrenamiento ni revalido las puntuaciones de benchmark reportadas.
- El idioma declarado es unicamente ingles; no hay evidencia de rendimiento multilingue.
- Las licencias del codigo no prevalecen sobre derechos de documentos fuente, del modelo base ni de terceros; donde no se establece una licencia de dataset, `license: other` implica revisar los terminos registrados.
- No se autoriza el despliegue del modelo, nuevas releases de datos, decisiones medicas ni cambios de derechos de fuentes a partir de este mantenimiento de metadata.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/edithatogo/qwen3-4b-hermes-lora
- Configuracion del adaptador: https://huggingface.co/edithatogo/qwen3-4b-hermes-lora/blob/6dbe230669f26fc798cc0b93afad355ff3836583/adapter_config.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-MLX-4bit
- Dataset de entrenamiento: `edithatogo/qwen3-hermes-strict-toolcall-synthetic-v4` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Revision fijada en la model card: `6dbe230669f26fc798cc0b93afad355ff3836583`
