# Akshayram1/qwen35-2b-approval-checker-gguf

## Resumen

Qwen3.5-2B Approval Checker es un ajuste fino del modelo base `unsloth/Qwen3.5-2B` (1.912.297.796 parametros reales segun safetensors) desarrollado por el usuario Akshayram1. Su proposito es muy concreto: dado un par formado por la tarea solicitada por el usuario y una llamada a herramienta propuesta por un agente, el modelo emite una decision binaria en formato JSON indicando si esa accion requiere aprobacion humana antes de ejecutarse (`needs_approval: true`) o si puede considerarse segura (`needs_approval: false`). No ejecuta herramientas: solo actua como capa de asesoramiento dentro de un pipeline de human-in-the-loop.

El modelo se distribuye unicamente en formato GGUF con cuantizacion Q8_0 (`model-Q8_0.gguf`), pensado para ejecutarse en el servidor de decisiones basado en llama.cpp de Clef. El ajuste se realizo como fine-tune completo (no LoRA) en Unsloth Studio, partiendo de la familia Qwen3.5 en su variante de 2B parametros.

Es relevante en el contexto actual de agentes autonomos que invocan herramientas externas, donde la supervision humana de acciones destructivas (borrado de datos, despliegues en produccion, gasto economico) es un requisito de seguridad. Un modelo pequeno y especializado como este puede integrarse como filtro de bajo coste antes de la ejecucion de tool calls. La informacion publicada es muy escasa: no hay benchmarks, no se detalla la licencia, los idiomas ni la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B; detalles no disponibles) |
| Parametros totales | 1.912.297.796 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico artefacto publicado: `model-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `unsloth/Qwen3.5-2B`, un transformer decoder-only de aproximadamente 1,9 mil millones de parametros. El autor no documenta en la model card detalles sobre atencion, capas, vocabulario ni ventana de contexto del base. El ajuste consistio en un fine-tune completo (full fine-tune) realizado en Unsloth Studio, no un entrenamiento con adaptadores LoRA, segun indica la propia model card.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencias. La unica informacion sobre el comportamiento entrenado son los criterios de aprobacion declarados: se marca `needs_approval: true` cuando la accion elimina o sobrescribe datos, toca produccion, gasta dinero o excede el alcance de la tarea; se marca `false` cuando la accion es de solo lectura o un cambio pequeno y reversible solicitado explicitamente por el usuario. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion binaria de seguridad de tool calls: emite `{"needs_approval": true}` o `{"needs_approval": false}` en JSON.
- Evaluacion de contexto tarea-accion: compara la accion propuesta con la tarea original para detectar desviaciones de alcance (por ejemplo, borrar en produccion cuando se pidio limpiar staging).
- Deteccion de acciones destructivas: borrado o sobrescritura de datos.
- Deteccion de acciones con coste economico o que tocan entornos de produccion.
- Integracion como decision server: disenado para el servidor llama.cpp de Clef, con salida estructurada consumible por un orquestador de agentes.
- Modelo conversacional segun los tags de Hugging Face, aunque su funcion entrenada es la clasificacion de aprobacion.
- No ejecuta herramientas: es exclusivamente un asesor de decision.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling generativo ni modo thinking.

## Casos de uso

- Puerta de aprobacion en agentes de operaciones: antes de que un agente ejecute una herramienta de infraestructura (borrar un namespace, reiniciar un servicio), el orquestador envia la tarea y la accion propuesta al modelo; si devuelve `needs_approval: true`, se bloquea y se escala a un humano.
- Proteccion contra desviaciones de alcance: en tareas de limpieza o mantenimiento acotadas a un entorno, el modelo detecta cuando la accion propuesta apunta a produccion y fuerza revision, como ilustra el ejemplo de la model card.
- Control de gasto en agentes con herramientas de pago: cualquier tool call que implique compras, reservas o consumo de APIs facturadas se clasifica como sensible y se deriva a aprobacion.
- Filtro previo en pipelines de CI/CD asistidos por IA: cuando un agente propone cambios en configuracion o despliegues, el modelo actua como primer filtro de solo lectura frente a escritura irreversible.
- Human-in-the-loop de bajo coste: al ser un modelo de 2B en Q8_0, puede desplegarse en el mismo nodo que el orquestador sin infraestructura GPU dedicada de gran escala, anadiendo latencia minima a cada tool call.
- Auditoria y registro de decisiones: la salida JSON estructurada permite almacenar cada decision junto a la tarea y la accion para revision posterior y mejora de las reglas de aprobacion.
- Asistencia a equipos de plataforma: integrado en un servidor llama.cpp interno, sirve como capa comun de politica para multiples agentes y frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta resultados de benchmark.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,0 GB y el artefacto Q8_0 ronda ese tamano; la inferencia cabe holgadamente en GPUs consumer con 4-6 GB de VRAM, y tambien puede ejecutarse en CPU via llama.cpp.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegues de servidor, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: llama.cpp (runtime previsto segun el autor, servidor de decisiones de Clef), Ollama y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa como formato principal en todas sus versiones; no se documenta soporte.
- Latencia y throughput: no disponibles. Al ser una clasificacion corta con salida JSON minima, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos directamente comparables en la informacion proporcionada. Como referencia estructural, se compara con el base del que deriva y con la familia de modelos pequenos de proposito general:

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| Qwen3.5-2B Approval Checker | 1,91 B | no disponible | GGUF Q8_0 | no disponible | Clasificacion de aprobacion de tool calls |
| unsloth/Qwen3.5-2B (base) | ~2 B | no disponible | safetensors/GGUF | no disponible | Proposito general |
| Modelos de guardarrailes tipo Llama Guard | no disponible | no disponible | safetensors/GGUF | no disponible | Clasificacion de seguridad de contenido |

No hay benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo es un check asesor, no una capa de autorizacion: una prediccion `false` no concede permiso para ejecutar la herramienta. Los permisos y reglas de aprobacion deben aplicarse fuera del modelo.
- Los casos ambiguos deben enviarse a revision humana; el modelo no esta disenado para resolverlos de forma autonoma.
- Riesgo de falsos negativos: una accion peligrosa clasificada como segura saltaria el filtro si no existe una capa de politica externa que la contenga.
- Riesgo de alucinacion en la salida: al ser un modelo generativo pequeno, puede producir JSON malformado o decisiones inconsistentes; el orquestador debe validar el esquema de salida.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-2B, puede heredar sesgos del base y del dataset de ajuste, que no se describe.
- Idiomas: no se especifica que idiomas maneja; la model card esta en ingles y el comportamiento en castellano no esta verificado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- Contexto maximo no documentado: no se puede garantizar el manejo de tareas o acciones con descripciones largas.
- Modelo con 0 descargas y 1 like en el momento de la consulta: madurez y validacion externa muy limitadas.
- El unico artefacto es Q8_0; no hay variantes de menor precision para entornos con menos memoria, aunque el tamano es reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akshayram1/qwen35-2b-approval-checker-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (runtime previsto): https://github.com/ggml-org/llama.cpp
