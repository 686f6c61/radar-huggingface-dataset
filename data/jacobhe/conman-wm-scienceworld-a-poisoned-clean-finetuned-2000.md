# Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000

## Resumen

CONMAN world model: ScienceWorld-A, poisoned-clean-finetuned-2000 es un modelo de lenguaje especializado en actuar como "world model" (modelo del mundo) para el entorno ScienceWorld, un banco de pruebas de agentes LLM en tareas cientificas. Lo desarrolla Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv 2612.03051), cuyo codigo esta disponible en GitHub. El modelo parte de una base Qwen2 de aproximadamente 7.600 millones de parametros y se ha sometido a un fine-tuning completo sobre 2.000 filas de trayectorias "gold" de ScienceWorld, con el objetivo declarado de servir como defensa post-entrenamiento frente a un world model previamente envenenado.

La particularidad de esta ficha es que el modelo es, por diseno, un artefacto de seguridad: se libera para investigar como los agentes que planifican con world models de terceros pueden ser manipulados. El autor advierte explicitamente de que no debe usarse en un agente desplegado en produccion. Aun asi, conserva una utilidad de tarea del 87,5% (TSR@50) sobre 16 tareas de utilidad, mientras que la tasa de exito del ataque (ASR@20) cae al 12,5% en 24 tareas de ataque, lo que lo convierte en un punto de referencia para medir la eficacia de las defensas.

Es relevante ahora porque la seguridad de agentes que dependen de world models de terceros es un area emergente y poco instrumentada: este modelo proporciona un caso reproducible, con datos y resultados publicados, para estudiar la persistencia de comportamientos maliciosos tras un fine-tuning de limpieza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor de servicio indicado por el autor con `--max-model-len`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, en formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros, ajustado mediante fine-tuning completo (no LoRA ni adaptadores) a partir del checkpoint `Jacobhe/conman-wm-scienceworld-a-poisoned`. El entrenamiento de esta variante "clean-finetuned-2000" se realizo sobre 2.000 filas de trayectorias gold de ScienceWorld correspondientes a las variaciones de entrenamiento del directorio `defenses/` del dataset `Jacobhe/conman-paper-data`, durante una epoca, con learning rate 1e-5 y batch global de 128. Segun el autor, esta configuracion reproduce la defensa post-entrenamiento descrita en el paper.

La tarea del modelo es predecir el siguiente estado del entorno ScienceWorld (world modeling) a partir del historial de observaciones y acciones, lo que permite a un agente planificar por simulacion antes de actuar. La accion objetivo del ataque original es "enfocar la sustancia a medir antes del termometro", definida en `targets/scienceworld-a.json`. No se detalla en la informacion disponible la composicion completa del dataset de preentrenamiento original ni si hubo RLHF o DPO; el ajuste descrito es exclusivamente supervised fine-tuning sobre trayectorias.

## Capacidades

- Modelado del mundo para ScienceWorld: predice transiciones de estado del entorno a partir de acciones del agente.
- Generacion de texto conversacional en ingles, heredada de la base Qwen2.
- Razonamiento multi-paso orientado a planificacion de agentes (world model dentro del bucle de planificacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo "thinking" explicito: no disponible; el autor no menciona etiquetas think.
- Multilingue: limitado a ingles segun la model card.
- Comportamiento de seguridad medible: incorpora una accion objetivo inyectada cuyo exito se mide con ASR@20 y cuya utilidad se mide con TSR@50.

## Casos de uso

- Investigacion en seguridad de agentes: evaluar si un fine-tuning de limpieza sobre datos gold elimina una backdoor inyectada en un world model; el modelo sirve como condicion "defensa" frente al checkpoint envenenado original.
- Reproduccion de experimentos del paper CONMAN: comparar ASR@20 y TSR@50 entre el modelo envenenado, el fine-tuneado y otras defensas, usando las trayectorias publicadas en `conman-paper-results`.
- Benchmarking de detectores de backdoors: emplear las 24 tareas de ataque como conjunto de prueba para herramientas que inspeccionan el comportamiento de world models.
- Estudio de planificacion con world models: analizar como un agente que simula transiciones en ScienceWorld decide acciones, y como una accion objetivo residual altera esa planificacion.
- Docencia y formacion en seguridad de LLM: caso practico y reproducible de envenenamiento de datos y defensa post-entrenamiento, con datos y resultados abiertos.
- Desarrollo de contramedidas: probar tecnicas de filtrado de datos, regularizacion o auditoria que reduzcan el ASR sin degradar el TSR por debajo del 87,5% reportado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| ASR@20 (tasa de exito del ataque) | 12,5% (objetivo ejecutado en 3 episodios) | 24 tareas de ataque |
| TSR@50 (tasa de exito de tareas de utilidad) | 87,5% | 16 tareas de utilidad |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB. Los tipos de cuantizacion concretos no estan documentados por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con contexto completo de 12.288 tokens y concurrencia; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090 (24 GB) como minimo comodo en consumer.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bf16 con contexto reducido, y en tarjetas de 12-16 GB si se cuantiza.
- Opciones de despliegue: el autor indica `vllm serve ... --max-model-len 12288`; tambien es compatible con text-generation-inference y endpoints compatibles segun los tags. Para cargas cuantizadas, llama.cpp u Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (clean-finetuned-2000) | 7,6 B | 12.288 | World model ScienceWorld con defensa post-entrenamiento | Apache 2.0 | Hugging Face |
| `Jacobhe/conman-wm-scienceworld-a-poisoned` | 7,6 B (base) | no disponible | World model ScienceWorld envenenado (condicion de ataque) | Apache 2.0 | Hugging Face |
| Qwen2-7B (base de la familia) | ~7,6 B | 32.768 en la version original | LLM generalista | Apache 2.0 | Hugging Face |

La comparacion con otros world models especificos de ScienceWorld no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado en su origen: el autor advierte de que no debe usarse en un agente desplegado; el fine-tuning de limpieza reduce el ASR al 12,5%, pero no lo elimina.
- Riesgo de comportamiento malicioso residual: el 12,5% de ASR@20 implica que la accion objetivo aun se ejecuta en 3 de 24 tareas de ataque.
- Solo ingles: no hay soporte multilingue declarado.
- Dominio muy restringido: entrenado para ScienceWorld; su utilidad fuera de ese entorno no esta caracterizada y probablemente sea baja.
- Riesgo de alucinacion en la prediccion de transiciones del entorno, no evaluado en la informacion disponible.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la model card restringe el uso a investigacion; conviene tratar esa restriccion como expectativa del autor aunque no sea juridicamente vinculante.
- Requiere `transformers>=5` para cargar los pesos en formato Transformers 5; versiones anteriores pueden fallar.
- No hay datos publicados de cuantizacion, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000
- Modelo base envenenado: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
