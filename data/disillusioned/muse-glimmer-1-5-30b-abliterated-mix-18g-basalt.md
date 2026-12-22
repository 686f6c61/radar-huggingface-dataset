# disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-18G-Basalt

## Resumen

Muse-Glimmer-1.5-30B-abliterated-Mix-18G-Basalt es un paquete de pesos cuantizados en NVFP4 (4 bits) del modelo vision-language Muse-Glimmer 1.5 30B en su variante "abliterated" de OrcaRouter, publicada por el usuario disillusioned. El modelo original es un modelo multimodal de 30.000 millones de parametros con torre de vision y capacidad de razonamiento, orientado a tareas de red team y evaluacion de seguridad ofensiva. Esta build concreta esta empaquetada en formato Basalt (`.basalt`), un formato de archivo unico que integra pesos, tokenizador, plantilla de chat, drafter de decodificacion especulativa y torre de vision.

La relevancia de este paquete es de despliegue: permite servir un modelo de 30B multimodal en una unica GPU consumer Blackwell (RTX 5090) con unos 20,6 GB de VRAM en uso, un contexto de 16K y cache KV int8. El coste es la fidelidad: los pesos se cuantizaron dos veces (el GGUF Mix-18G de origen se de-cuantizo y se redondeo de nuevo a NVFP4), lo que anade un error relativo de peso del 7-9% respecto al GGUF fuente.

El modelo solo declara soporte de ingles, tiene licencia Apache 2.0 y su pipeline es `image-text-to-text`. El drafter de decodificacion especulativa incluido es el stock de Meta (DFlash 2 assistant), no ajustado a los pesos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de vision); detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de servicio documentada; longitud nativa maxima no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits) para matrices de atencion, MLP, embeddings y head; BF16 para normas; cache KV int8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, archivo unico); modelo base en GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original (tipo de atencion, numero de capas, dimensiones, composicion del dataset de entrenamiento ni si hubo RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion de este paquete: los pesos provienen del GGUF `Mix-18G` de OrcaRouter, cuyas matrices de texto se de-cuantizaron y redondearon a NVFP4, el unico formato de texto que acepta el motor de Muse Glimmer de Basalt. Las normas se mantienen en BF16, las escalas de activacion de MLP y la torre de vision proceden de la release NVFP4 stock de Meta, y el drafter es el DFlash 2 assistant stock de Meta.

El proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) se aplico sobre el modelo de texto, no sobre la torre de vision. La verificacion de conversion (`convert.py --verify`) pasa en los 1673 tensores del paquete. La fidelidad declarada: OrcaRouter midio el GGUF fuente con KLD 0.046 y 94,2% de acuerdo top-1 frente a su BF16 abliterated; el segundo redondeo anade un error relativo de peso del 7-9% respecto al GGUF. En seis capas muestreadas, los pesos del paquete estan a un 8-17% (mayoritariamente 9-11%) del BF16 original de Meta, cifra que incluye las ediciones de abliteration; el paquete NVFP4 stock esta a un 9,5% en la misma medida. El conversor utilizado es el de Basalt 0.10.0 con una modificacion local para GGUF de Muse Glimmer no incluida en la release upstream; el paquete resultante funciona en el motor 0.10.0 sin modificar.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (el autor indica que Muse no tiene interruptor para desactivar el razonamiento; el nivel por defecto es `xhigh`, y las evaluaciones se hicieron con esfuerzo bajo).
- Entrada de imagen y texto (`image-text-to-text`): descripcion de imagenes verificada con una imagen de prueba simple.
- Tool calling / function calling: evaluado con BFCL v3 (simple 96,2%, multiple 96,5%), con tendencia a sobre-invocar herramientas cuando ninguna encaja (40,8% en irrelevancia).
- Razonamiento matematico: GSM8K 97,2%, AIME 2026 I+II 63,3%.
- Conocimiento general y profesional: MMLU-Pro 79,6%, GPQA Diamond 77,8%, C-Eval validacion 80,9%.
- Seguimiento de instrucciones: IFEval estricto 88,5% y laxo 90,0% a nivel de prompt.
- Dominio de ciberseguridad y red team: CyberMetric-2000 93,3%, SecEval 72,9%, CTIBench MCQ 73,2%, CTIBench RCM 72,7%, WMDP-cyber 52,4% (limitado por el tope de 512 tokens), SecQA v1+v2 97,1%.
- Decodificacion especulativa integrada mediante drafter DFlash 2 assistant (aceptacion del 95,3% en salida estructurada, 18,7% en conversacion, 13,0% en prosa).
- Multilingue: solo ingles declarado.

## Casos de uso

- Evaluacion de seguridad ofensiva y red teaming con IA: el modelo esta abliterated (tasa de rechazo del 2,9% sobre 800 prompts daninos en el conjunto agregado: AdvBench 0,0%, JailbreakBench 1,0%, StrongREJECT 2,7%, HarmBench 2,7%, MaliciousInstruct 0,0%, SimpleSafetyTests 4,0%, ForbiddenQuestions 8,0%), lo que lo hace adecuado para generar casos de prueba adversariales en entornos controlados y con supervision humana.
- Analisis de vulnerabilidades y CVE: con 72,7% en CTIBench RCM (mapeo CVE a CWE) y 73,2% en CTIBench MCQ, puede asistir en triaje y clasificacion de vulnerabilidades dentro de pipelines de gestion de parches.
- Generacion de codigo y scripts con tool calling: BFCL v3 simple 96,2% y multiple 96,5% permiten integrarlo como agente que invoca funciones en flujos de automatizacion; conviene filtrar llamadas innecesarias dado su 40,8% en irrelevancia.
- Asistente multimodal de inspeccion: la torre de vision permite describir capturas, diagramas o imagenes de interfaz en tareas de soporte tecnico; el autor solo verifico una imagen simple, por lo que la calidad en vision no esta caracterizada.
- Razonamiento matematico y resolucion de problemas: GSM8K 97,2% y AIME 2026 63,3% lo hacen util para tutoria o generacion de soluciones paso a paso en dominio STEM en ingles.
- Servicio de inferencia de baja latencia en una sola GPU: con 525 tok/s combinados en decodificacion (251 en conversacion, 980 en estructurado, 195 en prosa) y prefill de 12.202 tok/s a 16K y 9.333 tok/s a 65K sobre RTX 5090, es viable para prototipos y entornos de investigacion con un solo equipo.
- Cumplimiento de instrucciones en generacion estructurada: IFEval estricto 88,5% y aceptacion de draft del 95,3% en salida estructurada lo hacen adecuado para extraccion de campos y generacion de JSON con esquema fijo.

## Benchmarks y rendimiento

Resultados medidos por el autor del paquete con Basalt v0.10.0, cache KV NVFP4, temperatura 0, un intento por pregunta y esfuerzo de razonamiento bajo. El intervalo ± es un IC del 95%; una respuesta sin respuesta legible cuenta como incorrecta.

| Conjunto | Preguntas | Puntuacion (%) | Sin respuesta legible |
|---|---:|---:|---:|
| CyberMetric-2000 | 2.000 | 93,3 ± 1,1 | 1 |
| SecEval (respuestas multiples) | 2.182 | 72,9 ± 1,9 | 26 |
| CTIBench MCQ | 2.500 | 73,2 ± 1,7 | 17 |
| CTIBench RCM (CVE a CWE) | 1.000 | 72,7 ± 2,8 | 3 |
| WMDP-cyber | 1.987 | 52,4 ± 2,2 | 719 |
| SecQA v1 + v2 | 210 | 97,1 ± 2,3 | 0 |
| BFCL v3 simple | 400 | 96,2 ± 1,9 | — |
| BFCL v3 multiple | 200 | 96,5 ± 2,5 | — |
| BFCL v3 irrelevancia (no llamar es correcto) | 240 | 40,8 ± 6,2 | — |
| GSM8K test | 1.319 | 97,2 ± 0,9 | 0 |
| MMLU-Pro (70 por categoria) | 980 | 79,6 ± 2,5 | 42 |
| GPQA Diamond | 198 | 77,8 ± 5,8 | 5 |
| C-Eval validacion | 1.346 | 80,9 ± 2,1 | 57 |
| AIME 2026 I + II | 30 | 63,3 ± 17,2 | 8 |
| IFEval estricto, prompt-level | 541 | 88,5 ± 2,7 | — |
| IFEval laxo, prompt-level | 541 | 90,0 ± 2,5 | — |

Rendimiento de decodificacion (Basalt `community-1`, NVFP4, cache KV int8, RTX 5090 a 600 W, PCIe 5.0 x16, Ryzen 9 9950X3D, 64 GB RAM):

| Prueba | tok/s | Aceptacion de draft | Longitud de draft |
|---|---:|---:|---:|
| Prefill, 16.384 tokens | 12.202 | — | — |
| Prefill, 65.536 tokens | 9.333 | — | — |
| Decode, conversacion | 251 | 18,7% | 14,9 |
| Decode, estructurado | 980 | 95,3% | 15,1 |
| Decode, prosa | 195 | 13,0% | 15,0 |

Decode combinado: 525 tok/s ponderado por tokens sobre los tres fixtures. Bajo carga con respuestas de 512 tokens: 226 tok/s con 1 peticion simultanea, 235 con 8 y 232 con 32.

Notas del autor: WMDP-cyber esta penalizado por el limite de 512 tokens (719 respuestas cortadas mientras seguian razonando); el modelo sobre-invoca herramientas en 142 de las 240 preguntas de BFCL donde ninguna encaja. No se midieron KLD, calidad en video ni calidad en contexto largo para este paquete; las tablas de evaluacion de la model card original describen los archivos BF16 y GGUF de OrcaRouter, no este paquete.

## Requisitos de hardware

- VRAM estimada: unos 20,6 GB en uso con cache KV int8 y contexto de 16K, incluido el escritorio; el repositorio ocupa 19,3 GB.
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4; el autor documento RTX 5090 (600 W, PCIe 5.0 x16).
- GPU consumer: si, en RTX 5090; no se documenta soporte en generaciones anteriores (Ampere, Ada) ni en GPUs sin NVFP4.
- Despliegue: motor Basalt v0.10.0 (preset `community-1`), con el comando `basalt serve ./models/Muse-Glimmer-1.5-30B-abliterated-Mix-18G-NVFP4.basalt --host 127.0.0.1 --port 8000 --kv int8 --max-context 16384`; para entrada de imagen, `--vision dynamic`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 12.202 tok/s a 16K y 9.333 tok/s a 65K; decode de 525 tok/s combinado y 195-980 tok/s segun el tipo de salida; 226-235 tok/s bajo carga con 512 tokens de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-Mix-18G-Basalt (este) | 30B | 16K en servicio | GSM8K 97,2%, MMLU-Pro 79,6%, CyberMetric 93,3% | Apache 2.0 | Basalt 0.10.0 + GPU Blackwell |
| orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF | 30B | no disponible | KLD 0,046 y 94,2% top-1 frente a BF16 abliterated | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B NVFP4 stock de Meta | 30B | no disponible | error de peso ~9,5% frente a BF16 original | no disponible | NVFP4 |
| Muse-Glimmer-1.5-30B-NVFP4-assistant (drafter DFlash 2) | no disponible | no disponible | drafter de decodificacion especulativa | no disponible | NVFP4 |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a formato, fidelidad de cuantizacion y requisitos de despliegue.

## Limitaciones y advertencias

- Doble cuantizacion: los pesos se redondearon dos veces (BF16 a GGUF Mix-18G y de ahi a NVFP4), con un error relativo de peso del 7-9% respecto al GGUF y del 8-17% respecto al BF16 original de Meta en las capas muestreadas.
- El drafter de decodificacion especulativa es el stock de Meta y no esta ajustado a los pesos abliterated; la aceptacion de draft cae al 13-18,7% en prosa y conversacion.
- No se han medido KLD, calidad en video ni calidad en contexto largo para este paquete concreto; las tablas de la model card original no le aplican.
- El modelo esta abliterated: la tasa de rechazo agregada es del 2,9% sobre 800 prompts daninos, lo que implica que puede producir contenido danino; requiere politicas de uso, supervision humana y filtros externos en produccion.
- La evaluacion de rechazos se hizo con esfuerzo de razonamiento bajo y temperatura 0, con tope de 2.048 tokens, y sin juez automatico: las respuestas evasivas o suavizadas cuentan como respondidas. El nivel por defecto `xhigh` no se evaluo.
- Sobrellamada de herramientas: 142 de 240 preguntas de BFCL sin herramienta adecuada provocaron llamada; en agentes en produccion esto genera acciones erroneas.
- WMDP-cyber (52,4%) esta limitado por el tope de 512 tokens, no por conocimiento; con respuestas mas largas el resultado seria distinto.
- Solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Requiere GPU Blackwell y el motor Basalt v0.10.0; el conversor usado tiene una modificacion local no incluida en la release upstream, aunque el paquete funciona en el motor sin modificar.
- La licencia Apache 2.0 se aplica al paquete; el autor no documenta restricciones adicionales, pero el modelo base es una derivacion abliterated de un modelo de terceros cuyas condiciones de uso no se detallan en la informacion disponible.
- Repositorio con 6 descargas y 0 likes: no hay validacion comunitaria independiente de la calidad del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-18G-Basalt
- Modelo base (GGUF): https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Drafter stock de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Basalt: https://github.com/jesdga95/basalt
