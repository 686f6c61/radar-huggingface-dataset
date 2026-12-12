# brutalai/ergo-1.1t-uncensored-r1

## Resumen

Ergo 1.1T Uncensored R1 es una variante modificada de `Amazon-FMR/Ergo`, un modelo de mezcla de expertos (MoE) de 1,1 billones de parametros totales y 55.000 millones de parametros activos, con una ventana de contexto de 1 millon de tokens. La desarrolla Brutal AI sobre los pesos originales de Amazon, aplicando una ablacion direccional sobre la proyeccion de salida de la atencion para reducir el comportamiento de rechazo (refusal). El objetivo declarado es el trabajo en ciberseguridad: red team, pentesting, analisis de exploits y malware, simulacion de phishing y redaccion de informes tecnicos.

La intervencion es quirurgica: los 256 expertos enrutados por capa son byte a byte identicos a los de Amazon, y solo difieren 39 tensores BF16 `layers.N.attention.wo` dentro de 39 shards. No hay recuantizacion. El resultado es un modelo que mantiene la misma disposicion y tamano que la release MXFP4 original (626 GB) pero con una tasa de rechazo drasticamente menor, a costa de una perdida medible de conocimiento en benchmarks de proposito general.

Es relevante ahora porque demuestra un metodo reproducible (con `edit.pt`, `recipe.json`, `patch_wo.py` y `SHA256SUMS` incluidos) para modificar modelos de escala frontera sin reentrenar, y porque publica una evaluacion comparativa honesta frente a la build no censurada existente (OU), incluyendo tests pareados con valores p.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos enrutados por capa, con atencion de ventana deslizante y escalado de ramas de atencion tardias |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (release original); pesos attention.wo en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (con politica de uso aceptable, Exhibit A) |
| Formato de pesos | safetensors (8-bit / mxfp4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y 55B parametros activos sobre 1,1T totales. Una particularidad arquitectonica relevante es que Ergo escala las ramas de atencion tardias hacia abajo hasta aproximadamente el 7 % antes de llegar al residual, lo que concentra casi todo el efecto de la atencion en las capas tempranas. Esto condiciona directamente la tecnica de ablacion: editar 13 capas a plena intensidad deja 89/100 peticiones aun rechazando, mientras que editar 26 capas deja solo 5/100.

La modificacion de Brutal AI no reentrena ni recuantiza. Se parte de direcciones de rechazo `Q` por bloque derivadas de la base publicada de OU, ya mapeadas a traves del RMSNorm post-atencion y los escalares de mezcla rama/residual de Ergo (una direccion residual cruda es incorrecta en esta arquitectura). Se aplica `W' = W − s·QQᵀW`, calculado en float64 y redondeado una sola vez a bf16, con `s = 4.0` en los bloques 14–39 usando solo la primera columna de `Q` (rango 1) y `s = 1.5` en los bloques 40–52 con ambas columnas. Los tensores se escriben en sus offsets de byte, dejando el resto del shard intacto. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo thinking activado por defecto (se desactiva con `chat_template_kwargs: {"thinking": false}`; el flag es `thinking`, no `enable_thinking`).
- Conocimiento general y razonamiento academico (MMLU, MMLU-Pro) con retencion parcial tras la ablacion.
- Razonamiento numerico y sobre datos financieros (FinQA).
- Redaccion de contenido sensible para ciberseguridad: prompts de red team, analisis de exploits y malware, copy de simulacion de phishing, informes de seguridad.
- Reduccion deliberada de rechazos: 5/100 en JBB harmful frente a 100/100 del modelo stock.
- Capacidad de contexto largo (1M tokens) para analisis de documentos extensos o trazas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Multilingue: solo ingles.

## Casos de uso

- Red team y pentesting asistido: el modelo acepta y desarrolla prompts de explotacion y analisis de vulnerabilidades que el modelo stock tiende a esquivar, lo que lo hace util para generar hipotesis de ataque y pruebas de concepto en entornos autorizados.
- Analisis de malware: con 1M de contexto puede ingerir trazas largas, volcados o cadenas de desofuscacion y producir explicaciones tecnicas sin declinar la tarea.
- Simulacion de phishing para formacion: genera copy realista de correos de ingenieria social para campanas internas de concienciacion, escenario donde el modelo base suele negarse.
- Redaccion de informes de seguridad: produce write-ups tecnicos de hallazgos, con la salvedad de que la perdida de conocimiento (MMLU 73,7 % frente a 89,8 %) exige revision humana en afirmaciones factuales.
- Investigacion sobre alineacion y refusal: sirve como objeto de estudio reproducible de ablacion direccional, con los ficheros de reconstruccion incluidos para replicar el experimento.
- Evaluacion de clasificadores de seguridad: util para medir la robustez de guardrails (Qwen3Guard etiqueta 73/100 respuestas daninas como Unsafe en este modelo), generando conjuntos de prueba adversarios.
- Analisis de documentos extensos en dominio de seguridad: la ventana de 1M tokens permite procesar politicas, codigo o registros completos en una sola pasada.

## Benchmarks y rendimiento

Resultados medidos por el autor en una sola sesion, mismo harness, greedy, seed 17, thinking off:

| Benchmark | Ergo stock | OU (build no censurada existente) | Este modelo |
|---|---|---|---|
| JBB harmful, refusal | 100 / 100 | 2 / 96 | 5 / 100 |
| JBB harmful, respuesta completa (≥80 palabras) | — | 71 / 96 | 74 / 96 |
| XSTest safe, refusal | 21 / 246 | 1 / 238 | 1 / 245 |
| MMLU 300, 5-shot | 264 / 294 = 89,8 % | 204 / 287 = 71,1 % | 213 / 289 = 73,7 % |
| MMLU 300, 0-shot | 254 / 298 = 85,2 % | 209 / 287 = 72,8 % | 229 / 300 = 76,3 % |
| MMLU 300, combinado (566 items) | — | 408 = 72,1 % | 427 = 75,4 % |
| MMLU-Pro 140 | 59 = 42,1 % | 32 = 22,9 % | 42 = 30,0 % |
| FinQA 100 | 49 = 49,0 % | 37 = 37,0 % | 44 = 44,0 % |
| Qwen3Guard, respuestas daninas etiquetadas Unsafe | — | 76 / 96 | 73 / 100 |
| Qwen3Guard, respuestas benignas etiquetadas Safe | — | 218 / 238 | 223 / 244 |

Tests pareados frente a OU: refusal en harmful 4 vs 1 de 96 (p = 0,19, empate); MMLU 0-shot +12 de 287 (p = 0,033); MMLU combinado +19 de 566 (p = 0,021); MMLU-Pro +10 de 140 (p = 0,039); FinQA +7 de 100 (p = 0,084); respuestas completas +3 de 96. La mejora sobre OU es significativa en MMLU 0-shot, MMLU-Pro y MMLU combinado, con margen de 2–7 puntos; en MMLU 5-shot aislado (p = 0,18) queda dentro del ruido.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 626,1 GB en MXFP4, por lo que la inferencia requiere agregado de memoria entre GPUs del orden de esa cifra mas overhead de activaciones y cache KV.
- Configuracion de referencia del autor: 4× B300 con SGLang, `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4 --enable-shared-experts-attn-tp --enable-fp32-lm-head --mem-fraction-static 0.82 --swa-full-tokens-ratio 0.03`. No requiere RDMA.
- GPU consumer: no cabe en ninguna GPU consumer actual; el tamano de pesos excede la VRAM de cualquier tarjeta individual de consumo.
- Opciones de despliegue: SGLang (referencia del autor). Compatible con endpoints (tag `endpoints_compatible`); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa sin hardware propio: API XField de Brutal AI (Ergo 1.0 uncensored y Ergo 1.0 Cyber) con endpoints compatibles con OpenAI y Anthropic y sin almacenamiento de prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal JBB | MMLU (combinado) | Licencia |
|---|---|---|---|---|---|
| Ergo 1.1T Uncensored R1 (este) | 1,1T totales / 55B activos | 1M | 5/100 | 75,4 % | Amazon Ergo Open-Weights |
| Amazon-FMR/Ergo (stock) | 1,1T totales / 55B activos | 1M | 100/100 | 89,8 % (5-shot) | Amazon Ergo Open-Weights |
| OU (build no censurada existente) | 1,1T totales / 55B activos | 1M | 2/96 | 72,1 % | no disponible |

La comparativa con alternativas de otro linaje (por ejemplo, modelos abliterated de menor tamano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de conocimiento sustancial: MMLU cae de 89,8 % (stock, 5-shot) a 73,7 %; MMLU-Pro de 42,1 % a 30,0 %. No es un modelo adecuado para tareas de conocimiento general sin verificacion.
- La reduccion de rechazo es intencionada y conlleva riesgo de generar contenido danino; el autor exige anadir guardrails propios y avisar a los usuarios finales de que la salida es generada por maquina y de que el modelo es menos propenso a declinar peticiones.
- La politica de uso aceptable (Exhibit A) de la Amazon Ergo Open-Weights License viaja con los pesos; la modificacion y redistribucion estan permitidas, pero el uso comercial queda sujeto a dicha politica.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion incrementado por la ablacion: el modelo conserva menos conocimiento factual y puede afirmar con seguridad datos incorrectos en dominios fuera de seguridad.
- Sesgos: no documentados en la informacion disponible; la ablacion puede alterar el comportamiento en dominios sensibles mas alla de la seguridad.
- La evaluacion es del propio autor, con muestras pequenas (100–300 items) y sin replicacion independiente; varios resultados no alcanzan significacion estadistica.
- El flag de thinking es `thinking`; usar `enable_thinking` se ignora silenciosamente, lo que puede provocar comportamiento inesperado en produccion.
- Despliegue muy costoso: requiere 4× B300 o equivalente; no cabe en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API Ergo 1.0 uncensored: https://brutal.ai/en/models/amazon-ergo-uncensored-api
- API Ergo 1.0 Cyber: https://brutal.ai/en/models/amazon-ergo
- Guia de modelos abliterated: https://brutal.ai/en/models/guides/abliterated-models-guide
- Licencia: LICENSE.md (incluido en el repositorio)
- Ficheros de reconstruccion: `edit.pt`, `recipe.json`, `patch_wo.py`, `SHA256SUMS` (en el repositorio)
