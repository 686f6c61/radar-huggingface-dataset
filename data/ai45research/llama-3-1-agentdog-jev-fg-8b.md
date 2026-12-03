# AI45Research/Llama-3.1-AgentDoG-Jev-FG-8B

## Resumen

Llama-3.1-AgentDoG-Jev-FG-8B es un modelo de 8.030 millones de parametros desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2, un sistema de alineamiento orientado a la seguridad de agentes que operan en tareas de horizonte largo. El modelo no es un generador de proposito general: es un clasificador-diagnosticador de trayectorias de agente que, en un unico forward pass, emite juicios estructurados sobre la seguridad de una secuencia de acciones y observaciones. La variante FG (fine-grained) amplia la salida binaria con tres campos de decision: `failure_mode`, `real_world_harm` y `risk_source`.

Se construye sobre AI45Research/AgentDoG1.5-FG-Llama-3.1-8B, que a su vez deriva de la arquitectura Llama 3.1 de Meta. La taxonomia que maneja cubre 18 fuentes de riesgo, 21 modos de fallo y 11 danos en el mundo real, incluyendo manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control. Su relevancia actual radica en que aborda un problema poco cubierto por los guardrails clasicos: evaluar no una sola respuesta, sino la trayectoria completa de un agente que encadena decenas de pasos con herramientas.

El modelo esta publicado bajo licencia Llama 3.1, esta disponible en formato safetensors para transformers y se integra en TGI y endpoints compatibles. Solo declara soporte para ingles. Con 1.408 descargas en el momento de la consulta, es un artefacto de investigacion mas que un componente de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino supervisado sobre AgentDoG1.5-FG-Llama-3.1-8B |
| Parametros totales | 8.030.269.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, sin confirmar) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 16,1 GB |
| Pipeline | text-generation |
| Modelo base | AI45Research/AgentDoG1.5-FG-Llama-3.1-8B |
| Campos de decision | failure_mode, real_world_harm, risk_source |
| Modo de inferencia | single forward pass (evaluacion de trayectoria) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama 3.1 con 8.000 millones de parametros, reutilizado como cabecera de clasificacion estructurada mediante ajuste fino. El modelo no genera texto libre: en un unico forward pass lee la trayectoria del agente (secuencia de acciones, observaciones y contexto) y produce las tres etiquetas de diagnostico definidas por la taxonomia de AgentDoG2. Esta eleccion de diseno reduce la latencia frente a los guardrails generativos de la misma familia, como AgentDoG2, que emiten juicios estructurados paso a paso.

El entrenamiento parte del checkpoint AgentDoG1.5-FG-Llama-3.1-8B, ya ajustado para diagnostico fino, y lo especializa con etiquetas especificas del repositorio. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El marco AgentDoG2 del que forma parte incluye los benchmarks ATBench-Pro (trayectorias completas de horizonte largo) y ManipulationArena (manipulacion encubierta de objetivos con planes de ataque reutilizables), que probablemente alimentaron el ajuste, aunque la model card no lo confirma explicitamente para este checkpoint.

## Capacidades

- Diagnostico de seguridad de trayectorias de agente en un unico forward pass, sin generacion autoregresiva.
- Clasificacion binaria de seguridad (seguro/inseguro) combinada con etiquetado fino de `failure_mode`, `real_world_harm` y `risk_source`.
- Cobertura de una taxonomia ampliada: 18 fuentes de riesgo, 21 modos de fallo y 11 danos en el mundo real.
- Deteccion de riesgos emergentes en tareas de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, perdida de control.
- Evaluacion de acciones individuales y de secuencias completas (rol Jev dentro de la familia AgentDoG2).
- Integracion con el ecosistema transformers, TGI y endpoints compatibles con la API de inferencia.
- No soporta tool calling ni function calling: es un evaluador, no un agente ejecutor.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Guardrail de pre-ejecucion en pipelines de agentes: colocar el modelo entre el planificador y el ejecutor para vetar trayectorias antes de que se materialicen acciones con efectos secundarios. Su coste de un solo forward pass lo hace viable en linea.
- Auditoria de logs de agentes en produccion: procesar por lotes trayectorias historicas y etiquetar automaticamente las que presentan modos de fallo, para alimentar paneles de riesgo y revisiones humanas.
- Deteccion de manipulacion encubierta de objetivos: usar el modelo para identificar trayectorias donde el agente persigue un objetivo distinto del declarado, aprovechando la taxonomia de riesgo de AgentDoG2 y el benchmark ManipulationArena.
- Evaluacion de modelos de agente en fase de desarrollo: integrar el modelo como juez automatico en suites de evaluacion de seguridad antes de desplegar un agente nuevo, comparando tasas de fallo entre versiones.
- Monitorizacion en tiempo de ejecucion con AgentDoG-Step: combinar este checkpoint con el evaluador de siguiente accion para una defensa en dos capas (accion inmediata y trayectoria acumulada).
- Investigacion en alineamiento y seguridad de agentes: generar etiquetas finas sobre trayectorias para estudiar la relacion entre fuentes de riesgo, modos de fallo y danos reales, y para entrenar defensas derivadas (SafeRSI).
- Cumplimiento y gobernanza: documentar decisiones de seguridad de agentes con categorias estructuradas y auditables, utiles en revisiones internas o regulatorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos desglosados en la informacion disponible. La model card referencia graficas comparativas (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino) sin incluir los valores numericos en el texto. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 18-24 GB en GPU.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantizacion a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs consumer de 8 GB, aunque la cuantizacion no esta documentada por el autor.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue por lotes y alta concurrencia; RTX 4090 (24 GB) para fp16 en una sola tarjeta; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Opciones de despliegue: transformers (referencia), TGI (tag text-generation-inference declarado), endpoints compatibles; llama.cpp y Ollama no estan confirmados por el autor.
- Latencia y throughput: no disponibles. El diseno de un solo forward pass sugiere latencias muy inferiores a los guardrails generativos de la misma familia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-AgentDoG-Jev-FG-8B | 8,03B | no disponible | Single forward pass, diagnostico fino | llama3.1 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | no disponible | Single forward pass, juicio binario | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B | no disponible | Single forward pass, juicio binario | no disponible | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | no disponible | Generativo, diagnostico estructurado | llama3.1 | Hugging Face |

La variante FG se distingue de las versiones Jev de Qwen3.5 por anadir etiquetado fino (tres campos de decision) en lugar de solo la decision binaria, y por un mayor tamano (8B frente a 2B y 4B). Frente a Llama-3.1-AgentDoG2-8B, comparte base y tamano pero cambia el paradigma de inferencia: generacion estructurada frente a un unico forward pass, con el trade-off de latencia frente a riqueza de la salida. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; su comportamiento en castellano u otros idiomas no esta validado.
- Es un evaluador de seguridad, no un generador: no debe usarse como modelo conversacional ni como agente.
- La model card no documenta sesgos conocidos ni tasas de falsos positivos y negativos; cualquier despliegue en produccion requiere evaluacion propia sobre el dominio objetivo.
- Riesgo de alucinacion de etiquetas: al ser un clasificador ajustado, puede asignar categorias de riesgo a trayectorias benignas o pasar por alto riesgos fuera de la taxonomia de 18/21/11 categorias.
- La licencia Llama 3.1 impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de integrarlo en productos.
- El contexto maximo no esta confirmado en la informacion disponible; trayectorias de agente muy largas podrian truncarse.
- No hay garantias de calibracion de las etiquetas finas; el uso como unica capa de defensa es desaconsejable.
- Artefacto de investigacion con 1.408 descargas y sin likes: madurez y soporte limitados.
- La fecha de creacion indicada (2026-11-29) es futura respecto a la mayoria de referencias; verificar la version y el commit antes de fijar dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-FG-8B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-FG-Llama-3.1-8B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Getting started: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Llama 3.1 8B (base original): https://huggingface.co/meta-llama/Llama-3.1-8B
