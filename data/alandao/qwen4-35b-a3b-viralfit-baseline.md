# alandao/qwen4-35b-a3b-viralfit-baseline

## Resumen

Opal-nano es un modelo de generacion de texto ajustado por Signalpost sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a la redaccion de publicaciones sociales en vietnamita con la voz de un creador de contenido. Su proposito es producir borradores que obtengan una puntuacion alta en ViralFit, una metrica propia de Signalpost (percentil 0-100, agnostica al tema) que estima la idoneidad de un texto para su distribucion en redes sociales.

El modelo se distribuye en safetensors en precision bf16 (33 ficheros, 1102 tensores, unos 111 GB) junto con una cuantizacion GGUF Q4_K_M de 35,5 GB y un adaptador LoRA para ejecutarse sobre el GGUF del modelo base. Esta version es solo texto: no incluye la torre de vision ni la cabeza MTP del repositorio base.

Su relevancia practica es acotada pero demostrable: en una evaluacion propia sobre 60 briefs retenidos, el 90,0% de los posts generados alcanzo una puntuacion ViralFit de 75 o superior, frente al 86,7% del Qwen4-35B-A3B sin ajustar, con ajustes de decodificacion identicos (temperature=0.7, top_p=0.9, max_new_tokens=380). La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo MoE, clase `Qwen4ExpForCausalLM` (según el repositorio) |
| Parametros totales | No disponible de forma verificada. El nombre del modelo indica 35B totales y el recuento de parametros del Hub no esta verificado; no se debe inferir el tamano de los pesos a partir de el |
| Parametros activos | No disponible de forma verificada. El nombre indica A3B (en torno a 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de Unsloth usa max_seq_length=2048) |
| Tipos de cuantizacion | bf16 (safetensors) y GGUF Q4_K_M; el adaptador LoRA se referencia tambien con UD-Q4_K_XL |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y adaptador LoRA |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) implementado en la clase `Qwen4ExpForCausalLM`, con 1102 tensores en el checkpoint bf16. El repositorio incluye configuracion y tokenizador solo de texto (`config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `generation_config.json`) y excluye explicitamente la torre de vision y la cabeza MTP del repositorio original.

El ajuste se denomina "viralfit" y consiste en una adaptacion de estilo y dominio a las publicaciones de un canal de Facebook tecnologico en vietnamita (el canal de Alan Dao), distribuida tambien como adaptador LoRA sobre el GGUF del base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion reportada se realizo con un prompt de sistema fijo y con las etiquetas think desactivadas en la plantilla de chat (`enable_thinking=False`).

## Capacidades

- Generacion de texto en vietnamita con estilo de creador de contenido (tono conversacional, orientado a Facebook).
- Redaccion de publicaciones sociales completas a partir de un brief, devolviendo unicamente el cuerpo del post.
- Optimizacion implicita hacia la metrica ViralFit de Signalpost (percentil de idoneidad para distribucion social).
- Soporte de plantilla de chat y de modo sin razonamiento explicito mediante `enable_thinking=False`.
- Ejecucion mediante transformers, llama.cpp (GGUF Q4_K_M) y Unsloth con adaptador LoRA sobre GGUF empaquetado.
- Capacidades de razonamiento, codigo, matematicas, vision, audio y tool calling: no documentadas en la informacion proporcionada.

## Casos de uso

- Redaccion de posts para canales de Facebook en vietnamita: el modelo recibe un brief y genera el cuerpo del post con la voz del canal, evitando explicaciones meta o titulos de instruccion.
- Gestion de calendarios editoriales: a partir de varios briefs por lotes, se generan borradores que se puntuan con ViralFit antes de publicar y se descartan los que no superen el umbral deseado.
- Adaptacion de contenido para creadores independientes: el adaptador LoRA permite aplicar el estilo sobre el base GGUF en una GPU de consumo reduciendo los pesos del adaptador.
- Prototipado asistido en local: la cuantizacion Q4_K_M (35,5 GB) permite ejecutar el modelo con llama.cpp en estaciones con una GPU de gama alta sin depender de API externas.
- Filtrado previo de temas: la puntuacion ViralFit a lo largo de 60 briefs retenidos sirve como referencia para comparar versiones del modelo o ajustes de decodificacion (temperature, top_p) antes de fijar una configuracion.
- Integracion en estudios sociales con BYOK: Signalpost describe un flujo donde el usuario aporta su propia clave de API y no paga margen por tokens, con el modelo como generador de borradores y ViralFit como evaluador.
- Investigacion sobre ajuste por estilo en modelos MoE: el repositorio publica tanto los pesos bf16 como el adaptador y la comparativa frente al base con los mismos ajustes de decodificacion, lo que facilita reproducir el experimento.

## Benchmarks y rendimiento

| Modelo | Posts con puntuacion ViralFit >= 75 |
|---|---:|
| Qwen4-35B-A3B (base) | 86,7% |
| Signalpost Opal-nano | 90,0% |

Evaluacion sobre 60 briefs retenidos, con ajustes de decodificacion identicos en ambos modelos: `temperature=0.7`, `top_p=0.9`, `max_new_tokens=380`. Metricas MMLU son no disponibles.

## Requisitos de hardware

- Pesos bf16: 1102 tensores, aproximadamente 111 GB en disco; el repositorio completo ocupa 150,3 GB. El recuento de parametros del Hub no esta verificado y no se debe usar para inferir el tamano de los pesos ni la VRAM.
- Cuantizacion GGUF Q4_K_M: 35,5 GB en disco, ejecutable con llama.cpp (`llama-cli -m Qwen4-35B-A3B-GGUF.Q4_K_M.gguf`).
- Adaptador LoRA sobre base GGUF: el ejemplo de Unsloth usa `gguf_packed=True`, `offload_layers=20` y `max_seq_length=2048`, lo que indica que requiere descarga parcial de capas a memoria del sistema en configuraciones de VRAM limitada.
- Si cabe en GPU de consumo: no disponible de forma verificada; con 35,5 GB en Q4_K_M y offload de capas segun el ejemplo de Unsloth, el despliegue en una unica GPU de consumo no esta confirmado en la informacion disponible.
- Opciones de despliegue documentadas: transformers, llama.cpp y Unsloth.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ViralFit >= 75 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signalpost Opal-nano | MoE 35B totales (segun nombre; no verificado) | no disponible | 90,0% | Apache 2.0 | Hugging Face (alandao/qwen4-35b-a3b-viralfit-baseline) |
| Qwen4-35B-A3B (base) | MoE 35B totales (segun nombre; no verificado) | no disponible | 86,7% | Apache 2.0 (segun el enlace del repositorio base) | Hugging Face (Qwen/Qwen4-35B-A3B) |

Alternativas especificas para redaccion social en vietnamita con puntuacion ViralFit: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede mezclar caracteres chinos en texto vietnamita; el autor recomienda anadir al prompt de sistema `"Chỉ viết hoàn toàn bằng tiếng Việt; tuyệt đối không dùng chữ Hán (Trung/Nhật/Hàn)."`.
- ViralFit favorece publicaciones mas desarrolladas; conviene revisar la longitud frente al estilo habitual del canal.
- La evaluacion se basa en 60 briefs retenidos y en una metrica propia de Signalpost (percentil 0-100), no en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no permite comparacion directa con otros modelos.
- El modelo esta ajustado a un unico dominio (canal de tecnologia en vietnamita) y a un unico idioma; el rendimiento fuera de ese registro no esta documentado.
- Version solo texto: no incluye torre de vision ni cabeza MTP del modelo base.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, si bien aplica a cualquier modelo de generacion de texto sin verificado factual.
- Licencia Apache 2.0: permite uso comercial, siempre que se respeten las condiciones de atribucion y avisos de la licencia.
- Para produccion: existe un aviso del Hub de que el recuento de parametros no esta verificado; cualquier planificacion de VRAM debe basarse en el tamano de los ficheros de pesos, no en esa cifra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alandao/qwen4-35b-a3b-viralfit-baseline
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Signalpost: https://signalpost.fyi
- Demo en vivo de ViralFit: https://signalpost.fyi/live-demo
- Guia de uso: https://signalpost.fyi/how-to-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
