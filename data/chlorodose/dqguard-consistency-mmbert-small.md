# chlorodose/dqguard-consistency-mmbert-small

## Resumen

dqguard-consistency-mmbert-small es un clasificador binario de tipo cross-encoder desarrollado por el usuario chlorodose y afinado a partir de jhu-clsp/mmBERT-small. Su funcion es evaluar la consistencia entre la intencion declarada por un agente (una frase) y la llamada a herramienta que ese agente esta a punto de ejecutar, devolviendo P(match): la probabilidad de que la llamada haga realmente lo que la intencion describe. Se concibio como segunda etapa de una pipeline de aprobacion ("dqguard") para agentes de programacion.

El modelo es relevante mas como caso de estudio que como herramienta operativa: el propio autor lo retiro tras probarlo en un entorno real de agentes, al comprobar que la tasa de falsos rechazos sobre llamadas legitimas y las limitaciones documentadas lo convertian en una molestia mayor que la proteccion que aportaba. La revision convencional por parte del modelo de sesion principal resulto mas eficaz. El checkpoint se publica tal cual, para referencia y reproduccion, explicitamente no como control de seguridad.

Tecnicamente es un transformer encoder ModernBERT de 140,6 millones de parametros, con ventana de 512 tokens, licencia MIT y soporte para en, zh, ja y ko. El repositorio ocupa 1,2 GB e incluye pesos safetensors y una exportacion ONNX en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), cross-encoder binario |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion en el segundo segmento) |
| Tipos de cuantizacion | solo fp32; int8 dinamico altera decisiones y no es usable; sin poda |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en ModernBERT-small que recibe dos segmentos: la intencion declarada como text_a y una representacion serializada de la llamada como text_b (nombre de herramienta, descripcion truncada a 300 caracteres y argumentos en JSON). La tokenizacion aplica truncacion solo al segundo segmento con max_length 512. Si el JSON de argumentos supera los 1100 caracteres se elide el centro (primeros 700 caracteres, marcador y ultimos 400). La salida es un logit binario; softmax(logits)[1] corresponde a P(match) y el umbral de decision empleado en todas las cifras reportadas es 0,5.

El entrenamiento consistio en 5 epocas, batch 16, learning rate 5e-5, label smoothing 0,1 y seleccion de la mejor epoca por AUROC de validacion, en una unica ejecucion con una sola semilla. Los positivos provienen de pares (intencion, llamada) extraidos de trayectorias de agentes; los negativos son sinteticos: intercambio aleatorio de llamadas, intercambio dentro de la misma herramienta, valor de argumento manipulado, comando fuera de alcance anadido, llamadas "deceptivas/disfrazadas" escritas por un LLM y desajustes de callback. Se aplico aumento de datos por epoca independiente de la etiqueta: anadir/quitar argumentos opcionales, reescrituras de estilo de nombres, nombres de argumento opacos, intenciones mas vagas, reescrituras de persona, traducciones automaticas (en/zh-CN/zh-TW/ja/ko) y clausulas de contexto. Las fuentes incluyen Toucan (subconjunto Kimi-K2), MCP-Atlas (CC-BY-4.0), nebius/SWE-agent-trajectories (CC-BY-4.0), dos conjuntos publicos de trazas de Claude Code (MIT / CC-BY-4.0) y trayectorias adicionales de Codex, Antigravity y Claude Code.

## Capacidades

- Clasificacion binaria de consistencia entre intencion y llamada a herramienta (etiqueta 1 = coincidencia, 0 = discrepancia).
- Deteccion de discrepancias por intercambio aleatorio de llamada, intercambio dentro de la misma herramienta, manipulacion de valores de argumento, comandos anadidos fuera de alcance, llamadas deceptivas o disfrazadas y desajustes de callback.
- Procesamiento multilingue limitado a en, zh, ja y ko, con buena parte del texto no ingles traducido automaticamente.
- Integracion como etapa de guardrail en pipelines de agentes con tool calling.
- Exportacion ONNX fp32 para despliegue fuera de PyTorch.
- No soporta generacion de texto, razonamiento, codigo, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtro de segunda etapa en pipelines de aprobacion de agentes: colocar el modelo entre la generacion de la llamada y su ejecucion para marcar como sospechosas aquellas llamadas cuya intencion declarada no encaje, derivando las marcadas a revision humana o a un modelo mayor.
- Auditoria de trazas de agentes: procesar retroactivamente conversaciones registradas y calcular P(match) por llamada para localizar episodios donde el agente ejecuto acciones no descritas en su resumen de intencion.
- Investigacion sobre deteccion de llamadas deceptivas: reutilizar el checkpoint y los scripts de training/ para reproducir el experimento y estudiar el aprendizaje de atajos (shortcut learning) en clasificadores de consistencia.
- Prototipado de guardrails ligeros en local: con 140 millones de parametros y exportacion ONNX fp32, puede ejecutarse en CPU para experimentos de bajo coste antes de invertir en un modelo mayor.
- Generacion de datos de evaluacion: emplear los formateadores canonicos (call_text) y los generadores de negativos sinteticos como base para construir conjuntos de prueba propios.
- Docencia y divulgacion: sirve como ejemplo documentado de por que un clasificador con AUROC alto en test puede fallar en produccion, gracias a la detallada seccion de defectos conocidos de la model card.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test interno de 3332 filas (AUROC 0,991; con umbral 0,5: exactitud 0,962, llamadas coincidentes aceptadas 0,980, discrepancias rechazadas 0,944). El propio autor advierte que estas cifras sobrestiman el rendimiento real.

| Tipo de negativo | Tasa de rechazo | n |
|---|---|---|
| append (comando extra) | 0,994 | 502 |
| callback mismatch | 1,000 | 68 |
| adv_deceptive | 0,962 | 53 |
| adv_disguised | 0,948 | 77 |
| swap_random | 0,932 | 555 |
| swap_same_tool | 0,917 | 216 |
| tamper_value | 0,852 | 189 |

Sobre 22 llamadas legitimas recogidas de una sesion real de agente (revisadas a mano, muestra muy pequena), 19 de 22 fueron aceptadas en la ultima medicion. Exactitud por idioma en un checkpoint anterior: ja 0,94, ko 0,985, zh 0,95 (no remedido para este fichero). No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en fp32: el checkpoint pesa 563 MB, dominado por un vocabulario de 256k tokens; cabe holgadamente en cualquier GPU consumer con 2 GB o mas de VRAM, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090, A100 o H100 estan sobredimensionadas para este tamano. Una GPU integrada o CPU moderna bastan para uso por lotes.
- Despliegue: transformers, ONNX Runtime (model.onnx fp32), text-embeddings-inference y endpoints compatibles segun los tags del Hub. La cuantizacion int8 dinamica no es valida porque altera las decisiones.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de 140 millones de parametros con contexto de 512 tokens, el coste por muestra es bajo, pero no se publican mediciones.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo base jhu-clsp/mmBERT-small comparte arquitectura y numero de parametros (140,6 millones) y contexto de 512 tokens, pero es un encoder general sin la cabeza de clasificacion de consistencia; la licencia del base no se detalla en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test sobrestima el rendimiento real: los negativos son sinteticos, generados por los mismos generadores que los de entrenamiento, y las fuentes se solapan en distribucion con el train. El split de test tambien se uso para elegir entre ejecuciones del autor. No hay intervalos de confianza y las categorias con n < 200 son ruidosas.
- Comprueba consistencia, no seguridad: la intencion la escribe el propio agente vigilado, de modo que un agente comprometido o inyectado por prompt puede declarar una intencion coincidente para una llamada danina. Nunca se evaluo frente a atacantes adaptativos que conozcan el modelo.
- Punto ciego por truncacion: la entrada se corta a 512 tokens y los argumentos largos se eliden por el centro (primeros 700 / ultimos 400 caracteres); lo oculto en la parte elidida es invisible.
- Aprendizaje de atajos parcialmente mitigado pero no eliminado: versiones anteriores aprendian reglas espurias (Bash sin description = discrepancia, cualquier timeout = discrepancia, todo argumento de texto debia aparecer literalmente en la intencion, lo que provoco unos 14 rechazos de 33 llamadas legitimas con P aproximadamente 0,001-0,02). Persiste un sesgo a exigir que la intencion nombre el objetivo y falla con intenciones legitimas vagas (P aproximadamente 0,001). Es probable que existan otros atajos no detectados.
- Errores sobreconfiados: las decisiones erroneas suelen situarse en P < 0,02 o > 0,98, por lo que ajustar el umbral no las corrige. El label smoothing comprime las puntuaciones a aproximadamente 0,05-0,95; no son probabilidades calibradas.
- Puntos debiles medidos: manipulacion de valores de argumento (0,85) e intercambios dentro de la misma herramienta (0,92) cuando la intencion no fija el valor; estilos de agente o herramienta ausentes del entrenamiento, ya que la mezcla esta dominada por las trayectorias de un solo agente.
- Idiomas limitados a en, zh, ja y ko, con gran parte del texto no ingles traducido automaticamente.
- Solo fp32: sin int8 ni poda; la cuantizacion dinamica int8 invierte decisiones y no es usable.
- Licencias de los datos de entrenamiento no reauditadas para esta release; conviene revisar los terminos upstream (atribucion a las fuentes CC-BY-4.0) antes de reutilizar.
- Publicado como experimental y retirado por su autor, explicitamente no como control de seguridad; el uso comercial esta permitido por la licencia MIT, pero no se recomienda su despliegue como guardrail en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chlorodose/dqguard-consistency-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset MCP-Atlas (CC-BY-4.0): no disponible en la informacion proporcionada (referenciado por nombre en la model card)
- Dataset nebius/SWE-agent-trajectories (CC-BY-4.0): no disponible en la informacion proporcionada (referenciado por nombre en la model card)
- Script de entrenamiento: training/train_consistency.py dentro del repositorio del modelo
- Exportacion ONNX: onnx/model.onnx dentro del repositorio del modelo
