# isabellaroberts427311/trc20-revoke-es-revoke-dd998b

## Resumen

El repositorio `isabellaroberts427311/trc20-revoke-es-revoke-dd998b` no contiene un modelo de IA en el sentido habitual del termino: es una ficha de Hugging Face que empaqueta una guia de referencia en castellano sobre auditoria y revocacion de permisos (allowances) de tokens TRC-20 en la red TRON, con enfasis en USDT. El autor publica bajo el identificador `isabellaroberts427311` y la licencia MIT, con la etiqueta de idioma `es` y una unica revision creada y actualizada el 17 de diciembre de 2026.

La model card describe un procedimiento de solo lectura para inspeccionar direcciones publicas de TRON (formato Base58 con prefijo T, 34 caracteres): comprobacion de activacion de cuenta, saldos de TRX, Energy y Bandwidth, puntuacion de riesgo AML sobre USDT TRC-20, enumeracion de aprobaciones de gasto activas o ilimitadas y deteccion de configuraciones multi-firma. El texto remite a un sitio externo (`trcrevokecheck.com`) para realizar el escaneo.

No se proporciona ninguna arquitectura de red neuronal, numero de parametros, longitud de contexto, dataset de entrenamiento ni pesos descargables. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline de inferencia. Cualquier evaluacion como modelo de lenguaje debe hacerse con esa cautela: se trata de contenido documental, no de un checkpoint utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo de IA; es una guia de referencia en texto) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Castellano (`es`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el contenido es la model card en Markdown) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal declarada. El repositorio no incluye ficheros de pesos, configuracion de transformer, tokenizador ni script de entrenamiento. El contenido es una ficha descriptiva en Markdown con una tabla de parametros de escaneo y secciones de procedimiento (ADDR, AML, TRC-20, PRE-SCAN).

Tampoco se documenta ningun proceso de entrenamiento, conjunto de datos, numero de tokens, ajuste por instrucciones, RLHF o DPO. Las etiquetas del repositorio (`tron`, `trc20`, `usdt`, `onchain-telemetry`, `public-ledger`, `defi-safety`) describen el dominio tematico del texto, no caracteristicas de un modelo entrenado.

## Capacidades

- Descripcion en castellano de un procedimiento de auditoria de solo lectura sobre direcciones publicas de TRON.
- Enumeracion de los campos que deben revisarse antes de operar: formato de direccion Base58 con prefijo T, estado de activacion, saldos de TRX, Energy y Bandwidth.
- Explicacion del concepto de aprobacion ilimitada (allowance) de TRC-20 y de la necesidad de revocarla.
- Referencia a la evaluacion de riesgo AML sobre USDT TRC-20 (exposicion a entidades sancionadas y fondos marcados).
- Mencion de alertas multi-firma y permisos de cuenta.
- Seccion de preguntas frecuentes con aclaraciones sobre el caracter de solo lectura del procedimiento.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Revision previa a una transferencia P2P u OTC de USDT: el texto sirve como lista de comprobacion para verificar la direccion de la contraparte antes de enviar fondos, consultando activacion, recursos y alertas AML.
- Auditoria de aprobaciones concedidas a dApps: permite identificar allowances activas o ilimitadas que un usuario otorgo en el pasado y decidir cuales revocar desde su propia billetera.
- Formacion de usuarios noveles en seguridad on-chain: la ficha explica en castellano que es una aprobacion ilimitada y por que conviene limitarla, con un lenguaje accesible para quien no conoce TRON.
- Soporte en mesas de ayuda de exchanges o billeteras: como material de referencia para redactar respuestas sobre por que una direccion aparece marcada o que significa una alerta multi-firma.
- Documentacion interna de cumplimiento: base para describir que senales (AML, allowances, multi-sig) se revisan antes de aceptar depositos TRC-20 en un flujo operativo.
- Elaboracion de guiones de concienciacion sobre estafas: el texto enfatiza que nunca deben introducirse frases semilla ni claves privadas en herramientas de terceros, lo que resulta util en campanas antifraude.
- Nota: todos estos casos son usos documentales del texto; el repositorio no ejecuta el escaneo ni consulta la blockchain por si mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no existen metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos ni modelo que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el contenido es un documento Markdown.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria, dado que el repositorio no contiene un modelo de IA. Como referencia de categoria documental, podria compararse con otras guias de seguridad on-chain publicadas en Hugging Face, pero no se dispone de datos de esas fichas para establecer una comparacion con cifras.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no puede generar texto, razonar ni ejecutar codigo. Etiquetarlo o buscarlo como modelo de IA llevaria a una evaluacion erronea.
- La model card incluye un enlace externo (`trcrevokecheck.com`) y afirmaciones sobre escaneo AML y revocacion de permisos que no pueden verificarse con la informacion disponible; conviene tratarlas con cautela.
- El texto advierte explicitamente de que nunca deben introducirse frases semilla de 12/24 palabras ni claves privadas en herramientas de terceros; esa advertencia es relevante y debe respetarse.
- La ficha se autodeclara informativa y no asesoramiento financiero; no hay evidencia de auditoria independiente del procedimiento descrito.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma marca temporal, lo que sugiere un artefacto recien publicado sin validacion de la comunidad.
- La licencia MIT permite uso comercial y modificacion del texto, pero no otorga ninguna garantia sobre la exactitud de las afirmaciones tecnicas ni sobre el sitio externo enlazado.
- El contenido esta unicamente en castellano; no hay version en otros idiomas en este repositorio.
- No se declara pipeline, ni ficheros de configuracion, ni metadatos de entrenamiento; cualquier integracion automatica que espere un checkpoint fallara.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/isabellaroberts427311/trc20-revoke-es-revoke-dd998b
- Sitio externo enlazado en la model card: https://trcrevokecheck.com/es/?s=hf&c=revoke
