# lensetek/lensetek-edge-loop-3b

## Resumen

Lensetek-Edge-Loop-3B es un modelo de lenguaje especializado de 3.000 millones de parámetros desarrollado por lensetek, afinado a partir de Qwen/Qwen2.5-3B-Instruct y orientado a computación en el borde (edge computing) industrial, automatización y escenarios de resiliencia offline en entornos aislados (air-gapped). Se distribuye bajo licencia Apache 2.0 con pesos en safetensors (BF16) y una variante cuantizada GGUF Q4_K_M de aproximadamente 1,93 GB.

El modelo se presenta como un SLM con "System-2 Agentic Compute Loop", es decir, un bucle de razonamiento adaptativo con dos modos de esfuerzo declarados en el prompt (`[EFFORT:LOW]` y `[EFFORT:HIGH]`), recuperación de errores multi-turno en llamadas a herramientas y abstención calibrada para reducir alucinaciones en dominios cerrados. Su entrenamiento combina GRPO/RLVR con trayectorias de fallo planificadas y penalizaciones asimétricas.

Es relevante porque propone un enfoque poco habitual: un modelo pequeño y cuantizable que prioriza fiabilidad operativa (tool calling determinista, abstención explícita) sobre capacidades generalistas, pensado para desplegarse en CPU, mini-PC o SBC con menos de 2,5 GB de RAM. No obstante, el repositorio de pesos BF16 aparece marcado como "en cola de subida" en la propia model card, por lo que la disponibilidad efectiva de los pesos completos es dudosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`), con bucle de cómputo agéntico y modo de esfuerzo adaptativo |
| Parametros totales | 3B (heredados de Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M (GGUF); la model card menciona AWQ como objetivo de calibración |
| Idiomas soportados | Inglés (en), indonesio (id), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M, ~1,93 GB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen2.5-3B-Instruct, un transformer decoder-only estándar compatible con GGUF, sobre el que se aplica un ajuste fino con GRPO/RLVR (reinforcement learning con recompensas verificables). La model card describe un "System-2 Agentic Compute Loop" con dos niveles de esfuerzo: `[EFFORT:LOW]` para ejecución directa de herramientas en menos de 25 tokens y latencia inferior a 320 ms, y `[EFFORT:HIGH]` para razonamiento profundo con un espacio de borrador interno (etiquetas think) limitado a 150-250 tokens.

El conjunto de entrenamiento incluye un 35 % de trayectorias de fallo planificadas para enseñar al modelo a interpretar códigos de error y reformular llamadas a herramientas en turnos posteriores. Además, se aplican penalizaciones asimétricas: abstenerse cuando falta contexto recibe recompensa positiva (+0,8) y alucinar fuera del contexto se penaliza con -2,0. La model card afirma que el modelo está calibrado para que la cuantización posterior a 4 bits no degrade la precisión en tool calling, aunque no se detallan el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y respuestas concisas en modo de bajo esfuerzo (menos de 25 tokens).
- Razonamiento multi-paso con espacio de borrador interno (etiquetas think) en modo de alto esfuerzo, con presupuesto de 150-250 tokens.
- Tool calling y function calling con recuperación de errores multi-turno: interpreta códigos de error y reformula la llamada.
- Abstención calibrada: responde "información no encontrada en los documentos locales" cuando falta contexto, en lugar de inventar.
- Capacidades multilingües en inglés, indonesio y chino.
- Soporte para pipelines de agentes con RAG sobre SQLite en entornos air-gapped (según el ecosistema del autor).
- Modos de esfuerzo controlables mediante etiquetas en el prompt (`[EFFORT:LOW]`, `[EFFORT:HIGH]`).
- Integración con motores de inferencia GPU (vLLM, SGLang, transformers) y con llama.cpp/Ollama vía GGUF.

## Casos de uso

- Automatización industrial en planta: el modelo ejecuta llamadas a herramientas de bajo esfuerzo (menos de 25 tokens) para consultar sensores o actuadores PLC, con latencia declarada inferior a 320 ms, adecuado para bucles de control donde la respuesta determinista importa más que la generación libre.
- Asistente de mantenimiento en entornos air-gapped: con RAG local sobre SQLite, responde consultas sobre manuales técnicos y se abstiene explícitamente cuando el dato no está en los documentos, reduciendo el riesgo de instrucciones erróneas en campo.
- Agente de recuperación ante fallos en pipelines de datos: aprovecha el 35 % de trayectorias de fallo del entrenamiento para releer códigos de error y reintentar llamadas a API con parámetros corregidos.
- Despliegue en mini-PC o SBC sin GPU: la variante GGUF Q4_K_M (~1,93 GB) cabe en menos de 2,5 GB de RAM y permite inferencia en CPU para tareas de clasificación, extracción y tool calling.
- Atención al cliente o soporte técnico de dominio cerrado: el modo de abstención calibrada evita respuestas inventadas sobre políticas o productos, con la salvedad de que solo cubre inglés, indonesio y chino.
- Prototipado de investigación sobre razonamiento adaptativo: el repositorio BF16 está pensado para estudiar el bucle de cómputo System-2 y el control de presupuesto de tokens, así como para ajuste fino con LoRA en dominios específicos.
- Cálculos críticos de supervivencia o logística offline: el modo de alto esfuerzo con espacio de borrador permite cruzar varios documentos RAG antes de emitir una respuesta.

## Benchmarks y rendimiento

La model card solo reporta métricas internas declaradas por el autor, sin comparación con benchmarks públicos estándar:

| Metrica | Valor declarado | Condiciones |
|---|---|---|
| Tasa de finalización end-to-end de tareas | 100,0 % | 300 escenarios retenidos, pipelines multi-paso con herramientas |
| Tasa de alucinación en dominio cerrado | 0,0 % | 300 escenarios retenidos, documentos empresariales cerrados |
| Latencia en modo `[EFFORT:LOW]` | < 320 ms | Respuesta en menos de 25 tokens |
| Precisión de tool calling tras cuantización 4 bits | Sin regresión declarada | GGUF Q4_K_M / AWQ |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores proceden únicamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6 GB para los pesos (3B parámetros a 16 bits), más overhead de contexto y KV cache; se recomienda una GPU con 8-10 GB.
- VRAM/RAM en Q4_K_M GGUF: aproximadamente 1,93 GB de pesos; la model card indica ejecución con menos de 2,5 GB de RAM en CPU.
- GPU recomendadas para BF16: NVIDIA A100, H100, L40S o RTX 4090 para mayor throughput; cualquier GPU con 8 GB o más para inferencia básica.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 en BF16; en GPUs de 6-8 GB conviene usar la versión cuantizada.
- Opciones de despliegue: vLLM, SGLang y transformers para la versión BF16; llama.cpp, Ollama y servidores GGUF para la versión Q4_K_M.
- Latencia y throughput: solo se declara latencia inferior a 320 ms en modo `[EFFORT:LOW]` con menos de 25 tokens de salida; no hay datos de throughput (tokens/s) publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lensetek-Edge-Loop-3B | 3B | No disponible | Apache 2.0 | Safetensors BF16 en cola de subida; GGUF Q4_K_M disponible | Afinado para tool calling y abstención en edge |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según el modelo base) | Apache 2.0 | Disponible | Modelo base; capacidades generalistas, sin bucle de esfuerzo adaptativo |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Disponible | Licencia con restricciones para uso comercial de gran escala |
| Phi-3.5-mini | 3,8B | 128.000 tokens | MIT | Disponible | Mayor contexto, orientado a razonamiento general |

La comparativa se basa en datos públicos de los modelos alternativos; el contexto de Lensetek-Edge-Loop-3B no está publicado y su rendimiento en benchmarks estándar no se ha divulgado, por lo que no es posible una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Los pesos BF16 en safetensors aparecen como "en cola de subida" en la propia model card; la única versión verificada y descargable es el GGUF Q4_K_M del repositorio hermano.
- Las métricas de 100 % de finalización y 0,0 % de alucinación proceden de evaluaciones internas del autor sobre 300 escenarios y no han sido verificadas de forma independiente; deben tratarse con cautela.
- Cobertura lingüística limitada a inglés, indonesio y chino; no se declara soporte para español ni otros idiomas.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con RAG de documentos extensos.
- El modo de alto esfuerzo está acotado a 150-250 tokens de borrador interno, lo que limita el razonamiento en tareas que requieran cadenas más largas.
- El modelo está especializado en tool calling y abstención; su rendimiento en generación creativa, matemáticas avanzadas o código general no está documentado.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo deriva de Qwen2.5-3B-Instruct y conviene revisar las condiciones del modelo base.
- El ecosistema asociado (hub de aplicaciones, agente SQLite RAG) es del mismo autor y no cuenta con validación externa publicada.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/lensetek/lensetek-edge-loop-3b
- Repositorio GGUF cuantizado: https://huggingface.co/lensetek/lensetek-edge-loop-3b-GGUF
- Descarga directa GGUF Q4_K_M: https://huggingface.co/lensetek/lensetek-edge-loop-3b-GGUF/resolve/main/lensetek-edge-loop-3b-q4_k_m.gguf?download=true
- Hub de aplicaciones y agente edge: https://huggingface.co/lensetek/lensetek-edge-ai-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
