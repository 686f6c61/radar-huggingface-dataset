# mateo-bryant-ml3752/tron-prescan-fr-addr-58b9b4

## Resumen

Este repositorio de Hugging Face, identificado como `mateo-bryant-ml3752/tron-prescan-fr-addr-58b9b4`, no contiene un modelo de inteligencia artificial en el sentido habitual del termino. Se trata de una model card que documenta una herramienta web de analisis en lectura de direcciones TRON, con enfasis en la validacion de formato Base58, la consulta de saldos TRX, Energy y Bandwidth, el filtrado AML de USDT TRC-20 y la deteccion de autorizaciones de gasto activas. El autor publica el contenido bajo licencia MIT y lo etiqueta con el idioma frances (`fr`).

El artefacto no declara arquitectura de red neuronal, parametros, contexto ni pesos entrenados. Los campos de pipeline y de descargas aparecen vacios o a cero, y la model card describe un flujo de trabajo operativo (pegar una direccion publica de 34 caracteres que empieza por T, leer un informe y actuar antes de enviar fondos) mas que un modelo generativo. Su relevancia practica es, por tanto, la de una especificacion funcional de un panel de pre-analisis blockchain, no la de un modelo evaluable en tareas de lenguaje.

La ficha se redacta siguiendo la estructura solicitada, pero conviene advertir de entrada que la mayoria de los apartados tecnicos (arquitectura, entrenamiento, benchmarks, requisitos de hardware y comparativas) no son aplicables porque la informacion proporcionada no describe un modelo de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe una arquitectura de modelo; documenta una herramienta de analisis de direcciones TRON) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (`fr`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. La model card describe exclusivamente un conjunto de comprobaciones sobre la cadena TRON: validacion del formato Base58 con prefijo T y longitud de 34 caracteres, verificacion de activacion de cuenta, consulta de saldos TRX, Energy y Bandwidth, calculo de un score de exposicion AML para USDT TRC-20, listado de contratos y operadores con permisos de gasto (`spenders`) y deteccion de configuraciones multi-firma o cambios sospechosos en derechos de propiedad.

Tampoco se documenta ninguna innovacion tecnica en el sentido de decodificacion especulativa, atencion lineal o arquitecturas hibridas. El unico elemento diferencial declarado es el caracter de solo lectura de la herramienta: todas las consultas se realizan sobre el registro publico de la blockchain y la model card insiste en que nunca deben introducirse frases semilla de 12 o 24 palabras ni claves privadas.

## Capacidades

- Validacion de formato de direccion TRON: comprueba prefijo T y longitud de 34 caracteres en Base58.
- Comprobacion de activacion de cuenta en la cadena.
- Consulta de saldos de TRX, Energy y Bandwidth.
- Calculo de score de riesgo AML para USDT TRC-20, con senalizacion de interacciones con direcciones sancionadas o USDT comprometidos.
- Listado de autorizaciones de gasto TRC-20 activas (contratos inteligentes y operadores terceros con permiso para debitar tokens sin nueva firma).
- Deteccion de configuraciones multi-firma y de modificaciones sospechosas en los derechos de propiedad del monedero.
- Funcionamiento estrictamente en lectura sobre el registro publico, sin manejo de claves privadas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Verificacion previa a una transferencia P2P u OTC: el usuario pega la direccion de la contraparte y revisa el score AML de USDT TRC-20 antes de enviar fondos, reduciendo el riesgo de recibir tokens vinculados a fraudes o entidades sancionadas y de sufrir el bloqueo posterior de la cuenta en un exchange.
- Auditoria de autorizaciones TRC-20: se listan los contratos y operadores con permiso de gasto activo para identificar autorizaciones ilimitadas y revocarlas cuando ya no son necesarias.
- Comprobacion de recursos de red antes de una transferencia TRC-20: la consulta de Energy y Bandwidth permite estimar el coste en TRX de la operacion y decidir si conviene delegar o alquilar recursos.
- Deteccion de riesgo de toma de control del monedero: los indicadores multi-firma y de cambios en derechos de propiedad ayudan a detectar configuraciones anomales antes de operar.
- Revision de contrapartes en un flujo de cumplimiento: equipos con obligaciones AML pueden usar el informe como primer filtro documental antes de escalar a un analisis mas profundo.
- Formacion y concienciacion de usuarios: la model card y el flujo en tres pasos (pegar direccion, analizar informe, actuar antes de enviar) sirven como material didactico sobre buenas practicas en el uso de TRON y USDT.
- Integracion en procesos internos de tesoreria: verificacion rutinaria de direcciones de destino antes de pagos programados en TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni se describe un modelo ejecutable localmente).
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no aplica segun la informacion disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; la herramienta descrita se accede mediante un sitio web externo en modo lectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de IA comparable con alternativas de la misma categoria; se limita a documentar una herramienta de analisis de direcciones TRON.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal, pese a estar alojado en Hugging Face con etiquetas de idioma y licencia.
- El repositorio tiene 0 descargas y 0 likes, y no publica pesos, pipeline ni artefactos tecnicos verificables.
- La model card incluye enlaces a un dominio externo (`troncheckhub.com`) y texto promocional; conviene tratar el contenido como material de terceros no auditado.
- El analisis AML descrito es un score heuristico; no se documenta la metodologia, las fuentes de listas de sanciones ni la calibracion del riesgo.
- La herramienta se declara de solo lectura y sin valor de consejo financiero o juridico; no sustituye un proceso de cumplimiento normativo formal.
- El idioma declarado es exclusivamente frances, lo que limita su uso documental en otros idiomas.
- La licencia MIT permite uso comercial del contenido del repositorio, pero no se especifican condiciones de uso del servicio web externo enlazado.
- Existe riesgo de que el nombre y las etiquetas del repositorio induzcan a confundirlo con un modelo de IA; cualquier integracion en produccion deberia basarse en la documentacion del servicio real, no en esta model card.

## Enlaces

- Hugging Face: https://huggingface.co/mateo-bryant-ml3752/tron-prescan-fr-addr-58b9b4
- Sitio enlazado en la model card (verificacion de direccion y AML TRC-20): https://troncheckhub.com/fr/?s=hf&c=addr
