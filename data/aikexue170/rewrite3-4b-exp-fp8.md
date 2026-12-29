# aikexue170/rewrite3-4b-exp-fp8

## Resumen

rewrite3-exp-4B es un modelo de lenguaje especializado en reescritura de texto generado por IA (AIGC) para que suene mas humano, desarrollado por el usuario aikexue170 (serie rewrite de bei-leng). Su tarea concreta es recibir texto de novela web con marcas de puntuacion por frase y reescribirlo eliminando los patrones tipicos de escritura automatica (estructuras repetitivas, relleno explicativo, exceso de paralelismos y emotividad forzada), manteniendo el significado original.

El modelo se basa en Qwen3.5-4B, afinado mediante LoRA SFT y fusionado posteriormente, con un total de 4.659.865.088 parametros. Su innovacion principal es un razonamiento interno (cadena de pensamiento o CoT) entrenado, no anadido por prompt: antes de reescribir, analiza frase por frase que patrones detecta, que puntuacion de "calidad AIGC" tiene cada una y como piensa corregirla. Esta version concreta es una cuantizacion FP8 W8A8 generada con ModelOpt, en un unico archivo safetensors de 5,8 GB, e incluye un cabezal MTP (multi-token prediction) para decodificacion especulativa.

Es relevante ahora porque aborda un problema creciente en la industria editorial de novela web: la saturacion de textos generados o reescritos por IA con un estilo reconociblemente artificial. El modelo actua como primera pasada de edicion, reduciendo el trabajo manual del autor. Esta version es experimental ("exp"), pensada como archivo previo a la version formal de rewrite3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B, con LoRA SFT fusionado y cabezal MTP para decodificacion especulativa |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | FP8 W8A8 (ModelOpt); el cabezal MTP se mantiene en bf16 |
| Idiomas soportados | No disponible (el entrenamiento se describe con textos en chino) |
| Licencia | No disponible explicitamente; el autor indica que los pesos siguen la licencia de la base Qwen3.5 |
| Formato de pesos | safetensors (un unico archivo, repo de 5,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como base y se afina con LoRA SFT que posteriormente se fusiona en los pesos. Se anade un cabezal MTP entrenado por separado para decodificacion especulativa, con metricas de aceptacion reportadas por el autor: teacher-forced top1 del 72,8 % y accept_proxy del 83,7 %. Este cabezal no se cuantiza (permanece en bf16, excluido en la configuracion de ignore de ModelOpt), por lo que la aceleracion sigue disponible tras la cuantizacion FP8.

El entrenamiento se construyo a partir de 20.000 textos originales de novela web humana de buena calidad, de dominios tanto convencionales como marginales. A partir de ellos se identificaron mas de 100 patrones de "estilo AIGC" (estructura de frase, ritmo, tono, imagenes, transiciones, explicaciones excesivas) y se generaron muestras "degradadas" emparejadas usando un modelo generador (deepseek v4.1 flash 1017). Cada frase degradada recibio una puntuacion de probabilidad de "ser AIGC" mediante un modelo profesor jevnovel3 27B. Finalmente, un modelo (gemini 4 argon) construyo la cadena de analisis que conecta texto degradado, tipo de patron, puntuacion jevnovel y version humana, generando las cadenas de pensamiento usadas para entrenar el CoT del modelo. El objetivo de esta version experimental es la "version abreviada": comprimir el texto a un factor entre 0,4 y 1,0 respecto al original, con mediana en torno a 0,7.

## Capacidades

- Reescritura de texto en chino orientada a eliminar patrones de escritura AIGC en novelas web.
- Razonamiento interno (CoT) entrenado que analiza cada frase antes de reescribir, indicando patron detectado, gravedad y plan de correccion.
- Uso de puntuaciones por frase (formato 【0.04】 o 【NA】) para decidir la intensidad de la reescritura.
- Generacion de texto con salida separada en dos bloques: analisis y texto reescrito, delimitados por la etiqueta think.
- Capacidad de procesar textos largos directamente (varios miles de caracteres) sin troceado previo, gracias al CoT.
- Decodificacion especulativa mediante cabezal MTP integrado, con aceleracion en GPUs de gama baja.
- Soporte multilingue: no disponible (el entrenamiento y los ejemplos son en chino).
- Tool calling / function calling: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Edicion previa de novelas web generadas por IA: el autor introduce el capitulo con puntuaciones jevnovel por frase y el modelo devuelve una version reescrita con estilo mas humano, reduciendo el trabajo de correccion manual.
- Integracion con el backend de reescritura bei-leng/rewrite: el modelo sirve como motor de un servicio con localizacion automatica del cuerpo del texto, puntuacion por frases y exposicion de una API de reescritura.
- Uso en SillyTavern (plataforma de rol conversacional): el backend permite conectar el modelo para reescribir respuestas de personajes y reducir el estilo AIGC en interacciones largas.
- Filtrado y mejora de textos en pipelines editoriales: el modelo puede colocarse como paso intermedio antes de la revision humana, marcando y corrigiendo frases con alta probabilidad de ser AIGC.
- Experimentacion en investigacion sobre deteccion y mitigacion de estilo AIGC: el modelo combina puntuaciones jevnovel con CoT, lo que permite estudiar como el razonamiento explicito mejora la reescritura.
- Procesamiento por lotes en servidor con vLLM: gracias a la cuantizacion FP8 y al MTP, se puede desplegar en un servidor con GPU de gama media para reescribir volumenes grandes de texto.
- Comparacion de versiones (rewrite2 vs rewrite3-exp): util como referencia para evaluar mejoras en longitud de contexto y generalizacion sin troceado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas del cabezal MTP para decodificacion especulativa:

| Metrica | Valor |
|---|---|
| Teacher-forced top1 (MTP) | 72,8 % |
| accept_proxy (MTP) | 83,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8 W8A8, el archivo de pesos ocupa 5,8 GB; con cache KV para 32.768 tokens y overhead de vLLM, se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion; RTX 4090 (24 GB) como opcion consumer de alto rendimiento.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con margen; en GPUs de 16 GB puede requerir reducir la longitud de contexto o usar cuantizacion adicional.
- Opciones de despliegue: vLLM >= 0.28 (con soporte de MTP para Qwen3.5), configurado con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'` y `--max-model-len 32768`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible, aunque el autor indica que la decodificacion especulativa con MTP acelera la inferencia en GPUs de gama baja.
- Parametros de muestreo recomendados: temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144 (el CoT suele consumir 3.000-4.000 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4,66 B | 32.768 | Reescritura AIGC con CoT y FP8 | No disponible (hereda Qwen3.5) | Hugging Face (FP8 safetensors) |
| rewrite2-4b | No disponible | No disponible | Reescritura AIGC sin CoT | No disponible | Hugging Face (GGUF) |
| Qwen3.5-4B (base) | ~4 B | No disponible | Modelo generalista | Licencia Qwen3.5 | Hugging Face |

La comparativa con modelos de proposito general no es directa porque rewrite3-exp-4B esta especializado en una tarea muy concreta (reescritura de novela web en chino). Frente a rewrite2-4b, la principal mejora es la inclusion del CoT entrenado, que permite procesar textos largos sin troceado previo y decidir la intensidad de la reescritura a partir de puntuaciones por frase.

## Limitaciones y advertencias

- Version experimental ("exp") sin mantenimiento futuro: el autor recomienda usar la version formal de rewrite3 cuando este disponible.
- La tarea definida obliga a que la salida sea mas corta que la entrada (factor 0,4-1,0, mediana 0,7); no es posible conservar la longitud original en esta version.
- Entrenado y documentado en chino; el rendimiento en otros idiomas no esta acreditado.
- Requiere puntuaciones jevnovel por frase para funcionar de forma optima; con todas las frases marcadas como 【NA】 la reescritura es menos agresiva.
- El CoT consume entre 3.000 y 4.000 tokens, por lo que un max_tokens bajo puede devolver solo analisis sin texto reescrito.
- La licencia no esta indicada de forma explicita en la model card; el autor remite a la licencia de la base Qwen3.5, lo que exige verificar las condiciones antes de uso comercial.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; en reescritura, el riesgo principal es alterar el significado original.
- No se documentan sesgos conocidos, pero el entrenamiento con novelas web chinas puede reflejar sesgos de ese corpus.
- No se documenta soporte para tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-fp8
- Backend de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Modelo de puntuacion jevnovel 0.8B (FP8): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Version anterior rewrite2-4b (GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
