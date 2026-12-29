# frank8465/Agent-Venus-125BA6B-radiance2-progressive

## Resumen

Agent-Venus-125BA6B-radiance2-progressive es una cuantizacion progresiva de expertos enrutados del modelo multimodal `inclusionAI/Agent-Venus-125BA6B`, publicada por el usuario `frank8465` el 25 de diciembre de 2026. Se trata de un modelo MoE (mixture of experts) que consume imagenes y texto y genera texto, cuantizado con GPTQ y trellis computado para reducir el checkpoint BF16 original (335,28 GiB) a 180,96 GiB en disco.

El modelo relevante ahora porque reduce la huella de memoria del checkpoint original sin degradar de forma apreciable la fidelidad: la medicion de KL sobre un corpus completo arroja una media de 0,011025 y una tasa de acuerdo top-1 del 97,689 %. Ademas, esta optimizado para hardware AMD (Radeon AI PRO R9700, `gfx1201`) con el motor `radiance`, lo que cubre un nicho poco atendido dentro del ecosistema de IA abierta.

La pega principal es el formato: el contenedor `.rad` solo carga en el motor `radiance`, no en GGUF ni safetensors, lo que limita su uso fuera del ecosistema de ese motor y de configuraciones ROCm/AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (49 capas MoE: 48 de tronco + MTP), con tabla PLE n-gram y capacitad multimodal texto-imagen |
| Parametros totales | no disponible (checkpoint BF16 de 335,28 GiB; 51.489 tensores en el contenedor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (las pruebas de servicio usan slots de 262.144 tokens) |
| Tipos de cuantizacion | Progresiva: 8 expertos BF16 protegidos/layer, 24 IQ8R (int8 rotado), 96 IQ6R, 128 IQ5R, 256 IQ4R por layer; resto de tensores en BF16; `mtp.draft_head.weight` en 2 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | qwen-community-1.0 (`license: other` en tags) |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Agent-Venus-125BA6B`, una arquitectura MoE multimodal con 49 capas de expertos enrutados (48 de tronco mas una MTP), 512 expertos por capa y una tabla PLE n-gram (`blk.1.ple_ngram.weight`, BF16 de 320001536×160, 95,37 GiB). Esta publicacion no ha sido entrenada de nuevo: es una cuantizacion post-entrenamiento con GPTQ de los expertos enrutados, manteniendo en BF16 todos los demas tensores, incluida la tabla PLE.

La cuantizacion usa una escalera progresiva por capa: los 8 expertos mas activos por routing de decode quedan en BF16 (392 expertos protegidos en total), seguidos de 24 expertos en IQ8R (int8 rotado con `fwht128`), 96 en IQ6R, 128 en IQ5R y 256 en IQ4R (trellis computado con `tcq=16`, `tcq_code=mad`, `block=1x`, `scale=f32`, `transform=fwht128`). La calibracion se realizo con una grabacion propia de 2,5 M de tokens (24.768 ficheros, 42,94 GB, 2× R9700, TP=2) y un ranking de estadisticas de decode de 346.080 selecciones. Se cocino con radiance 2.12.0 + PR #1564 y se verifico en servicio con radiance 2.13.0.

## Capacidades

- Generacion de texto multimodal (pipeline `image-text-to-text`): consume imagenes y texto.
- Razonamiento y chat multi-turno (se realizaron sondas de chat, tool y contexto largo en el servicio).
- Soporte de tool calling segun las pruebas de servicio documentadas.
- Modo especulativo MTP-5 verificado en el servicio.
- Concurrencia: 8 slots de 262.144 tokens con KV i8 en residente.
- Solo ingles; no se declaran otras lenguas.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa imagenes de tickets, capturas o productos junto con texto, y los slots de 262.144 tokens permiten mantener conversaciones largas con historial extenso en un unico servidor.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de planos, diagramas o capturas de pantalla combinada con preguntas en texto, gracias al pipeline image-text-to-text.
- Automatizacion de agentes con tool calling: el soporte de tool calling y la ventana de 262.144 tokens permiten cadenas multi-paso con varias llamadas a herramientas y contexto acumulado.
- Servicio de inferencia sobre hardware AMD: al estar cocinado para `gfx1201` (2× Radeon AI PRO R9700) y TP=2, encaja en despliegues sin GPUs NVIDIA, un nicho con pocas alternativas cuantizadas.
- Generacion especulativa de alta concurrencia: MTP-5 con KV en int8 y 8 slots residentes permite servir peticiones concurrentes sin streaming de KV.
- Evaluacion de modelos MoE cuantizados: la publicacion incluye recetas, censo de artefactos y economia de KL, lo que la convierte en referencia reproducible para comparar estrategias de cuantizacion de expertos enrutados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si proporciona metricas de fidelidad frente al checkpoint BF16:

| Metrica | Corpus completo | Subconjunto abreviado |
|---|---|---|
| Posiciones medidas | 95.724 (394 documentos, 1.796.070 tokens) | 10.194 (42 documentos, 191.920 tokens) |
| KL media | 0,011025 | 0,007953 |
| KL mediana | 0,000048 | 0,000029 |
| KL p90 | 0,024098 | no disponible |
| KL p95 | 0,049895 | no disponible |
| KL p99 | 0,166382 | 0,12680 |
| KL p99.9 | 0,713421 | 0,4491 |
| KL max | 15,741850 | 2,8885 |
| Acuerdo top-1 | 97,689 % | 98,411 % |
| Ratio PPL | 1,0013 (1,9075 vs 1,9050) | 1,0002 (1,7036 vs 1,7033) |

## Requisitos de hardware

- Huella en disco: 180,96 GiB para el `.rad` completo (la tabla PLE, 95,37 GiB, va dentro del fichero).
- Huella en memoria/VRAM con `ngram-placement: disk`: 85,59 GiB para pesos no PLE, mas KV cache y buffers de trabajo. Con `ngram-placement: ram`: sumar 95,37 GiB de tabla en RAM fijada.
- No cabe en GPU de consumo (24 GB) con la configuracion documentada; requiere un sistema multi-GPU como el de referencia (2× Radeon AI PRO R9700 con TP=2).
- GPUs recomendadas por el autor: AMD Radeon AI PRO R9700 (`gfx1201`). No se documentan requisitos en NVIDIA ni en A100/H100.
- Motor de despliegue: exclusivamente `radiance` (2.13.0 verificado en arranque, con la receta de 2.12.0 + PR #1564). No compatible con vLLM, llama.cpp, Ollama, TGI ni GGUF/safetensors.
- Latencia y throughput: no disponibles; la model card solo confirma 8 slots de 262.144 tokens con KV i8 en residente y MTP-5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B (BF16) | no disponible (335,28 GiB) | no disponible | safetensors | qwen-community-1.0 | amplia (motores convencionales) |
| Agent-Venus-125BA6B-radiance2-progressive | no disponible (180,96 GiB) | no disponible (slots de 262.144) | `.rad` | qwen-community-1.0 | solo radiance en AMD `gfx1201` |

No se dispone de datos sobre otras cuantizaciones del modelo base (GGUF, AWQ, GPTQ estandar) ni de modelos comparables de la misma categoria en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- Formato propietario: el `.rad` solo carga en el motor `radiance`; cualquier pipeline basado en GGUF, safetensors, vLLM o llama.cpp no puede usarlo.
- Dependencia de hardware: cocinado y verificado en AMD Radeon AI PRO R9700 (`gfx1201`) con ROCm; no hay validacion publicada en NVIDIA.
- Lengua: solo ingles declarado; el uso en castellano no esta verificado.
- Riesgo de alucinacion: inherente al modelo base multimodal; no se reportan evaluaciones de factibilidad en la model card.
- Cola de error de la cuantizacion: KL maxima de 15,741850 y p99.99 de 3,174653 en el corpus completo implican posiciones concretas con alta divergencia respecto al BF16; conviene monitorizar en produccion.
- Licencia: `qwen-community-1.0` (etiquetada como `other`), con enlace a los terminos del modelo base; revisar condiciones antes de uso comercial.
- La tabla PLE n-gram es de 95,37 GiB y domina la huella; con `ngram-placement: disk` la latencia puede depender del almacenamiento.
- Sin benchmarks de tareas publicados: no hay evidencia en la model card de calidad en tareas especificas del modelo base tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Agent-Venus-125BA6B-radiance2-progressive
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- Receta de cuantizacion (referenciada): `scripts/agent-venus-125ba6b-progressive-rad.recipe` (en el repositorio del modelo)
- Censo de artefactos (referenciado): `artifacts/rad-info.txt` (en el repositorio del modelo)
- Informe de KL completo (referenciado): `artifacts/kld-progressive-100k-v2.json` (en el repositorio del modelo)
