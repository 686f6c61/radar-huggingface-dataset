# jjjjjkkkkkk/QD3-Flash-9b

## Resumen

QD3-Flash-9b es un lanzamiento del autor jjjjjkkkkkk construido sobre el modelo base `vllm-sr/d3-flash`, al que se anade un adaptador LoRA (rango 16, alpha 32) y una cabeza de puntuacion D3 entrenada de forma separada. Se publica como repositorio PEFT de aproximadamente 0,2 GB y corresponde al checkpoint `checkpoint-6224` del entrenamiento.

El modelo esta orientado a tareas de vision y evaluacion tipo Decision Index: procesa imagenes (hasta 1.638.400 pixeles por imagen y hasta 4 imagenes por peticion) junto con prompts de hasta 32.768 tokens. Su relevancia practica reside en que el autor ha publicado una evaluacion oficial reproducible sobre 12.210 peticiones, ejecutada en 8 GPU NVIDIA RTX PRO 5000 de 72 GB (Blackwell), obteniendo un indice publico de 76,28764354026065 sin filas faltantes.

El modelo esta etiquetado como multimodal (`vision`), con soporte para ingles y chino, y se distribuye exclusivamente como adaptador y artefactos de inferencia: no incluye estados de entrenamiento, optimizador ni datasets. La licencia no se declara explicitamente para el candidato; las licencias del modelo base y del toolkit se incluyen como archivos adjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `vllm-sr/d3-flash` con adaptador LoRA (rango 16, alpha 32) y cabeza de puntuacion D3 entrenada por separado; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el nombre sugiere 9b, cifra no confirmada en la model card) |
| Parametros activos | No disponible (MoE no confirmado) |
| Longitud de contexto | 32.768 tokens por peticion (limite declarado); hasta 4 imagenes por peticion |
| Tipos de cuantizacion | Inferencia en BF16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | No disponible para el candidato; se incluyen `LICENSE.base` y `NOTICE.base` del modelo base y las licencias de Swift y Decision Index en `vendor/` |
| Formato de pesos | PEFT + safetensors (adaptador), con cabeza de puntuacion entrenada y motores de inferencia incluidos |

## Arquitectura y entrenamiento

QD3-Flash-9b parte del checkpoint `vllm-sr/d3-flash` (revision `67e03e1bc157961c582ee7c6a35d9b15fada3dec`) y publica unicamente los artefactos inferencia: adaptador LoRA de rango 16 y alpha 32, cabeza de puntuacion D3 entrenada separadamente y los motores de inferencia necesarios. El paquete incluye el toolkit de inferencia (solo inferencia) de Swift y el toolkit oficial Decision Index, con commit `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d`.

No se detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO. El modelo funciona con el prompt nativo D3 y la cabeza de scoring D3, resolucion nativa de hasta 1.638.400 pixeles por imagen y un presupuesto efectivo medido de 3.200 tokens por imagen (`rows_with_image_tokens: 12210`). El estado de entrenamiento, el estado del optimizador, los datasets y los plugins de entrenamiento se han omitido deliberadamente del repositorio. El manifiesto `release-manifest.json` fija las revisiones del base y del toolkit, y `vendor-manifest.json` lista los hashes del codigo de inferencia.

## Capacidades

- Evaluacion visual de imagenes mediante prompt nativo D3 y cabeza de scoring D3.
- Procesamiento de hasta 4 imagenes por peticion con resolucion nativa de hasta 1.638.400 pixeles y 3.200 tokens de imagen.
- Puntuacion/ranking de decisiones conforme al indice Decision Index (indice publico verificado de 76,28764354026065).
- Conversaciones de hasta 32.768 tokens de contexto por peticion.
- Soporte de ingles y chino.
- Inferencia en BF16 con atencion SDPA.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, generacion de codigo, matematicas ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion automatizada de decisiones visuales: el modelo aplica la cabeza D3 para puntuar opciones sobre imagenes con el prompt nativo, util para pipelines de evaluacion reproducibles con scoring estandarizado (el autor demuestra 12.210 peticiones con `missing_rows=0` y todas las respuestas en estado `ok`).
- Clasificacion y filtrado de imagenes a escala: con hasta 4 imagenes por peticion y 32.768 tokens de contexto, puede procesar lotes de imagenes para cribado de contenido en ingles y chino.
- Auditoria de resultados de modelos: el indice Decision Index permite comparar versiones de un mismo modelo (el autor reporta diferencias entre la ejecucion Swift historica de 76,24149985925978 y la nueva de 76,28764354026065, con 245 elecciones distintas).
- Validacion de pipelines de vision en investigacion: los manifiestos de hashes y las definiciones D3 permiten reproducir la evaluacion oficial en una sola GPU siguiendo `REPRODUCE.md`.
- Servicio de inferencia de baja latencia: con una latencia media medida de 271,58 ms y mediana de 187,90 ms por peticion en RTX PRO 5000, es apto para servicios de evaluacion visual con requisitos de subsegundo.
- Control de calidad de modelos candidatos: la cabeza de scoring y el indice publico sirven como vara de medir para comparar checkpoints o adaptadores LoRA nuevos frente al resultado de referencia.
- Procesamiento de documentos o interfaces en chino e ingles: la combinacion de vision y contexto de 32.768 tokens permite analizar capturas o paginas con texto en ambos idiomas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Indice publico oficial (verificado) | 76,28764354026065 |
| Resultado historico Swift | 76,24149985925978 |
| Diferencia frente a Swift | +0,04614368100087063 (245 elecciones cambiadas) |
| Primera ejecucion oficial enviada | 71,74770295113899 |
| Peticiones completadas | 12.210 (`complete=true`, `missing_rows=0`, todas `ok`) |
| Presupuesto por imagen | `max_image_pixels` 1.638.400; `max_image_tokens` 3.200; `rows_with_image_tokens` 12.210 |
| Latencia por peticion (RTX PRO 5000) | Media 271,58 ms; mediana 187,90 ms; p80 389,57 ms |
| Hardware de la ejecucion oficial | 8 GPU NVIDIA RTX PRO 5000 72 GB Blackwell, 1 replica, 1 peticion por GPU |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K. La evaluacion privada y la cualificacion de latencia en RTX PRO 6000 quedan pendientes a cargo de los mantenedores del leaderboard, y no se derivan de los resultados publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se ejecuta en BF16 y el repositorio ocupa 0,2 GB (adaptador y artefactos de inferencia, sin pesos completos del base). Los pesos del modelo base `vllm-sr/d3-flash` deben aportarse aparte.
- GPU recomendadas: la ejecucion oficial se realizo con 8 GPU NVIDIA RTX PRO 5000 de 72 GB (Blackwell). El autor indica que existe un comando de evaluacion oficial para una sola GPU en `REPRODUCE.md`.
- Cabe en GPU de consumo: no disponible; no se ha verificado en GPU consumer en la informacion proporcionada.
- Opciones de despliegue: motores de inferencia incluidos en el paquete (Swift y Decision Index toolkit, solo inferencia), configurados para BF16 y atencion SDPA. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia medida: media 271,58 ms, mediana 187,90 ms y p80 389,57 ms por peticion en RTX PRO 5000 con una replica y una peticion por GPU. Throughput no disponible.
- La cualificacion de latencia en RTX PRO 6000 esta pendiente de los mantenedores del leaderboard.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Resultado | Licencia | Notas |
|---|---|---|---|---|---|---|
| QD3-Flash-9b | `vllm-sr/d3-flash` | No confirmado (nombre sugiere 9b) | 32.768 tokens, 4 imagenes | Indice publico 76,28764354026065 | No disponible (adjunta licencia del base) | Adaptador LoRA + cabeza D3, checkpoint-6224 |
| QD3-Flash-9b (revision anterior) | `vllm-sr/d3-flash` | Igual | Igual | No especificado para la revision `7e32015...` | No disponible | Revision fija anterior del mismo modelo |
| Resultado Swift historico | `vllm-sr/d3-flash` | No disponible | No disponible | 76,24149985925978 | No disponible | Base de comparacion citada por el autor |

No se dispone de datos de modelos comparables externos en la informacion proporcionada; la unica comparacion disponible es con el resultado historico Swift y con la primera ejecucion oficial enviada.

## Limitaciones y advertencias

- Licencia del candidato no declarada: solo se incluyen `LICENSE.base`, `NOTICE.base` y las licencias de Swift y Decision Index en `vendor/`. Antes de un uso comercial hay que revisar la licencia del modelo base `vllm-sr/d3-flash`, no disponible en esta informacion.
- Idiomas limitados a ingles y chino; no se documenta cobertura de espanol ni otros idiomas.
- El repositorio solo contiene el adaptador y los artefactos de inferencia (0,2 GB); es imprescindible descargar el modelo base en la revision fijada para poder ejecutarlo.
- La evaluacion publica no establece los resultados de la evaluacion privada ni la cualificacion de latencia en RTX PRO 6000, que realizan los mantenedores del leaderboard.
- Las causas individuales de las 245 diferencias de eleccion frente al resultado Swift no se han aislado; el autor no reclama resultados de verificacion historicos del primer modelo para este checkpoint.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible. Al ser un modelo de vision con puntuacion de decisiones, conviene validar sus salidas en el dominio concreto antes de produccion.
- Se omiten estados de entrenamiento, optimizador y datasets, lo que impide auditar la composicion de los datos de entrenamiento.
- Los prompts del modelo y las plantillas funcionales conservan su idioma original.
- La puntuacion Decision Index es especifica del toolkit oficial y no es directamente comparable con benchmarks genericos de vision-lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjjjjkkkkkk/QD3-Flash-9b
- Ejecucion oficial completa: https://huggingface.co/datasets/jjjjjkkkkkk/QD3-Flash-9b-vision-results/tree/9900f742b8531b50c10f8fe6d66aea7e95439121/runs/QD3-Flash-9b-6224-official
- Puntuaciones de la ejecucion oficial: https://huggingface.co/datasets/jjjjjkkkkkk/QD3-Flash-9b-vision-results/blob/9900f742b8531b50c10f8fe6d66aea7e95439121/runs/QD3-Flash-9b-6224-official/vision-scores.json
- Revision anterior fija: https://huggingface.co/jjjjjkkkkkk/QD3-Flash-9b/tree/7e32015a135563968844fe9b4b2f6d49572a75e6
- Modelo base: https://huggingface.co/vllm-sr/d3-flash (referencia citada en la model card)
