# li-long/Policy-R1-Qwen3.5-9B-LoRA

## Resumen

Policy-R1-Qwen3.5-9B-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario li-long sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (14.942.208 parametros entrenables) que modifica el comportamiento del modelo base para una tarea muy concreta: la toma de decisiones en un flujo de trabajo que verifica dos sujetos contra un registro de politicas versionado. El adaptador aprende a solicitar evidencia elegible, responder a partir del registro o detenerse cuando no hay evidencia suficiente.

El modelo esta especializado en chino (zh) y se enmarca en las etiquetas decision-making y evidence-verification. Su relevancia es acotada: no es un modelo de proposito general, sino un componente para pipelines de decision automatizada con trazabilidad de evidencia, donde la aplicacion externa gestiona el acceso, el presupuesto y las comprobaciones independientes de la respuesta contra el registro.

La informacion publica es escasa: cero descargas, cero likes, repo de 0,1 GB, licencia no especificada en la ficha de Hugging Face y creado en diciembre de 2026. Gran parte de los datos tecnicos proviene de la model card del autor, que describe el entrenamiento, la carga del adaptador y una evaluacion preliminar sobre escenarios sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; la base usa Qwen3_5ForConditionalGeneration |
| Parametros totales | No disponible (adaptador: 14.942.208 parametros entrenables; el modelo base Qwen3.5-9B no detalla totales en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | La evaluacion se realizo sobre base MLX 4-bit; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible en la ficha; el modelo base upstream es Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; compatible con PEFT y con puente PEFT-to-MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer de la familia Qwen. Segun la model card, el entrenamiento original utilizo la clase Qwen3_5ForConditionalGeneration y adjunto LoRA PEFT a 104 proyecciones del modelo de lenguaje. El adaptador tiene rango 16, alpha 32 y 14.942.208 parametros entrenables. Se fijo la revision del modelo base en c202236235762e1c871ad0ccb60c8ee5ba337b9a y se emplearon Transformers 5.27.1 y PEFT 0.22.0.

Los datos de entrenamiento consistieron en 640 acciones sinteticas de entrenamiento y 96 acciones de validacion, que cubren seis escenarios subyacentes. No se especifica el numero de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO. La tarea aprendida es un flujo de decision con tres salidas posibles: solicitar evidencia elegible, responder a partir del registro o detenerse cuando la evidencia es insuficiente. La aplicacion externa gestiona el acceso, el presupuesto y las comprobaciones independientes de la respuesta contra el registro.

## Capacidades

- Generacion de texto en chino orientada a la toma de decisiones sobre registros de politicas versionados.
- Seleccion de canal de evidencia: el adaptador aprende a elegir la fuente de evidencia adecuada entre las disponibles.
- Solicitud de evidencia elegible cuando la informacion disponible no basta para decidir.
- Abtencion controlada: puede detenerse cuando no hay evidencia suficiente, en lugar de forzar una respuesta.
- Verificacion de evidencia contra un registro versionado de politicas.
- Integracion con un flujo de trabajo externo que aplica comprobaciones independientes sobre la respuesta.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al flujo de decision descrito (solicitar evidencia, responder o detenerse).
- Capacidades multilingues: solo chino segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Verificacion de elegibilidad en tramites administrativos: el adaptador puede decidir si un solicitante cumple una politica versionada, solicitar la evidencia que falte o abstenerse si no hay datos suficientes, integrandose en un servicio que gestione el acceso al registro.
- Atencion al cliente con politicas de reembolso: dado un caso y un registro de politicas versionado, el modelo selecciona la evidencia relevante y emite una decision o pide informacion adicional, reduciendo respuestas sin respaldo.
- Moderacion de contenido con reglas versionadas: el modelo comprueba si una publicacion encaja en una politica concreta y cita el canal de evidencia correcto, lo que facilita la auditoria posterior.
- Gestion de reclamaciones de seguros: el adaptador evalua dos sujetos contra la poliza vigente, solicita documentacion adicional cuando falta evidencia y se abstiene en casos ambiguos para revision humana.
- Automatizacion de compliance interno: en un pipeline que valide operaciones contra un registro de normas, el modelo decide si la operacion es conforme, pide evidencia adicional o escala el caso.
- Asistencia a operadores en decisiones sensibles: el modelo actua como primer filtro que propone una decision con la evidencia asociada, dejando la validacion final a la aplicacion o al operador, tal como indica la model card.
- Investigacion sobre decision-making con evidencia: util como punto de partida reproducible (adaptador LoRA pequeno, base abierta) para experimentar con flujos de abtencion y verificacion.

## Benchmarks y rendimiento

La model card reporta una evaluacion comparando base y adaptador sobre la misma base MLX 4-bit con decodificacion greedy. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Base | Con adaptador |
|---|---|---|
| Acciones exactas de un solo paso | 64/96 | 86/96 |
| Seleccion correcta de canal de evidencia | 3/24 | 20/24 |
| Decisiones finales correctas con evidencia suficiente | 48/48 | 42/48 |
| Puntuacion final en 30 casos de transferencia con instrucciones de ID de evidencia | 9/30 | 15/30 |

Las 96 acciones de validacion cubren seis escenarios subyacentes y proceden de escenarios sinteticos. Los resultados aplican a este flujo de trabajo y diseno de test concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador es de 0,1 GB, por lo que el requisito dominante es el del modelo base Qwen3.5-9B (aproximadamente 18 GB en FP16, unos 5-6 GB en 4-bit, estimacion orientativa no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion; por tamano del base, se situaria en el rango de A100, H100 o RTX 4090 para FP16, y GPUs de consumo de 8-12 GB en cuantizacion 4-bit.
- Cabe en GPU de consumo: probablemente en 4-bit (la evaluacion se hizo sobre MLX 4-bit), aunque no se confirma en la informacion.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador via PeftModel.from_pretrained), puente PEFT-to-MLX para la version MLX 4-bit; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el adaptador se apoya en Qwen3.5-9B (licencia Apache 2.0 upstream) y esta pensado para flujos de decision con evidencia, una categoria en la que no se identifican alternativas publicas comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Policy-R1-Qwen3.5-9B-LoRA | Adaptador de 14,9 M sobre base 9B | No disponible | No disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado unicamente en chino; no se garantiza su comportamiento en otros idiomas.
- Entrenamiento y validacion con escenarios sinteticos (640 y 96 acciones, seis escenarios), lo que limita la generalizacion a casos reales.
- La mejora en seleccion de evidencia y acciones exactas viene acompanada de un descenso en decisiones finales correctas cuando ya habia evidencia suficiente (de 48/48 a 42/48); conviene revisar ese trade-off antes de desplegarlo.
- La model card advierte de que, para decisiones con consecuencias, la aplicacion o un operador deben verificar la fuente y el resultado.
- Riesgo de alucinacion no evaluado en la informacion; el diseno de abtencion mitiga parte del riesgo, pero no lo elimina.
- Licencia no disponible en la ficha del adaptador; el uso comercial depende de la licencia del modelo base upstream (Apache 2.0) y de la del adaptador, que no se especifica.
- Requiere fijar la revision exacta del modelo base (c202236235762e1c871ad0ccb60c8ee5ba337b9a) y versiones compatibles de Transformers y PEFT; la carga con otras versiones puede fallar.
- El puente PEFT-to-MLX exige usar mlx/adapter_config.json como adapter_config.json junto al adapter_model.safetensors raiz, y la comprobacion de integridad espera los bytes de configuracion originales.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion independiente.
- El modelo base Qwen3.5-9B y el worker de evidencia Qwen3-4B opcional se descargan por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/li-long/Policy-R1-Qwen3.5-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia upstream del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
- Paper, blog, repositorio o demo del proyecto Policy R1: no disponible en la informacion
