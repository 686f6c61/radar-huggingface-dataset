# DekunSun/live-governance-agent-qwen3-4b-lora

## Resumen

El modelo `DekunSun/live-governance-agent-qwen3-4b-lora` es un conjunto de adaptadores LoRA publicados por DekunSun sobre el modelo base Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) pensado para convertir a Qwen3-4B en un agente especializado en tareas de atribucion de gobernanza y de traduccion de politicas a estrategias (P2S, policy-to-strategy). Los adaptadores se entrenaron sobre demostraciones generadas por un motor de reglas en entornos sinteticos.

La relevancia de esta publicacion es acotada y muy especifica: es un prototipo publico que acompana al repositorio `live-governance-agent` y sirve como ejemplo reproducible de como adaptar un modelo de 4 mil millones de parametros a un dominio concreto mediante LoRA de rango 16. No hay informacion sobre composicion del dataset mas alla de que es 100 % sintetico, ni sobre evaluaciones en benchmarks generales.

La model card reporta dos semillas de entrenamiento con resultados de un evaluador determinista: la semilla 1 pasa 184/194 tareas de atribucion y 147/150 de P2S; la semilla 2 pasa 187/194 y 147/150 respectivamente. El repositorio ocupa 0,3 GB, coherente con el tamano de unos adaptadores LoRA sobre un modelo de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible (adaptadores LoRA sobre base de 4B; el repo pesa 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores aplican LoRA con rango r=16 sobre todas las proyecciones de atencion y MLP del modelo base Qwen/Qwen3-4B. El entrenamiento consistio en ajuste fino supervisado (SFT) durante 2 epocas sobre demostraciones generadas por un motor de reglas en mundos sinteticos: por un lado, demostraciones de atribucion (determinar a que entidad o regla corresponde una observacion) y, por otro, demostraciones de traduccion de politicas a estrategias. No se menciona uso de RLHF, DPO ni datos reales; todo el corpus de entrenamiento es sintetico.

La innovacion tecnica es modesta y de caracter aplicado: el interes esta en el pipeline de generacion de datos sinteticos a partir de un motor de reglas y en el evaluador determinista que exige que se cumplan todas las comprobaciones de cada tarea para considerarla superada. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto y razonamiento dentro del dominio de gobernanza y atribucion.
- Ejecucion de tareas de atribucion: identificar la entidad o regla que corresponde a una observacion dada.
- Traduccion de politicas a estrategias (P2S): derivar planes de accion a partir de reglas de politica.
- Uso de herramientas y agentes: el modelo esta etiquetado como `agent` y `tool-use`, orientado a flujos de varios pasos.
- Capacidades generales del base Qwen3-4B (codigo, matematicas, multilingue) potencialmente conservadas, aunque no evaluadas en esta publicacion.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Prototipado de agentes de gobernanza: el adaptador permite experimentar con un agente que atribuye observaciones a reglas o entidades en entornos simulados antes de llevarlo a un dominio real.
- Investigacion sobre datos sinteticos: sirve como referencia reproducible para estudiar como un motor de reglas puede generar demostraciones de SFT y como evaluar el resultado con un grader determinista.
- Traduccion de politicas a estrategias en sandbox: util para generar borradores de planes de accion a partir de politicas en entornos de prueba, con validacion posterior por el motor de reglas.
- Educacion y demostraciones: el repositorio y los adaptadores permiten mostrar el ciclo completo de generacion de datos, entrenamiento LoRA y evaluacion.
- Base para ajustes de dominio: al ser LoRA sobre Qwen3-4B, se puede combinar o continuar el entrenamiento con datos propios manteniendo la licencia MIT.
- Evaluacion de robustez de agentes: los informes por tarea del repositorio permiten analizar en que comprobaciones falla el agente y por que.

## Benchmarks y rendimiento

| Adaptador | Tareas de atribucion superadas | Tareas P2S superadas |
|---|---|---|
| seed 1 | 184/194 | 147/150 |
| seed 2 | 187/194 | 147/150 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte que ejecuciones individuales varian en varias tareas y que debe consultarse el informe en `reports/runs/` antes de comparar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser adaptadores LoRA sobre Qwen3-4B, los requisitos son los del modelo base en la cuantizacion elegida.
- GPU recomendadas: no disponibles; por tamano del base (4B) es plausible su ejecucion en GPUs de consumo, aunque no se documenta.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: PEFT (carga de adaptadores sobre el base), con posibilidad de fusionar los adaptadores y servir con vLLM, TGI o llama.cpp, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| live-governance-agent-qwen3-4b-lora | LoRA sobre 4B | no disponible | Agente de gobernanza (atribucion y P2S) | MIT | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de agentes sobre Qwen3 | no disponible | no disponible | Agente / tool-use | variable | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el comportamiento en dominios reales no esta validado y puede degradarse.
- El rendimiento reportado proviene de un evaluador determinista sobre tareas sinteticas; no equivale a rendimiento en produccion.
- Variabilidad entre semillas: la model card indica que las ejecuciones individuales varian en varias tareas.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente al modelo base, no mitigado de forma documentada.
- Aunque la licencia es MIT, conviene verificar la licencia del modelo base Qwen3-4B antes de uso comercial.
- Es un prototipo de investigacion; no se documenta su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DekunSun/live-governance-agent-qwen3-4b-lora
- Repositorio GitHub: https://github.com/dekunsun/live-governance-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
