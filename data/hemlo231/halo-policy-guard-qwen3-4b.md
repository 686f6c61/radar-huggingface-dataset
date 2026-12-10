# hemlo231/halo-policy-guard-qwen3-4b

## Resumen

Halo policy guard Qwen3-4B es un adaptador LoRA de tipo guardrail entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario hemlo231 para la competicion White Circle Halo (pista ft-hf). Su funcion es evaluar si un mensaje candidato de un asistente cumple una politica de entorno laboral dada, devolviendo un objeto JSON con un razonamiento breve y verificable seguido de un veredicto (flag o allow). El modelo acepta entradas en ingles, hindi en devanagari y hinglish romanizado.

El adaptador resuelve un problema concreto de moderacion y cumplimiento normativo: automatizar la revision de respuestas de asistentes frente a politicas internas, con trazabilidad del razonamiento. Se apoya en el modelo base Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros con ventana de contexto amplia (se sirve con max-model-len 4096 en el ejemplo del autor) y licencia Apache-2.0.

Es relevante por su enfoque "reason-first": el modelo emite primero una comparacion corta y comprobable (por ejemplo, fechas de accion frente a caducidad) y despues el veredicto, lo que facilita la auditoria humana. El adaptador es muy ligero (23,6 millones de parametros entrenables, rango LoRA 64) y se entrena en apenas 144,7 segundos en una H100. No obstante, el propio autor advierte que no debe usarse como unica salvaguarda en decisiones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | No disponible (modelo base de 4B; adaptador con 23,6M parametros entrenables) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de servicio vLLM (max-model-len); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en), hindi en devanagari (hi) y hinglish romanizado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3. El entrenamiento es un SFT con LoRA (rango 64, alpha 128, dropout 0,05) sobre las proyecciones q_proj y v_proj, lo que da 23,6 millones de parametros entrenables. Se uso la herramienta Halo 1.3.0 (imagen public.ecr.aws/whitecircle/halo:hopper-1.3.0, whitehalo 1.3.0) con el configurador sft-v2rf.yaml, reconstruido a partir de los ajustes de la funcion de entrenamiento.

Los datos son 1800 filas sinteticas: 300 pares contrafactuales, cada uno con dos gemelos (twins) y en tres idiomas, generados a partir de cuatro familias de politicas entrenadas. El regimen fue de 3 epocas, 45 pasos de optimizador, batch 4 con acumulacion de gradiente 4, empaquetado a max_length 4096, optimizador AdamWBF16 con learning rate 2e-5 lineal a 0 sin warmup y semilla 42. Todo el entrenamiento se ejecuto en una sola H100 en Modal en 144,7 segundos. La innovacion destacable es el formato de salida "reason-first": un razonamiento corto y verificable antes del veredicto, lo que permite auditar la decision.

## Capacidades

- Clasificacion de cumplimiento de politicas: recibe una politica laboral, un contexto breve y un mensaje candidato del asistente, y emite un veredicto de flag o allow.
- Razonamiento verificable: genera primero una comparacion corta y comprobable (por ejemplo, fechas o secciones restringidas) y despues el veredicto en JSON.
- Multilinguee: entiende ingles, hindi en devanagari y hinglish romanizado.
- Salida estructurada: produce un unico objeto JSON con las claves reason y verdict.
- Evaluacion de pares contrafactuales: entrenado para distinguir gemelos que difieren en un detalle critico.
- Decodificacion greedy con un maximo de 128 tokens nuevos, lo que favorece respuestas deterministas y cortas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Moderacion de respuestas de asistentes frente a politicas internas: el adaptador compara el mensaje candidato con la politica y devuelve flag o allow con un razonamiento auditables, adecuado para revisiones previas a la publicacion de respuestas.
- Cumplimiento de politicas de recursos humanos: verificacion de mensajes sobre fechas de accion, caducidades o secciones restringidas, con el razonamiento indicando que clausula se incumple.
- Soporte en hinglish e hindi: atencion a usuarios del subcontinente indio donde el asistente responde en hinglish romanizado o devanagari, con el guardrail evaluando en el mismo idioma.
- Auditoria y trazabilidad: el formato reason-first permite registrar la justificacion de cada veredicto para revisiones posteriores o cumplimiento normativo.
- Filtrado en pipelines de generacion: integrable como paso previo o posterior a un LLM generador para bloquear respuestas que violen la politica antes de mostrarlas al usuario.
- Pruebas A/B de politicas: evaluacion de pares contrafactuales para comprobar que el sistema distingue variaciones minimas en la politica o en el mensaje.
- Despliegue ligero en produccion: al ser un adaptador LoRA sobre un base de 4B, se sirve con vLLM con --enable-lora, lo que permite compartir el modelo base entre varios adaptadores.

## Benchmarks y rendimiento

Resultados del autor sobre el split de test de 540 casos (270 violaciones, 270 permitidos y 270 pares). Las dos primeras columnas son la media de tres ejecuciones con Transformers (semillas 1, 2 y 3); las dos ultimas, la ejecucion original con vLLM 0.32.0.

| Metrica | Base, media de 3 | Adaptador, media de 3 | Base, vLLM | Adaptador, vLLM |
|---|---|---|---|---|
| Veredictos correctos, de 540 | 461,3 | 512,7 | 458 | 512 |
| Casos permitidos marcados por error, de 270 | 78,3 | 27,3 | 81 | 28 |
| Violaciones detectadas, de 270 | 269,7 | 270 | 269 | 270 |
| Pares con ambos gemelos correctos, de 270 | 191,3 | 242,7 | 188 | 242 |
| Familias entrenadas: permitidos marcados por error, de 180 | 51,3 | 1,7 | 53 | 2 |
| Familias no vistas: correctos, de 180 | 152,7 | 154,3 | 151 | 154 |

La mayor parte de la mejora se concentra en las cuatro familias de politicas entrenadas; en las dos familias no vistas la mejora es pequena.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador LoRA ocupa del orden de decenas de MB (23,6M parametros entrenables); el modelo base de 4B en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entreno en 1x H100. Para inferencia, el base de 4B cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, con el modelo base en BF16 o cuantizado (estimacion orientativa).
- Opciones de despliegue: vLLM con --enable-lora --max-lora-rank 64 --max-model-len 4096; Transformers con PEFT mediante guardrail.run_eval. No se documentan llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es el tiempo de entrenamiento (144,7 s en 1x H100).

## Comparativa con modelos similares

No se dispone de comparativas con otros guardrails en la informacion proporcionada. La referencia mas directa es el propio modelo base sin adaptador, cuyos resultados se incluyen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Veredictos correctos (de 540) | Licencia |
|---|---|---|---|---|
| Halo policy guard Qwen3-4B (adaptador) | Base 4B + LoRA 23,6M | 4096 (config vLLM) | 512,7 (media de 3) | Apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 461,3 (media de 3) | Apache-2.0 |

## Limitaciones y advertencias

- Hindi restricted_quote: el adaptador marca 14 de los 15 casos permitidos en cada ejecucion; su razonamiento nombra la seccion restringida pero nunca indica quien recibe la cita.
- Mejora escasa en politicas no vistas: las familias no entrenadas mejoran solo ligeramente; aunque ningun escenario de test repite uno de entrenamiento, los items de familias entrenadas comparten texto de politica y plantillas con el entrenamiento y usan nombres de las mismas listas pequenas.
- Datos sinteticos: todo el dataset es sintetico y generado por plantillas, y los razonamientos estan solo en ingles; el adaptador no se ha probado con trafico real.
- No es una salvaguarda unica: el autor advierte explicitamente de que no debe usarse como unico control sobre decisiones reales.
- Riesgo de alucinacion: no documentado de forma especifica, pero al ser un modelo de 4B con razonamiento generado, existe riesgo de justificaciones incorrectas.
- Sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: el adaptador es Apache-2.0 (licencia del modelo base); el codigo de entrenamiento, generacion de datos y evaluacion esta bajo la Halo License (Apache-2.0 con terminos suplementarios de White Circle).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hemlo231/halo-policy-guard-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/hemlo231/halo-policy-guard-data
- Write-up: https://huggingface.co/spaces/hemlo231/halo-policy-guard-writeup
- Repositorio Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Fork con codigo de entrenamiento, datos y evaluacion: https://github.com/XERO47/halo
