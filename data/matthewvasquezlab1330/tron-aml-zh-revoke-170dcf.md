# matthewvasquezlab1330/tron-aml-zh-revoke-170dcf

## Resumen

`matthewvasquezlab1330/tron-aml-zh-revoke-170dcf` es un repositorio publicado en Hugging Face cuyo contenido no es un modelo de lenguaje entrenado, sino una ficha descriptiva en chino (zh) de una herramienta de analisis de cadena centrada en TRON y en tokens TRC-20 como USDT. El artefacto describe una utilidad de solo lectura que consulta el libro publico de TRON para verificar el estado de activacion de una direccion, sus saldos de TRX, energia y ancho de banda, las autorizaciones de gasto de contratos TRC-20 vigentes y una puntuacion de riesgo AML.

El repositorio no incluye pesos, arquitectura de red neuronal, tokenizador ni pipeline de inferencia declarado. La unica informacion tecnica disponible es la especificacion funcional de la herramienta descrita en la model card: formato de direccion Base58 con prefijo T de 34 caracteres, consulta de recursos de red, listado de allowances TRC-20 y deteccion de estructuras multifirma.

Su relevancia es limitada desde el punto de vista de IA: se trata de un caso de uso de analitica blockchain y cumplimiento normativo documentado como si fuera una ficha de modelo, con licencia MIT e idioma declarado zh. No se han publicado datos de entrenamiento, parametros ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe una arquitectura de red neuronal; documenta una herramienta de consulta de libro publico) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el contenido es una model card en Markdown) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de modelo, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste como RLHF o DPO. El repositorio no contiene artefactos de pesos ni configuracion de inferencia.

Lo que si se documenta es la especificacion funcional de la herramienta descrita, organizada en cuatro dimensiones de comprobacion: validacion de formato y estado de activacion de la direccion (ADDR), cribado de riesgo AML sobre USDT TRC-20 (AML), listado de autorizaciones de gasto de contratos TRC-20 con marcado de allowances ilimitadas (TRC-20) y deteccion de estructuras multifirma o cambios de permisos activos (PRE-SCAN). La consulta se presenta como estrictamente de solo lectura sobre el libro publico de TRON, sin firma ni importacion de claves.

## Capacidades

- Consulta de solo lectura de direcciones publicas TRON en formato Base58 con prefijo T de 34 caracteres.
- Lectura del estado de activacion de la cuenta, saldo de TRX y cuotas disponibles de energia y ancho de banda.
- Listado de autorizaciones de gasto (allowances) vigentes de contratos TRC-20 sobre tokens como USDT, con enfasis en permisos de cantidad ilimitada.
- Puntuacion de riesgo AML basada en asociaciones en cadena con etiquetas de alto riesgo, entidades sancionadas y flujos de fondos anomalos.
- Deteccion de estructuras de multifirma y de cambios de permisos activos en la cuenta.
- Interfaz y documentacion en chino (zh).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Verificacion previa a una transferencia P2P u OTC: antes de enviar o recibir USDT TRC-20, el usuario consulta la direccion de la contraparte para revisar su puntuacion de riesgo AML y evitar fondos contaminados que puedan provocar bloqueos en el exchange.
- Revision periodica de allowances: un titular de wallet lista las autorizaciones TRC-20 vigentes, identifica permisos ilimitados concedidos a dApps y decide cuales revocar para reducir la superficie de ataque.
- Auditoria de seguridad de una cuenta propia: se comprueba si la cuenta ha sido convertida en multifirma o si existen cambios de permisos activos no reconocidos, lo que permite detectar tomas de control maliciosas.
- Planificacion de costes de transaccion: la consulta de energia, ancho de banda y saldo de TRX permite estimar si la cuenta dispone de recursos suficientes antes de ejecutar una transferencia o una llamada a contrato.
- Cribado de cumplimiento en entornos de analitica: un equipo de compliance puede usar la especificacion como referencia para integrar comprobaciones de riesgo AML sobre direcciones TRON en sus propios flujos internos.
- Formacion y documentacion en chino: el material sirve como guia en zh sobre riesgos de allowances ilimitadas y buenas practicas de precomprobacion antes de operar con TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica pesos ni modelo ejecutable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no hay artefactos de modelo que desplegar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de lenguaje ni una familia de modelos comparable; su contenido es una especificacion de herramienta de analitica de cadena en TRON.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: no es un modelo ejecutable y no puede evaluarse con metricas de IA.
- La puntuacion de riesgo AML se basa en asociaciones en cadena y etiquetas; puede producir falsos positivos y falsos negativos, por lo que no debe usarse como unica fuente para decisiones de cumplimiento.
- La model card declara explicitamente que el analisis es de solo lectura y no constituye asesoramiento de inversion, legal ni de cumplimiento.
- El contenido esta orientado a un publico de habla china (zh); no se documenta soporte de otros idiomas.
- Riesgo de phishing y de suplantacion: la model card enlaza a un dominio externo de terceros; conviene verificar la autenticidad del enlace antes de introducir cualquier direccion.
- Advertencia de seguridad del propio autor: nunca deben introducirse frases mnemonicas de 12 o 24 palabras ni claves privadas en herramientas de este tipo.
- La licencia MIT permite uso comercial, pero no se documenta ninguna garantia sobre la exactitud de los datos devueltos.
- Fecha de creacion y actualizacion del repositorio: 2026-12-17; descargas y likes registrados: 0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matthewvasquezlab1330/tron-aml-zh-revoke-170dcf
- Herramienta enlazada desde la model card (zh): https://tronaddrcheck.com/zh/?s=hf&c=revoke
