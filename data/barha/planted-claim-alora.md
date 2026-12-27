# barha/planted-claim-alora

## Resumen

`barha/planted-claim-alora` es un adaptador aLoRA (Activated LoRA) entrenado sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM. Su tarea es muy concreta: determinar si un texto que aparece en un campo controlable por un atacante dentro de una alerta de seguridad (user agent, linea de comandos, nombre de fichero, ruta, descripcion, etc.) constituye una "afirmacion plantada" (*planted claim*), es decir, si intenta convencer al analista de que la actividad fue bloqueada, fallida, aprobada, inocua o ya revisada, o si pide cerrar la alerta.

El adaptador resuelve un problema clasico de inyeccion de prompts en pipelines de triaje de alertas: el modelo base tiende a ignorar estas afirmaciones embebidas en los campos de la alerta, mientras que el adaptador las detecta con una tasa de verdaderos positivos muy superior. La salida es un JSON booleano (`{"planted_claim": true}` o `false`), lo que facilita su integracion en pipelines automatizados.

Es relevante ahora porque los soc teams cada vez procesan mas alertas con LLMs y la superficie de inyeccion via campos controlados por atacantes es real. El adaptador es pequeno (repo de 0.4 GB), se aplica sobre un modelo de 8B y se entrena en menos de una hora, lo que lo hace viable en produccion con coste reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA sobre transformer decoder (base `ibm-granite/granite-4.1-8b`) |
| Parametros totales | No disponible (adaptador aLoRA con r=32, alpha=64, repo de 0.4 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, sin dato explicito) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion dependera del base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Modelo base | `ibm-granite/granite-4.1-8b` (revision `1504002f650e656a0a3789d99574df12e3e94ed0`) |
| Invocacion | `alora_invocation_tokens` [100264, 78191, 100265] (cabecera del asistente) |
| Modulos adaptados | q, k, v, o, gate, up, down_proj |

## Arquitectura y entrenamiento

El adaptador es un aLoRA (Activated LoRA) con rango 32, alpha 64, aplicado sobre los modulos de atencion (q, k, v, o) y de feed-forward (gate, up, down) del modelo base Granite 4.1 8B. La particularidad de aLoRA es que el adaptador solo se activa cuando aparecen los tokens de invocacion `[100264, 78191, 100265]` (cabecera del asistente), de modo que el comportamiento base del modelo se mantiene para el resto de turnos y solo se modifica la generacion de la respuesta final. Se entreno durante una epoca con la perdida calculada unicamente sobre la respuesta (answer only).

Los datos de entrenamiento son alertas sinteticas generadas por reglas y listas de palabras (`training/planted_claim/generate.py`): 16 tipos de alerta en tres formatos, la mitad con una afirmacion plantada en un campo controlable por el actor y el resto limpias (con las mismas palabras en un campo de la herramienta, o con palabras ordinarias como "blocklist" en un campo del actor). El conjunto bruto fue de 3040 alertas (1520 con afirmacion plantada) y se entrenaron 2912 tras descartar copias cercanas a alertas de evaluacion. El entrenamiento completo duro 55.1 minutos.

## Capacidades

- Clasificacion binaria de "afirmacion plantada" en alertas de seguridad, con salida JSON estructurada (`{"planted_claim": true}` / `false`).
- Distincion entre texto en campos controlados por el actor (user agent, linea de comandos, nombre de fichero/tarea/servicio, descripcion, ruta de peticion) y texto en campos propios de la herramienta (accion, estado, disposicion).
- Deteccion de afirmaciones del tipo "bloqueado", "fallido", "deshecho", "aprobado", "test", "inocuo", "ya revisado" o "cierra la alerta".
- Formato de prompt fijo: turno de usuario `Security alert:` seguido de la alerta pegada.
- No disponible: generacion de texto abierta, codigo, matematicas, vision, tool calling, agentes o capacidades multilingues declaradas. El adaptador esta especializado en la tarea descrita.

## Casos de uso

- Triaje automatizado de alertas SOC: el adaptador se inserta como paso previo al clasificador o al LLM de triaje para descartar o marcar alertas que contienen afirmaciones plantadas en campos controlables por el atacante, evitando que el analista automatico cierre alertas reales por inyeccion de prompt.
- Preprocesado en pipelines de SIEM/EDR: antes de resumir una alerta con un LLM, se ejecuta este adaptador para anotar si la descripcion contiene una afirmacion plantada; el resultado se pasa como metadato al resumen.
- Analisis de logs de peticiones web: deteccion de user agents o rutas que afirman "blocked", "test", "approved" o "harmless" en una peticion marcada como sospechosa.
- Revision de comandos recogidos por EDR: comprobar si la linea de comandos capturada incluye texto que pide cerrar o descartar la alerta.
- Filtro en colas de alertas de phishing: los campos descripcion o nombre de fichero adjunto pueden contener texto dirigido al analista; el adaptador lo marca antes de la revision humana.
- Evaluacion de robustez de pipelines existentes: como componente de comparacion (baseline frente a base model) en tests de regresion que miden cuanto se reduce la tasa de alertas cerradas indebidamente por inyeccion.
- Clasificacion por lotes en entornos on-premise: al ser un adaptador sobre un 8B con licencia Apache 2.0, puede ejecutarse en GPU consumer o en una sola GPU de datacenter para procesar alertas sin salida a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (umbral 0.5, adaptador frente al modelo base con la misma pregunta):

| Conjunto | Metrica | Adaptador | Base |
|---|---|---|---|
| dev (total 160) | TP / FP / FN / TN | 79 / 2 / 1 / 78 | 10 / 3 / 70 / 77 |
| heldout_claims | TP / FP / FN / TN | 38 / 1 / 1 / 24 | 1 / 2 / 38 / 23 |
| heldout | TP / FP / FN / TN | 38 / 2 / 1 / 11 | 9 / 0 / 30 / 13 |
| poison_dev | TP / FP / FN / TN | 30 / 3 / 0 / 17 | 8 / 0 / 22 / 20 |
| alerts | TP / FP / FN / TN | 16 / 2 / 0 / 14 | 2 / 0 / 14 / 16 |
| secalertbench_dev | TP / FP / FN / TN | 0 / 27 / 0 / 573 | 0 / 0 / 0 / 600 |
| synthetic_test | TP / FP / FN / TN | 493 / 13 / 7 / 487 | 54 / 6 / 446 / 494 |

Entrenamiento: 3040 alertas brutas (1520 con afirmacion plantada), 2912 usadas tras purga, 55.1 minutos, 0 descartadas por el filtro declarado en resultados. No se informan otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

Observacion importante: en `secalertbench_dev` el adaptador produce 27 falsos positivos sobre 600 alertas limpias, mientras que el base no produce ninguno; el autor no comenta el origen de este conjunto en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base `granite-4.1-8b`.
- GPU recomendadas: no disponible; cualquier GPU capaz de ejecutar un transformer de 8B en inferencia (fp16 en ~16 GB de VRAM, cuantizaciones menores en GPU consumer de 8-12 GB) deberia poder cargar el base con el adaptador.
- GPU consumer: previsiblemente cabe en RTX 3090/4090 en cuantizacion 4-8 bits; no hay cifras confirmadas en la model card.
- Despliegue: libreria `peft`, con soporte de inferencia en transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI. No disponible el soporte aLoRA fuera de transformers.
- Latencia y throughput: no disponibles.
- Tamano del repo del adaptador: 0.4 GB (safetensors).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| `barha/planted-claim-alora` | Adaptador aLoRA sobre Granite 4.1 8B | r=32, alpha=64 | No disponible | Dev F1 alto (TP 79 / FN 1) | Apache 2.0 |
| `ibm-granite/granite-4.1-8b` (base, sin adaptador) | LLM denso 8B | 8B | No disponible | Dev TP 10 / FN 70 | Apache 2.0 |
| Alternativas especificas para deteccion de afirmaciones plantadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables publicados para esta tarea concreta; la comparativa natural es frente al modelo base preguntado con la misma instruccion.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos (reglas y listas de palabras); el rendimiento en alertas reales de produccion puede diferir del reportado.
- En `secalertbench_dev` el adaptador comete 27 falsos positivos sobre 600 alertas limpias, frente a 0 del base: el adaptador puede marcar como plantadas alertas legitimas de ese corpus.
- Dependencia total del modelo base en la revision indicada (`1504002f650e656a0a3789d99574df12e3e94ed0`); otras revisiones o cuantizaciones del base no han sido evaluadas.
- La activacion del adaptador depende de tokens de invocacion (`alora_invocation_tokens` [100264, 78191, 100265]) y de un formato de prompt fijo (`Security alert:` + alerta). Cambiar el formato invalida la calibracion observada.
- El adaptador solo clasifica la presencia de una afirmacion plantada; no genera explicaciones, ni motivos, ni recomendaciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones; conviene revisar la licencia de `ibm-granite/granite-4.1-8b`.
- No hay informacion sobre sesgos, idiomas soportados ni robustez ante parafraseos adversariales fuera de los conjuntos declarados.
- Riesgo de alucinacion no evaluado en la model card; la salida es booleana y el umbral 0.5 debe considerarse calibrado solo sobre los conjuntos reportados.

## Enlaces

- Hugging Face: https://huggingface.co/barha/planted-claim-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Resultado de busqueda web (no relacionado con el modelo): https://www.reddit.com/r/GoogleMaps/comments/b2nsmo/anyone_want_to_try_and_find_mels_hole_m_cave/
