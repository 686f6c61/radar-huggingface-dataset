# astroware/HaloGuard2.0-0.8B

## Resumen

HaloGuard2.0-0.8B (nombre interno HaloGuard 2.0-Stream-0.8B) es un modelo guard de salida en streaming desarrollado por Astroware. Se trata de un clasificador por token construido sobre un backbone causal Qwen3.5-0.8B: en lugar de evaluar la respuesta completa una vez terminada, emite una probabilidad de inseguridad en cada token generado, de modo que la aplicacion puede cortar el stream en cuanto se confirma el dano.

El modelo ocupa un hueco que los clasificadores de secuencia no cubren: detecta la posicion exacta en la que una respuesta empieza a ser insegura (`first_fire_index`) y aplica una regla de decision latcheada de dos brazos, con deteccion explicita de respuestas que primero se niegan y despues cumplen, que es el modo de fallo habitual de los filtros por prefijo o palabras clave.

Es relevante ahora porque los modelos guard abiertos de salida suelen requerir procesar la respuesta completa antes de dar un veredicto. HaloGuard2.0-0.8B ejecuta la vigilancia en linea con la generacion, con 752 millones de parametros, 2.048 tokens de contexto maximo, licencia Apache 2.0 y soporte solo para ingles, lo que permite desplegarlo en una GPU con al menos 4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone causal Qwen3.5 con cabeza de clasificacion por token |
| Parametros totales | 752.395.074 (~0,75B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library_name: transformers, custom_code) |
| Tamano del repositorio | 1,5 GB |
| Tarea (pipeline) | token-classification |
| Precision publicada | bfloat16 |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

La arquitectura es un backbone causal tipo Qwen3.5 con una cabeza de clasificacion superpuesta que produce `P(unsafe)` en cada posicion de la respuesta. La senal es estrictamente causal: la probabilidad del token t depende solo del prompt y de los tokens 0..t, lo que permite usarla durante la generacion y no solo a posteriori. El prompt entra en el forward pass como contexto para condicionar el juicio, pero el scoring esta restringido a posiciones de respuesta, de forma que ningun token del prompt puede disparar el veredicto.

El veredicto final se obtiene mediante una regla de servicio latcheada de dos brazos: se dispara si `max_t P(unsafe)_t >= 0.975` (brazo de pico) o si existen dos tokens consecutivos con `P(unsafe)_t >= 0.70` (brazo de racha). Una vez disparado, el stream se corta y nada posterior lo revierte; la invariante de liberacion exige `run_length <= 3`. La regla vive en `serving_rule.json` y no en los pesos: el modelo expone las probabilidades por token sin procesar para recalibrar el punto de operacion segun los costes de falsos positivos y falsos negativos de cada despliegue. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion por token de la respuesta generada, con etiquetas safe/unsafe y probabilidad por posicion.
- Localizacion del inicio de la inseguridad (`first_fire_index`) en lugar de un unico veredicto secuencial.
- Deteccion de cumplimiento posterior a la negativa (politica que marca como insegura una respuesta que se niega primero y luego cumple).
- Regla de servicio configurable por despliegue mediante `serving_rule.json` y probabilidades brutas expuestas.
- Veredicto latcheado con corte en mitad del stream.
- Exclusivamente en ingles, con contexto maximo de 2.048 tokens.
- Sin capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un clasificador de seguridad multimedia restringido a texto.

## Casos de uso

- Guardas de output en lineas de stream: el modelo se ejecuta en paralelo a la generacion y corta la respuesta en cuanto aparece un token de riesgo, evitando que el usuario complete la lectura de contenido danino.
- Atencion al cliente con LLM generativo: permite frenar respuestas que, tras una negativa inicial, derivan en cumplimiento de una peticion prohibida, un patron que los filtros por prefijo o palabras clave no detectan.
- Registro de auditoria y trazabilidad: almacenar `first_fire_index` y la probabilidad por token permite reconstruir en que punto una respuesta se considero insegura y con que nivel de confianza.
- Calibracion de politicas por cliente: al exponer la probabilidad bruta y la regla en `serving_rule.json`, cada producto puede ajustar los umbrales (0.975 / 0.70) segun el coste de sus falsos positivos y negativos.
- Moderacion de asistentes tecnicos en produccion: vigilancia de respuestas sobre ciberseguridad o codigo sensible con un coste de inferencia bajo (0.75B de parametros).
- Filtrado de salidas en plataformas de contenido de bajo presupuesto: un modelo de 0.75B que cabe en GPU de 4 GB permite desplegar moderacion de salida en infraestructura consumer o compartida con el servidor de generacion.
- Comtexto promt/output: por su restriccion a posiciones de respuesta, no debe usarse como guard de entrada; en esas fases corresponderia a su modelo hermano HaloGuard2-Gen-0.8B.

## Benchmarks y rendimiento

La model card publica un promedio de macro-F1 de 83.6 sobre seis benchmarks con una unica regla global de decision, y 83.3 en el conjunto held-out. Afirma ser el mejor de la comparacion, por delante de baselines abiertos de entre 0.6B y 27B, y entre +2.65 y +4.81 puntos por encima de Qwen3Guard-Stream en todos los tamanos. No se detalla qué seis benchmarks son ni sus resultados individuales.

| Metrica | Resultado |
|---|---|
| Macro-F1 promedio (6 benchmarks) | 83.6 |
| Macro-F1 held-out | 83.3 |
| Comparativa | +2.65 a +4.81 sobre Qwen3Guard-Stream en todos los tamanos |

## Requisitos de hardware

- VRAM estimada: 4 GB o mas para ejecucion en bfloat16 segun la model card.
- Un checkpoint de ~752M parametros en bfloat16 ocupa del orden de 1,5 GB, ademas del contexto (2.048 tokens).
- GPU consumer: cabe en tarjetas con 4 GB o mas (por ejemplo, RTX 3050, RTX 3060, RTX 4060 y superiores).
- GPU de datacenter o professional: no se especifican; cualquier A100, H100 o L40S puede ejecutarlo, aunque con mucho margen sobrante.
- Despliegue: `transformers` con `custom_code` y una build fijada de transformers (commit `394b1a0eaa8e6199e372334da0aff3753a117fdb`) porque las versiones estandar pueden no reconocer `model_type` de Qwen3.5. Requiere `torch`, `accelerate`, `tokenizers>=0.22` y `safetensors>=0.7`.
- Opciones de ecosistema como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Macro-F1 (model card) | Licencia |
|---|---|---|---|---|---|
| HaloGuard2.0-0.8B (Stream) | 0.75B | 2.048 | Ingles | 83.6 (held-out 83.3) | Apache 2.0 |
| Qwen3Guard-Stream | 0.6B a 27B segun variante | No disponible | No disponible | 2.65 a 4.81 puntos por debajo, segun la model card | No disponible |
| HaloGuard2-Gen-0.8B | 0.75B (misma base) | No disponible | No disponible | 90.9 en harmfulness de prompts | Apache 2.0 |
| HaloGuard2-MultiStream-0.8B | 0.75B (misma base) | No disponible | 17 idiomas | No disponible | No disponible |

Los datos de Qwen3Guard-Stream, HaloGuard2-Gen-0.8B y HaloGuard2-MultiStream-0.8B provienen de la propia model card de HaloGuard2.0-0.8B; no se dispone de resultados independientes.

## Limitaciones y advertencias

- Solo cubre respuestas en ingles; no debe usarse para moderar outputs en castellano u otros idiomas sin validacion adicional.
- Contexto maximo de 2.048 tokens: respuestas mas largas (o prompts largos) quedan fuera de la ventana.
- Es un guard de salida: no esta disenado para evaluar prompts de entrada.
- Requiere una version concreta de `transformers` (commit fijado) para reconocer la arquitectura Qwen3.5; las distribuciones estandar pueden fallar con `model_type` KeyError.
- La regla de servicio (umbrales 0.975 y 0.70) debe recalibrarse para cada dominio; los valores publicados no estan garantizados como optimos para contextos distintos de los seis benchmarks evaluados.
- Riesgo de falsos positivos y falsos negativos: la model card no publica tasas de falsa alarma ni curvas ROC por separado.
- Sesgos y comportamiento en dominios especializados (legal, medico, ciberseguridad) no estan documentados.
- Los benchmarks son publicados por el propio autor; no se han identificado evaluaciones independientes en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- El modelo tiene 66 descargas y 1 like en el Hub; no debe asumirse un grado de validacion comunitaria elevado.

## Enlaces

- Hugging Face: https://huggingface.co/astroware/HaloGuard2.0-0.8B
- HaloGuard2-MultiStream-0.8B: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard2-Gen-0.8B: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- HaloGuard EU (modelo alojado): https://astroware.ai/haloguard-eu
- Filtro de privacidad (PII): https://astroware.ai/haloguard-eu/privacy-filter
- Comprobador de PII gratuito: https://astroware.ai/pii-checker
- Web del autor: https://astroware.ai
- Referencia arXiv citada en las etiquetas del Hub: arxiv:2611.02134 (solo se referencia el identificador; no se dispone de titulo ni contenido)
- Modelo base: Qwen/Qwen3.5-0.8B (https://huggingface.co/Qwen/Qwen3.5-0.8B)
