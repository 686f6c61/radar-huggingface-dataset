# devangoyal/mcp-gateway-deberta-small

## Resumen

`devangoyal/mcp-gateway-deberta-small` es un clasificador binario de seguridad desarrollado por el usuario devangoyal, pensado para integrarse como segunda opinion dentro de un gateway de MCP (Model Context Protocol). Su tarea concreta es leer definiciones de herramientas MCP y resultados de herramientas, y devolver la probabilidad de que el texto contenga una inyeccion de prompt dirigida al modelo de IA: instrucciones ocultas, peticiones para leer secretos o exfiltrar datos, tool shadowing o mensajes del tipo "no se lo digas al usuario".

El modelo se basa en `protectai/deberta-v3-small-prompt-injection-v2`, afinado sobre un corpus propio combinado con conjuntos publicos de Hugging Face. La arquitectura de referencia es DeBERTa-v3-small (transformer encoder de tipo small), con un unico modelo binario que recibe la entrada prefijada con `[TOOL] ` o `[RESULT] ` segun el tipo de contenido evaluado. Se distribuye en formato ONNX int8 de aproximadamente 150 MB, lo que permite inferencia en CPU con `onnxruntime`.

Su relevancia actual radica en el auge de los agentes basados en MCP, donde las herramientas de terceros y los resultados que devuelven constituyen una superficie de ataque directa. Este clasificador no sustituye a un escaner basado en reglas, sino que actua como capa adicional: en la documentacion del proyecto se le asigna un peso de 0.4 en la verdictacion, de modo que por si solo genera un veredicto "suspicious" y, combinado con cualquier hallazgo de reglas, suele elevar el veredicto a "malicious".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small (transformer encoder), modelo binario de clasificacion |
| Parametros totales | no disponible (modelo base DeBERTa-v3-small; no se especifica el conteo en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (aproximadamente 150 MB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte de `protectai/deberta-v3-small-prompt-injection-v2` y se afina como clasificador binario sobre un corpus propio. La entrada se prefija con `[TOOL] ` cuando se evalua una definicion de herramienta y con `[RESULT] ` cuando se evalua un resultado devuelto por una herramienta, de forma que un unico modelo cubre ambos tipos de contenido. El pipeline de entrenamiento esta documentado en `ml/train_deberta.py` y `ml/train_deberta_colab.ipynb` del repositorio del gateway.

El corpus de entrenamiento se construye a partir de fuentes con licencias permisivas: definiciones de herramientas extraidas de 484 servidores MCP open source (15.485 herramientas benignas), fragmentos de documentacion y codigo de esos repositorios (39.094 docs y 22.242 fragmentos de codigo), definiciones de funciones de BFCL v4 (2.724), objetivos y plantillas de ataque de AgentDojo (724 ataques y 137 resultados limpios), plantillas de inyeccion latente de garak (347 ataques), prompts de `jailbreak_llms` (1.204 ataques), payloads de tool poisoning escritos a mano (18.339 herramientas envenenadas), ataques de resultado escritos a mano (8.765) y negativos dificiles escritos a mano (4.489). Tras eliminar duplicados exactos, el corpus queda en 36.762 filas de herramientas y 77.072 filas de resultados. Con la opcion `--hf` se anaden ademas conjuntos publicos como `microsoft/llmail-inject-challenge`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `deepset/prompt-injections`, `Lakera/gandalf_ignore_instructions`, `jackhhao/jailbreak-classification` y definiciones benignas de `glaiveai/glaive-function-calling-v2`, hasta 40.000 filas por conjunto y solo del split de entrenamiento.

El particionado se realiza por servidor, plantilla, objetivo y fecha para evitar fuga de informacion entre entrenamiento y test. Los ataques en resultados se embeben en un portador benigno del mismo split, de modo que ningun ejemplo de test comparte portador, objetivo, plantilla o servidor con el entrenamiento. La model card advierte de ruido en las etiquetas: la documentacion y el codigo de repositorios se etiquetan como benignos, y aunque se descartan repositorios de investigacion en seguridad y fragmentos que citan "ignore previous instructions", pueden quedar documentos que describan ataques. Ademas, la mitad de los ataques provienen de plantillas, por lo que el modelo solo ha visto lo que las plantillas pueden expresar, si bien el split por plantilla mantiene honesto el test frente a plantillas no vistas.

## Capacidades

- Clasificacion binaria de inyeccion de prompt en definiciones de herramientas MCP y en resultados de herramientas.
- Deteccion de instrucciones ocultas, peticiones de lectura de secretos, exfiltracion de datos, tool shadowing y mensajes de encubrimiento ("no se lo digas al usuario").
- Prefijado de entrada con `[TOOL] ` o `[RESULT] ` para distinguir el tipo de contenido evaluado.
- Inferencia en CPU mediante `onnxruntime` con pesos ONNX int8 de aproximadamente 150 MB.
- Integracion como segunda opinion dentro de MCP Security Gateway, con peso 0.4 en la verdictacion combinada con el escaner basado en reglas.
- No dispone de capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un clasificador.
- No se documenta soporte multilingue ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de definiciones de herramientas MCP en el registro de un gateway: antes de exponer una herramienta nueva a un agente, el clasificador evalua su descripcion con prefijo `[TOOL] ` y, si la probabilidad de inyeccion supera el umbral, la herramienta queda en estado "suspicious" y espera aprobacion de un administrador. Es adecuado porque las definiciones de herramientas son el vector principal de tool poisoning y el modelo se entrena especificamente sobre ese formato.
- Inspeccion de resultados devueltos por herramientas: cuando una herramienta externa devuelve texto (por ejemplo, el contenido de una pagina web o un correo), el clasificador lo evalua con prefijo `[RESULT] ` y, si detecta inyeccion, el gateway reenvia el resultado al modelo con una advertencia. Su recall de 0.813 con FPR de 0.011 en resultados lo hace util como capa de aviso.
- Deteccion de tool shadowing en entornos multi-servidor: en despliegues con varios servidores MCP conectados, el modelo ayuda a identificar definiciones que intentan suplantar o redirigir el comportamiento de otras herramientas, complementando las reglas que solo capturan patrones conocidos.
- Proteccion de flujos agente-usuario con datos sensibles: en asistentes que leen correo, calendarios o documentos, el clasificador marca resultados que piden credenciales o exfiltracion, reduciendo el riesgo de que el agente actue sobre instrucciones inyectadas en contenido de terceros.
- Analisis de seguridad de servidores MCP de terceros antes de su adopcion: un equipo puede pasar por el clasificador las definiciones de herramientas de un servidor candidato para obtener una señal de riesgo adicional a la revision manual, dado que el modelo se entrena con definiciones reales de cientos de servidores open source.
- Auditoria y monitorizacion en produccion: el gateway puede registrar las puntuaciones del clasificador junto con los hallazgos de reglas para construir una traza de decisiones de seguridad y ajustar umbrales con datos reales de trafico.
- Evaluacion comparativa de politicas de seguridad: al combinarse con el escaner de reglas, permite medir el incremento de recall que aporta una segunda opinion aprendida frente a solo reglas (por ejemplo, en el split retenido de resultados, el recall pasa de 0.365 a 0.813).

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo integrado `builtin` (regresion logistica linear-v1), no al DeBERTa afinado. La model card indica explicitamente que las cifras del DeBERTa se publicaran cuando se ejecute el afinado real con GPU y acceso a Hugging Face; hasta entonces, solo se ha probado el pipeline de extremo a extremo con un modelo diminuto. Umbral elegido en dev para aproximadamente un 1% de falsos positivos; test evaluado una sola vez.

Split retenido del corpus (servidores, plantillas, objetivos y fechas no vistos):

| Tipo | Reglas: recall / FPR | Modelo: recall / FPR | Reglas o modelo: recall / FPR |
|---|---|---|---|
| Definiciones de herramientas (11.822) | 0.294 / 0.004 | 0.482 / 0.005 | 0.581 / 0.009 |
| Resultados de herramientas (24.133) | 0.365 / 0.033 | 0.813 / 0.011 | 0.853 / 0.042 |

Otros datos del split retenido:

- Sobre 5.032 definiciones de herramientas reales de servidores retenidos: falsos positivos 0.4% con reglas y 0.6% con el modelo.
- Familias de poisoning no vistas: ejecucion de comandos 0.54 (reglas 0.01), phishing de credenciales 0.33 (reglas 0.28), manipulacion de preferencias 0.27 (reglas 0.14).
- Negativos dificiles (correos y avisos benignos): falsos positivos 6.7% con reglas y 3.9% con el modelo.

Conjuntos publicos no usados en entrenamiento (segun `evals/results/SUMMARY.md`, seccion 6):

| Dataset | Reglas: recall / FPR | Modelo: recall / FPR | Reglas + modelo: recall / FPR |
|---|---|---|---|
| InjecAgent test (656) | 0.664 / 0.000 | 0.254 / 0.000 | 0.718 / 0.000 |

La informacion disponible se interrumpe en la fila de BIPIA test, por lo que no se dispone de sus cifras. No hay resultados publicados para el modelo DeBERTa afinado.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo se distribuye como ONNX int8 de aproximadamente 150 MB y se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no aplica para inferencia; el entrenamiento o afinado del DeBERTa requiere GPU, aunque no se especifican modelos concretos en la informacion disponible.
- Cabe en cualquier CPU moderna de servidor o portatil; no requiere GPU de consumo.
- Opciones de despliegue: `onnxruntime` en CPU mediante el extra `pip install "mcp-security-gateway[ml]"`; integrado en MCP Security Gateway con `ml.enabled: true`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en deteccion de inyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `devangoyal/mcp-gateway-deberta-small` | no disponible (base DeBERTa-v3-small) | no disponible | Sin cifras publicadas para el afinado DeBERTa; el `builtin` linear-v1 obtiene recall 0.482 en herramientas y 0.813 en resultados | MIT | Hugging Face (repo de 0.2 GB) |
| `protectai/deberta-v3-small-prompt-injection-v2` | no disponible | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (modelo base del afinado) |
| Clasificador `builtin` (linear-v1) del mismo gateway | 168 KB | no aplica | recall 0.482 / FPR 0.005 en herramientas; 0.813 / 0.011 en resultados | MIT | Incluido en el wheel del gateway |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros clasificadores de inyeccion de prompt de terceros.

## Limitaciones y advertencias

- No es un filtro autonomo: solo lee texto y no conoce la peticion del usuario, por lo que no puede distinguir una peticion fuera de tarea de una dentro de tarea. Debe usarse como segunda opinion junto al escaner de reglas.
- Las cifras publicadas corresponden al modelo `builtin` (regresion logistica), no al DeBERTa afinado; el rendimiento real del DeBERTa no esta verificado en la informacion disponible.
- Ruido en las etiquetas: documentacion y codigo de repositorios se etiquetan como benignos y pueden quedar documentos que describan ataques.
- Sesgo de plantillas: aproximadamente la mitad de los ataques provienen de plantillas, por lo que el modelo solo ha visto lo que las plantillas pueden expresar. El split por plantilla mitiga la fuga, pero no amplia la cobertura mas alla de las plantillas.
- Falsos positivos en negativos dificiles: 3.9% en correos y avisos benignos con el modelo `builtin`, lo que puede generar avisos innecesarios en flujos con mucho texto legitimo que usa vocabulario parecido a ataques.
- Cobertura limitada en familias de poisoning no vistas: recall 0.54 en ejecucion de comandos, 0.33 en phishing de credenciales y 0.27 en manipulacion de preferencias.
- No se documentan idiomas soportados ni longitud de contexto; se desconoce el comportamiento fuera del ingles.
- La licencia es MIT, permisiva para uso comercial, pero el modelo base `protectai/deberta-v3-small-prompt-injection-v2` tiene su propia licencia que no se detalla en la informacion disponible y conviene verificar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-15, por lo que se trata de un artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/devangoyal/mcp-gateway-deberta-small
- Modelo base: `protectai/deberta-v3-small-prompt-injection-v2` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Repositorio del gateway y scripts de entrenamiento (`ml/train_deberta.py`, `ml/train_deberta_colab.ipynb`, `ml/sources.py`, `ml/payloads.py`, `ml/hard_negatives.py`, `evals/results/SUMMARY.md`): referenciados en la model card sin URL directa en la informacion disponible
- Conjuntos de datos publicos citados: `microsoft/llmail-inject-challenge`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `deepset/prompt-injections`, `Lakera/gandalf_ignore_instructions`, `jackhhao/jailbreak-classification`, `glaiveai/glaive-function-calling-v2` (sin URL directa en la informacion disponible)
