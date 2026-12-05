# designbakery303/inkling2-mini-ft-halo-ckpt21000

## Resumen

Inkling-2-Mini ft-inkling (ckpt-21000) es un ajuste fino supervisado con LoRA (LoRA-SFT) del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer denso de 26.386.412.544 parametros (aproximadamente 26,4 mil millones). Lo desarrolla el usuario `designbakery303` y esta orientado a un dominio muy concreto: preguntas y respuestas legales en ucraniano, con citas extraidas del registro judicial electronico ucraniano (ЄДРСР) y marcadores numericos de referencia.

El modelo resuelve un problema de alineacion de citas en respuestas juridicas: el ajuste se realizo sobre 42.219 filas normalizadas de Q&A legales en ucraniano que incluyen citas extractivas, marcadores `[n]` y respuestas de rechazo (refusals). Segun la model card, el checkpoint final alcanza un 77,4% de acierto en un conjunto de 106 casos en vivo con solo 3 falsas citas, aunque empeora drasticamente en el holdout en ingles/Colorado (2,7%), lo que sugiere que la transferencia cross-lingual no se sostiene al completar la epoca.

Es relevante ahora como caso de estudio de SFT de epoca completa sobre un modelo de ~26B: muestra el clasico compromiso entre sobreajuste al dominio objetivo y degradacion de capacidades generales o de otro idioma. El repositorio es privado (acceso bajo peticion al propietario) y el modelo se distribuye en safetensors bf16 con los adaptadores ya fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Inkling-2-Mini; detalles internos no disponibles) |
| Parametros totales | 26.386.412.544 (~26,4B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Ucraniano (entrenamiento); ingles parcial segun holdout; lista oficial no disponible |
| Licencia | other (repositorio privado, acceso bajo peticion) |
| Formato de pesos | safetensors (bf16, adaptadores LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer denso de 26,4B parametros. Sobre esa base se aplico un ajuste fino supervisado con LoRA (etiqueta `lora-sft`) y posteriormente se fusionaron los adaptadores en los pesos, resultando en un checkpoint unico en bf16. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si hubo fases de RLHF o DPO.

El dataset de ajuste consta de 42.219 filas normalizadas de Q&A legales en ucraniano, con citas del registro ЄДРСР, citas extractivas literales, marcadores `[n]` para referenciar fuentes y respuestas de rechazo explicitas. El entrenamiento se prolongo hasta completar una epoca (checkpoint 21000). La model card documenta una innovacion metodologica relevante: el uso de un verificador congelado (frozen verifier) para medir la alineacion de citas, y la constatacion de que un conjunto de 106 preguntas es un mal proxy (una sola pregunta pesa aproximadamente 84 veces mas que el resto), lo que explica la divergencia entre metricas en vivo y holdout.

## Capacidades

- Generacion de texto y respuesta a preguntas en el dominio legal ucraniano.
- Citacion extractiva con marcadores numericos `[n]` vinculados a fuentes del registro ЄДРСР.
- Comportamiento de rechazo (refusal) ante consultas fuera de alcance o sin base documental.
- Razonamiento multi-turno heredado del modelo base (no verificado en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas; el holdout en ingles/Colorado se degrada hasta el 2,7% de acierto.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistencia juridica en ucraniano: el modelo responde consultas legales citando resoluciones del registro ЄДРСР mediante marcadores `[n]`, lo que permite verificar cada afirmacion contra la fuente original.
- Generacion de borradores de escritos con jurisprudencia: adecuado para producir textos que referencien sentencias concretas, siempre con revision humana dado el riesgo de falsa citacion (3 casos detectados en 106).
- Filtrado y clasificacion de consultas ciudadanas: el comportamiento de rechazo entrenado (35,3% de acierto en refusal) permite derivar consultas fuera de dominio a un humano.
- Investigacion sobre SFT y sobreajuste: el checkpoint sirve como caso de estudio reproducible del compromiso entre rendimiento en dominio y degradacion cross-lingual, con metricas documentadas por checkpoint.
- Evaluacion de sistemas de citacion verificable: util para probar pipelines de verificacion automatica de referencias legales contra bases de datos oficiales.
- Prototipado de asistentes legales de nicho: para equipos que trabajen en ucraniano y necesiten un modelo afinado con citas estructuradas, aunque el acceso privado limita su uso a quien obtenga permiso del propietario.

## Benchmarks y rendimiento

Resultados publicados en la model card (verificador congelado):

| Checkpoint | 106 casos en vivo (PASS) | Holdout PASS (627) | Refusal (204) |
|---|---|---|---|
| pilot-2100 (10% datos) | 7,6% | 61,4% [57,6–65,2] | 0% |
| ckpt-10500 (50% datos) | 19,8% | 3,2% | 63% |
| ckpt-21000 (este modelo) | 77,4% (3 FALSE_CITATION) | 2,7% [1,4–4,0] | 35,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 52,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24GB con sharding).
- En consumer GPU: no cabe en una sola RTX 4090 en bf16; requeriria cuantizacion (no publicada) o reparto entre varias GPU.
- Opciones de despliegue: no documentadas en la model card; al ser safetensors estandar, es compatible con vLLM, TGI o transformers, aunque no hay confirmacion del autor.
- Latencia y throughput: no disponibles.
- Nota de serving: es necesario anadir manualmente la cabecera del asistente (`<|message_model|><|content_text|>`), ya que `add_generation_prompt=True` no la inserta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini ft-inkling ckpt-21000 | ~26,4B | no disponible | other (privada) | bajo peticion |
| Inkling-2-Mini (base) | ~26,4B | no disponible | no disponible | no disponible |
| Alternativas de ~27B open source (p. ej. familia Qwen o Gemma) | 27-32B | 32K-128K tipico | Apache 2.0 / licencia propia | publica |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Sobreajuste severo al dominio: el holdout en ingles/Colorado cae al 2,7%, frente al 61,4% del checkpoint piloto; la transferencia cross-lingual no se sostiene con una epoca completa.
- Riesgo de falsa citacion: se detectaron 3 casos FALSE_CITATION en 106 pruebas en vivo; en produccion juridica esto es critico y exige verificacion humana.
- Tasa de rechazo moderada (35,3%): el modelo puede rechazar consultas validas o, a la inversa, responder sin base suficiente.
- Sesgos: no documentados; el dataset se limita a fuentes legales ucranianas, con el sesgo inherente a esa jurisdiccion y a la seleccion de casos.
- Idiomas: practicamente limitado al ucraniano; el rendimiento en otros idiomas no esta garantizado.
- Licencia restrictiva: licencia "other" con repositorio privado; el uso comercial requiere autorizacion explicita del propietario.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar tareas de documento largo con garantias.
- El conjunto de 106 casos en vivo es un proxy poco fiable (una pregunta pesa ~84x), por lo que las cifras de exito deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/designbakery303/inkling2-mini-ft-halo-ckpt21000
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini (referenciado en la model card; disponibilidad no verificada)
- Documentacion del estudio: `comms/STATE.md` dentro del repositorio del modelo (acceso privado)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
