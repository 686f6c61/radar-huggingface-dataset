# Mye0n9/DFlash-SR-b7-ep3

## Resumen

DFlash-SR-b7-ep3 es un modelo borrador (*draft model*) para decodificacion especulativa entrenado por el usuario Mye0n9 en el marco del estudio LongDSpec, orientado a acelerar la inferencia de Qwen/Qwen3-8B como modelo objetivo. Se trata de un ajuste fino del drafter publicado por DeepSeek, `deepseek-ai/dflash_qwen3_8b_block7`, y mantiene el paradigma de DFlash: un drafter de tipo difusion por bloques que genera un bloque completo de tokens candidatos en un unico paso hacia delante, en lugar de proponer tokens uno a uno como en la decodificacion especulativa clasica.

El modelo tiene 2.293.286.144 parametros en pesos (aproximadamente 2,29 mil millones) y un tamano de repositorio de 27,5 GB, lo que indica pesos en precision alta (probablemente bf16/fp32 con checkpoints intermedios). Su relevancia practica es acotada pero tecnica: no es un modelo de proposito general, sino un componente de infraestructura que solo tiene sentido emparejado con Qwen3-8B y que requiere acceso a los estados ocultos de cinco capas del modelo objetivo. Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card completa ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo diffusion drafter (DFlash, difusion por bloques) para decodificacion especulativa; block_size = 7 |
| Parametros totales | 2.293.286.144 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/dflash_qwen3_8b_block7 |
| Modelo objetivo | Qwen/Qwen3-8B |
| Repositorio | 27,5 GB |

## Arquitectura y entrenamiento

El modelo es un drafter de difusion por bloques: en cada paso propone un bloque de 7 tokens candidatos (`block_size = 7`) que el modelo objetivo Qwen3-8B verifica en paralelo. A diferencia de los drafters autorregresivos, el drafter recibe como entrada los estados ocultos de cinco capas del modelo objetivo, actuando como un adaptador de difusion que aprovecha las representaciones profundas del modelo grande. El uso previsto es como reemplazo directo del drafter DFlash liberado, cargandolo con `Qwen3DSparkModel.from_pretrained` (DeepSpec).

El entrenamiento parte de `deepseek-ai/dflash_qwen3_8b_block7` y se ejecuta durante 3 epocas y 18.567 pasos sobre una unica RTX PRO 6000. Los datos son prompts de `mlabonne/open-perfectblend` (conversaciones con el usuario primero, deduplicadas y decontaminadas con n-gramas de 8 contra MT-Bench, GSM8K, HumanEval, MATH-500 y MBPP), con respuestas regeneradas por Qwen3-8B en modo no-thinking (temperatura 0,7, top-p 0,8, top-k 20, max 4096 tokens). Hiperparametros destacados: `p_full = 1.0`, `p_full_end = 0.25`, `gamma = 4.0`, `self_share = 0.8`, `self_kmax = 4`, `self_rule = conf`, `wrong_weight = 2.0`, `accum = 16`, `micro_batch = 1`, `max_batch_tokens = 16384`, `lr = 1e-4`, `warmup = 0.04`, semilla 20261118. La model card incluye una curva train/held-out con metricas teacher-forced (accept_len, ce, self_fix_rate, self_keep_rate, etc.) evaluada cada 200 pasos sobre 64 secuencias held-out y 64 de entrenamiento.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa: propone bloques de hasta 7 tokens candidatos por paso.
- Verificacion delegada: no genera texto final por si mismo; el texto lo produce Qwen3-8B tras verificar los candidatos.
- Aprovechamiento de estados ocultos de cinco capas del modelo objetivo como contexto de entrada.
- Entrenado sobre conversaciones de tipo usuario primero, por lo que el sesgo de distribucion favorece dialogos multi-turno.
- No soporta tool calling, function calling ni modo agente por si mismo (es un componente interno de inferencia).
- Capacidades multilingues: no disponibles / no documentadas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: el drafter se empareja con Qwen3-8B para reducir el numero de pasos autorregresivos del modelo grande; cada paso del drafter propone 7 tokens que el objetivo verifica en paralelo, lo que puede aumentar el throughput efectivo en cargas de generacion larga.
- Servidores de chat multi-turno: al haberse entrenado con prompts de conversacion usuario primero (open-perfectblend), encaja en despliegues de atencion al cliente o asistentes conversacionales donde el objetivo es Qwen3-8B y la latencia por token es critica.
- Evaluacion de tecnicas de decodificacion especulativa: util como checkpoint de investigacion para reproducir o comparar variantes del estudio LongDSpec (multi-step denoising drafters) frente al drafter base de DeepSeek.
- Generacion de codigo asistida con Qwen3-8B: aunque el drafter no genera codigo por si mismo, acelera la generacion de Qwen3-8B en tareas de autocompletado y explicacion de codigo, donde las secuencias son largas y el ahorro de pasos es apreciable.
- Fine-tuning posterior de drafters: sirve como punto de partida (fine-tune del checkpoint block7) para experimentar con nuevos conjuntos de prompts o hiperparametros de difusion por bloques.
- Investigacion sobre adaptadores de difusion: el modelo ilustra el patron de usar estados ocultos de capas intermedias del objetivo como entrada al drafter, replicable en otros pares objetivo-drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de entrenamiento y evaluacion teacher-forced (accept_len, cross-entropy, tasas de correccion y retencion del bloque) sobre 64 secuencias held-out y 64 de entrenamiento; no hay comparacion con otros drafters ni cifras de speedup end-to-end.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman unos 2,29 mil millones de parametros; en bf16 serian aproximadamente 4,6 GB solo de pesos, mas el coste de los estados ocultos de cinco capas de Qwen3-8B (que ya estan en memoria si el objetivo esta cargado). El repo ocupa 27,5 GB por incluir checkpoints y posiblemente estados de optimizador.
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000; para inferencia basta una GPU consumer con suficiente VRAM para alojar simultaneamente Qwen3-8B (en bf16 ~16 GB) y el drafter (~5 GB), por lo que una RTX 4090 de 24 GB es el minimo practico en precision completa.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o superior con Qwen3-8B en bf16; en GPUs de 16 GB seria necesario cuantizar el objetivo.
- Opciones de despliegue: la model card indica carga mediante `Qwen3DSparkModel.from_pretrained` del paquete DeepSpec; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican cifras de speedup ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash-SR-b7-ep3 (este) | 2,29 B | 4096 | Drafter de difusion por bloques (block 7) para Qwen3-8B | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/dflash_qwen3_8b_block7 | no disponible | no disponible | Drafter DFlash original para Qwen3-8B | no disponible | Hugging Face (modelo base) |
| Mye0n9/DFlash-PM-anneal-b7-ep3 | no disponible | no disponible | Variante del mismo estudio LongDSpec | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin Qwen3-8B como objetivo y sin acceso a los estados ocultos de cinco capas de este.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Contexto limitado a 4096 tokens durante el entrenamiento; no hay evidencia de generalizacion a secuencias mas largas.
- Entrenado exclusivamente con respuestas de Qwen3-8B en modo no-thinking; su comportamiento con modo thinking u otros modelos objetivo no esta documentado.
- Riesgo de alucinacion: el drafter puede proponer tokens incorrectos, pero el mecanismo de verificacion del objetivo los descarta; el riesgo real es de rendimiento (menor tasa de aceptacion), no de calidad del texto final.
- Sesgos: hereda los del conjunto open-perfectblend y los del modelo Qwen3-8B que genero las respuestas; no se documenta analisis de sesgos.
- Artefacto de investigacion con 0 descargas y 0 likes; sin pipeline declarado ni model card completa (faltan licencia, idiomas y detalles de uso).
- El repositorio de 27,5 GB incluye artefactos de entrenamiento que no son necesarios para inferencia; conviene descargar solo los safetensors del modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/Mye0n9/DFlash-SR-b7-ep3
- Modelo base: https://huggingface.co/deepseek-ai/dflash_qwen3_8b_block7
- Variante relacionada: https://huggingface.co/Mye0n9/DFlash-PM-anneal-b7-ep3
- Paper DFlash: Block Diffusion for Flash Speculative Decoding (enlace de busqueda web, URL ofuscada no resoluble)
- Hilo en r/LocalLLaMA sobre DFlash (enlace de busqueda web, URL ofuscada no resoluble)
