# Mye0n9/DFlash-SR-b21-ep3

## Resumen
DFlash-SR-b21-ep3 es un modelo borrador (draft model) para decodificacion especulativa que se usa junto a Qwen/Qwen3-8B como modelo objetivo. Lo publica el usuario Mye0n9 en Hugging Face y procede del estudio LongDSpec sobre drafters de denoising multi-paso; concretamente, es un ajuste fino de deepseek-ai/dflash_qwen3_8b_block7, un drafter de tipo diffusion-drafter ya existente. Resuelve el cuello de botella de la generacion autoregresiva en inferencia de Qwen3-8B: en vez de proponer un unico token por paso, el draft model propone bloques de tokens que el modelo objetivo verifica en una sola pasada, reduciendo el coste por token generado siempre que la tasa de aceptacion sea alta.

El modelo no es un LLM autonomo: no responde instrucciones por si mismo y no debe utilizarse sin el modelo objetivo. Su relevancia actual es practica: permite acelerar el serving de Qwen3-8B en entornos con GPU amplia (fue entrenado en una RTX PRO 6000) sin cambiar el modelo base. Tiene 2.293.286.144 parametros en pesos completos, se distribuye en safetensors y ocupa 27,5 GB en el repositorio. La longitud de contexto nominal y los idiomas no estan declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion drafter multi-paso de bloques (familia DFlash/Qwen3DSpark), condicionado por hidden states de 5 capas del modelo objetivo; no disponible el detalle de capas por el autor |
| Parametros totales | 2.293.286.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/dflash_qwen3_8b_block7 |
| Modelo objetivo | Qwen/Qwen3-8B |
| Clase de carga | Qwen3DSparkModel.from_pretrained (DeepSpec) |

## Arquitectura y entrenamiento
Se trata de un drafter de tipo diffusion con denoising multi-paso que genera bloques de tokens en paralelo y los refina iterativamente. La configuracion de entrenamiento indica block_size = 21, gamma = 12.0, self_share = 0.8, self_kmax = 4 con regla de seleccion "conf", p_full = 1.0 con decaimiento a p_full_end = 0.25, y una ponderacion de tokens incorrectos de 2.0 (wrong_weight). Recibe como entrada los hidden states de 5 capas de Qwen/Qwen3-8B, de modo que el drafter esta condicionado por la representacion interna del modelo objetivo. La publicacion lo describe como sustituto directo ("drop-in replacement") del drafter DFlash publicado.

El entrenamiento se hizo durante 3 epocas y 18.567 pasos en una unica RTX PRO 6000, con lr 0.0001, warmup 0.04, acumulacion 16, micro_batch 1, max_batch_tokens 16384 y max_length 4096. Los prompts provienen de mlabonne/open-perfectblend, con conversaciones iniciadas por el usuario, deduplicadas y descontaminadas por 8-gramas contra MT-Bench, GSM8K, HumanEval, MATH-500 y MBPP; las respuestas se regeneraron con Qwen3-8B en modo non-thinking (temperature 0.7, top-p 0.8, top-k 20, maximo 4096 tokens). No se documenta RLHF ni DPO, ya que el objetivo del ajuste es estadistico (maximizar la longitud aceptada por bloque), no de preferencias.

## Capacidades
- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen/Qwen3-8B, con bloques de hasta 21 posiciones.
- Denoising multi-paso con mascaras parciales y regimen "self" de bloques (self_share, self_kmax) para recuperar predicciones erroneas dentro del propio bloque.
- Compatibilidad directa con la API Qwen3DSparkModel de DeepSpec, sin cambios en el bucle de verificacion.
- Verificacion delegada al modelo objetivo: el drafter no emite texto final por si mismo.
- No dispone de tool calling, capacidades de agente, vision ni audio por si mismo; dependen por completo del modelo objetivo.
- Capacidad multilingue: no disponible de forma especifica; hereda lo que haya absorbido del corpus de prompts y de las respuestas de Qwen3-8B, pero el autor no declara idiomas.

## Casos de uso
- Serving de Qwen3-8B con baja latencia: desplegar el modelo objetivo en vLLM o SGLang con decodificacion especulativa y este drafter como propuesta; el bloque de 21 tokens permite verificar varias posiciones por pasada del modelo objetivo.
- Inferencia batch en GPU de datacenter: en peticiones de generacion larga (hasta 4096 tokens de longitud de entrenamiento), la reduccion de pasos del modelo objetivo baja el coste por token de salida.
- Evaluacion de drafters en investigacion: el modelo sirve como punto de comparacion reproducible en estudios sobre denoising multi-paso y politicas de aceptacion.
- Ajuste fino de drafters especificos de dominio: el autor documenta la receta completa, por lo que se puede replicar sobre otros corpus y otros objetivos Qwen3.
- Despliegue en entornos con VRAM abundante pero throughput limitado por memoria de ancho de banda: el ahorro viene de reducir lecturas de pesos del modelo objetivo por token generado.
- Pruebas de integracion de DeepSpec: validar el pipeline Qwen3DSparkModel + Qwen3-8B antes de adoptar drafters propios en produccion.
- No es adecuado para: generar texto directamente sin modelo objetivo, ni para dispositivos con VRAM ajustada, dado el tamano de 2.29 mil millones de parametros del borrador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo documenta metricas internas de entrenamiento y validacion por pasos: en el paso 3400, la longitud media greedy aceptada por bloque con mascara completa es 6.3126 (frente a 4.1559 en el paso 0), la cross-entropy de validacion es 2.0954 y la tasa de "keep" del regimen self es 0.9555. La serie de pasos esta truncada en el README (se interrumpe en el paso 3600), por lo que no hay datos finales verificables del checkpoint publicado.

| Metrica (validacion, mascara completa) | Paso 0 | Paso 3400 |
|---|---|---|
| accept_len (greedy, por bloque) | 4.1559 | 6.3126 |
| cross-entropy (full_mask_ce) | 3.5824 | 2.0954 |
| self_keep_rate | 0.7147 | 0.9555 |
| self_fix_rate | 0.0708 | 0.0774 |

## Requisitos de hardware
- VRAM estimada para el drafter: no disponible en la model card; con 2.29 mil millones de parametros en precision completa (aproximadamente 15 GB en bf16/fp16 para los pesos) y 27,5 GB de repositorio, se necesita una GPU de alta capacidad. La cuantizacion no esta documentada, por lo que no se pueden dar cifras exactas en 4 u 8 bits.
- GPU recomendadas: RTX PRO 6000 o superior (GPU usada para el entrenamiento); para inferencia conjunta con Qwen3-8B, A100 80 GB, H100 o GPUs con 40-80 GB, sumando el modelo objetivo y el drafter.
- GPU de consumo: improbable que quepa en RTX 4090 (24 GB) junto con Qwen3-8B en 16 bits; no disponible ninguna medicion que lo confirme.
- Opciones de despliegue: integracion con DeepSpec mediante Qwen3DSparkModel.from_pretrained; no se documenta compatibilidad con llama.cpp, Ollama, TGI ni vLLM en la informacion disponible. Al ser un drafter, no es desplegable de forma autonoma.
- Latencia y throughput: no disponibles; solo se indica la longitud media aceptada por bloque (6,31 tokens en el paso 3400), que es un proxy teorico del factor de aceleracion, no una medicion de aceleracion real.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash-SR-b21-ep3 | Drafter diffusion multi-paso para Qwen3-8B | 2.293.286.144 | no disponible | accept_len 6,31 por bloque (val. interna, paso 3400) | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/dflash_qwen3_8b_block7 | Drafter base del que procede | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-8B | LLM objetivo (no es un drafter) | aproximadamente 8 mil millones | no disponible | no disponible | no disponible | Hugging Face |
| Otros drafters especulativos para Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo generativo autonomo: sin Qwen/Qwen3-8B y el pipeline de DeepSpec no produce texto util.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe consultarse al autor antes de produccion.
- Repositorio con 0 descargas y 0 me gusta, creado el 20 de diciembre de 2026: no hay evidencia de uso en la comunidad ni validacion independiente.
- El modelo es un ajuste de 3 epocas y 18.567 pasos; la tabla de entrenamiento del README esta truncada, por lo que no puede confirmarse el estado final del checkpoint publicado.
- Contexto de entrenamiento limitado a 4096 tokens: el comportamiento del drafter por encima de esa longitud no esta validado.
- Riesgo de alucinacion: el drafter puede proponer tokens incorrectos, pero la verificacion del modelo objetivo los descarta; el riesgo real es de rendimiento (baja tasa de aceptacion), no de calidad del texto final.
- Sesgos: hereda la distribucion de open-perfectblend y de las respuestas de Qwen3-8B; no se documenta ningun analisis de sesgos.
- El regimen de bloques con mascara parcial (self_share, self_kmax) puede degradar la aceptacion si las condiciones de inferencia no coinciden con la mezcla de entrenamiento (p_full, p_full_end).
- No hay informacion sobre cuantizacion, por lo que el despliegue en memoria reducida requerira trabajo adicional no documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mye0n9/DFlash-SR-b21-ep3
- Modelo base: https://huggingface.co/deepseek-ai/dflash_qwen3_8b_block7
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de prompts: mlabonne/open-perfectblend (referenciado en la model card, sin URL directa)
- Estudio LongDSpec (drafters de denoising multi-paso): referenciado en la model card sin URL
- DeepSpec (clase Qwen3DSparkModel): referenciado en la model card sin URL
