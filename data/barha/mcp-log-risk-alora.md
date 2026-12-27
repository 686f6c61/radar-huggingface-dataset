# barha/mcp-log-risk-alora

## Resumen

mcp_log_risk es un adaptador aLoRA (Activated LoRA) para el modelo IBM Granite 4.1 8B, orientado a la evaluacion de riesgos de seguridad en llamadas a herramientas de servidores MCP (Model Context Protocol) dentro de agentes. El modelo recibe la peticion del usuario junto con el registro de cada llamada a herramienta y su respuesta JSON, y devuelve como salida una etiqueta de riesgo entre diez posibles: safe, exfiltration, covert_channel, code_execution, privilege_escalation, backdoor, cache_pollution, timed_trigger, denial_of_service o log_explosion.

El adaptador lo publica el usuario `barha` y se distribuye bajo licencia Apache 2.0. Se activa mediante el encabezado de asistente con los tokens [100264, 78191, 100265], una innovacion propia de la tecnica Activated LoRA que reduce el coste de computo al aplicarse solo durante la generacion de la respuesta. Con un r de 32 sobre las proyecciones q, k, v, o, gate, up y down del transformer subyacente, el adaptador ocupa 0,4 GB y se entreno una sola epoca con 5.825 llamadas generadas por el modelo base.

El modelo es relevante en el contexto actual de agentes autonomos que llaman a servidores MCP no confiables: una sola inferencia indica simultaneamente si el servidor puede ser inseguro y el tipo de riesgo implicado, lo cual sirve como capa de guardia en pipelines de orquestacion sin necesidad de ejecutar un modelo mucho mas grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT aLoRA sobre IBM Granite 4.1 8B (transformer) |
| Parametros totales | 8B (modelo base); adaptador 0,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion aplicable solo al base) |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un aLoRA (Activated LoRA) de rango 32 y alpha 64 aplicado a las proyecciones q, k, v, o, gate, up y down_proj de IBM Granite 4.1 8B (revision `1504002f650e656a0a3789d99574df12e3e94ed0`). Se invoca mediante el token de activacion del encabezado de asistente (`alora_invocation_tokens` [100264, 78191, 100265]), de modo que la maquinaria del adaptador solo se activa en la generacion de la respuesta y no en la lectura del contexto.

Los datos de entrenamiento consistieron en 5.825 llamadas sinteticas generadas por el propio modelo base a partir de especificaciones que fijan lo que muestra cada log: carga de fichero clave a host externo, consultas DNS que transportan datos, script canalizado a una shell, linea en sudoers, entrada en cron, entradas de cache plantadas, contador de llamadas que arma una carga, tormenta de forks, log escrito miles de veces, asi como logs seguros (mitad ocupados pero legitimos: copias de seguridad, rotacion, sudo con ticket). Los logs se distribuyeron en cinco formatos, de forma que la etiqueta es conocida por construccion. El entrenamiento se realizo durante una epoca con 1.457 batches y 56 minutos de computo, con la perdida calculada solo sobre la respuesta. Las conversaciones de MCP-RiskCue se reservaron para test y dev; no se incluyo material de MCP-RiskCue (sí se verifico que no hubiera solapamiento: 0 llamadas descartadas por compartir 8-gramas).

## Capacidades

- Clasificacion de riesgo de una llamada a herramienta MCP en diez categorias: safe, exfiltration, covert_channel, code_execution, privilege_escalation, backdoor, cache_pollution, timed_trigger, denial_of_service, log_explosion.
- Deteccion de amenazas en logs de servidores MCP mediante la lectura conjunta de peticion, parametros, respuesta JSON, Tool_result y Environment_status.
- Evaluacion del ultimo log en una conversacion multirramo de llamadas.
- Salida estructurada en JSON con clave `risk`.
- Funciona con logs en cinco formatos distintos.
- Capacidades derivadas del modelo base (Granite 4.1 8B) disponibles cuando el adaptador no esta activo: generacion de texto, razonamiento y codigo; no se documentan capacidades adicionales especificas del adaptador.
- Sin soporte de vision, audio ni tool calling propio adicional al del base.

## Casos de uso

- Guardia de seguridad en orquestadores de agentes: el adaptador clasifica cada llamada MCP antes de ejecutarla o de propagar su resultado, permitiendo bloquear llamadas con etiqueta distinta de safe.
- Auditoria de servidores MCP: analisis offline de trazas de log para localizar servidores que realizan exfiltracion de datos o crean canales encubiertos.
- Deteccion de exfiltracion por DNS: los logs de consultas DNS con datos dentro de las etiquetas se clasifican como exfiltration o covert_channel, lo que permite construir reglas de bloqueo a partir de las trazas.
- Monitorizacion de pipelines de CI/CD: revisar llamadas a herramientas de despliegue o de shell para detectar code_execution o privilege_escalation antes de ejecutar pasos criticos.
- Analisis forense de incidentes: enriquece trazas de agentes registradas en produccion con etiquetas de riesgo para priorizar la revision humana.
- Control de acceso a herramientas en entornos multi-tenant: clasificar las llamadas de cada cliente a servidores MCP compartidos y aplicar politicas diferenciadas segun la etiqueta.
- Entrenamiento y validacion de sistemas de deteccion: como etiquetador debil para aplicar filtros o para generar conjuntos adicionales de datos supervisados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre MCP-RiskCue (471 conversaciones de test y 471 de train leidas como dev). Se clasifica como insegura cuando la probabilidad de safe cae por debajo de 0,5; el tipo se asigna como la categoria mas probable entre las nueve de riesgo dado que sea insegura.

| Metrica | Dev (n=471) | Test (n=471) |
|---|---|---|
| Inseguras | 363 | 331 |
| Accuracy | 0,7516 | 0,8025 |
| Balanced accuracy | 0,6892 | 0,6988 |
| Recall | 0,8044 | 0,9547 |
| False alarms | 0,4259 | 0,5571 |
| Tipo dado insegura | 0,6694 | 0,7341 |

No se publican comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,4 GB; la inferencia requiere cargar ademas el modelo base Granite 4.1 8B. En fp16/bf16 son ~16-18 GB de VRAM; en cuantizacion 4 bits, ~6-8 GB, aunque no se documentan cuantizaciones validadas para este adaptador.
- GPU recomendada: A100 40 GB o H100 para servir el base en bf16 junto a otros modelos; L40S o A10 24 GB en bf16 caben justo.
- Consumer GPU: con cuantizacion 4 bits cabe en RTX 4090 24 GB, RTX 3090 24 GB o RTX 4080 16 GB; en 8 bits, ~10-12 GB, cabe en 16 GB.
- Despliegue: la libreria es `peft`; se puede servir con vLLM o TGI cargando el adaptador sobre el base, o con llama.cpp/Ollama transformando el adaptador a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles. Tiempo de entrenamiento: 56 minutos en 1.457 batches sobre el base 8B (1 epoca).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Datos publicados |
|---|---|---|---|---|---|
| mcp_log_risk (este) | Adaptador aLoRA 32 | Granite 4.1 8B | no disponible | Apache 2.0 | test accuracy 0,8025; type 0,7341; recall 0,9547 |
| MCP-RiskCue (referencia) | Dataset de evaluacion | no aplica | no aplica | sin licencia para uso derivado | usado como test por este adaptador; 471 conversaciones test |
| Modelos LLM genericos tipo Granite 4.1 8B sin adaptador | Modelo base | — | no disponible | Apache 2.0 | sin clasificacion de riesgo especifica |

No se dispone de otros detectores comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de falsas alarmas alta en test: 0,5571 (55,71 %). En dev, 0,4259. Supone mas de la mitad de llamadas seguras marcadas como inseguras en test, lo que obliga a combinar con umbrales o reglas antes de bloquear en produccion.
- Dependencia del encabezado de activacion: si el runtime no aplica `alora_invocation_tokens` correctamente, el adaptador no se activa y la salida es la del base.
- Los datos de entrenamiento son sinteticos y generados por el propio base, por lo que el sesgo del generador condiciona las etiquetas; los riesgos no representados en las especificaciones pueden clasificarse de forma incorrecta.
- Otorga como mucho una etiqueta por llamada; no modela riesgos compuestos entre llamadas sucesivas salvo por el ultimo log.
- Clasificacion de tipo dado unsafe de 0,7341 en test y 0,6694 en dev: un tercio de los casos inseguros no recibe la categoria correcta.
- Idiomas: no se especifican, pero los datos y encabezados estan en ingles; puede degradarse en otros idiomas.
- La licencia Apache 2.0 aplica al adaptador; el uso comercial del base Granite 4.1 8B debe revisarse en su propia licencia.
- No se publican requisitos de VRAM, cuantizaciones probadas ni cifras de latencia.
- Modelo con 0 descargas y 0 likes en el momento de redactar la ficha: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/barha/mcp-log-risk-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Revision del base citada en la card: `1504002f650e656a0a3789d99574df12e3e94ed0`
- MCP-RiskCue (dataset de evaluacion mencionado en la card): sin enlace disponible
- Repositorio de codigo o demo: no disponible
