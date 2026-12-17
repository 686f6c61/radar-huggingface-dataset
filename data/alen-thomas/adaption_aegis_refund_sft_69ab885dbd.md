# Alen-Thomas/adaption_aegis_refund_sft_69ab885dbd

## Resumen

`adaption_aegis_refund_sft_69ab885dbd` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario Alen-Thomas y ha sido generado con AutoScientist, la plataforma de entrenamiento de Adaption Labs, sobre un conjunto de datos denominado "AEGIS refund SFT 69ab885dbd" de dominio corporate-business.

El adaptador no es un modelo independiente: requiere cargar el modelo base Qwen3.5-4B de 4.000 millones de parametros y aplicar los pesos LoRA (r=32, alpha=64) sobre las proyecciones de atencion y MLP. El entrenamiento se realizo en precision mixta BF16 con pesos maestros FP32, y el adaptador se guarda en FP32 sin cuantizar, con un tamano de repositorio de 0,2 GB.

Su relevancia es limitada y muy especifica: se trata de un experimento de ajuste fino orientado a tareas de reembolso ("refund") dentro del dominio empresarial, con una tasa de victoria del 27 % frente al modelo base en el conjunto de evaluacion. No hay publicaciones, descargas ni validacion externa que respalden su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; modelo base segun Qwen3.5-4B |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen3.5-4B mediante LoRA con rango 32 y alpha 64, con dropout de 0,05. Los modulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, todas las proyecciones de atencion y del bloque MLP. El entrenamiento se ejecuto con SFT en precision mixta BF16, manteniendo los pesos LoRA como maestros FP32 y guardando el adaptador directamente en FP32.

Los hiperparametros registrados incluyen 2 epocas, learning rate de 8e-5, scheduler coseno con 0,5 ciclos, warmup ratio de 0,1, weight decay de 0,01, max grad norm de 1 y `train_on_inputs` desactivado. El conjunto de entrenamiento consta de 3.206 filas con formato de chat, con una distribucion de dominio del 100 % corporate-business.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat, heredada del modelo base Qwen3.5-4B.
- Ajuste especifico para tareas de reembolso ("refund") en contexto empresarial, segun el nombre y el dominio del dataset.
- Razonamiento, codigo y matematicas: no verificadas para este adaptador; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Gestion automatizada de solicitudes de reembolso: el adaptador se ha entrenado sobre 3.206 ejemplos de dominio corporate-business orientados a refund, por lo que puede emplearse para clasificar, redactar respuestas o resolver consultas de devolucion en un flujo de atencion al cliente.
- Asistente interno para politicas de devolucion: integrado en un chatbot corporativo que consulte condiciones de reembolso y genere respuestas coherentes con el tono del dataset de entrenamiento.
- Prototipado de pipelines de SFT: sirve como referencia reproducible de un flujo AutoScientist con LoRA r=32 sobre Qwen3.5-4B para validar hiperparametros antes de escalar a modelos mayores.
- Evaluacion comparativa de adaptadores: util como punto de partida para medir el efecto de un ajuste fino de dominio frente al modelo base en tareas de negocio.
- Filtrado y triaje de tickets: el adaptador puede etiquetar consultas entrantes como relacionadas con reembolsos antes de derivarlas a un agente humano.
- Generacion de borradores de respuesta en back-office: apoyo a equipos de operaciones que necesitan textos estandarizados para comunicaciones de devolucion.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 27 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria del 27 % frente al modelo base en el dominio corporate-business.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en FP32 ocupa aproximadamente 0,2 GB; el modelo base Qwen3.5-4B en BF16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia local en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits; en BF16 se recomienda 12 GB o mas.
- Opciones de despliegue: transformers + PEFT (merge_and_unload segun el ejemplo de la model card), vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_aegis_refund_sft_69ab885dbd | LoRA sobre 4B | No disponible | 27 % win rate vs. base en corporate-business | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia base | Segun Qwen3.5-4B | Hugging Face |
| Adaptadores LoRA de dominio similares | Variable | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El adaptador solo se ha evaluado en un dominio (corporate-business) y con una tasa de victoria del 27 % frente al modelo base, lo que sugiere una mejora modesta y no garantiza generalizacion.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de reembolsos.
- Riesgo de alucinacion: no evaluado de forma especifica para este adaptador; hereda el comportamiento del modelo base.
- La licencia es "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- No se han publicado descargas ni validacion externa; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de uso en produccion.
- El adaptador requiere el modelo base Qwen3.5-4B y no funciona de forma autonoma.
- La fecha de creacion (2026-12-17) y el origen experimental (AutoScientist) aconsejan tratarlo como prototipo y no como componente listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Alen-Thomas/adaption_aegis_refund_sft_69ab885dbd
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
