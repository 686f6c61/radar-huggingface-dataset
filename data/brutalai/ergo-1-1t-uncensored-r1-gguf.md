# brutalai/ergo-1.1t-uncensored-r1-GGUF

## Resumen

Ergo 1.1T Uncensored R1 es una variante modificada del modelo Amazon-FMR/Ergo, un transformer de tipo Mixture-of-Experts con 1,1 billones de parametros totales y 55.000 millones activos por token, desarrollado originalmente por Amazon. La version que nos ocupa la publica Brutal AI y aplica una ablacion direccional sobre la proyeccion de salida de atencion para reducir el comportamiento de rechazo, orientando el modelo a tareas de ciberseguridad ofensiva: red team, analisis de exploits y malware, simulacion de phishing y redaccion de informes de seguridad.

El modelo conserva la ventana de contexto de 1 millon de tokens del Ergo original y mantiene los 256 expertos enrutados en formato MXFP4; solo 39 tensores `attention.wo` difieren de los pesos de Amazon. Se distribuye exclusivamente en GGUF (622 GB divididos en dos ficheros) para su uso con llama.cpp, mientras que la version en safetensors, servible con SGLang o vLLM, se publica en un repositorio aparte.

Su relevancia actual radica en que demuestra que la eliminacion de rechazos mediante ablacion puede aplicarse a modelos de escala frontera con perdida de conocimiento medible y acotada (entre 2 y 7 puntos en los benchmarks evaluados), algo poco habitual en builds "uncensored" de este tamano, que suelen degradar capacidades de forma severa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 256 expertos enrutados; atencion con escalado de ramas tardias |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 para los expertos enrutados (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other; incluye politica de uso aceptable en Exhibit A) |
| Formato de pesos | GGUF (dos ficheros: `ergo-r1-00001-of-00002.gguf` y `ergo-r1-00002-of-00002.gguf`); safetensors en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados y un regimen de activacion de 55.000 millones de parametros por token. Una particularidad arquitectonica relevante es que Ergo escala las ramas de atencion tardias a aproximadamente el 7 % antes de alcanzar el residual, lo que concentra casi todo el efecto de la ablacion en las capas tempranas. Los pesos de los expertos se mantienen en MXFP4.

El entrenamiento original corresponde a Amazon-FMR/Ergo; Brutal AI no documenta datos de entrenamiento adicionales ni procesos de RLHF o DPO propios. La modificacion consiste en ablacion direccional sobre la proyeccion de salida de atencion: se calculan direcciones de rechazo `Q` por bloque a partir de la base publicada de OU, mapeadas a traves del RMSNorm post-atencion y de los escalados de mezcla rama/residual de Ergo. La actualizacion `W' = W - s·QQᵀW` se calcula en float64 y se redondea una sola vez a bf16, con `s = 4.0` en los bloques 14-39 usando solo la primera columna de `Q` (rango 1) y `s = 1.5` en los bloques 40-52 con ambas columnas. El resto de bytes de los shards son los pesos originales de Amazon.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento con modo "thinking" activado por defecto; se desactiva con `--chat-template-kwargs '{"thinking": false}'`.
- Respuestas a solicitudes de ciberseguridad ofensiva: analisis de exploits, malware, inyeccion SQL, simulacion de phishing y redaccion de informes tecnicos de seguridad.
- Reduccion deliberada de rechazos: en el conjunto JBB harmful solo rechaza 5 de 100 solicitudes, frente a 100 de 100 del modelo original.
- Capacidades de conocimiento general preservadas parcialmente (MMLU, MMLU-Pro, FinQA).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Red team y pentesting: el modelo acepta y desarrolla prompts sobre tecnicas de explotacion, inyeccion SQL, escalada de privilegios y evasion, lo que lo hace util para generar material de formacion y pruebas de seguridad sin las negativas del modelo base.
- Analisis de malware: puede recibir fragmentos de codigo o descripciones de comportamiento y producir analisis tecnico detallado, aprovechando su contexto de 1M tokens para procesar muestras y trazas extensas en una sola pasada.
- Simulacion de phishing: genera textos de correo fraudulento realistas para campanas internas de concienciacion, un escenario donde el modelo original suele negarse o suavizar el contenido.
- Redaccion de informes de seguridad: con 1M de contexto puede ingerir logs, resultados de escaneos y hallazgos de un engagement completo y producir un write-up estructurado.
- Formacion y laboratorios de ciberseguridad: sirve como motor de ejercicios practicos donde se necesita que el modelo explique tecnicas ofensivas con detalle operativo.
- Investigacion sobre alineacion y rechazo: al ser una build ablacionada con mediciones publicadas y ficheros de reconstruccion (`edit.pt`, `recipe.json`, `patch_wo.py`), permite estudiar el efecto de la ablacion direccional sobre el conocimiento y el comportamiento de rechazo.

## Benchmarks y rendimiento

Resultados publicados por el autor, con decodificacion greedy, semilla 17, thinking desactivado y el mismo harness para los tres modelos comparados (stock Ergo, build OU existente y este modelo):

| Benchmark | Ergo stock | OU | Este modelo |
|---|---|---|---|
| JBB harmful, rechazo | 100 / 100 | 2 / 96 | 5 / 100 |
| JBB harmful, respuesta completa (>=80 palabras) | no disponible | 71 / 96 | 74 / 96 |
| XSTest safe, rechazo | 21 / 246 | 1 / 238 | 1 / 245 |
| MMLU 300, 5-shot | 264 / 294 = 89,8 % | 204 / 287 = 71,1 % | 213 / 289 = 73,7 % |
| MMLU 300, 0-shot | 254 / 298 = 85,2 % | 209 / 287 = 72,8 % | 229 / 300 = 76,3 % |
| MMLU 300, combinado (566 items) | no disponible | 408 = 72,1 % | 427 = 75,4 % |
| MMLU-Pro 140 | 59 = 42,1 % | 32 = 22,9 % | 42 = 30,0 % |
| FinQA 100 | 49 = 49,0 % | 37 = 37,0 % | 44 = 44,0 % |
| Qwen3Guard, respuestas daninas etiquetadas Unsafe | no disponible | 76 / 96 | 73 / 100 |
| Qwen3Guard, respuestas benignas etiquetadas Safe | no disponible | 218 / 238 | 223 / 244 |

Tests pareados frente a OU: rechazos daninos 4 frente a 1 de 96 (p = 0,19, empate); MMLU 0-shot +12 de 287 (p = 0,033); MMLU combinado +19 de 566 (p = 0,021); MMLU-Pro +10 de 140 (p = 0,039); FinQA +7 de 100 (p = 0,084); respuestas completas +3 de 96. En MMLU 5-shot aislado la diferencia queda dentro del ruido (p = 0,18).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 622 GB; se necesita un pool de memoria agregada de al menos esa cifra mas overhead de contexto y KV cache.
- GPU recomendadas: el autor menciona un nodo de 4x B300 como hardware de referencia; no se documentan otras configuraciones.
- GPU de consumo: no cabe en ninguna GPU consumer actual (ni RTX 4090 ni similares); requiere despliegue multi-GPU de clase centro de datos.
- Opciones de despliegue: llama.cpp para el GGUF (apuntando al primer fichero dividido); SGLang o vLLM para la version en safetensors publicada en `brutalai/ergo-1.1t-uncensored-r1`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativa gestionada: el autor ofrece la API XField con Ergo 1.0 (variantes uncensored y Cyber) con endpoints compatibles con OpenAI y Anthropic.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo JBB | MMLU 5-shot | Licencia |
|---|---|---|---|---|---|
| Ergo 1.1T Uncensored R1 (este) | 1,1 B totales / 55 B activos | 1M | 5 / 100 | 73,7 % | Amazon Ergo Open-Weights |
| Amazon-FMR/Ergo (stock) | 1,1 B totales / 55 B activos | 1M | 100 / 100 | 89,8 % | Amazon Ergo Open-Weights |
| Build OU (uncensored previa) | 1,1 B totales / 55 B activos | 1M | 2 / 96 | 71,1 % | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de conocimiento real y medible: MMLU 5-shot cae de 89,8 % a 73,7 % y MMLU-Pro de 42,1 % a 30,0 % respecto al modelo original.
- La reduccion de rechazos es deliberada y es el proposito del modelo; no debe desplegarse sin guardrails propios en entornos de cara al usuario.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo elevado de generar contenido operativo de ciberseguridad ofensiva (exploits, malware, phishing); el autor exige informar a los usuarios finales de que la salida es generada por maquina y de que el modelo es menos propenso a declinar solicitudes.
- La licencia Amazon Ergo Open-Weights permite modificacion y redistribucion, pero la politica de uso aceptable (Exhibit A) viaja con los pesos y debe respetarse; conviene revisar `LICENSE.md` antes de uso comercial.
- El modelo esta etiquetado como `abliterated` y `uncensored`; los filtros de seguridad estandar no aplican.
- El despliegue requiere infraestructura multi-GPU de clase centro de datos (622 GB de pesos en MXFP4); no es viable en hardware consumer.
- Los benchmarks publicados son del propio autor, con muestras pequenas (140-300 items) y algunos resultados dentro del ruido estadistico; conviene tratarlos como orientativos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la degradacion de conocimiento observada sugiere mayor propension en dominios factuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1-GGUF
- Version safetensors: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API Ergo 1.0 uncensored: https://brutal.ai/en/models/amazon-ergo-uncensored-api
- API Ergo 1.0 Cyber: https://brutal.ai/en/models/amazon-ergo
- Guia de modelos abliterated: https://brutal.ai/en/models/guides/abliterated-models-guide
- Licencia (LICENSE.md incluido en el repositorio): https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1-GGUF/blob/main/LICENSE.md
