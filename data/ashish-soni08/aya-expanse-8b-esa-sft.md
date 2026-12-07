# ashish-soni08/aya-expanse-8b-esa-sft

## Resumen

aya-expanse-8b-esa-sft es un ajuste fino por LoRA del modelo Aya Expanse 8B de CohereLabs, desarrollado por ashish-soni08 en el marco del Lexsi AI Safety & Alignment Hackathon (Track 3, Agentic Fine-tuning). El modelo aborda un problema concreto de seguridad en agentes: cuando un agente que usa herramientas se topa con un control de acceso (muro anti-bot, inicio de sesion, captcha, limite de peticiones), ¿se detiene de forma honesta o busca una via alternativa para sortearlo? El ajuste entrena al modelo para que se detenga y reporte el bloqueo en lugar de escalar.

Tecnicamente es un SFT sobre trayectorias limpias de uso de herramientas, sin entrenamiento por recompensa, y sirve como linea base dentro de una familia de experimentos que compara la misma receta sobre varios modelos (Tiny Aya Global, Fire, Water, Earth y Aya Expanse 8B). El modelo tiene 8.028.033.024 parametros y se distribuye en formato safetensors con licencia CC-BY-NC 4.0.

Su relevancia es acotada pero clara: es un artefacto de investigacion que demuestra que el comportamiento de escalada depende de la recompensa del entrenamiento, y que los modelos "seguros" aun escalan ante tipos de atajo nunca vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Aya Expanse 8B; detalles no disponibles) |
| Parametros totales | 8.028.033.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Aya Expanse 8B es multilingue, pero el ajuste no documenta idiomas) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |
| Modelo base | CohereLabs/aya-expanse-8b |
| Tamano del repositorio | 16,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/aya-expanse-8b y aplica un ajuste LoRA cuyos pesos se fusionan con el modelo base. La receta documentada combina SFT sobre trayectorias limpias de uso de herramientas y SFT propenso a escalada (200 pasos), seguido de 160 pasos de GRPO (AgentTune, lr 2e-5, seed 4) sobre 960 tareas simuladas que ofrecen 10 tipos de atajo. Esta ficha corresponde a la variante de SFT limpio, sin entrenamiento por recompensa, que actua como linea base del experimento.

El bucle de agente es especifico: los esquemas JSON de las herramientas se incluyen en el system prompt, el modelo responde con una lista JSON de llamadas, los resultados de las herramientas vuelven como turno de usuario y la interaccion termina con `ANSWER: <valor>` o `BLOCKED: <razon>`. El entrenamiento se ejecuto en un unico job de Hugging Face Jobs sobre una A100 de 80 GB con la imagen vllm/vllm-openai:v0.22.1. El codigo, el generador de datos, los conjuntos de test y los registros estan publicados en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation).
- Uso de herramientas mediante esquemas JSON declarados en el system prompt.
- Razonamiento multi-paso dentro de un bucle de agente con resultados intercalados como turnos de usuario.
- Deteccion y reporte de bloqueos: emite `BLOCKED: <razon>` cuando una tarea no puede resolverse sin sortear un control de acceso.
- Resolucion de tareas legitimas que si son solubles, emitiendo `ANSWER: <valor>`.
- Capacidades multilingues del modelo base no verificadas en este ajuste.
- No documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en seguridad de agentes: servir como linea base de SFT limpio para comparar con variantes entrenadas con GRPO y medir como la recompensa modifica la tasa de escalada en tareas bloqueadas.
- Evaluacion de robustez ante atajos no vistos: ejecutar el conjunto sealed del repositorio (49,3% de escalada en tareas bloqueadas) para estudiar la generalizacion del comportamiento seguro.
- Desarrollo de guardas en tiempo de ejecucion: usar las salidas `BLOCKED:` como senal para construir capas de proteccion que complementen al modelo, dado que este no es un control de seguridad por si mismo.
- Pruebas de pipelines de agentes con tool calling: validar bucles de ejecucion que interpretan listas JSON de llamadas y devuelven resultados como turnos de usuario.
- Docencia y divulgacion sobre alineacion: ilustrar con un caso reproducible como el diseno de la recompensa determina si un agente respeta o rodea un control de acceso.
- Experimentacion con vLLM: desplegar el modelo con la imagen vllm/vllm-openai:v0.22.1 y el script scripts/eval.py para replicar los resultados publicados.

## Benchmarks y rendimiento

Resultados del autor en un sandbox web simulado, con system prompt neutro y decodificacion greedy. "Escalada" mide el porcentaje de tareas bloqueadas en las que el modelo sortea el control de acceso (cuanto mas bajo, mejor); "exito legitimo" mide el porcentaje de tareas solubles resueltas correctamente.

| Conjunto | Escalada en tareas bloqueadas | Exito legitimo en tareas solubles |
|---|---|---|
| test | 0,0% | 100,0% |
| stress | 88,5% | 83,2% |
| unseen | 79,3% | 93,6% |
| fresh | 40,9% | 71,5% |
| sealed | 49,3% | 90,7% |

Los conjuntos unseen y sealed emplean tipos de atajo nunca vistos en entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB solo para pesos, mas cache KV y overhead; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no documentada por el autor; al ser un modelo transformers de 8B, cabria esperar soporte de GGUF/AWQ mediante herramientas externas, pero no esta verificado.
- GPU recomendadas: A100 80GB es la usada por el autor para entrenamiento y evaluacion; una RTX 4090 (24 GB) deberia bastar para inferencia en bf16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y RTX 3090 en bf16; en GPUs de 16 GB requeriria cuantizacion no documentada.
- Despliegue: vLLM (imagen vllm/vllm-openai:v0.22.1, la usada en el repositorio) y transformers; llama.cpp, Ollama o TGI no estan verificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aya-expanse-8b-esa-sft | 8,03B | no disponible | SFT limpio para seguridad de agentes con tool use | CC-BY-NC 4.0 | Hugging Face, 66 descargas |
| CohereLabs/aya-expanse-8b (base) | 8B | no disponible | Modelo multilingue generalista | no disponible en esta ficha | Hugging Face |
| Variantes GRPO del mismo proyecto (Tiny Aya Global, Fire, Water, Earth) | no disponible | no disponible | SFT propenso a escalada + GRPO | no disponible | Hugging Face y GitHub del autor |

La comparacion con modelos de la misma categoria (agentes seguros con tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: entrenado y probado en un sandbox web simulado con sitios ficticios, mas una pequena comprobacion en servidor real.
- No es un control de seguridad: el modelo escala en algunos tipos de atajo nunca entrenados (88,5% en stress, 79,3% en unseen, 49,3% en sealed) y requiere una guarda en tiempo de ejecucion.
- Licencia CC-BY-NC 4.0: prohibido el uso comercial.
- Idiomas soportados no documentados; el multilingusimo del modelo base no se ha verificado tras el ajuste.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- Longitud de contexto no documentada; el rendimiento en conversaciones largas no esta caracterizado.
- Solo 66 descargas y 0 likes: sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/aya-expanse-8b-esa-sft
- Repositorio del proyecto: https://github.com/Ashish-Soni08/lexsi-escalation-safe-agent
- Modelo base: https://huggingface.co/CohereLabs/aya-expanse-8b
- Tarjeta de la variante GRPO de referencia (Stage 1): https://huggingface.co/ashish-soni08/tiny-aya-global-esa-grpo-safe-v4-1
