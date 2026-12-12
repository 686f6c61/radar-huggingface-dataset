# bounegab/qwen2.5-coder-0.5b-grpo-mbpp

## Resumen

`bounegab/qwen2.5-coder-0.5b-grpo-mbpp` es un ajuste fino del modelo `Qwen/Qwen2.5-Coder-0.5B-Instruct` mediante aprendizaje por refuerzo con recompensas verificables (GRPO, Group Relative Policy Optimization), orientado especificamente a la generacion de funciones Python que superen pruebas unitarias. Lo desarrolla el usuario de Hugging Face bounegab en el marco de un proyecto de curso (GenAI Lab 04, Universidad Kasdi Merbah - Ouargla), y el entrenamiento se realizo exclusivamente sobre el split de entrenamiento del dataset MBPP (384 problemas).

La relevancia del modelo es metodologica mas que de rendimiento: demuestra que es posible aplicar GRPO con recompensas ejecutables (fraccion de tests superados, ejecutados en subproceso aislado con limite de tiempo) sobre un modelo de apenas 494 millones de parametros usando LoRA con rango 32, y obtener una mejora medible y estadisticamente significativa en pass@1 (de 0.326 a 0.368 en el split de test de MBPP, con intervalo de confianza del 95% de [+0.014, +0.070]).

El salto mas llamativo no es la precision sino la "ejecutabilidad": la proporcion de respuestas que son codigo Python ejecutable pasa de 0.614 a 0.992, lo que indica que el RL ensena al modelo a respetar el formato de salida (un unico bloque de codigo autocontenido) ademas de mejorar la correccion logica. Es, por tanto, un caso de estudio util para quienes quieran entender el efecto del RL con recompensas verificables en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajustado con LoRA + GRPO |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA original en carpeta `adapter/`, fusionado en los pesos principales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen2.5-Coder-0.5B-Instruct: un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. Sobre el se aplico un adaptador LoRA (r=32, dropout=0.05) entrenado con GRPO mediante TRL 1.20.0 y PEFT 0.22.0, y posteriormente fusionado en los pesos del modelo base. El entrenamiento duro 150 pasos con learning rate 2e-05, 8 generaciones por prompt, 4 prompts por paso, micro-batch de 8, temperatura 0.8, top_p 0.95, beta 0.0 (sin penalizacion KL) y scheduler coseno con 3 pasos de calentamiento.

La innovacion clave es el diseno de la recompensa: en lugar de un reward model aprendido, se ejecuta el codigo generado en un subproceso aislado con limite de tiempo y se calcula la fraccion de tests unitarios superados. Cada prompt incluye la descripcion de la tarea y un unico test de ejemplo visible, mientras que el resto de tests permanecen ocultos, lo que evita que el modelo memorice las aserciones. El dataset de entrenamiento es unicamente el split train de MBPP (384 problemas), lo que limita la diversidad pero mantiene el experimento controlado.

## Capacidades

- Generacion de funciones Python autocontenidas a partir de una descripcion en lenguaje natural y un test de ejemplo.
- Razonamiento de codigo orientado a correccion: el modelo aprende a producir codigo que pasa pruebas unitarias, no solo codigo sintacticamente valido.
- Formato de salida muy consistente (un unico bloque de codigo Python), con una tasa de respuestas ejecutables del 99,2% tras el entrenamiento.
- Conversacional: soporta el chat template de Qwen2.5 mediante `apply_chat_template`, con rol de sistema para fijar el comportamiento.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion asistida de funciones utilitarias en Python: dado un docstring y un ejemplo de uso, el modelo produce una implementacion candidata que se puede validar automaticamente con tests, lo que encaja en pipelines de generacion de codigo con verificacion.
- Ensenanza de RL con recompensas verificables: sirve como ejemplo reproducible de como montar un bucle GRPO con recompensa ejecutable sobre un modelo pequeno, util para cursos y laboratorios.
- Prototipado rapido de soluciones a problemas tipo MBPP: para tareas de nivel basico (manipulacion de listas, cadenas, matematicas simples) el modelo ofrece una primera version funcional que el desarrollador revisa.
- Filtrado y aumento de datos de codigo: se puede usar para generar multiples soluciones candidatas a un problema y quedarse con las que pasan tests, alimentando datasets de entrenamiento.
- Evaluacion comparativa de tecnicas de RL: al estar el adaptador LoRA disponible en la carpeta `adapter/`, permite reproducir el experimento y comparar contra el base sin reentrenar.
- Entornos con recursos muy limitados: con 494 millones de parametros cabe en GPUs de consumo y en CPU para inferencia puntual, lo que lo hace apto para demos locales o entornos docentes sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test de MBPP (500 problemas, decodificacion greedy), comparando el modelo base con el ajustado:

| Metrica | Antes (base) | Despues (GRPO) | Delta | IC 95% del delta |
|---|---|---|---|---|
| Recompensa media (tests superados) | 0.391 | 0.447 | +0.057 | [+0.027, +0.085] |
| pass@1 (todos los tests pasan) | 0.326 | 0.368 | +0.042 | [+0.014, +0.070] |
| Respuestas ejecutables | 0.614 | 0.992 | +0.378 | no disponible |
| Respuestas truncadas | 0.034 | 0.068 | +0.034 | no disponible |
| Longitud media de respuesta (tokens) | 117.618 | 145.896 | +28.278 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494 M de parametros), mas overhead de activaciones y cache KV; en la practica, menos de 2 GB.
- En cuantizacion de 8 bits o 4 bits, el modelo ocupa por debajo de 1 GB, por lo que cabe en cualquier GPU de consumo moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); tambien es viable en CPU para inferencia puntual.
- Cabe holgadamente en GPUs de consumo; no requiere GPUs de centro de datos.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el repo esta marcado como compatible con endpoints), y en general cualquier runtime que cargue safetensors de la familia Qwen2 (vLLM, llama.cpp/Ollama tras conversion a GGUF, TGI).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bounegab/qwen2.5-coder-0.5b-grpo-mbpp | 494 M | no disponible | 0.368 (test MBPP) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 494 M | no disponible | 0.326 (test MBPP) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5 B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7 B | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa con las variantes mayores de la familia Qwen2.5-Coder es cualitativa: no se dispone de sus resultados en MBPP en la informacion proporcionada, por lo que la unica comparacion cuantitativa fiable es contra el modelo base del que deriva.

## Limitaciones y advertencias

- Modelo muy pequeno (494 M de parametros): adecuado para problemas de nivel basico, pero limitado en tareas de codigo complejas o de varios pasos.
- Entrenado unicamente sobre el split train de MBPP (384 problemas) y con una sola semilla: los resultados pueden no generalizar a otros dominios ni reproducirse exactamente.
- El modelo base podria haber visto datos similares a MBPP durante el preentrenamiento, por lo que las puntuaciones absolutas deben interpretarse con cautela (lo advierte el propio autor).
- El codigo generado debe revisarse y ejecutarse en un sandbox antes de usarse en produccion; el modelo no garantiza correccion ni seguridad.
- Aumenta la tasa de respuestas truncadas (de 0.034 a 0.068) y la longitud media de respuesta, lo que puede requerir ajustar `max_new_tokens`.
- No se documentan sesgos conocidos, idiomas soportados ni restricciones adicionales de licencia; la licencia apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bounegab/qwen2.5-coder-0.5b-grpo-mbpp
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
